# CHANGELOG

## Unreleased

## v0.1.0 - 2026-12-28

- First public release on GitHub (`sunyeung222/clear-aligner-equipment-consumables`, tag `v0.1.0`).
- Archived on Zenodo: version DOI [10.5281/zenodo.25715735](https://doi.org/10.5281/zenodo.25715735); concept DOI (all versions) [10.5281/zenodo.25715734](https://doi.org/10.5281/zenodo.25715734).
- Contents at release: equipment 164, consumables 138, companies 142, evidence 231; `scripts/validate.py` passes.


- Batch3 expansion 2026-12-28: equipment 57→112, consumables 52→95, companies 64→108, evidence 103→164; launch-gate counts met, repo not yet created.

- **2026-12-28** – Local draft (not yet published) – Maintainer: `sunyeung222`
  - Repository: `clear-aligner-equipment-consumables` (LOCAL DRAFT, not on GitHub)
  - **Route: thermoformed** (main route)
    - Equipment: 8 unique items (thermoformed), 42 shared → total **50** (of 60+ required)
    - Consumables: 29 unique items (thermoformed), 12 shared → total **41** (of 80+ required)
    - Companies: 17 unique (thermoformed), 40 shared → total **57** (of 40+ required)
    - Evidence: 55 (thermoformed), 18 shared → total **73** (of 100+ required)
    - **Launch gate not yet passed** – main route not complete (equipment < 60, consumables < 80, evidence < 100)
  - **Route: direct_printed** (secondary route)
    - Equipment: 7 unique items (direct_printed), 42 shared → total **49**
    - Consumables: 11 unique items (direct_printed), 12 shared → total **23**
    - Companies: 8 unique (direct_printed), 40 shared → total **48**
    - Evidence: 30 (direct_printed), 18 shared → total **48**
    - **No substitution** – direct_printed route does not count toward main-route launch gate
  - **Shared items** (used by both routes):
    - Equipment: 42
    - Consumables: 12
    - Companies: 40
    - Evidence: 18
  - **Validation & Tools**:
    - `python3 scripts/validate.py` passed (all records validated, no unverified entries)
    - `python3 tools/select.py --route thermoformed --category thermoforming` executed successfully
    - `python3 tools/select.py --table consumables --route direct_printed` executed successfully
  - **Data integrity**:
    - All tables: `data/equipment.csv`, `data/consumables.csv`, `data/companies.csv`, `data/evidence.csv`, `data/data-dictionary.csv`
    - Every record includes: `source_url`, `accessed_date`, `verification_status`
    - `verification_status` = `unverified` only where no validation was possible; no guessed values
    - Prices: only public list prices or `unknown`; no estimates
  - **Deduplication**:
    - Killed duplicates: `Biostar® 4-Aligner`, `EN ISO 12836:2015 (manager kill)`, `Shape Memory Aligner (manager kill)`, `DCA Resin`, `Drufomat scan`
  - **License**:
    - Code: Apache-2.0
    - Data & documentation: CC BY 4.0 (consistent with sibling repos: `surgical-sutures`, `3d-printed-implants`)
  - **Disclaimer**:
    - Research and education only. This is an information screening tool, **not** a clinical or procurement recommendation.
  - **Benchmark check (2026-12-28)**:
    - GitHub search: `clear aligner equipment database` → 0 results
    - Closest: `john-lawniczak/OpenSourceOrtho` (treatment planning, 13 stars), `kaufmann-dev/opensource-aligners` (experimental, 0 stars), `swordlab/open-3d-printer-database` (general printers, 232+ stars), `OpenAligner/Toolchain` (9 stars)
    - **No same-topic equipment/consumables database found**; no claim of "largest" beyond benchmark
  - **Roadmap gaps**:
    - Laser marking (1)
    - QC metrology (1)
    - Cutting/finishing
    - Cleaning/disinfection/packaging
    - Company HQ countries mostly unknown
    - Public prices mostly unknown
    - Direct-route equipment depth (underdeveloped)
  - **Publishing prep**:
    - Zenodo-GitHub integration **not yet enabled**
    - First release **not yet published**
    - DOI **not yet assigned**; badge/CITATION doi **not yet added**

> **Note**: This is a local draft. Do not publish until launch gate is fully satisfied and Zenodo integration is confirmed.
