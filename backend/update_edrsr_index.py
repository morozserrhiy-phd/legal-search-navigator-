cat_code = (row.get("category_code") or "").strip()
                cat_name = categories.get(cat_code, "")
                judge = (row.get("judge") or "").strip()

                review_url = f"https://reyestr.court.gov.ua/Review/{doc_id}"
                rtf_url = (row.get("doc_url") or "").strip()

                batch.append((doc_id, cause_num, court_name, adj_date, doc_type, justice_name, cat_name, judge, review_url))
                if len(batch) >= 10000:
                    cur.executemany(
                        "INSERT OR REPLACE INTO decisions VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                        batch,
                    )
                    batch.clear()

                court_low = court_name.lower()
                if "верховн" in court_low or "касаційн" in court_low:
                    rec = {
                        "doc_id": doc_id,
                        "cause_num": cause_num,
                        "court": court_name,
                        "date": adj_date,
                        "type": doc_type,
                        "justice": justice_name,
                        "category": cat_name,
                        "judge": judge,
                        "url": review_url,
                    }
                    if rtf_url:
                        rec["rtf"] = rtf_url

                    type_low = doc_type.lower()
                    if "постанов" in type_low or "рішен" in type_low:
                        sc_postanovy.append(rec)
                    else:
                        sc_other.append(rec)

        if batch:
            cur.executemany(
                "INSERT OR REPLACE INTO decisions VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                batch,
            )
        conn.commit()
        conn.close()

    # Формуємо підсумковий список: спочатку найсвіжіші постанови ВС, добираємо інші лише якщо менше ліміту
    sc_records = list(sc_postanovy)
    if len(sc_records) < MAX_JSON_RECORDS:
        need = MAX_JSON_RECORDS - len(sc_records)
        sc_records.extend(list(sc_other)[-need:])
    sc_records.sort(key=lambda r: r.get("date") or "", reverse=True)

    os.makedirs(os.path.dirname(JSON_OUT) or ".", exist_ok=True)
    payload = {
        "updated_at": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "source": "Відкриті дані ДСАУ (https://court.gov.ua/opendata/)",
        "total_postanovy": len(sc_postanovy),
        "records": sc_records,
    }
    with open(JSON_OUT, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, separators=(",", ":"))
    print(
        f"Оновлено: {len(sc_records)} записів ВС (із них постанов/рішень: {len(sc_postanovy)}) "
        f"у {JSON_OUT} та повний SQLite-індекс у {SQLITE_OUT}"
    )


def main() -> None:
    if not EDRSR_ZIP_URL:
        print("Змінну EDRSR_ZIP_URL не задано. Залишаємо поточний стартовий індекс без змін.")
        return
    print(f"Завантаження архіву відкритих даних ЄДРСР: {EDRSR_ZIP_URL}")
    resp = requests.get(EDRSR_ZIP_URL, timeout=180)
    resp.raise_for_status()
    process_zip(resp.content)


if __name__ == "__main__":
    main()
