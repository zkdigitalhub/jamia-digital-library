#!/usr/bin/env python3
"""Refresh the discovery catalogue with Urdu text items from Internet Archive.
This indexes metadata only; it does not download or re-host book files.
"""
import json
import os
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "database" / "books.json"
API = "https://archive.org/advancedsearch.php"
QUERY = 'mediatype:texts AND (language:urd OR language:Urdu)'
FIELDS = ["identifier", "title", "creator", "date", "subject", "description", "downloads", "language"]
ROWS = int(os.environ.get("IA_ROWS", "100"))
MAX_PAGES = int(os.environ.get("IA_MAX_PAGES", "10"))


def fetch_page(page: int) -> dict:
    params = {"q": QUERY, "fl[]": FIELDS, "rows": ROWS, "page": page, "output": "json", "sort[]": "downloads desc"}
    url = API + "?" + urllib.parse.urlencode(params, doseq=True)
    request = urllib.request.Request(url, headers={"User-Agent": "JamiaDigitalLibrary/1.0 (metadata catalogue)"})
    with urllib.request.urlopen(request, timeout=35) as response:
        return json.load(response)


def clean(value):
    if isinstance(value, list):
        return ", ".join(str(x) for x in value)
    return "" if value is None else str(value)


def main():
    entries, seen = [], set()
    for page in range(1, MAX_PAGES + 1):
        payload = fetch_page(page)
        response = payload.get("response", {})
        docs = response.get("docs", [])
        if not docs:
            break
        for doc in docs:
            identifier = clean(doc.get("identifier"))
            if not identifier or identifier in seen:
                continue
            seen.add(identifier)
            entries.append({
                "id": identifier,
                "title": clean(doc.get("title")) or "بلا عنوان",
                "author": clean(doc.get("creator")) or "نامعلوم مصنف",
                "date": clean(doc.get("date")),
                "subjects": clean(doc.get("subject")),
                "description": clean(doc.get("description")),
                "downloads": int(doc.get("downloads") or 0),
                "language": clean(doc.get("language")),
                "category": "",
                "source": "Internet Archive",
                "source_id": identifier,
                "cover": f"https://archive.org/services/img/{urllib.parse.quote(identifier)}",
                "read_url": f"https://archive.org/details/{urllib.parse.quote(identifier)}",
                "pdf_url": "",
                "license": "Check source item before redistribution",
                "verified": False
            })
        if page * ROWS >= int(response.get("numFound", 0)):
            break
        time.sleep(1.2)
    data = {"schema_version": 1, "library": "Jamia Digital Library", "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "source": "Internet Archive metadata search", "notice": "Discovery metadata only. Verify item availability and rights before redistribution.", "books": entries}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(entries)} catalogue records to {OUT}")


if __name__ == "__main__":
    main()
