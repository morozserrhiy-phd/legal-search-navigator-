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


def load_lookup(zf, name_part):
    for fname in zf.namelist():
        if name_part in fname.lower() and fname.lower().endswith(".csv"):
            result = {}
            with zf.open(fname) as raw:
                reader = csv.reader(io.TextIOWrapper(raw, encoding="utf-8-sig", errors="replace"), delimiter="\t")
                next(reader, None)
                for row in reader:
                    if len(row) >= 2:
                        result[row[0].strip()] = row[1].strip()
            return result
    return {}


def process_zip(zip_path):
    with zipfile.ZipFile(zip_path) as zf:
        courts = load_lookup(zf, "courts")
        judgments = load_lookup(zf, "judgment_forms")

        doc_file = next(
            (f for f in zf.namelist() if "documents" in f.lower() and f.lower().endswith(".csv")),
            None,
        )
        if not doc_file:
            raise RuntimeError("У ZIP-архіві не знайдено файл documents.csv")

        sc_records = []
        with zf.open(doc_file) as raw:
            reader = csv.DictReader(io.TextIOWrapper(raw, encoding="utf-8-sig", errors="replace"), delimiter="\t")
            for row in reader:
                doc_id = (row.get("doc_id") or "").strip()
                cause_num = (row.get("cause_num") or "").strip()
                court_code = (row.get("court_code") or "").strip()
                court_name = courts.get(court_code, court_code)
                adj_date = (row.get("adjudication_date") or "").strip()[:10]
                form_code = (row.get("judgment_code") or "").strip()
                doc_type = judgments.get(form_code, "Судове рішення")
                url = (row.get("doc_url") or "").strip() or (f"https://reyestr.court.gov.ua/Review/{doc_id}" if doc_id else "")

                if not doc_id:
                    continue

                if ("верховн" in court_name.lower() or "касаційн" in court_name.lower()) and len(sc_records) < MAX_JSON_RECORDS:
                    sc_records.append({
                        "doc_id": doc_id,
                        "cause_num": cause_num,
                        "court": court_name,
                        "date": adj_date,
                        "type": doc_type,
                        "summary": f"{doc_type} Верховного Суду (відкриті дані ДСАУ).",
                        "url": url,
                    })

    os.makedirs(os.path.dirname(JSON_OUT) or ".", exist_ok=True)
    payload = {
        "updated_at": datetime.now(timezone.utc).strftime("%Y-%m-%d"),
        "source": "Відкриті дані ДСАУ (https://court.gov.ua/opendata/)",
        "records": sc_records,
    }
    with open(JSON_OUT, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
    print(f"Оновлено: {len(sc_records)} записів Верховного Суду у {JSON_OUT}")


def main():
    if not EDRSR_ZIP_URL:
        print("Змінну EDRSR_ZIP_URL не задано.")
        return
    print(f"Завантаження: {EDRSR_ZIP_URL}")
    headers = {"User-Agent": "Mozilla/5.0 (compatible; LegalSearchNavigator/1.3)"}
    tmp_zip = "edrsr_tmp.zip"
    with requests.get(EDRSR_ZIP_URL, headers=headers, stream=True, timeout=300) as resp:
        resp.raise_for_status()
        with open(tmp_zip, "wb") as f:
            for chunk in resp.iter_content(chunk_size=1024 * 1024):
                if chunk:
                    f.write(chunk)
    try:
        process_zip(tmp_zip)
    finally:
        if os.path.exists(tmp_zip):
            os.remove(tmp_zip)


if __name__ == "__main__":
    main()
