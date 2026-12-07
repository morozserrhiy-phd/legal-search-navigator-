from collections import deque
import csv, io, json, os, sys, zipfile
from datetime import datetime, timezone
import requests

csv.field_size_limit(min(sys.maxsize, 2**30))
URL = os.environ.get("EDRSR_ZIP_URL", "").strip()
OUT = os.environ.get("JSON_OUT", "data/edrsr_sc_index.json")
LIMIT = int(os.environ.get("MAX_JSON_RECORDS", "15000"))

def lookup(zf, part):
    for f in zf.namelist():
        if part in f.lower() and f.lower().endswith(".csv"):
            with zf.open(f) as raw:
                r = csv.reader(io.TextIOWrapper(raw, encoding="utf-8-sig", errors="replace"), delimiter="\t")
                next(r, None)
                return {row[0].strip(): row[1].strip() for row in r if len(row) >= 2}
    return {}

def main():
    if not URL:
        print("EDRSR_ZIP_URL not set"); return
    resp = requests.get(URL, timeout=180)
    resp.raise_for_status()
    with zipfile.ZipFile(io.BytesIO(resp.content)) as zf:
        courts = lookup(zf, "courts")
        forms = lookup(zf, "judgment_forms")
        cats = lookup(zf, "cause_categories")
        justs = lookup(zf, "justice_kinds")
        doc_f = next(f for f in zf.namelist() if "documents" in f.lower() and f.lower().endswith(".csv"))
        post, other = deque(maxlen=LIMIT), deque(maxlen=LIMIT)
        with zf.open(doc_f) as raw:
            for row in csv.DictReader(io.TextIOWrapper(raw, encoding="utf-8-sig", errors="replace"), delimiter="\t"):
                doc_id = (row.get("doc_id") or "").strip()
                if not doc_id: continue
                court = courts.get((row.get("court_code") or "").strip(), "")
                if "верховн" not in court.lower() and "касаційн" not in court.lower(): continue
                dtype = forms.get((row.get("judgment_code") or "").strip(), "Рішення")
                rec = {
                    "doc_id": doc_id,
                    "cause_num": (row.get("cause_num") or "").strip(),
                    "court": court,
                    "date": (row.get("adjudication_date") or "").strip()[:10],
                    "type": dtype,
                    "justice": justs.get((row.get("justice_kind") or "").strip(), ""),
                    "category": cats.get((row.get("category_code") or "").strip(), ""),
                    "judge": (row.get("judge") or "").strip(),
                    "url": f"https://reyestr.court.gov.ua/Review/{doc_id}",
                }
                if (row.get("doc_url") or "").strip(): rec["rtf"] = row["doc_url"].strip()
                (post if ("постанов" in dtype.lower() or "рішен" in dtype.lower()) else other).append(rec)
    recs = list(post)
    if len(recs) < LIMIT: recs.extend(list(other)[-(LIMIT - len(recs)):])
    recs.sort(key=lambda x: x.get("date") or "", reverse=True)
    os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump({"updated_at": datetime.now(timezone.utc).strftime("%Y-%m-%d"), "records": recs}, f, ensure_ascii=False, separators=(",", ":"))
    print(f"Оновлено: {len(recs)} записів ВС (постанов: {len(post)}) у {OUT}")

if __name__ == "__main__":
    main()
