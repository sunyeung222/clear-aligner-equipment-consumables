#!/usr/bin/env python3
"""Validate CSV tables: schema, source_url, route values, duplicates, DOI."""
import csv, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
ROUTES = {"thermoformed", "direct_printed", "shared", "unknown"}  # unknown = route not stated in source (evidence only; see data-dictionary)
errors = []
def load(name, required, routed=True):
    path = ROOT / "data" / name
    with path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        errors.append(f"{name}: empty"); return rows
    missing = [c for c in required if c not in rows[0]]
    if missing: errors.append(f"{name}: missing columns {missing}")
    for i, r in enumerate(rows, start=2):
        if routed and not (r.get("source_url") or "").startswith("http"):
            errors.append(f"{name} line {i}: source_url not http")
        if routed and r.get("route") not in ROUTES:
            errors.append(f"{name} line {i}: bad route {r.get('route')!r}")
        if routed and r.get("verification_status") not in {"source_checked", "unknown", "verified", "partially_verified", "unverified"}:
            errors.append(f"{name} line {i}: bad verification_status")
        if routed and not re.match(r"^\d{4}-\d{2}-\d{2}$", r.get("accessed_date") or ""):
            errors.append(f"{name} line {i}: bad accessed_date")
    from collections import Counter
    print(f"{name}: {len(rows)} records" + (f", routes={dict(Counter(r['route'] for r in rows))}" if routed else ""))
    return rows

eq = load("equipment.csv", ["equipment_id","product_name","company","category","route","key_specs","price_public","source_url","accessed_date","verification_status"])
co = load("consumables.csv", ["consumable_id","product_name","company","category","route","key_specs","price_public","source_url","accessed_date","verification_status"])
cp = load("companies.csv", ["company_id","company","headquarters_country","route","product_lines","source_url","accessed_date","verification_status"])
ev = load("evidence.csv", ["evidence_id","study","authors","year","design","route","topic","sample_size","key_finding","doi","source_url","accessed_date","verification_status"])
load("data-dictionary.csv", ["table","field","description_en","description_zh","unit","allowed_values","unknown_semantics","source_requirement"], routed=False)
for name, rows, key in [("equipment",eq,"equipment_id"),("consumables",co,"consumable_id"),
                        ("companies",cp,"company_id"),("evidence",ev,"evidence_id")]:
    ids = [r[key] for r in rows]
    if len(ids) != len(set(ids)): errors.append(f"{name}: duplicate {key}")
    names = [(r.get("product_name") or r.get("company") or r.get("doi") or "").strip().lower() for r in rows]
    dup = [n for n in set(names) if names.count(n) > 1 and n]
    if dup: errors.append(f"{name}: duplicate names {dup[:5]}")
for i, r in enumerate(ev, start=2):
    if not r["doi"].strip().startswith("10."):
        errors.append(f"evidence line {i}: bad DOI {r['doi']!r}")
# no real-name leakage guard
for p in list((ROOT/"data").glob("*.csv")) + [ROOT/"README.md", ROOT/"CITATION.cff"]:
    if p.exists() and re.search(r"Sen Yang|Jinwu|jinwu", p.read_text(encoding="utf-8", errors="ignore")):
        errors.append(f"{p.name}: real-name leakage")
if errors:
    print("FAIL"); [print(" -", e) for e in errors]; sys.exit(1)
print("validate OK")
