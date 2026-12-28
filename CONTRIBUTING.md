# CONTRIBUTING.md

## Overview
This repository, `clear-aligner-equipment-consumables`, is a public, open-source database of equipment and consumables used in clear aligner manufacturing. It is structured into two primary routes:  
- **MAIN route**: `thermoformed` – traditional thermoformed clear aligners (scanning, model printing, thermoforming, films, cutting/trimming, laser marking, cleaning/disinfection/packaging, QC).  
- **SECONDARY route**: `direct_printed` – direct-printed aligners (direct printers, direct resins, post-cure, post-processing, QC).  
- **shared**: items used by both routes.  

**No patient, company, or proprietary data is included.** All records are based on publicly available sources.  

This project is maintained under the alias `sunyeung222`. No real names are used anywhere in the repository.  

---

## Repository Structure

- `data/equipment.csv` – Equipment records  
- `data/consumables.csv` – Consumables records  
- `data/companies.csv` – Company records  
- `data/evidence.csv` – Source evidence (URLs and access dates)  
- `data/data-dictionary.csv` – Field definitions and validation rules  

Each record must include:  
- `source_url` (publicly accessible, verifiable)  
- `accessed_date` (ISO 8601 format: `YYYY-MM-DD`)  
- `verification_status` (one of: `verified`, `unverified`, `deduped`)  

> ❗ **Never guess** `source_url`, `accessed_date`, or `verification_status`. If unknown, leave as `unverified` and do not invent.  

---

## Route Tagging Rules

Each record must be tagged with **exactly one** of:  
- `thermoformed` (only for items used in traditional thermoforming process)  
- `direct_printed` (only for items used in direct printing process)  
- `shared` (used in both processes)  

> ⚠️ **Route counts must never be merged** to claim main-route size.  
> Example: `shared` equipment counts toward both routes but must not be double-counted in totals.  

### Valid Route Counts (validated as of 2026-12-28):
| Category        | thermoformed | direct_printed | shared | Total |
|----------------|--------------|----------------|--------|-------|
| equipment      | 8            | 7              | 42     | 57    |
| consumables    | 29           | 11             | 12     | 52    |
| companies      | 17           | 8              | 40     | 65    |
| evidence       | 55           | 30             | 18     | 103   |

> ✅ **All counts are validated via `scripts/validate.py`**.  

---

## Data Quality & Validation

### ✅ Run Validator Before PR
Before submitting any pull request:  
```bash
python3 scripts/validate.py
```
- The script checks for:  
  - Missing `source_url` or `accessed_date`  
  - Invalid `verification_status`  
  - Invalid route tagging  
  - Duplicate entries (based on `source_url` + `accessed_date`)  
  - Missing required fields in `data-dictionary.csv`  
- **PRs failing validation will be rejected.**

### 📌 Deduplication Rules
The following entries were removed during deduplication (due to being non-unique or invalid):  
- `Biostar® 4-Aligner`  
- `EN ISO 12836:2015 (manager kill)`  
- `Shape Memory Aligner (manager kill)`  
- `DCA Resin`  
- `Drufomat scan`  

> These are **not** to be re-added.  

---

## Pricing Policy

- Only **public list price** (e.g., from official websites, catalogs, or public pricing pages) is allowed.  
- If no public price is available, use `unknown`.  
- **Never** include internal, negotiated, or confidential pricing.  

---

## Tools

Use the following tools to explore and filter data:

- **Select records by route and category**:  
  ```bash
  python3 tools/select.py --route thermoformed --category thermoforming
  ```

- **Select direct-printed consumables**:  
  ```bash
  python3 tools/select.py --table consumables --route direct_printed
  ```

> These tools help ensure correct route tagging and data integrity.

---

## Licensing

- **Code**: Apache-2.0  
- **Data and documentation**: CC BY 4.0 (same as sibling repos: `surgical-sutures`, `3d-printed-implants`)  

> Attribution required when reusing data:  
> `Data from clear-aligner-equipment-consumables (https://github.com/...), licensed under CC BY 4.0.`

---

