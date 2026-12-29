#!/usr/bin/env python3
"""Information screening only — not a clinical or procurement recommendation.
Filter equipment/consumables by route, category and keyword."""
import argparse, csv
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--table", choices=["equipment", "consumables"], default="equipment")
    ap.add_argument("--route", choices=["thermoformed", "direct_printed", "shared", "unknown", "all"], default="all")
    ap.add_argument("--category", default="")
    ap.add_argument("--keyword", default="")
    a = ap.parse_args()
    with (ROOT / "data" / f"{a.table}.csv").open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    out = [r for r in rows
           if (a.route == "all" or r["route"] == a.route or r["route"] == "shared")
           and (not a.category or a.category.lower() in r["category"].lower())
           and (not a.keyword or a.keyword.lower() in
                (r["product_name"] + r["company"] + r["key_specs"]).lower())]
    print(f"{a.table}: {len(out)}/{len(rows)} match (route={a.route} category={a.category or '-'} keyword={a.keyword or '-'})")
    for r in out:
        print(f"- [{r['route']}] {r['product_name']} | {r['company']} | {r['category']} | {r['source_url']}")
    print("Note: information screening only; verify specs with the manufacturer before any decision.")
if __name__ == "__main__":
    main()
