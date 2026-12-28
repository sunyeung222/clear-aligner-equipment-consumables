# Expansion ledger 扩容台账

External compute first （外部算力优先）; manager only sets schema/gates,
spot-checks sources, runs validator. No core/company/private data sent out.

| Batch | Date | External compute | Consumption | Added | Killed (no source / manager) |
|---|---|---|---|---|---|
| batch1 equipment+consumables | 2026-12-28 | Keenable search + Nebius Qwen3-30B extraction | Keenable 84 searches paid:false; Nebius 21 calls, in 33,379 / out 11,758 tokens | equipment 51, consumables 31 | 2 (Carbon M2 search error; Scheu cleaning name not in source) |
| evidence | 2026-12-28 | Europe PMC API + Nebius Qwen extraction | Europe PMC 6 queries ok (2 HTTP 500); Nebius 21 calls, in 35,942 / out 6,558 tokens | evidence 103 | 2 query clusters failed (shared scanner/model accuracy) |
| batch2 direct route + extra consumables | 2026-12-28 | Keenable + Nebius Qwen | Keenable 34 searches paid:false; Nebius 9 calls, in 12,311 / out 6,021 tokens | equipment +8, consumables +22 (pre-dedupe) | 2 (TP Orthodontics, Rocky Mountain: name not in source) |
| docs draft | 2026-12-28 | Nebius Qwen | 3 calls, in 2,530 / out 4,028 tokens | README/CONTRIBUTING/CHANGELOG drafts | — |
| benchmark | 2026-12-28 | Keenable + GitHub API | Keenable 5 searches paid:false | docs/benchmark.md | — |
| manager dedupe/review | 2026-12-28 | local only (validator/gates) | — | final counts below | 5 (2 duplicates, 1 duplicate variant, Shape Memory Aligner + EN ISO 12836 manager kill) |

Pirten: not used this round (Nebius/Keenable covered it; Pirten 429-prone,
verify before routing). Local compute: schema, dedupe, validator, spot-check only.

## Final counts 2026-12-28 (route-split, never merged for main-route claims)

- equipment 57 (thermoformed 8 / direct_printed 7 / shared 42)
- consumables 52 (thermoformed 29 / direct_printed 11 / shared 12)
- companies 64 (thermoformed 17 / direct_printed 8 / shared 39)
- evidence 103 (thermoformed 55 / direct_printed 30 / shared 18)

## Gaps 缺口

- equipment categories thin: laser_marking 1, qc_metrology 1, cleaning_packaging 2, cutting_finishing 3
- direct_printed equipment only 7; main-route equipment depth relies on shared
- companies headquarters_country mostly unknown; price_public mostly unknown
- evidence shared route thin (18) after 2 Europe PMC query failures

## Next batch queries 下一批

1. Laser marking / aligner marking machines (more makers), QC force/thickness
   measurement devices, aligner trimming/polishing machines.
2. Direct-printed: more direct printers/resins/post-cure (Graphy/LuxCreo depth,
   other makers), direct-route QC.
3. Company HQ countries from official about pages; public list prices where published.
4. Re-run failed Europe PMC shared clusters with narrower queries.
5. Launch gate check: equipment>=60, consumables>=80, companies>=40,
   evidence>=100, validator pass — then ask maintainer to create GitHub repo;
   enable Zenodo integration BEFORE first release.

## Batch3 2026-12-28 (gap filling, external compute, manager merge)

| Batch | External compute | Consumption | Added (merged) | Killed |
|---|---|---|---|---|
| batch3a equipment gaps | Keenable + Nebius Qwen | Keenable 29 paid:false; Nebius 8 calls in 16,864/out 10,797 | laser_marking +6, qc_metrology +6, cleaning_packaging +8, cutting_finishing +6 (all shared; Coherz ATS-100 manager route=thermoformed) | 2 search/extraction + 1 manager (ESM303 software-page source) |
| batch3b direct/thermo depth + consumables | Keenable + Nebius Qwen | Keenable 148 paid:false; Nebius 37 calls in 52,059/out 25,558 (incl. one rerun from script guard bug, disclosed) | equipment thermoformed +9, direct_printed +7, shared +13; consumables +28 | 23 + 13 route downgrades to shared (no direct evidence) |
| batch3c consumables/HQ/evidence | Keenable + Nebius Qwen + Europe PMC | Keenable 73 paid:false; Nebius 32 calls in 45,749/out 11,102; Europe PMC 4 narrow queries ok | consumables +16 net, company HQ filled 17, evidence shared +61 | 34 (incl. 24 HQ unsupported, kept unknown) |
| manager merge | local only | validate/select/tests | totals below | 7 (5 cross-batch duplicates, Rodin Titan category, ESM303) + 1 duplicate Universal tray removed |

