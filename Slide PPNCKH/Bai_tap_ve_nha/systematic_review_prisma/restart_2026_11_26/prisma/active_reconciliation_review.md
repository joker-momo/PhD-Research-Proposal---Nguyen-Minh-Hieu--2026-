# HK261 PRISMA reconciliation for the 48-study selection

The 26 November 2026 search, deduplication, title and abstract screening,
and full-text retrieval carry forward. The 1 December joint re-review
covered 47 flagged reports. The [final eligibility register](../../manuscript/sn_computer_science/supplement_s2_eligibility.csv)
combines those decisions, subsequent author closures and the unaffected
decisions from the previous ledger.

| Check | Result | Evidence |
| --- | --- | --- |
| Identification and screening | Pass | 693 identified minus 228 duplicates gives 465 screened. After 328 exclusions, 137 reports were sought. |
| Retrieval | Pass | 44 initially retrieved and 92 recovered gives 136 assessed. R0116 is the sole unretrieved report. Its retrieval record identifies a candidate source-code ZIP. |
| Exclusion reasons | Pass | 136 assessed comprises 48 included reports and 88 exclusions. Awaiting classification is zero. E1 12, E2 29, E3 38, E6 1, E7 8. Each exclusion has one primary reason. |
| Study linkage | Pass | The 48 included reports map to 48 studies. R0113 keeps S040. R0082 remains S047. R0157 is S048, with DOI 10.1145/3769102.3774247 and a distinct title and author group. |
| Historical integrity | Pass | The locked search, retrieval, full-text, extraction and appraisal source ledgers retain their prior counts. The current selection is applied as an overlay to the previous 46-study active ledger. |
| Reproducibility | Pass | Seven automated tests pass. `reconcile.py --check` reproduces the count ledger and LaTeX source. The one-page flow PDF displays the final counts. |

- [Active IEEE PRISMA 2020 checklist](../../manuscript/ieee_journal/prisma_2020_checklist.md)
- [Count ledger by ID](prisma_counts.json)
- [PRISMA 2020 flow diagram](prisma_flow.pdf)
- [S2 decision provenance](../../manuscript/sn_computer_science/supplement_s2_adjudication.md)
- [Supplemental retrieval and R0116 provenance](../supplemental_screening/manifest.json)
- [Historical 46-study comparison checklist](active_prisma_checklist.md)
