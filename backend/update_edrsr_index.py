"""
Щоденний ETL-скрипт оновлення індексу постанов Верховного Суду (v2.0)
із відкритих даних Державної судової адміністрації України (ЄДРСР).

Витягує довідники:
- courts.csv (назва суду)
- judgment_forms.csv (форма рішення: Постанова, Ухвала, Рішення)
- cause_categories.csv (категорія спору)
- justice_kinds.csv (вид судочинства: Цивільне, Адміністративне, Господарське, Кримінальне)

Офіційне джерело наборів відкритих даних ДСАУ:
https://court.gov.ua/opendata/
https://data.gov.ua/organization/derzhavna-sudova-administratsiia-ukrayiny
"""

from collections import deque
import csv
import io
import json
import os
import sqlite3
import sys
import zipfile
from datetime import datetime, timezone
import requests

EDRSR_ZIP_URL = os.environ.get("EDRSR_ZIP_URL", "").strip()
JSON_OUT = os.environ.get("JSON_OUT", "data/edrsr_sc_index.json")
SQLITE_OUT = os.environ.get("SQLITE_OUT", "backend/edrsr_index.db")
MAX_JSON_RECORDS = int(os.environ.get("MAX_JSON_RECORDS", "15000"))

csv.field_size_limit(min(sys.maxsize, 2**30))


def load_lookup(zf: zipfile.ZipFile, name_part: str) -> dict:
    for fname in zf.namelist():
        if name_part in fname.lower() and fname.lower().endswith(".csv"):
            result = {}
            with zf.open(fname) as raw:
                reader = csv.reader(
                    io.TextIOWrapper(raw, encoding="utf-8-sig", errors="replace"),
                    delimiter="\t",
                )
                next(reader, None)
                for row in reader:
                    if len(row) >= 2:
                        result[row[0].strip()] = row[1].strip()
            return result
    return {}


def init_sqlite(db_path: str) -> sqlite3.Connection:
    os.makedirs(os.path.dirname(db_path) or ".", exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.execute("DROP TABLE IF EXISTS decisions")
    conn.execute("""
        CREATE TABLE decisions (
            doc_id TEXT PRIMARY KEY,
            cause_num TEXT,
            court TEXT,
            adjudication_date TEXT,
            doc_type TEXT,
            justice TEXT,
            category TEXT,
            judge TEXT,
            url TEXT
        )
    """)
    conn.execute("CREATE INDEX idx_cause_num ON decisions(cause_num)")
    return conn


def process_zip(zip_bytes: bytes) -> None:
    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        courts = load_lookup(zf, "courts")
        judgments = load_lookup(zf, "judgment_forms")
        categories = load_lookup(zf, "cause_categories")
        justices = load_lookup(zf, "justice_kinds")

        doc_file = next(
            (f for f in zf.namelist() if "documents" in f.lower() and f.lower().endswith(".csv")),
            None,
        )
        if not doc_file:
            raise RuntimeError("У ZIP-архіві не знайдено файл documents.csv")

        conn = init_sqlite(SQLITE_OUT)
        cur = conn.cursor()

        # Тримаємо найсвіжіші постанови/рішення ВС (останні за порядком у файлі),
        # а також запасний буфер інших актів ВС на випадок, якщо постанов менше ліміту
        sc_postanovy = deque(maxlen=MAX_JSON_RECORDS)
        sc_other = deque(maxlen=MAX_JSON_RECORDS)
        batch = []

        with zf.open(doc_file) as raw:
            reader = csv.DictReader(
                io.TextIOWrapper(raw, encoding="utf-8-sig", errors="replace"),
                delimiter="\t",
            )
            for row in reader:
                doc_id = (row.get("doc_id") or "").strip()
                if not doc_id:
                    continue

                cause_num = (row.get("cause_num") or "").strip()
                court_code = (row.get("court_code") or "").strip()
                court_name = courts.get(court_code, court_code)
                adj_date = (row.get("adjudication_date") or "").strip()[:10]
                form_code = (row.get("judgment_code") or "").strip()
                doc_type = judgments.get(form_code, "Судове рішення")
                justice_code = (row.get("justice_kind") or "").strip()
                justice_name = justices.get(justice_code, "")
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