Pirten not used (Nebius/Keenable covered; verify-before-routing rule).

## Counts after batch3 2026-12-28 (route-split)

- equipment 112 (thermoformed 18 / direct_printed 14 / shared 80); categories: laser_marking 7, qc_metrology 7, cleaning_packaging 10, cutting_finishing 9, thermoforming 14, direct_aligner_printer 10, direct_post_cure 4
- consumables 95 (thermoformed 44 / direct_printed 20 / shared 31)
- companies 108 (thermoformed 26 / direct_printed 9 / shared 73); headquarters_country unknown 68/108
- evidence 164 (thermoformed 55 / direct_printed 30 / shared 79)
- price_public known: equipment 2/112, consumables 9/95; rest unknown (no public price in source)

## Launch gate

MET on counts 2026-12-28: equipment 112≥60, consumables 95≥80, companies 108≥40, evidence 164≥100, validate.py pass, select.py examples run, tests OK.
NOT uploaded: repository creation awaits maintainer decision. Zenodo integration must be enabled BEFORE first release.

## Remaining gaps

- HQ country unknown 68/108; public price mostly unknown.
- direct_printed equipment 14 vs shared 80 — direct depth still thinnest route.
- Next: HQ/price fill from official pages; direct-route post-processing/QC depth; thermoformed cutting/marking dedicated (not shared) depth.

## Batch4 2026-12-28 (maintainer: one more round before upload)

| Batch | External compute | Consumption | Added/filled (merged) | Killed |
|---|---|---|---|---|
| batch4a HQ+price | Keenable + Nebius Qwen | Keenable search 611 + fetch 1,132 paid:false; Nebius 112 calls in 421,308/out 47,997 | HQ filled 41 (unknown 68→27 of original 108); equipment price +56 (2→58 of original 112); consumables price +48 (9→57 of original 95) | audit kills 54 (wrong entity/subsidiary HQ/non-official source/wrong price) |
| batch4b direct depth | Keenable + Nebius Qwen + Europe PMC | Keenable 104 + 160 rerun paid:false (disclosed); Nebius 37 calls in 61,931/out 15,874; Europe PMC 6 queries | equipment direct +2, shared +40; consumables direct +7, shared +16; evidence direct +41 | 73; 63 route downgrades to shared (no direct-aligner evidence in source) |
| batch4c thermo depth | Keenable + Nebius Qwen + Europe PMC | Keenable search 74 + fetch 33 paid:false; Nebius 27 calls in 51,435/out 14,513; Europe PMC 6 clusters (2 retried narrow) | equipment thermoformed +4, shared +6; consumables thermoformed +15 pre-merge, shared +6; evidence thermoformed +30 pre-merge | 125 |
| manager merge | local only | validate/select/tests | new companies +34 from merged records (HQ unknown); totals below | SmartTrack manager kill (news-release material); 4 evidence DOI duplicates vs batch4b |

Pirten not used (Keenable/Nebius covered; verify-before-routing).

## Counts after batch4 2026-12-28 (route-split)

- equipment 164 (thermoformed 22 / direct_printed 16 / shared 126); price_public known 58/164
- consumables 138 (thermoformed 58 / direct_printed 27 / shared 53); price_public known 63/138
- companies 142 (thermoformed 30 / direct_printed 12 / shared 100); headquarters_country unknown 61/142 (27 original + 34 newly added companies)
- evidence 231 (thermoformed 81 / direct_printed 71 / shared 79)
- validate.py pass, select.py examples run, tests OK. NOT uploaded; repository creation awaits maintainer decision. Zenodo integration BEFORE first release.

## Remaining gaps

- HQ unknown 61/142 (incl. 34 new companies from batch4 records); public price unknown equipment 106/164, consumables 75/138 (mostly quote-only equipment).
- direct_printed equipment 16 still thinnest route (evidence gate: maker pages rarely state direct-aligner use; 56 shared post-processing/QC/printer records downgraded honestly).
- Next if another round: HQ for 34 new companies; direct post-processing/QC maker-page evidence depth; thermoformed dedicated marking (independent marking machines, not all-in-one).
