# S3. Study characteristics, appraisal, outcomes and S2 audit

| Need | Evidence |
| --- | --- |
| Find one of the 48 studies | [Study characteristics](../../restart_2026_11_26/synthesis/final_46/study_characteristics.csv), [source identity and SHA-256](../../restart_2026_11_26/synthesis/final_46/synthesis_input_index.csv), and [sources for individual technical-table cells](s4_study_row_sources.csv). |
| Check the R0082 source and relation to R0019 | [Source review](../../restart_2026_11_26/synthesis/final_46/r0082_review.md), [accepted field and appraisal evidence](../../restart_2026_11_26/synthesis/final_46/r0082_evidence.json), and [reconciliation script](../../restart_2026_11_26/synthesis/final_46/reconcile_inputs.py). |
| Check one engineering judgment | [480 judgments with rationales and original locators](../../restart_2026_11_26/synthesis/final_46/appraisal_rationale.csv). |
| Reconstruct the uniform RQ5 reread | [Pre-extraction rule](../../restart_2026_11_26/extraction/rq5_uniform/rule.md), [frozen PDF manifest](../../restart_2026_11_26/synthesis/final_46/outcome_manifest.json), [report coverage](../../restart_2026_11_26/synthesis/final_46/report_coverage.csv), and [outcome ledger](../../restart_2026_11_26/synthesis/final_46/outcomes.csv). |
| Check the quantitative prose and the two summary tables | [RQ5 claim sources](../../restart_2026_11_26/synthesis/final_46/rq5_claim_sources.csv), [mechanism and evaluation coding with original locators](../../restart_2026_11_26/synthesis/final_46/mechanisms.csv), and [table generator](build_editorial_evidence.py). |
| Check the nine illustrated comparisons | [IEEE S4 row map](../ieee_journal/supplement_s4.md#numerical-contrast-row-map) and [source-verified R0092 correction](../../restart_2026_11_26/synthesis/active_rq_p08_erratum_R0092.json). |
| Check the release of R0113 and R0157 | [Two-study source-check workbook](../../restart_2026_11_26/synthesis/final_46/human_review_packet/submitted_pair_comparison/HK261_Phieu_kiem_chung_R0157_R0113_da_dien.xlsx) and [official eligibility decisions](../../restart_2026_11_26/synthesis/final_46/human_review_packet/submitted_pair_comparison/R1_R2_consensus_s2_decisions.csv). |
| Reproduce the current eligibility census | [S2](supplement_s2_adjudication.md), [PRISMA counts](../../restart_2026_11_26/prisma/prisma_counts.json), and [IEEE S4](../ieee_journal/supplement_s4.md). |

The [historical reread review](../../restart_2026_11_26/extraction/rq5_uniform/review.md) documents the extraction rules. The current release adds R0113 and R0157 following the joint eligibility review. R0082 and R0292 remain included. The reconciled ledger has 112 entries. It retains 52 matched and 47 descriptive entries from 36 studies. The remainder consists of eight held entries, three cross-references, and two reference benchmarks. Eleven studies supply eligible results only in plots and one study has printed results held for unresolved context. R0113 has printed results whose evaluation conditions cannot be assigned unambiguously to individual measurements. R0157 contributes results associated with identifiable workloads and conditions. R0145 provides labeled benchmark reference values, counted separately from its study outcomes. The inventory samples explicit outcomes and supplies no pooled effect.

R0082's bibliography identifies the IEEE proceedings publication. The archived extraction uses physical pages counted from one in the retained arXiv v1 PDF. All six field anchors, all ten appraisal anchors and all four result figure captions were cross-checked at the same physical pages in the author-supplied IEEE proceedings PDF. The [cross-check](../../restart_2026_11_26/synthesis/final_46/r0082_publisher_crosscheck.json) records the file fingerprints and results. Source review records overlap with R0019 and the distinct technical evaluations. Shared run provenance remains unresolved. The figure-only R0082 results contribute zero exact outcome entries.

The [S2 author statement](supplement_s2_adjudication.md#author-statement-on-reviewer-responsibilities) describes reviewer responsibilities. The [S4 verification record](../ieee_journal/supplement_s4.md#human-verification-coverage) documents direct human checks for the original 460 appraisal judgments. The retained appraisal rationales and the R1/R2 records document the underlying source locators and the archived source checks.

## Joint review of two baseline comparability judgments

On 2 December 2026, the lead reviewer reported that R1 and R2 agreed to change the D04 ratings for R0080 and R0121 from Yes to Partial. The archived workbook retains the earlier ratings. The current [appraisal table](../../restart_2026_11_26/synthesis/final_46/appraisal_table.csv) and [summary](../../restart_2026_11_26/synthesis/final_46/appraisal_summary.csv) show 4 Yes and 44 Partial ratings across 48 studies.

| Report | Evidence for Partial |
| --- | --- |
| R0080 | Physical pp. 5–6, Table I and Fig. 3. Table I supports the matched 100 Mb/s contrasts. The separate 100 MHz sweep labels the comparator GDUP in Fig. 3 and GSUP in the text. R0080-Q03 remains outside the retained outcomes. |
| R0121 | Physical pp. 5–9, Eq. (7), Table 3, Fig. 3, and Conclusions. The one-hop transmission comparisons use the same tensor and rate. The results give the quorum probabilities 0.93 and 0.74 for thresholds of 3 and 4 at the same tensor delivery probability, while the Conclusions attribute them to a protocol change at threshold 3. The current outcome ledger retains the bounded one-hop estimates. |

## Twelve priority decisions

The author resolved the 12 listed items after reviewing the source-check comparison. The [decision ledger](../../restart_2026_11_26/integrity/source_review_887/r1_r2_reconciliation/author_decisions.csv) records the author confirmations. The [application data](../../restart_2026_11_26/synthesis/final_46/author_decision_application.json) record each coding change and open issue. Physical PDF pages are counted from one. The comparison did not repeat the extraction independently for all reports and did not change eligibility.

| Decision | Applied finding | Open evidence |
| --- | --- | --- |
| 1. R0003 D06 · PARTIAL | The number of requests and UAVs was varied. The sensitivity evidence supports Partial. [Original PDF](../../restart_2026_11_26/fulltext_retrieval/pdf/R0003.pdf), pp. 5–6, §V.B, Hình 2–3, Bảng 1. | Independent repetitions and within-setting dispersion are unreported. |
| 2. R0036 Q01 · MATCHED | SAC² reports 22% higher accumulated surveillance coverage than Random-to-upload (RU) at 20 Mbps. [Original PDF](../../restart_2026_11_26/fulltext_retrieval/pdf/R0036.pdf), pp. 12, §VI, Hình 8(a) và đoạn thảo luận. | — |
| 3. R0080 Q03 · PARTIAL | At 20 UAVs and 100 MHz, the prose reports 0.9% above GSUP and 1.5% above Raw-Only. [Original PDF](../../restart_2026_11_26/fulltext_retrieval/pdf/R0080.pdf), pp. 5–6, §IV.C, Hình 3; Bảng I để phân biệt thiết lập. | The relative-percent versus percentage-point calculation and GSUP in the prose versus GDUP in the figure legend remain unresolved. No plot-derived values enter the retained count. Table I is a separate 100 Mbps comparison. |
| 4. R0090 Q05 · originally descriptive, now held | Figure 5 labels 91% task completion for AeroAgriNet at 20 UAVs. [Original PDF](../../restart_2026_11_26/fulltext_retrieval/pdf/R0090.pdf), pp. 5, Hình 5; Performance Parameters; mục H. Scalability under Load. | The prose describes throughput above 90%. The definitions table measures throughput as data processed per unit time, so the throughput percentage and modality attribution remain unresolved. The author approved holding this row outside the retained RQ5 count on 1 December 2026. |
| 5. R0092 Q02 · MATCHED | VGG-16 system-total energy was 1.477 ± 0.054 Wh for DDCI and 1.502 ± 0.048 Wh for Comm-Min. [Original PDF](../../restart_2026_11_26/fulltext_retrieval/pdf/R0092.pdf), pp. 13, Bảng V, nhóm VGG-16, cột Energy (Wh) và đoạn Energy overhead. | — |
| 6. R0118 t2_workload · BOUNDED | CIFAR-100 image classification is the representative instantiation in §VI.B, with MobileNetV3-Small expert models and a ResNet-50 comparator. The label is restricted to this configuration. [physical p. 9, §VI.B] [Original PDF](../../restart_2026_11_26/fulltext_retrieval/pdf/R0118.pdf), pp. 9, §VI.B Evaluation Results. | — |
| 7. R0121 t3_network_event_response · ANALYTICAL | Analytical model and preliminary specification. No simulation or empirical validation is reported. [physical pp. 7–8, Fig. 3 and Table 4] [Original PDF](../../restart_2026_11_26/fulltext_retrieval/pdf/R0121.pdf), pp. 7–8, Hình 3 và đoạn thảo luận; Bảng 4, hàng Maturity level. | The attribution of the probability input remains unresolved. Modeled results do not establish observed recovery. |
| 8. R0125 D09 · NOT_REPORTED | The original five-page PDF describes software tools and the test setup. Access to study implementation code, test video, or study-specific reproducibility artifacts is unreported within that PDF. [Original PDF](../../restart_2026_11_26/fulltext_retrieval/pdf/R0125.pdf), pp. 1–5, §III và phần cuối bài (trọng tâm trang 3 và 5). | — |
| 9. R0125 Q01 · CROSS_REFERENCE | The study reports 12.8 FPS with two workers at four threads each versus 6.9 FPS with one four-thread worker (1.85× as reported). The same two-worker point is counted once in Q02. [Original PDF](../../restart_2026_11_26/fulltext_retrieval/pdf/R0125.pdf), pp. 3, §IV.A và Bảng I; §IV.B và Hình 1. | — |
| 10. R0145 D06 · PARTIAL | Section 6.3 and Figure 12 compare 20 randomly generated edge–cloud scenarios. This supports scenario sensitivity. [Original PDF](../../restart_2026_11_26/fulltext_retrieval/pdf/R0145.pdf), pp. 18–19, §6.3 (trang 18), Hình 12 (trang 19). | Independent repetitions or dispersion within the same fixed setting are unreported. |
| 11. R0145 Q01 · REFERENCE | Figure 4 gives reference TTFT of 0.68 s (17/25 s) and 0.19 s (19/100 s) for DeepSeek-R1-Distill-Llama-8B and LLaMA-3.2-3B respectively. [Original PDF](../../restart_2026_11_26/fulltext_retrieval/pdf/R0145.pdf), pp. 8, 15, §3.4 (trang 8), Hình 4 cột TTFT màu xanh (trang 15). | Attribution to local measurements remains unresolved. |
| 12. R0145 Q02 · REFERENCE | Figure 4 gives reference TPOT of 1/53 s and 1/246 s for the same models, in that order. [Original PDF](../../restart_2026_11_26/fulltext_retrieval/pdf/R0145.pdf), pp. 8, 15, §3.4 (trang 8), Hình 4 cột TPOT màu cam (trang 15). | Attribution to local measurements remains unresolved. |

## Eligibility and reviewer responsibilities

The [current S2 eligibility register](supplement_s2_eligibility.csv) records 48 inclusions and 88 exclusions across 136 assessed reports. No report awaits classification. The [official reviewer decisions](../../restart_2026_11_26/synthesis/final_46/human_review_packet/submitted_pair_comparison/R1_R2_consensus_s2_decisions.csv) link the current dispositions to the joint review and report-version evidence. The [two-study source-check workbook](../../restart_2026_11_26/synthesis/final_46/human_review_packet/submitted_pair_comparison/HK261_Phieu_kiem_chung_R0157_R0113_da_dien.xlsx) preserves the extraction entries and 20 appraisal judgments for R0113 and R0157. The original instructions tab (cell A14) names R1 and R2 as assigned reviewers and records no sign-off. R1 separately confirmed direct checks of all 34 entries against both original PDFs on 30 November 2026. The [item-level verification index](../ieee_journal/human_source_verification_index.csv) records the date and locators. The [completed R1 appraisal workbook](../../restart_2026_11_26/synthesis/final_46/human_source_audit/HK261_Phieu_kiem_tra_D01-D10_460.xlsx) preserves the 460 judgments for the earlier set. The completed R1 workbook documents direct human PDF checks for those 460 judgments. See the [IEEE Acknowledgment](../ieee_journal/main.pdf) for the roles in preliminary extraction and cross-checking.

See [IEEE S4](../ieee_journal/supplement_s4.md) for screening and evidence provenance.

## Unified coding and scope sensitivity

[Primary technical coding](technical_coding.psv) gives one unit and one modality per included report. The [reconciliation script](../../restart_2026_11_26/synthesis/final_46/reconcile_inputs.py) projects these two columns into [mechanisms.csv](../../restart_2026_11_26/synthesis/final_46/mechanisms.csv). The active mechanism table uses the same retained-outcome counts as report coverage. The updated model-family figure codes NetMoE as a CNN classifier for the representative configuration in Sect. VI.B and retains its expert-dispatch code. The IEEE mechanism-by-modality table and outcomes-coverage table aggregate these codes. The evaluation table and Figures 2 and 4 use the primary ledger.

### Historical continuity correction for R0019

The [publisher-version PDF](../../restart_2026_11_26/fulltext_retrieval/pdf/R0019.pdf) (SHA-256 `cf3b03ea32b227fabed31d14fc41bcb5d6645db248d821bb576bb81cd10818f1`), physical p. 15 (printed p. 8199), Fig. 19 and its discussion, varies membership in simulation from three to four and then two UAVs. The plot gives average cumulative rewards by learning episode for a five-layer LeNet configuration and shows reconvergence after changes. The original does not establish a planned handoff of inference work or state already in progress, or the time to a correct resumed inference output. Code R0019 as **modeled reliability or stress** (`analytic`), with membership-change sensitivity as the subtype. Keep simulation as its evaluation modality.

| Figure 4 continuity category | Before | After |
| --- | ---: | ---: |
| Modeled reliability or stress | 4 | 5 |
| Planned reassignment | 4 | 3 |
| Link disruption or fallback | 5 | 5 |
| Controlled disconnection | 3 | 3 |
| Node unavailability | 5 | 5 |
| No qualifying evidence | 25 | 25 |
| Total | 46 | 46 |

The [generator](build_technical_survey.py) counts distinct report IDs by `resilience` in [primary coding](technical_coding.psv) and fills the [Figure 4 macros](../ieee_journal/technical_macros.tex). It draws the corresponding event and response cells in [Table IV](../ieee_journal/technical_evaluation.tex) from the same row. The two columns reconstruct the earlier 46-study correction. In the current 48-study coding, R0113 and R0157 both enter the no-qualifying-evidence category, giving 27 in that category.

| Scenario | Reports | Dispatch studies | Studies with retained entries | Retained entries | Matched entries |
| --- | ---: | ---: | ---: | ---: | ---: |
| Final corpus | 48 | 11 | 36 | 98 | 52 |
| Omit R0145 | 47 | 10 | 36 | 98 | 52 |
| Omit R0223 | 47 | 10 | 35 | 96 | 52 |
| Omit both | 46 | 9 | 35 | 96 | 52 |

[Computed scenarios](../../restart_2026_11_26/synthesis/final_46/scope_sensitivity.json) reuse the updated extraction and frozen eligibility. Each omission removes one software-simulation dispatch study. Omitting R0145 removes zero retained study-outcome entries, and omitting R0223 removes two descriptive entries. The official corpus and PRISMA disposition remain as adjudicated. No pooled effect was calculated.