## Disclaimer

This repository is for **research and educational purposes only**.  
The selection tool is an **information screening aid**, not a clinical recommendation or procurement guide.  
No endorsement of any product, company, or process is implied.

---

## Benchmark & Uniqueness

- **GitHub search**: `clear aligner equipment database` → **0 results** (checked 2026-12-28)  
- Closest similar projects:  
  - `john-lawniczak/OpenSourceOrtho` (treatment planning, 13 stars)  
  - `kaufmann-dev/opensource-aligners` (experimental pipeline, 0 stars)  
  - `swordlab/open-3d-printer-database` (general printers, 232+ stars)  
  - `OpenAligner/Toolchain` (9 stars)  

> ❗ **No other public database of clear aligner equipment and consumables was found.**  
> Do **not** claim this is the "largest" or "only" database beyond the benchmark check.

---

## Launch Gate (Pre-GitHub)

Before creating the GitHub repository, the following must be met:  
- **Main route (thermoformed)**:  
  - `equipment` ≥ 60 (with complete coverage of thermoformed + shared categories)  
  - `consumables` ≥ 80  
  - `companies` ≥ 40  
  - `evidence` ≥ 100  
  - `scripts/validate.py` passes  
- **Direct-printed route**:  
  - Counted separately; **must not substitute** for main-route counts  

> ✅ **Maintainer approval required** before repo creation.

---

## Zenodo Integration

1. Enable **Zenodo-GitHub integration** for the repo **before** publishing the first release.  
2. Publish the first release (e.g., `v0.1.0`).  
3. Verify the **DOI** is active and valid (check via Zenodo).  
4. Add the DOI badge and `CITATION` file **only after** DOI verification.  

> ❗ **Do not add DOI badge or CITATION file before Zenodo release and verification.**

---

## Roadmap Gaps (Open Issues)

- Laser marking (1)  
- QC metrology (1)  
- Cutting/finishing tools  
- Cleaning and packaging processes  
- Company HQ countries (mostly unknown)  
- Public prices (mostly unknown)  
- Direct-printed equipment depth (underdeveloped)  

> Contributions to fill these gaps are welcome.

---

## Chinese Summary (简体中文摘要)

本仓库 `clear-aligner-equipment-consumables` 是一个公开的、开源的隐形矫治器制造设备与耗材数据库。分为两个路线：  
- **主路线**：`thermoformed`（传统热压成型矫治器，含扫描、模型打印、热压、薄膜、切割/修整、激光标记、清洁/消毒/包装、质检）  
- **次路线**：`direct_printed`（直接打印矫治器，含直接打印机、树脂、后固化、后处理、质检）  
- **shared**：两者共用项  

**不包含患者、公司或专有数据**。所有记录均来自公开来源。  

### 关键事实（截至2026-12-28）：
- 设备：57（热压8，直接打印7，共用42）  
- 耗材：52（热压29，直接打印11，共用12）  
- 公司：65（热压17，直接打印8，共用40）  
- 证据：103（热压55，直接打印30，共用18）  
- 已去重项：`Biostar® 4-Aligner`、`EN ISO 12836:2015`、`Shape Memory Aligner`、`DCA Resin`、`Drufomat scan`  

### 要求：
- 每条记录必须有 `source_url` 和 `accessed_date`（ISO 8601格式）  
- 严禁猜测，未知则标记为 `unverified`  
- 仅允许公开标价，否则为 `unknown`  
- 提交前运行 `scripts/validate.py`  
- 路线标签不可合并统计  

### 许可：
- 代码：Apache-2.0  
- 数据/文档：CC BY 4.0（与 `surgical-sutures`、`3d-printed-implants` 一致）  

### 发布前检查：
- 主路线设备≥60，耗材≥80，公司≥40，证据≥100，验证通过  
- 仅主路线可启动发布  
- Zenodo集成需在发布前启用，DOI需验证后才可添加  

> 无同类数据库，不宣称“最大”或“唯一”。  
> 未来待补项：激光标记、质检、清洁包装、公司国家、价格、直接打印设备深度。
