# clear-aligner-equipment-consumables

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25715734.svg)](https://doi.org/10.5281/zenodo.25715734)

> **DOI**: concept DOI (all versions) [10.5281/zenodo.25715734](https://doi.org/10.5281/zenodo.25715734); v0.1.0 version DOI [10.5281/zenodo.25715735](https://doi.org/10.5281/zenodo.25715735). Cite the version DOI for the exact v0.1.0 release, or the concept DOI for the latest version.

A curated, open-source database of equipment and consumables for clear aligner manufacturing — supporting both traditional thermoformed and direct-printed production routes.

> **Disclaimer**: This repository is for research and educational purposes only. The tools and data provided are for information screening and do not constitute clinical recommendations, procurement advice, or endorsements. Use at your own discretion.

## Route Structure

| Route             | Focus                                  | Key Components                                                                 |
|-------------------|----------------------------------------|--------------------------------------------------------------------------------|
| **Main** (`thermoformed`) | Traditional thermoformed aligners      | Scanning, model printing, thermoforming, films, cutting/trimming, laser marking, cleaning/disinfection/packaging, QC |
| **Secondary** (`direct_printed`) | Direct-printed aligners                | Direct printers, direct resins, post-cure, post-processing, QC                |
| **Shared**        | Used by both routes                    | Common tools, materials, processes, and standards across both methods          |

> **Note**: Route counts are kept separate. No merging of counts is performed to claim main-route size.

## Data Summary

| Category        | Total | Thermoformed | Direct-Printed | Shared |
|-----------------|-------|--------------|----------------|--------|
| Equipment       | 164   | 22           | 16             | 126    |
| Consumables     | 138   | 58           | 27             | 53     |
| Companies       | 142   | 30           | 12             | 100    |
| Evidence Records| 231   | 81           | 71             | 79     |

## Quick Start

```bash
git clone https://github.com/sunyeung222/clear-aligner-equipment-consumables.git
cd clear-aligner-equipment-consumables

# Validate data integrity
python3 scripts/validate.py

# Select thermoformed equipment (e.g., thermoforming category)
python3 tools/select.py --route thermoformed --category thermoforming

# Select direct-printed consumables
python3 tools/select.py --table consumables --route direct_printed
```

## Roadmap

- **Launch Gate (Pre-Repo Creation)**:  
  - Main route (`thermoformed`) must meet:  
    - Equipment ≥ 60 (with complete `thermoformed` + `shared` coverage per category)  
    - Consumables ≥ 80  
    - Companies ≥ 40  
    - Evidence ≥ 100  
    - `scripts/validate.py` passes  
  - `direct_printed` route is counted separately and **cannot substitute** for main-route thresholds.

- **Zenodo Integration & Release**:  
  1. Enable Zenodo-GitHub integration **before** publishing the first release.  
  2. Create the first release.  
  3. Verify the DOI is issued and valid.  
  4. Add the DOI badge and `CITATION.cff` file **after** verification.

- **Known Gaps**:  
  - Company HQ countries: 61/142 still unknown  
  - Public pricing: still incomplete (equipment 58/164, consumables 63/138 with public price)  
  - Direct-printed equipment depth (16) still thinner than shared (126)  
  - Launch gate counts met 2026-12-28 (equipment 164≥60, consumables 138≥80, companies 142≥40, evidence 231≥100, validator pass); repository published and v0.1.0 released 2026-12-28 with Zenodo DOI (see badge above).

## License

- **Code**: Apache-2.0  
- **Data and Documentation**: CC BY 4.0 (same as sibling repos: `surgical-sutures`, `3d-printed-implants`)

## Contributing

Contributions are welcome! Please review the data validation and selection tools before submitting changes. All new entries must include: `source_url`, `accessed_date`, and `verification_status` (only `source_checked` or `unknown` — no guesses). See `data/data-dictionary.csv` for field definitions.

---

## 中文说明

隐形矫治器生产设备与耗材开放数据库，一主一副两条线：**主线 `thermoformed`** 为传统热成型路线（扫描、模型打印、热成型、膜片、切割修边、激光打标、清洗消毒包装、质检）；**副线 `direct_printed`** 为直接打印路线（直印打印机、直印树脂、后固化、直印后处理与质检）；`shared` 为两线共用。主副条数分开计，副线不冒充主线。

每条记录带 `source_url`、`accessed_date`、`verification_status`；查不到的值写 `unknown`，绝不编参数、型号、价格或批准号。价格只记公开标价，无公开价写 `unknown`。

> **声明**：本库仅供研究与教育。筛选工具只作信息筛选，不是临床推荐，也不是采购推荐。

上线门槛（达到后再请维护者建仓上传）：equipment ≥60、consumables ≥80、companies ≥40、evidence ≥100、校验器全过，主线先达标、副线单独计。Zenodo 顺序：先开 Zenodo–GitHub 集成，再发第一个 release，核实 DOI 后才加徽章与 CITATION 中的 DOI。

许可证：代码 Apache-2.0，自有数据与文档 CC BY 4.0（与 surgical-sutures、3d-printed-implants 两库一致）。
