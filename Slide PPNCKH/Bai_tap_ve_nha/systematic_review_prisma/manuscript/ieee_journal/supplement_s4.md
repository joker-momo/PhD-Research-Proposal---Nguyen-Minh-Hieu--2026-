# S4. Evidence and reproduction record for the IEEE manuscript

Unless specified otherwise, page references are one-based physical pages of the [English IEEE journal PDF](main.pdf). LaTeX labels and links refer to the IEEE sources. Shared input ledgers retain their original report IDs and PDF locators. Figure labels and tables use the same Times Roman family as the IEEE body text.

| Evidence | Source |
| --- | --- |
| Search and eligibility | [S1](../sn_computer_science/supplement_search_strategies.md), [S2](../sn_computer_science/supplement_s2_adjudication.md), [IEEE PRISMA checklist](prisma_2020_checklist.md) and [reconciled counts](../../restart_2026_11_26/prisma/prisma_counts.json). |
| Per-study source locators | [48-study table row map](../sn_computer_science/s4_study_row_sources.csv), [report identity and checksums](../../restart_2026_11_26/synthesis/final_46/synthesis_input_index.csv) and [study characteristics](../../restart_2026_11_26/synthesis/final_46/study_characteristics.csv). |
| Appraisal and numerical synthesis | [S3](../sn_computer_science/supplement_s3.md), [appraisal rationale](../../restart_2026_11_26/synthesis/final_46/appraisal_rationale.csv), [pre-restriction outcome ledger](../../restart_2026_11_26/synthesis/final_46/outcomes.csv), [current RQ5 analysis dataset](rq5_synthesis_v1_2.csv), [risk-of-bias judgments](risk_of_bias_v1_2.csv) and [claim source matrix](../../restart_2026_11_26/synthesis/final_46/claim_source_matrix.csv). |
| Rebuild both IEEE PDFs | [Build instructions](README.md). |

The archive rebuilds both IEEE PDFs from the supplied LaTeX and provides the analysis ledgers for tracing results. The upstream Python commands in `build_technical_survey.py` and `build_editorial_evidence.py` require the full repository checkout and their historical Springer paths and inputs.

Publisher PDFs are identified by report ID and physical locator. Access to the original reports is subject to their distribution terms. Readers may request project-held materials from the corresponding author, subject to applicable access restrictions. The package includes the CC BY 4.0 ACM MobiSys version of R0308 for the [eligibility check documented below](#joint-r1r2-re-review-on-1-december-2026).

## Availability of data, code and other materials

“Supplied” means included in the S1–S4 archive accompanying this draft. No separate public deposit of the review materials is identified here. Requests for project-held files may be sent to [Nguyen Minh Hieu](mailto:hieu.nguyenminhcse@hcmut.edu.vn), the corresponding author. Sharing depends on the records available and their access terms.

| Material | Access and location |
| --- | --- |
| Data collection forms | S1–S4 omits the extraction form templates, the two populated extraction workbooks and their comparison workbook. Contact the corresponding author about access. The [comparison below](#comparison-of-two-extraction-workbooks) describes the fields that can be paired and the limits of the record. The supplied [D01–D10 workbook](../../restart_2026_11_26/synthesis/final_46/human_source_audit/HK261_Phieu_kiem_tra_D01-D10_460.xlsx) documents engineering appraisal checks. The two source-verification CSVs described [below](#human-verification-coverage) are separate project-held records. |
| Extracted data | Supplied in [S3](../sn_computer_science/supplement_s3.md), the [study characteristics](../../restart_2026_11_26/synthesis/final_46/study_characteristics.csv), [technical coding](../sn_computer_science/technical_coding.psv), [outcome ledger](../../restart_2026_11_26/synthesis/final_46/outcomes.csv) and [report coverage](../../restart_2026_11_26/synthesis/final_46/report_coverage.csv). |
| Data used for analysis | Supplied in the [S2 eligibility register](../sn_computer_science/supplement_s2_eligibility.csv), the [paired dispositions in S4](#agreement-between-the-archived-screening-forms), the [contrast ledger](../../restart_2026_11_26/synthesis/final_46/contrast_evidence.csv), the [appraisal table](../../restart_2026_11_26/synthesis/final_46/appraisal_table.csv), the [risk-of-bias judgments](risk_of_bias_v1_2.csv), the [current RQ5 analysis dataset](rq5_synthesis_v1_2.csv), and the [current sensitivity results](#post-hoc-scope-sensitivity) linked to their source ledgers. |
| Analytic code and build sources | The archive supplies the [synthesis reconciliation script](../../restart_2026_11_26/synthesis/final_46/reconcile_inputs.py), [PRISMA reconciliation script](../../restart_2026_11_26/prisma/reconcile.py), selected upstream scripts and [LaTeX sources and build instructions](README.md). Building from the supplied LaTeX works within the archive. Upstream generation requires the full checkout. |
| Other review materials | The [protocol](../../restart_2026_11_26/protocol_restart.md) and [executed searches](../sn_computer_science/supplement_search_strategies.md) are supplied. The raw database exports, original screening workbooks and internal workflow records are project-held and subject to the request conditions above. Original report access follows publisher terms. The package includes the open-licensed R0308 copy identified above. |

## Reference metadata and formatting

The [English bibliography](references_ieee.bib) retains all 57 citations in their original order. The [metadata audit](reference_metadata_audit.csv) links 56 DOI records to their publishers’ deposits and links R0113 [31] to the journal article page. The archived publisher PDF confirms the issue and pages for R0113. Its article DOI remains unverified.

Six IEEE entries use the early-access year and DOI. Their archived accepted manuscripts and publisher deposits did not establish final issue pagination or the day of publication. The audit distinguishes those records from R0145 [56], which ACM lists as an accepted manuscript available online. Both editions use the same normalized IEEE bibliography and citation numbering.

## Protocol changes and follow-up

| Stage | Change or follow-up and reason | Effect |
| --- | --- | --- |
| Restart protocol, after the initial searches and before fresh screening | Clarified report type to require a peer-reviewed full report with substantive methods and evaluated results. See [S1 changes before screening](../sn_computer_science/supplement_search_strategies.md#restart-changes-before-screening) and [restart protocol](../../restart_2026_11_26/protocol_restart.md). | The clarified eligibility rule governed the restart. |
| Query audit before dataset lock | Revised the complementary OpenAlex query to preserve the intended terms, wildcards, Boolean structure, and filters. See [S1](../sn_computer_science/supplement_search_strategies.md#restart-changes-before-screening). | The revised export replaced the earlier snapshot. |
| Editorial reread | Fixed the [post-protocol RQ5 rule](../../restart_2026_11_26/extraction/rq5_uniform/rule.md) before retaining outcomes under it. The rule selects the first eligible numerical result per report and domain, with explicit measurement conditions. | Originally applied to 46 reports, then used for the two later inclusions. It changes which results count toward RQ5 and leaves review eligibility separate. |
| 1 December 2026 | R1 and R2 held a [targeted joint re-review](#joint-r1r2-re-review-on-1-december-2026) to resolve flagged decisions and reason codes. R1 verified and excluded R0028 (E3) and R0081 (E7) after discussion. The joint screening record documents the decision to include R0157 and R0113. | Two reports moved from excluded to included. Final S2 and the PRISMA flow record 48 included, 88 excluded, and zero awaiting classification. |
| 30 November 2026, targeted backward reference check | Checked the DistInference reference cited in R0068. | The report was absent from the locked exports. The [2 December published-version check](#follow-up-source-check-on-2-december-2026) found it eligible and confirmed a separate E3 exclusion for the IEEE version of R0170. The locked set is unchanged. |
| 3 December 2026, risk-of-bias reconciliation and result restriction | The reviewers agreed on the [v1.2 domain-based judgments](#risk-of-bias-by-synthesis). The restart protocol specified the D01–D10 engineering appraisal. The added assessment addresses bias in study-level technical claims and in individual RQ5 results. For R0121, the reviewers retained the identifiable 200 B comparison with a stated payload and protocol stacks. The other four results were outside this matched comparison. | The reconciliation records 682 judgments across 48 reports. The restriction reduces the active numerical synthesis from 98 to 94 entries and preserves the 48 included studies. The adjudicated R0121 judgments remain traceable. |

## Abstract evidence

The abstract on p. 1 uses 465 deduplicated title-and-abstract records from [the reconciled PRISMA counts](../../restart_2026_11_26/prisma/prisma_counts.json). The abstract identifies the four database searches on 26 November and the targeted backward check on 30 November that added no studies to the locked set. It reports independent assessment of 136 full texts by two reviewers. Section II-C describes the screening roles. The abstract states that two reviewers rated risk of bias separately and reconciled their domain judgments, with study-level ratings for technical claims and result-level ratings for numerical outcomes. The [archived-form comparison](#agreement-between-the-archived-screening-forms) records R1’s identification of the workbooks used. Table VII and the [appraisal rationale](../../restart_2026_11_26/synthesis/final_46/appraisal_rationale.csv) give 44/48 Partial ratings for configuration reproducibility (D03), 45/48 Partial for network and mobility realism (D07), and 41/48 Not reported for artifact availability (D09). The RQ5 risk-of-bias assessment below reports 63/94 results with insufficient information about runs or missing data and 85/94 with some concerns about validation in context. Section VI-B and Eq. 3 define the proposed recovery interval from disruption onset to the first correct output at the declared observation point.

## Figures, tables, and equations

| Item | Source, inputs and reproduction rule |
| --- | --- |
| Figure 1 `fig:flow` (PDF p. 5) | [PRISMA reconciler](../../restart_2026_11_26/prisma/reconcile.py) takes the locked records and decisions plus [the S2 author adjudication log](../sn_computer_science/human_adjudication_log.csv) and the [47-row human decision ledger](../../restart_2026_11_26/synthesis/final_46/human_review_packet/submitted_pair_comparison/R1_R2_consensus_s2_decisions.csv), fills [the TikZ template](../../restart_2026_11_26/prisma/flow_template.tex) and writes [counts](../../restart_2026_11_26/prisma/prisma_counts.json) and [standalone source](../../restart_2026_11_26/prisma/prisma_flow.tex). The [English layout source](prisma_flow_ieee.tex) and [Vietnamese layout source](vi/prisma_flow.tex) show E1 (12), E2 (29), E3 (38), E6 (language ineligible, one), and E7 (eight), as recorded in the [final S2 eligibility register](../sn_computer_science/supplement_s2_eligibility.csv). From the IEEE source directory, run `pdflatex -jobname=prisma_flow prisma_flow_ieee.tex` to rebuild the embedded [figure PDF](prisma_flow.pdf). Arithmetic is raw − duplicates = screened, screened − title/abstract exclusions = sought, sought − unretrieved = assessed, assessed = full-text exclusions + pending + included reports. |
| Figure 2 `fig:macro` (PDF p. 6) | [TikZ](technical_overview_figure.tex) uses [generated counts](technical_macros.tex). The [generator](../sn_computer_science/build_technical_survey.py) counts each report once per panel, using the citation year and BibTeX venue type in panel A and the family, optimizer, and evaluation columns of [primary coding](../sn_computer_science/technical_coding.psv) in the remaining panels. Unscaled TikZ segment height in panel A is 0.14 cm × count, with conference at the bottom and journal stacked above. Horizontal bar length in panels B–D is 0.115 cm × count. Panel A shows count ticks and marks 2026 with an asterisk linked to the 26 November 2026 search cutoff. Panels B–D start at a visible zero baseline and share the same count scale. The enclosing LaTeX resize applies one scale to the figure. Each panel counts 48 studies. Summing the venue blocks in panel A gives 29 journal and 19 conference studies. |
| Figure 3 `fig:topologies` (PDF p. 6) | [TikZ](technical_architecture_figure.tex) illustrates the three analyst-defined topology categories from the coding ledger and Table III. Representative mappings are peer transport R0010/R0121, a head–worker hierarchy R0014/R0118, and tiered processing R0001/R0080. Panel B uses one UAV head for task dispatch and result merging. The PDF caption cites representative studies by panel and defines solid arrows as data flow and dashed arrows as coordination or recovery signaling. Panel C illustrates the route that uses the cloud. Arrows represent logical relationships. They carry no measured distance, time, or scale. |
| Figure 4 `fig:taxonomy` (PDF p. 8) | [TikZ](technical_taxonomy_figure.tex) uses [generated counts](technical_macros.tex) for topology, unit, optimizer and continuity, derived by [the generator](../sn_computer_science/build_technical_survey.py) from [primary coding](../sn_computer_science/technical_coding.psv). The four panels show the dimensions in a two-by-two grid. Each row counts distinct report IDs assigned to that label. Each dimension totals 48. For continuity, [Section II-E](sections/en/methodology.tex) assigns the primary label from the documented event and response. R0019 supports modeled stress through reward reconvergence after membership changes. R0090 supports node unavailability through reported dropout and redundant reassignment, with test setting unresolved for individual outcomes. See [the joint count table](#topology-by-partition-or-dispatch-unit) for the relationship between two dimensions. R0019 changes from `proactive` to `analytic`, moving one from planned reassignment (4 → 3) to modeled reliability or stress (4 → 5). See the [S3 continuity correction](../sn_computer_science/supplement_s3.md#historical-continuity-correction-for-r0019). |
| Figure 5 `fig:appraisalbar` (PDF p. 16) | [TikZ](technical_appraisal_figure.tex) draws [generated bar inputs](technical_appraisal_bars.tex) from the accepted summary. Segment width in percentage points is 100 × status count / 48. The endpoints are cumulative percentages for Yes, Partial, and Not reported, followed by 100% for any No votes. Diagonal hatching marks Not reported. Vertical hatching marks No. The Artifact availability bar labels its Not reported count directly from the same input. The corresponding Table VII percentage is 100 × Yes count / 48 rounded to one decimal. |
| Table I `tab:related` (PDF p. 2) | [LaTeX](sections/en/introduction.tex#L13) and [bibliography](references_ieee.bib). Row-level sources are listed below. |
| Table III `tab:architecture` (PDF pp. 9–10) | [Generated LaTeX](technical_architecture.tex) uses the 48-study characteristics and coding ledgers. The report citation joins each cell back to architecture, model and partition fields in the accepted extraction and locator inventory. |
| Table IV `tab:evaluation` (PDF pp. 12–13) | [Generated LaTeX](technical_evaluation.tex) uses the same 48 IDs and joins evaluation settings, connectivity, mobility, faults and continuity cells to the original report through the extraction and locator inventory. |
| Table VI `tab:outcomes` (PDF p. 15) | [LaTeX](sections/en/evaluation.tex#L58) transcribes checked values in their reported units and conditions. The row map below identifies the accepted ledger record and the original page/table. |
| Table II `tab:settings` (PDF p. 5) | [Generated LaTeX](editorial_mechanism_setting.tex) and [generator](../sn_computer_science/build_editorial_evidence.py) count report IDs grouped by primary mechanism and strongest evaluation setting in the [coded input](../../restart_2026_11_26/synthesis/final_46/mechanisms.csv). Each report contributes to exactly one cell. The two grouping fields are projected from the [primary coding ledger](../sn_computer_science/technical_coding.psv). Source descriptions are retained in the coded input. |
| Table V `tab:coverage` (PDF p. 15) | [Generated LaTeX](editorial_outcome_coverage.tex) and [generator](../sn_computer_science/build_editorial_evidence.py) join the [primary coding](../../restart_2026_11_26/synthesis/final_46/mechanisms.csv) and [report coverage](../../restart_2026_11_26/synthesis/final_46/report_coverage.csv) by report ID. The Unresolved column counts studies with unresolved coverage status. Nine individually held rows remain traceable outside the retained total, including five for R0113 and three for R0090. Entries sum matched and descriptive rows in the [outcome ledger](../../restart_2026_11_26/synthesis/final_46/outcomes.csv). [Rule and gap definitions](../../restart_2026_11_26/extraction/rq5_uniform/rule.md). |
| Table VII `tab:appraisal` (PDF p. 15) | [Generated rows](technical_appraisal.tex) use the accepted summary. Domain counts and percentages share the same source as Figure 5. Use the rationale matrix for individual ratings or missing reporting evidence. |
| Table VIII `tab:adjudication_audit` (PDF p. 17) | The [IEEE table](adjudication_audit_table.tex) records the final decisions for nine cases flagged in the joint re-review. Three code changes appear in the table. The fourth was R0238 (E2 to E3), traced in the S4 decision record. The table marks R0028 and R0081 as verified after discussion and cites the two additions, R0157 and R0113. The [joint re-review and final decisions](#joint-r1r2-re-review-on-1-december-2026) trace each resolution. The report locators refer to the original evidence. For E2AR (R0157, reference [57]), the [publisher-deposited Crossref record](https://api.crossref.org/works/10.1145/3769102.3774247) gives proceedings pages 1–7. |
| Eq. 1 `eq:objective` (PDF p. 7) | [LaTeX](sections/en/architectures.tex#L48). This review's synthesized objective defines a feasible decision tuple and weights latency, energy, quality and recovery cost across scenarios. The quality measure is task-specific. Its negative sign suits minimization. The expectation averages costs over scenarios. A deadline probability bound is a separate constraint. Weights carry unit conversions and recovery cost must have a distinct boundary from end-to-end delay unless deliberate weighting is explained. See R0001/R0006/R0058/R0080 and RQ2 for examples of subproblems. The review did not fit weights or compute a pooled objective. |
| Eq. 2 `eq:link` (PDF p. 7) | [LaTeX](sections/en/architectures.tex#L57). The serialization duration in seconds follows from payload size in bits divided by effective rate in bits per second. Queueing and protocol time are additive for the stated non-overlapping accounting boundary. R0121 and R0092 provide context for link accounting, with exact assumptions in their extraction. This equation is a schematic decomposition. |
| Eq. 3 `eq:recovery` (PDF p. 14) | [LaTeX](sections/en/discussion.tex#L15). Use elapsed wall time from event onset to the first correct output at the declared observation point. Compute it separately for requests pending at onset and post-onset arrivals. Apply the declared arrival window, observation cutoff, and quality criterion. Count runs without a correct output by the cutoff as failed recoveries and use runs with eligible requests as the denominator for each cohort. Phase timing and false failovers are diagnostic records. R0038/R0062/R0014 are motivating examples. This is a proposed measurement definition. No recovery values were computed with it. |

### Vietnamese edition

The [Vietnamese PDF](main_vi.pdf) and [XeLaTeX source](main_vi.tex) are the author’s reading copy of the English revision at `3e7adc19135d65d4366f8623a0d1d97a762fd824`. The two editions share the four-author byline, study IDs, quantitative entries, citation numbering, and figure, table, and equation numbering. Figure captions, plot labels, and table text are translated. The PRISMA counts and exclusion categories are shared with the reconciled flow. The [Vietnamese figure source](vi/prisma_flow.tex) reproduces the flow in translation. Figures 1–5 appear on physical pp. 5, 6, 7, 8, and 16. Tables I–VIII appear on pp. 1, 5, 9–10, 12–13, 15, 15, 16, and 17, respectively. Equations 1–3 appear on pp. 7, 7, and 16. The Vietnamese Acknowledgment spans pp. 17–18. The PRISMA checklist links to the English edition.

### R1-approved corrections to Tables III–IV

R1 submitted a source-check workbook dated 30 November 2026 with 9 Table VI contrasts, 97 RQ5 rows, 46 Table III study rows and 92 Table IV coding rows completed. The 97 rows refer to the earlier workbook. See the [current RQ5 reconciliation below](#human-verification-coverage). In the subsequent HK261 chat, R1 approved the 16 corrections below. The row numbers are worksheet rows in the archived workbook under `restart_2026_11_26/synthesis/final_46/human_source_audit/submitted/`. This correction record supplements the baseline extraction. The table lists physical PDF pages. The 1 December attestation below documents the scope of direct review separately.

| Workbook row | Report | Approved change and source locator |
| --- | --- | --- |
| III–8 | R0073 | ILP optimizes layer allocation and UAV cell placement. PPO allocates layers given UAV operability. Pp. 5–6, §3, Eqs. 11–14 and pp. 7–9, §4 and Algorithm 1. |
| III–15 | R0092 | Retain coding. Topology pp. 3–4, §III.A and Fig. 1. Workload p. 5, §III.E and p. 8, Table III. |
| III–16 | R0121 | Retain coding. Optimization pp. 5–6, §5, Eqs. 1–7. Workload p. 7, Table 3. |
| III–26 | R0048 | Include inference latency and mean UAV energy, position/offloading/bandwidth/DAG decisions and distinguish JDTSO from MAPDP. Pp. 6–8, §§V–VI, Eqs. 16, 23 and 26. |
| III–29 | R0110 | Retain coding. Add p. 5, §III.E and Eq. 16 for the latency–energy objective. |
| III–32 | R0089 | Maximize system inference accuracy subject to per-task latency constraints. Pp. 5–6, §3.4, Eqs. 3–20 and p. 8, §4.2, Eq. 21. |
| III–36 | R0071 | Retain the tiered execution code. Both request and service UAVs are airborne. Pp. 2–3, §II and Fig. 1, and pp. 3–4, §§II.C–E and III, Algorithm 1. |
| III–37 | R0080 | Add ResNet-34 at the edge and ResNet-152 in the cloud to the workload. Pp. 5–6, Table I and §IV.A–B. |
| III–39 | R0145 | Retain coding. Locate system model, partition and compute/radio inputs on pp. 6–9, §3, with selection and replay described in §§4–5. |
| III–40 | R0001 | Weighted latency and energy are the objective. Compute and bandwidth are constraints. Pp. 2–3, §§II.D–F and Eq. 6. |
| III–43 | R0045 | Minimize total weighted energy subject to the delay constraint. Include task migration among the decisions. Pp. 5–6, §§II.E–F and Eq. 23. |
| IV–20 | R0019 | Retain coding. Channel model p. 5, §III.A, Eqs. 4–5. Collision constraint p. 6, §III.B, Eq. 8f. Modeled membership stress p. 15, Fig. 19. |
| IV–70 | R0090 | Retain coding and the per-outcome modality caveat. Add p. 5, §V.F and p. 6, §V.K, Fig. 8 alongside pp. 3–4. |
| IV–80 | R0110 | Retain coding. Add p. 11, Fig. 6 and pp. 13–14, §V.F, Fig. 11 and Table V to pp. 9–10. |
| IV–82 | R0118 | Distinguish expert rerouting from the trajectory rule that moves a disconnected UAV toward its last connected position. See physical pp. 7–8, §V.C–D and Algorithms 1–2. The mission metrics on pp. 14–15, Tables VIII and XI, do not resolve recovery phases or durations. |
| IV–90 | R0145 | Retain coding. Use pp. 6–9, §§3.2–3.5 for models and pp. 12–19, §§5–6 for replay and evaluation. |

### Finding an individual cell in the architecture and evaluation tables

In the included input index, take the row's report ID to the matching
record in the accepted extraction. The keys below describe the baseline
extraction under `fields`. Supplemental records use compact keys such as
`architecture`, `workload`, `evaluation`, and `mobility_continuity`. Both
schemas are resolved in the S4 row map above.

| Cells | Extraction keys and analyst input |
| --- | --- |
| architecture table topology | `uav_architecture_role_and_topology` and `topology` in primary coding. |
| architecture table workload | `inference_model_task_and_dataset` and `baselines_and_workloads`. |
| architecture table partition / dispatch | `partition_and_assignment` and `unit` in primary coding. |
| architecture table decisions, objective and solver | `decision_variables_objectives_constraints_and_solver`, supplemented by `partition_and_assignment` and `compute_and_radio`. |
| evaluation table modality and platform | `evaluation_platform_simulator_hardware_and_traces` and `evaluation` in primary coding. |
| evaluation table channel, mobility, disruption, action and evidence class | `mobility_channel_intermittency_failure_and_recovery`, supplemented by `compute_and_radio` and `evaluation_platform_simulator_hardware_and_traces`. `resilience` in primary coding supplies the analyst's evidence class. |

### Primary optimization codes

Figures 2(c) and 4 and the optimization subsection use the same 48-study ledger. The counts are mathematical 4, heuristic or auction 11, learning-led 17, hybrid 10, and system rules or descriptive models 6. Table III describes the solver components for each study.

| Report | Primary code | Basis and original PDF locator |
| --- | --- | --- |
| R0068 | `rl` | Multi-agent meta-RL uses A3C with offline training and online execution. LDTP is evaluated separately as a benchmark. Physical PDF pp. 7–10, §V and Algorithm 1. |
| R0044 | `hybrid` | The joint method uses Bat search for partitioning and offloading and subgradient/KKT steps for radio resource allocation. Physical PDF pp. 4–6, §III.B–C and Algorithm 1. |
| R0118 | `rl` | The primary code follows PPO expert routing. The system also uses a heuristic trajectory planner. Physical PDF pp. 7–8, §V.C–D and Algorithms 1–2. |

## Search yield by source

Join [normalized records](../../restart_2026_11_26/records_normalized.csv) to the [deduplication map](../../restart_2026_11_26/dedup_map.csv) on `record_id`. For each source count raw rows, distinct screening IDs, and their overlap with the 48 included report IDs in [S2](../sn_computer_science/supplement_s2_eligibility.csv). A report is unique to a source if all its linked raw records came from that source.

| Source | Raw records | Linked screening IDs | Included reports linked | Included reports unique to source |
| --- | ---: | ---: | ---: | ---: |
| IEEE Xplore | 63 | 56 | 18 | 1 |
| Scopus | 110 | 98 | 37 | 4 |
| ACM Digital Library | 404 | 327 | 4 | 4 |
| OpenAlex | 116 | 106 | 38 | 6 |
| Union | 693 | 465 | 48 | 15 |

The linked IDs can overlap across sources. Of the two additions, R0157 was linked only to ACM Digital Library and R0113 only to OpenAlex. These are yields under the [executed searches](../sn_computer_science/supplement_search_strategies.md). Search recall was not estimated or independently validated. Sources used different queries and capture procedures. ACM entries were manually captured from two lists. The revised OpenAlex complementary export replaced its earlier version before dataset lock. DistInference [25] is outside these counts.

### Follow-up source check on 2 December 2026

The full English-language IEEE IWCMC 2021 proceedings paper on DistInference [25] (printed pp. 1954–1959, DOI [10.1109/IWCMC51323.2021.9498967](https://doi.org/10.1109/IWCMC51323.2021.9498967)) met E1–E7 in the supplementary assessment. Section III-A and Fig. 2 (printed pp. 1955–1956) describe collaborative CNN inference across UAVs. Section III-C and Algorithm 1 (pp. 1957–1958) specify how DistInference assigns CNN layers to UAVs. Section IV (pp. 1958–1959, Figs. 3–6) reports multi-UAV simulation, including latency and shared data. The [publication record](https://researchportal.hkust.edu.hk/en/publications/efficient-real-time-image-recognition-using-collaborative-swarm-o/) identifies it as peer reviewed. The study remains outside the locked synthesis. The lead reviewer’s attestation dates the original backward reference check to 30 November 2026.

For R0170, the published IEEE/ACM Transactions on Networking article (printed pp. 2422–2438, DOI [10.1109/TNET.2022.3226458](https://doi.org/10.1109/TNET.2022.3226458)) was excluded under E3 in the supplementary assessment. Section IV-C (printed p. 2427) describes off-chain storage and computation offloading. Section V-C (pp. 2431–2433, Table II and Algorithms 1–2) uses DQN to select UAV payments and ground-vehicle computing resource contributions. Section VI-A–B (pp. 2433–2435, especially Figs. 12–13) evaluates that system, including offloading delay and UAV energy savings. The evaluated workload does not establish collaborative neural inference. S2 retains E7 for the assessed arXiv v1. For R0113, the [publication verification below](#joint-r1r2-re-review-on-1-december-2026) distinguishes the published article and journal policy from unavailable article-level review records. This follow-up does not change the review dataset.

## Topology by partition or dispatch unit

Cross-tabulate the existing topology and unit fields in the [primary coding ledger](../sn_computer_science/technical_coding.psv). Each study contributes once. The margins reproduce the corresponding panels of Figure 4.

| Primary partition or dispatch unit | Peer | Head–worker / cluster | Tiered | Total |
| --- | ---: | ---: | ---: | ---: |
| Sequential layers or stages | 8 | 4 | 5 | 17 |
| Spatial blocks, shards or transport | 3 | 4 | 1 | 8 |
| Graph, branch or early exit | 1 | 4 | 1 | 6 |
| Adaptive model or representation | 2 | 0 | 4 | 6 |
| Expert, request or state dispatch | 2 | 2 | 7 | 11 |
| Total | 16 | 14 | 18 | 48 |

The sequential category includes selectable cuts, multiple cuts, layer-to-host assignments and migration of predefined modules. Table III and the partition column of the coding ledger retain those distinctions.

R0019 uses intra-swarm peer execution. The system model (physical p. 4, §III.A and Fig. 1) passes intermediate layer outputs among UAVs in the swarm. R0118-Q05 is a descriptive within-method result for planner and hop-matrix overhead. Physical p. 16, Table XIV in §VI.H, reports 0.57 and 12.17 ms per control step at 6 and 50 UAVs, respectively.

## Related-survey matrix source locators

Table I compares seven selected surveys spanning adjacent topics. The source column records whether each judgment drew on an abstract, full text, or other specified material. Coverage marked `?` was unestablished in the material inspected.

| Row | Source location and recorded basis |
| --- | --- |
| McEnroe et al. | [University of Oulu author record](https://oulurepo.oulu.fi/handle/10024/32545), Abstract. Names edge AI, UAV functions and civilian applications. [Published DOI](https://doi.org/10.1109/JIOT.2022.3176400). |
| Ren et al. | [Springer publisher record](https://link.springer.com/article/10.1007/s11633-022-1391-7), Abstract. Defines collaborative DNN inference across cloud, edge and end devices and a four-paradigm organization. |
| Xia et al. | [Author preprint](https://arxiv.org/abs/2210.06679), Abstract. Describes resource-management taxonomy, collaborations and wireless communication models. [Published DOI](https://doi.org/10.1145/3626566) and [issue catalog](https://findit.library.nd.edu/EdsRecord/edb%2C173383387?sid=2265930) distinguish the 2024 issue from earlier versions. |
| Ning et al. | [Author institution record](https://researchportal.hkust.edu.hk/en/publications/mobile-edge-computing-and-machine-learning-in-the-internet-of-unm/), Abstract and publication metadata. Describes the topic. [ACM metadata deposited with Crossref](https://api.crossref.org/works/10.1145/3604933) lists online publication in 2023 and the 2024 issue cited as reference [13]. |
| Cao et al. | [IEEE publisher record](https://xplorestaging.ieee.org/document/10516683), Abstract and Sections III–V. Covers networking, collaboration and cooperative task assignment. |
| Wang et al. | [IEEE publisher record](https://xplorestaging.ieee.org/document/10508191/metrics), Abstract and Section I. Covers training, inference and updating with partitioning among enabling techniques. |
| Hao et al. | [Publisher-deposited abstract](https://api.crossref.org/works/10.1145/3786145), JSON field `message.abstract`. Gives mathematical modeling, optimization, granularity and toolchains. [Publication history](https://crossmark.crossref.org/dialog?cm_version=v2.0&doi=10.1145%2F3786145&domain=dl.acm.org) records the 2026 issue. |
| This review | Sections II–V, accepted protocol, PRISMA counts, and coded primary studies. |

Matrix codes apply to the cited scope passages. Unestablished coverage is
marked with a question mark. A check denotes explicit, substantive coverage
and a triangle denotes adjacent or limited documented coverage. The positive
and partial marks are traced by row below. S = systematic search, selection
and synthesis, U = multi-UAV architectures, P = inference partitioning and
assignment, J = joint mobility/radio decisions, L = LLM/MoE, F = failure and
recovery of inference, and A = engineering appraisal.

| Survey | Basis for marked coverage |
| --- | --- |
| McEnroe | U is adjacent. The abstract describes edge AI for UAV functions and applications. |
| Ren | P is direct. The publisher abstract centers on collaborative inference and partition-oriented execution paradigms. F is direct in §5.2.3 and Table 5 of the [author full text](https://arxiv.org/html/2207.07812v1), which classify failure-resilient distributed inference. |
| Xia | U and J are adjacent. The abstract describes UAV roles and device collaboration, resource management and wireless models. The author text organizes communication models and resource allocation, providing context for the joint decision axis. |
| Ning | U and J are adjacent. The abstract is about the Internet of UAVs and covers resource allocation and trajectory design as related topics. |
| Cao | U is direct. The survey centers on swarm networking and collaboration. J is adjacent given §III–V coverage of network constraints and task assignment. |
| Wang | P is direct. The abstract and §I describe model partitioning among enabling methods for inference across computing tiers. |
| Hao | P is direct. The [ACM article](https://doi.org/10.1145/3786145), Abstract and §3, center on DNN partitioning and its solution space. |
| This review | S follows the archived protocol and PRISMA flow. U and P follow eligibility and the two detailed study tables. J is limited to documented co-design examples (R0006 p. 4, R0118 pp. 5–8); L is limited to selected settings (R0074, R0110 and R0118). F and A are direct across the continuity coding and ten-domain engineering appraisal. |

## Numerical contrast row map

The report ID and contrast key identify a record in [contrast_evidence.csv](../../restart_2026_11_26/synthesis/final_46/contrast_evidence.csv). RQ5 IDs refer to related records in [outcomes.csv](../../restart_2026_11_26/synthesis/final_46/outcomes.csv). The contrast ledger gives the exact values displayed in Table VI where the related RQ5 record reports a relative change or a subset of the comparators.

| Displayed contrast | Contrast key (per report) | Related RQ5 outcome ID | Original physical location |
| --- | --- | --- | --- |
| R0080 top-1 accuracy | `quantity:1` | R0080-Q01 | p. 5, Table I, ResNet-18 at the edge and ResNet-101 in the cloud, 100 Mb/s (p. 6), Ours and GSUP, accuracy. |
| R0080 end-to-end latency | `quantity:2` | R0080-Q02 | p. 5, same block, simulated end-to-end latency per sample (edge processing, transfer and cloud inference). The 100 Mb/s rate is stated on p. 6. |
| R0092 deadline success | `quantity:1` and R0092 erratum | R0092-Q06 | p. 13, Table V, VGG-16, DDCI and Comm-Min, deadline satisfaction with SD. |
| R0075 computation and communication | `quantity:1` | R0075-Q05 | p. 10, Table III, CIDER and Full Final Exit, combined column. |
| R0074 Orion vs Cloud-Edge-Opt | `quantity:1` | R0074-Q01 | p. 16, Section 4.2 and Fig. 4, Llama-2 7B prefill. |
| R0074 Orion vs Edge-Solo | `quantity:1` | R0074-Q01 | p. 16, same setting, second comparator. |
| R0014 20 vs four devices | `quantity:1` | R0014-Q01 (relative change), Q02 (cross-reference) | p. 11, §VIII.B, first-to-100th task timing definition and high-resolution input; p. 12, Table III, ResNet152, ASAP columns for 20 and four nodes. The task-rate ratio is 2.32 / 1.32 ≈ 1.76 within this indoor setup. |
| R0062 three vs four UAVs | `quantity:2`, `quantity:1` | R0062-Q01 and R0062-Q02 | p. 6, Effect of UAV Unavailability, first paragraph. |
| R0125 four four-thread workers vs one four-thread worker | `quantity:1` | R0125-Q02 | p. 3, Fig. 1 and §IV.B for four workers, and Table I for one four-thread worker. |

The contrast rows use different types of comparators. Orion compares with cloud-assisted and single-device configurations. ASAP compares device counts within the same method. The workstation test varies worker counts and aggregate threads. The prose uses the two-versus-one-worker contrast (8 versus 4 threads, R0125-Q01). Table VI uses four versus one (16 versus 4 threads, R0125-Q02). The CIDER row covers compute and radio time alone. The two R0080 rows describe observed means across three seeds, with overlapping reported intervals for each metric.

### Numerical evidence from the two additions

R0157 [57] contributes two retained component-level RQ5 entries. Physical p. 2, §2.1 and Fig. 2 report up to 2.3× energy with Wi-Fi transmission versus no transmission on GAP8 using the same one-block ResNet. Section 4.2 on physical p. 6 reports a nearly sixfold increase in transmission throughput as image size decreased. Fig. 6 is on physical p. 5, with discussion in §4.2 on pp. 5–6. A later result of up to 56% energy savings remains in the source workbook because the first qualifying energy result already occupies that report-domain slot. The approximately three-minute operating duration describes the integrated indoor demonstration (physical p. 6, §4.2 and Fig. 8). The component results do not quantify end-to-end multi-UAV performance.

R0113 [31] remains in the architecture and appraisal synthesis. The two-study workbook preserves the reported values in Tables 1–4 (physical pp. 10–13). Section V-C explains why all five ledger entries remain outside the retained RQ5 count. The paper describes both simulation and hardware-in-the-loop testing (physical p. 9), but does not identify the setting for the individual results recorded from Tables 1 and 3 (physical pp. 10 and 12). For example, Table 3 reports average navigation latency by swarm size without assigning those values to either setting.

### Open interpretation questions for RQ5

| Report | Source and unresolved question |
| --- | --- |
| R0080 [51] | Original pp. 5–6, Fig. 3 and discussion. In the separate 100 MHz, 20-UAV sweep the prose reports 0.9% over GSUP and 1.5% over Raw-Only. Relative percentage versus percentage points is unspecified. The legend says GDUP while the prose says GSUP. |
| R0090 [53] | Original p. 5, Fig. 5 labels 91% task completion at 20 UAVs. R0090-Q05 is held outside the retained count because the test setting for that value is unspecified. The prose instead describes throughput above 90%. |
| R0145 [56] | Original pp. 8 and 15, §3.4 and Fig. 4. Benchmark-reference TTFT values are 0.68 s and 0.19 s, and TPOT values are 1/53 s and 1/246 s, for DeepSeek-R1-Distill-Llama-8B and LLaMA-3.2-3B respectively. Local measurement is unverified. |

## PRISMA 19 and 20 outcome gaps

The [48-report extraction map in S3](../sn_computer_science/supplement_s3.md#outcome-coverage-by-included-report) identifies the original result blocks and the retained domains for every included report. The archived PDFs match the fingerprints in the report-coverage index. The [outcome ledger](../../restart_2026_11_26/synthesis/final_46/outcomes.csv) contains 98 entries from 36 reports eligible before the R0121 restriction, nine held rows, three cross-references, and two external-reference rows. The [current analysis dataset](rq5_synthesis_v1_2.csv) retains 94 entries from those 36 reports. The other 12 reports comprise 11 plot-only reports and R0113, whose printed outcomes are held. Figure-only values without exact labels cannot be transcribed as exact estimates. The review does not enumerate every operating point, and precision is available for only some comparisons.

### Original-PDF candidates for supplementary reporting

The lead reviewer (R1) confirmed checking the seven source blocks below against the original PDFs. The index and detailed tables give additional results and precision beyond the first eligible result per report and domain. These results are supplementary and were not used in the synthesis or sensitivity analyses. The current analysis dataset retains the 94 synthesis entries. Report identifiers and physical pages below refer to the PDF versions listed in the [report coverage ledger](../../restart_2026_11_26/synthesis/final_46/report_coverage.csv).

| Report and original physical page | Source-located coverage gap | Conditions and precision to retain |
| --- | --- | --- |
| R0075, p. 12, Tables V–VI | CIFAR-100 accuracy and delay under the latency-weight sweep, plus CIFAR-10 accuracy and delay under the offline training ablation. These settings extend the Table III–IV anchors. | Keep the two datasets and the full versus ablated training variants separate. Both tables give point estimates without a row-level interval. |
| R0092, p. 13, Table V | High-priority deadline satisfaction and the additional VGG-19 and GoogLeNet-22 results for P50 latency, deadline satisfaction and energy. | Table V gives mean and SD over 30 common-seed episodes. Keep network, method and denominator. The SD is not a confidence interval. |
| R0092, pp. 12, 14, §V-F and Tables VI–VIII | Failure and drop rates, component ablations, and deadline-satisfaction confidence intervals and effect-size statistics in the significance table. | Split unrecoverable link failure from expiry or admission-control drop. Table VII uses a frozen-policy VGG-16 ablation. Record Table VIII's 95% intervals, Cliff's delta and adjusted p-values in separate fields. |
| R0118, pp. 13–14, §VI-D and Tables VIII–X | Planner ablation completion and latency under nominal or heavy interference, router comparisons, and trajectory comparisons with latency, completion and PDR. | Tables VIII–X use three seeds and 100 episodes per seed. §VI-D defines mean and 95% CI for Table VIII. Preserve the intervention, comparator, interference and per-target boundary. |
| R0125, p. 4, §§IV-C–E, Table II and Figs. 2–3 | Per-frame latency percentiles, latency and FPS under heterogeneous thread allocations, and throughput before/after the reported thread reduction. | Host emulation and reported thread allocation apply. Percentiles describe latency tails, while Table II gives point results. A percentile is not an interval for a mean or a treatment effect. |
| R0157, p. 5, §4.2 and Fig. 6 | Source-stated maximum relative energy reduction for E2AR against baseline, beyond the first energy anchor on p. 2. | GAP8 component comparison across input sizes. Preserve the “up to” boundary. The integrated two-drone demonstration supplies no matched system-wide outcome for this comparison. |
| R0292, p. 5, §5.2 and Table 3 | Longest success streak, in frames at each reported padding, alongside the already retained target-coverage result. | Recorded cross-view footage, not a live recovery trial. The table gives frame counts without a stated sampling interval or dispersion. |

#### R0075 — Latency-weight sweep and offline-training ablation

Physical p. 12, Tables V–VI. The CIFAR-100 sweep varies the latency weight λ. The CIFAR-10 rows compare the full framework with individual offline-training ablations under the reported evaluation protocol. Both tables give point estimates without row-level uncertainty.

| λ (CIFAR-100) | Accuracy (%) | Delay (ms) | FLOPs (million) |
| ---: | ---: | ---: | ---: |
| 0.25 | 71.52 | 26.31 | 1398 |
| 0.35 | 71.04 | 25.56 | 1296 |
| 0.45 | 64.01 | 22.66 | 1160 |
| 0.55 | 60.24 | 20.92 | 1095 |

| Method (CIFAR-10) | Accuracy (%) | Change vs. full (percentage points) | Delay (ms) |
| --- | ---: | ---: | ---: |
| Full framework | 89.09 | Reference | 26.85 |
| Without exit-wise knowledge distillation | 86.65 | −2.44 | 25.30 |
| Without feature alignment | 87.55 | −1.54 | 26.98 |
| Without exit loss weighting | 88.62 | −0.47 | 26.10 |

#### R0092 — Results by network and method

Physical p. 13, Table V. Results are means ± SD over 30 common-seed episodes. Latency is the end-to-end P50. The source uses a strict all-arrived-task denominator for satisfaction. The same-substrate EPCTA variant and the original five-node chain are separate comparators. N/A marks P50s the source did not compare because the chain dropped most tasks.

**YOLOv5m**

| Method | P50 latency (s) | Deadline satisfaction (%) | High-priority satisfaction (%) | Energy (Wh) |
| --- | --- | --- | --- | --- |
| DDCI (Ours) | 0.852 ± 0.05 | 38.6 ± 1.8 | 85.6 ± 2.7 | 1.794 ± 0.062 |
| Comm-Min | 1.075 ± 0.06 | 26.3 ± 2.8 | 64.0 ± 7.4 | 1.834 ± 0.063 |
| CoDNN | 3.343 ± 0.11 | 13.4 ± 2.2 | 24.9 ± 6.3 | 1.823 ± 0.064 |
| Greedy-Load | 5.052 ± 0.15 | 2.7 ± 1.2 | 4.9 ± 2.7 | 1.879 ± 0.067 |
| EPCTA (same substrate) | 5.048 ± 0.15 | 2.7 ± 1.0 | 4.4 ± 2.6 | 1.871 ± 0.055 |
| EPCTA (original) | N/A | 35.8 ± 1.3 | 56.4 ± 2.9 | 2.055 ± 0.153 |
| Random | 2.728 ± 0.10 | 14.1 ± 2.4 | 29.7 ± 6.1 | 1.843 ± 0.063 |
| Local | 0.852 ± 0.05 | 39.0 ± 2.0 | 86.1 ± 2.8 | 1.803 ± 0.048 |

**VGG-16**

| Method | P50 latency (s) | Deadline satisfaction (%) | High-priority satisfaction (%) | Energy (Wh) |
| --- | --- | --- | --- | --- |
| DDCI (Ours) | 0.594 ± 0.03 | 71.6 ± 3.4 | 93.6 ± 2.0 | 1.477 ± 0.054 |
| Comm-Min | 0.630 ± 0.03 | 64.4 ± 4.3 | 91.8 ± 2.5 | 1.502 ± 0.048 |
| CoDNN | 1.738 ± 0.08 | 21.0 ± 3.0 | 35.1 ± 5.7 | 1.513 ± 0.062 |
| Greedy-Load | 2.236 ± 0.10 | 8.0 ± 1.8 | 15.3 ± 4.4 | 1.503 ± 0.054 |
| EPCTA (same substrate) | 2.267 ± 0.10 | 8.3 ± 2.1 | 16.1 ± 5.0 | 1.510 ± 0.046 |
| EPCTA (original) | N/A | 37.6 ± 1.4 | 44.3 ± 3.3 | 1.820 ± 0.267 |
| Random | 1.776 ± 0.08 | 25.4 ± 2.3 | 41.0 ± 4.7 | 1.499 ± 0.052 |
| Local | 0.727 ± 0.04 | 58.0 ± 2.8 | 87.7 ± 3.3 | 1.506 ± 0.050 |

**VGG-19**

| Method | P50 latency (s) | Deadline satisfaction (%) | High-priority satisfaction (%) | Energy (Wh) |
| --- | --- | --- | --- | --- |
| DDCI (Ours) | 0.784 ± 0.04 | 61.0 ± 2.5 | 90.6 ± 1.9 | 1.889 ± 0.045 |
| Comm-Min | 0.796 ± 0.04 | 57.1 ± 2.9 | 90.7 ± 2.3 | 1.896 ± 0.079 |
| CoDNN | 1.774 ± 0.08 | 23.0 ± 2.7 | 44.8 ± 5.6 | 1.925 ± 0.069 |
| Greedy-Load | 2.034 ± 0.09 | 13.1 ± 2.8 | 25.7 ± 5.7 | 1.944 ± 0.062 |
| EPCTA (same substrate) | 1.996 ± 0.09 | 13.7 ± 2.4 | 27.0 ± 5.4 | 1.926 ± 0.063 |
| EPCTA (original) | N/A | 33.5 ± 1.3 | 41.3 ± 3.8 | 2.129 ± 0.183 |
| Random | 1.592 ± 0.07 | 27.1 ± 2.3 | 50.1 ± 3.1 | 1.934 ± 0.055 |
| Local | 0.931 ± 0.05 | 50.0 ± 2.4 | 86.5 ± 2.5 | 1.905 ± 0.071 |

**GoogLeNet-22**

| Method | P50 latency (s) | Deadline satisfaction (%) | High-priority satisfaction (%) | Energy (Wh) |
| --- | --- | --- | --- | --- |
| DDCI (Ours) | 0.097 ± 0.01 | 86.8 ± 3.6 | 94.1 ± 3.0 | 0.222 ± 0.004 |
| Comm-Min | 0.557 ± 0.03 | 28.2 ± 3.6 | 57.7 ± 7.3 | 0.248 ± 0.006 |
| CoDNN | 1.162 ± 0.05 | 13.7 ± 1.7 | 27.2 ± 4.0 | 0.250 ± 0.005 |
| Greedy-Load | 3.125 ± 0.14 | 2.5 ± 1.0 | 3.8 ± 1.8 | 0.252 ± 0.007 |
| EPCTA (same substrate) | 3.197 ± 0.14 | 2.5 ± 1.2 | 3.7 ± 2.1 | 0.252 ± 0.007 |
| EPCTA (original) | 0.076 ± 0.01 | 95.7 ± 0.6 | 97.7 ± 1.2 | 0.164 ± 0.007 |
| Random | 2.224 ± 0.10 | 8.7 ± 1.1 | 11.9 ± 2.8 | 0.250 ± 0.006 |
| Local | 0.090 ± 0.01 | 89.3 ± 4.0 | 95.3 ± 3.9 | 0.221 ± 0.005 |

#### R0092 — Failures, component ablation and deadline-satisfaction statistics

Physical pp. 12 and 14, §§V-F–G and Tables VI–VIII. Table VI reports mean percentages over 30 episodes. Failures are tasks lost to unrecoverable link errors. Drops are expired tasks or tasks shed by admission control. Table VI gives no row-level uncertainty.

| Method | YOLOv5m fail / drop (%) | VGG-16 fail / drop (%) | VGG-19 fail / drop (%) | GoogLeNet-22 fail / drop (%) |
| --- | --- | --- | --- | --- |
| DDCI (Ours) | 0.0 / 8.8 | 0.0 / 6.4 | 0.0 / 9.5 | 0.0 / 2.6 |
| Comm-Min | 0.1 / 9.2 | 0.0 / 7.2 | 0.0 / 9.8 | 0.0 / 2.6 |
| CoDNN | 0.0 / 9.5 | 0.0 / 8.6 | 0.0 / 11.4 | 0.0 / 2.6 |
| Greedy-Load | 0.0 / 10.0 | 0.0 / 8.7 | 0.0 / 12.0 | 0.0 / 2.6 |
| EPCTA (same substrate) | 0.0 / 10.1 | 0.0 / 8.8 | 0.0 / 11.8 | 0.0 / 2.6 |
| EPCTA (original) | 0.0 / 63.2 | 0.0 / 61.7 | 0.0 / 65.7 | 0.0 / 3.4 |
| Random | 0.0 / 9.7 | 0.0 / 8.2 | 0.0 / 11.3 | 0.0 / 2.5 |
| Local | 0.0 / 9.1 | 0.0 / 7.8 | 0.0 / 10.6 | 0.0 / 2.7 |

Table VII reports means ± SD over 30 VGG-16 episodes with ten UAVs and a 200 m communication range. Each ablation disables one component while holding the trained policy fixed. Energy includes compute and communication. Section V-F reports that disabling the pipeline changed P50 latency from 0.594 s to 0.782 s.

| Variant | Deadline satisfaction (%) | High-priority satisfaction (%) | Energy (Wh) |
| --- | --- | --- | --- |
| DDCI (Full) | 71.6 ± 3.4 | 93.6 ± 2.0 | 1.477 ± 0.054 |
| w/o Pipeline | 43.8 ± 1.2 | 78.8 ± 1.3 | 1.487 ± 0.020 |
| w/o Pareto | 62.2 ± 2.5 | 90.7 ± 2.6 | 1.499 ± 0.049 |
| w/o Recovery | 71.3 ± 4.0 | 93.1 ± 2.2 | 1.478 ± 0.055 |

Table VIII gives the 95% CI for DDCI's deadline satisfaction and separate comparison statistics for Comm-Min and Local. The study used paired Wilcoxon tests on 30 episodes and Holm–Bonferroni adjustment.

| Network | DDCI satisfaction, 95% CI (%) | vs. Comm-Min, adjusted p | vs. Comm-Min, Cliff’s δ | vs. Local, adjusted p | vs. Local, Cliff’s δ |
| --- | --- | --- | --- | --- | --- |
| YOLOv5m | [37.9, 39.2] | &lt; 10⁻⁵ | 1.00 | 0.75 (n.s.) | −0.06 |
| VGG-16 | [70.4, 72.8] | &lt; 10⁻⁵ | 0.83 | &lt; 10⁻⁵ | 1.00 |
| VGG-19 | [60.1, 61.9] | &lt; 10⁻⁵ | 0.71 | &lt; 10⁻⁵ | 1.00 |
| GoogLeNet | [85.5, 88.1] | &lt; 10⁻⁵ | 1.00 | 0.99 (n.s.) | −0.41 |

#### R0118 — Planner ablation, router comparison and trajectory comparison

Physical pp. 13–14, §§VI-D–F and Tables VIII–X. Each experiment uses three seeds and 100 episodes per seed. For Table VIII, §VI-D defines the entries as mean ± 95% CI half-width. Heavy interference is 32 times nominal. Welch’s tests compare each ablation with the full planner under the same interference condition.

| Variant | Nominal completion (%) | Heavy-interference completion (%) | Heavy-interference latency per target (s) |
| --- | --- | --- | --- |
| Planner (full) | 90.60 ± 1.43 | 82.53 ± 2.02 | 46.18 ± 4.96 |
| w/o tether | 89.27 ± 1.56 (ns) | 78.87 ± 2.04 (`*`) | 54.49 ± 4.83 (`*`) |
| w/o fallback | 89.33 ± 1.57 (ns) | 68.47 ± 2.46 (`***`) | 78.22 ± 5.92 (`***`) |

Table IX uses the same centralized planner trajectory and compares each heuristic router with the learnable router. Table X uses the learnable router in every trajectory variant. The centralized oracle in Table X has advance knowledge of all target positions. Tables IX–X print ± values without identifying the interval or dispersion measure in their captions or result descriptions. The tables below preserve those values as printed.

| Router | Completion (%) | Latency per target (s) | Packet delivery ratio (%) | Carrier delay (s) |
| --- | --- | --- | --- | --- |
| Learnable | 90.60 ± 1.43 | 24.26 ± 3.57 | 94.60 ± 0.98 | 0.08 ± 0.02 |
| AccuracyOnly | 90.27 ± 1.50 (ns) | 25.08 ± 3.75 (ns) | 94.76 ± 0.96 (ns) | 0.09 ± 0.02 (ns) |
| Nearest | 88.20 ± 1.63 (`*`) | 29.77 ± 3.99 (`*`) | 95.57 ± 0.80 (ns) | 5.21 ± 1.89 (`***`) |
| Random | 89.13 ± 1.64 (ns) | 28.03 ± 4.06 (ns) | 96.29 ± 0.73 (`**`) | 2.39 ± 1.19 (`***`) |
| Greedy | 89.93 ± 1.55 (ns) | 25.85 ± 3.86 (ns) | 94.87 ± 1.00 (ns) | 0.08 ± 0.02 (ns) |

| Trajectory | Completed targets (out of 5) | Detection time (s) | Latency per target (s) | Packet delivery ratio (%) |
| --- | --- | --- | --- | --- |
| NetMoE planner (κc=1) | 4.53 ± 0.07 | 23.50 ± 3.58 | 24.26 ± 3.57 | 94.60 ± 0.98 |
| Learned decentr. (MARL) | 3.89 ± 0.12 (`***`) | 53.52 ± 5.76 (`***`) | 58.32 ± 5.71 (`***`) | 79.62 ± 1.33 (`***`) |
| Random walk | 3.22 ± 0.13 (`***`) | 87.35 ± 6.29 (`***`) | 89.76 ± 6.26 (`***`) | 91.32 ± 1.24 (`***`) |
| Lawnmower | 3.46 ± 0.12 (`***`) | 74.52 ± 5.79 (`***`) | 76.94 ± 5.80 (`***`) | 92.04 ± 1.18 (`**`) |
| Centr. oracle† | 5.00 ± 0.01 (`***`) | 0.00 ± 0.00 (`***`) | 1.29 ± 0.35 (`***`) | 91.98 ± 1.21 (`**`) |

Source Welch-test annotations appear in parentheses. “ns” means not significant. One, two and three asterisks denote p &lt; 0.05, p &lt; 0.01 and p &lt; 0.001, respectively.

#### R0125 — Frame-latency distribution, asymmetric resources and thread reduction

Physical p. 4, §§IV-C–E, Table II and Figs. 2–3. These experiments use host emulation. Section IV-C reports the frame-latency percentiles below. The source gives no confidence intervals for these percentiles.

| Number of workers (§IV-C, Fig. 2) | Median frame latency (ms) | P95 frame latency (ms) |
| ---: | ---: | ---: |
| 1 | Not reported in §IV-C | 178 |
| 2 | Not reported in §IV-C | 89 |
| 4 | 42 | 58 |

| Four-worker configuration (Table II) | Threads per worker | Latency (ms) | Throughput (frames/s) |
| --- | --- | ---: | ---: |
| Homogeneous | 4, 4, 4, 4 | 44 | 22.4 |
| Mild heterogeneity | 6, 4, 4, 2 | 52 | 19.2 |
| Strong heterogeneity | 8, 4, 2, 2 | 67 | 14.9 |

At 5 s, worker 3 drops from four to two threads. Section IV-E states that the change takes effect within one frame-processing cycle (approximately 45 ms). The following throughput values and the results in Table II have no reported intervals.

| Thread-reduction phase (§IV-E, Fig. 3) | Worker 3 threads | Throughput (frames/s) |
| --- | ---: | ---: |
| Before the reduction | 4 | 22.4 |
| After the reduction | 2 | 18.6 |

#### R0157 — On-device energy

Physical p. 5, §4.2 and Fig. 6 caption. The comparison covers the GAP8 component of the system. The caption does not assign the maximum to a specific plotted condition.

| Measure and comparison | Reported result | Uncertainty |
| --- | --- | --- |
| Energy consumption of E2AR vs. baseline in the GAP8 image-size comparison | Up to 56% lower | No interval reported |

#### R0292 — Longest success streak during cross-view matching

Physical p. 5, §5.2 and Table 3. The results use recorded cross-view footage. Table 3 and the accompanying results paragraph identify the third padding as 70 pixels. An earlier §5.2 sentence lists 100 pixels for the third setting. The rows below preserve the labels printed in Table 3. Counts and percentages have no reported dispersion measure or interval.

| Template padding (pixels) | Target cover (%) | Longest success streak (frames) |
| ---: | ---: | ---: |
| 30 | 68.37 | 94 |
| 50 | 80.21 | 92 |
| 70 | 82.98 | 236 |

### Outcomes that still need context or primary data

- R0080-Q03, physical p. 6, §IV-C and Fig. 3. The accuracy contrast is printed, but the percentage scale and GSUP/GDUP correspondence are unresolved. The separate Table I comparison remains retained.
- R0090-Q01, Q03 and Q05, physical p. 5, §§V-H–J and Figs. 5–7. Mission energy saving, edge inference time and completion over fleet size have incomplete or unequal result-level settings or boundaries. The 20-UAV completion label cannot resolve the prose's different throughput definition.
- R0113-Q01–Q05, physical pp. 10, 12, Tables 1 and 3. Navigation accuracy, energy efficiency, success, swarm navigation latency and communication efficiency are printed. The paper does not assign these results to simulation versus hardware-in-the-loop at the result level. Denominators, units or trial context are missing for some metrics. Tables 2 and 4 on pp. 11, 13 are indexed as additional result blocks and do not resolve that assignment.
- R0145, physical pp. 8, 15, §3.4 and Fig. 4. The labeled TTFT and TPOT refer to benchmark inputs. Task-level figures are plotted. Local measurement attribution or primary experimental values would be needed to count a study outcome.
- The three cross-reference rows reuse measurements already counted. The remaining plot-only reports need printed labels, a source table or underlying primary data before their exact values can be added. The report-specific plot and metric locators are in S3.

### Which reports contribute to each synthesis

RQ1–RQ4 use the same 48 included studies, with one report per study in the [study-characteristics ledger](../../restart_2026_11_26/synthesis/final_46/study_characteristics.csv). The [primary coding ledger](../sn_computer_science/technical_coding.psv) gives the report IDs, subgroup assignments and study-level setting. The [claim-source matrix](../../restart_2026_11_26/synthesis/final_46/claim_source_matrix.csv) links individual findings to their source evidence.

| Synthesis | Contributing studies and characteristics | Report-level evidence |
| --- | --- | --- |
| RQ1: Execution topology and inference mechanism | All 48 studies. The primary execution path uses an air–edge or air–edge–cloud tier in 18, intra-swarm peers in 16, and clusters or head–worker execution in 14. The primary inference unit is sequential layers or stages in 17, expert, whole-request or state dispatch in 11, spatial or tensor partitioning in 8, DAG or early-exit execution in 6, and adaptive models or representations in 6. The dispatch group includes two studies in which planning and qualifying inference dispatch were both evaluated. | `topology` and `unit` in the coding ledger. Figures 2 and 4 and Tables II–III. |
| RQ2: Assignment and optimization | All 48 studies. Learning-led methods account for 17, heuristics or auctions for 11, hybrid search or control for 10, system rules or descriptive models for 6, and mathematical optimization for 4. The designs control different variables, including partition placement, routing and resource allocation. Reported online costs depend on which decision steps each study measures. | `decisions` and `optimizer` in the coding ledger, with report-level decision and solver descriptions in Table III. |
| RQ3: Evaluation setting | All 48 studies. The primary setting is software simulation in 28, trace- or profile-backed simulation in 10, bench, emulation or hardware-in-the-loop in 8, outdoor multi-UAV inference in 1, and analytical evaluation in 1. Trace or profile inputs supply empirical information about particular parts of a setup. Table IV records whether links and mobility were modeled, replayed or measured. | `evaluation`, `platform` and `channel_mobility` in the coding ledger. Tables II and IV. |
| RQ4: Continuity evidence | All 48 studies contribute to the classification. Primary codes cover modeled reliability or stress (5), planned reassignment (3), link disruption or tier fallback (5), controlled disconnection (3), and node unavailability with recovery or completion evidence (5). The other 27 have no qualifying disruption-and-response evidence in the accepted extraction. The controlled-disconnection studies are R0014, R0038 and R0062. The studies measure different events and endpoints, including reassignment, resumption and task completion. | `resilience`, `disruption` and `action` in the coding ledger. Figure 4 and Table IV. |
| RQ5: Numerical outcomes | The [current analysis dataset](rq5_synthesis_v1_2.csv) retains 94 entries from 36 studies, including 48 matched entries from 24 studies and 46 descriptive entries. Of the 36, 17 are coded primarily as software simulation, 9 as trace- or profile-backed simulation, 8 as bench, emulation or hardware-in-the-loop, 1 as analytical and 1 as outdoor multi-UAV inference. These are study-level codes. The ledger records the setting of each result separately, with 72 entries labeled simulation. Workloads and measurement boundaries vary across the retained entries. The remaining 12 studies contribute no retained numerical entry. | Filter `comparison_status` to `matched` and `descriptive`. The table below identifies the contributing reports by domain. Tables V–VI present coverage and selected comparisons. The [48-report map in S3](../sn_computer_science/supplement_s3.md#outcome-coverage-by-included-report) records the evidence types of the other 12. |

#### RQ5 contributors by outcome domain

A study can contribute to more than one domain. The counts of entries sum to 94. Each ID identifies one report in the study-characteristics ledger.

| Outcome domain | Studies | Retained entries | Report IDs |
| --- | ---: | ---: | --- |
| Latency | 28 | 34 | R0003, R0006, R0009, R0010, R0014, R0015, R0019, R0038, R0048, R0054, R0058, R0059, R0062, R0063, R0064, R0074, R0075, R0080, R0083, R0090, R0092, R0095, R0110, R0118, R0137, R0157, R0223, R0292 |
| Reliability | 13 | 19 | R0006, R0036, R0038, R0054, R0058, R0090, R0092, R0095, R0106, R0110, R0118, R0223, R0292 |
| Accuracy | 12 | 13 | R0003, R0019, R0038, R0058, R0075, R0080, R0089, R0107, R0118, R0125, R0137, R0292 |
| Scalability | 9 | 10 | R0009, R0010, R0015, R0074, R0075, R0083, R0092, R0118, R0125 |
| Energy | 8 | 9 | R0009, R0029, R0048, R0083, R0092, R0110, R0157, R0292 |
| Communication | 7 | 8 | R0059, R0063, R0075, R0089, R0118, R0121, R0125 |
| Composite delay and energy | 1 | 1 | R0071 |

#### Risk of bias by synthesis

Two reviewers recorded separate ratings using original-PDF evidence. The 3 December 2026 record documents joint agreement between R1 and R2. The reconciliation covers 682 judgments across 48 studies: 30 prior consensus judgments, 447 matching ratings and 205 subsequently reconciled ratings. The [item-level CSV](risk_of_bias_v1_2.csv) records the decision basis, locator and synthesis membership. Its outcome IDs link to the [RQ5 analysis dataset](rq5_synthesis_v1_2.csv). Each CSV row includes the judgment, its original-PDF locator and the recorded rationale in Vietnamese. For the 235 consensus judgments, the consensus column contains the reason recorded at reconciliation. For the 447 matching ratings, the two reviewer columns retain each reviewer's reason and any recorded limitation. Agreement on a rating can rest on different observations. The CSV marks the four R0121 results outside the active synthesis and retains their assessment record. The original workbooks and reconciliation record are held by the project.

Rule set v1.2 uses one judgment per study for each of RQ1–RQ4 and five judgments per numerical result for RQ5. Low risk requires evidence adequate for the specific claim. Some concerns identifies a plausible mechanism for bias. High risk requires direct evidence of a mechanism likely to distort the claim materially. Insufficient information marks missing or conflicting evidence essential for judgment. Not applicable indicates a criterion outside the claim. Pair-specific judgments retain different ratings within an outcome. For RQ1, the form records the inputs, roles, inference boundary and handoff. RQ2 records the decision maker, assignment and conditions. RQ3 distinguishes measured outputs from simulated outputs and measured inputs. RQ4 distinguishes disruption descriptions, responses and tested recovery endpoints. B1 checks inputs, resources and comparator conditions. B2 checks the metric definition, boundary, units and denominator. B3 checks runs, dependence, failures and exclusions. B4 checks which result was selected and how it was analyzed. B5 checks whether key assumptions were validated or tested for sensitivity in the setting studied. The D01–D10 engineering appraisal used a separate form. We calculated no composite risk score.

Each RQ1–RQ4 row below covers 48 studies. Each B1–B5 row covers 94 numerical results from 36 studies. Pair-specific ratings count once in the corresponding domain. Plot-only records have no numerical risk-of-bias judgment in this dataset.

| Assessment domain | Low | Some concerns | Insufficient information | High | Not applicable | Pair-specific |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| RQ1 · Architecture and partitioning | 46 | 1 | 1 | 0 | 0 | 0 |
| RQ2 · Assignment and optimization | 46 | 0 | 1 | 0 | 1 | 0 |
| RQ3 · Evaluation setting | 45 | 1 | 2 | 0 | 0 | 0 |
| RQ4 · Continuity | 17 | 4 | 1 | 0 | 26 | 0 |
| B1 · Design and comparison | 64 | 15 | 15 | 0 | 0 | 0 |
| B2 · Measurement | 72 | 6 | 16 | 0 | 0 | 0 |
| B3 · Runs and missing data | 27 | 0 | 63 | 0 | 2 | 2 |
| B4 · Result selection and analysis | 81 | 13 | 0 | 0 | 0 | 0 |
| B5 · Validation in context | 1 | 85 | 8 | 0 | 0 | 0 |

Figure 4(d) and Section V-B classify 27 studies as having no qualifying disruption-and-response evidence. In Section V-C, continuity risk of bias was inapplicable to 26 studies because of the scope of the claims assessed. Cross-checking by report ID against the [primary technical coding](../sn_computer_science/technical_coding.psv) and the item-level risk-of-bias CSV gives 23 studies in both groups. R0077, R0095, R0125 and R0145 lacked qualifying evidence and received a continuity judgment other than Not applicable. R0019, R0106 and R0137 had another primary evidence label and received Not applicable.

The two most frequent RQ5 limitations are shown by outcome group. The item-level CSV gives the other domain judgments within each group.

| RQ5 outcome group | Studies | Results | B3 insufficient information | B5 some concerns |
| --- | ---: | ---: | ---: | ---: |
| Latency | 28 | 34 | 25 | 30 |
| Reliability | 13 | 19 | 12 | 17 |
| Accuracy | 12 | 13 | 10 | 13 |
| Scalability | 9 | 10 | 7 | 7 |
| Energy | 8 | 9 | 6 | 9 |
| Communication | 7 | 8 | 3 | 8 |
| Composite | 1 | 1 | 0 | 1 |

For R0121, the numerical synthesis uses only the analytical 200 B pair (22.5% versus 32.0%, §6, printed pp. 149–150, physical pp. 6–7). Measurement (R0121-Q01/B2) has some concerns. The comparison covers encapsulation for a specified payload and does not capture routing-control or retransmission overhead. R0121-Q02 through Q05 remain in the historical extraction and reconciliation, outside the active synthesis and counts.

For R0110-Q01 and Q02, runs and missing data (B3) depend on the comparator (§V.C, Table IV, physical p. 13). The RDI-LLM and AoI-GWO-TP pair is low risk for this domain with 30/30 missions completed for both. Comparisons against methods completing 1–22/30 missions raise some concerns when interpreted as conditional on success. A method completing 0/30 contributes completion evidence only. For latency, generalizing successful-mission averages to all runs would be high risk.

Risk from missing results across a synthesis and certainty of evidence were not assessed separately.

## Human verification coverage

R1 and Nguyen Hoang Dung (R2) independently extracted data from all 48 included reports, as documented in R1’s 2 December 2026 attestation. R1’s 3 December attestation records that R2 used only the original PDFs to complete the extraction form and that neither reviewer contacted study authors to obtain or confirm data. The [workbook comparison below](#comparison-of-two-extraction-workbooks) identifies the paired fields. The reviewers compared their forms and agreed on the final entries where they differed. The archived forms do not establish the extent of independent duplicate extraction by field. The review received no funding. The Acknowledgment thanks Ho Chi Minh City University of Technology (HCMUT) and Vietnam National University Ho Chi Minh City (VNU-HCM) for supporting the study. The type of support and the universities' roles in the review have not been specified.

The two project-held source-verification CSVs associated with R1 and R2 use the same 887 keys across the original 46 studies. The source packet groups them into 276 technical field groups, 105 numerical items (retained, held, or linked), 46 coverage judgments, and 460 engineering appraisal judgments. Each key combines the packet ID, check type, and check key. These CSVs record a source-check workflow separate from the two extraction workbooks compared below. The [packet record for 27 November 2026](../../restart_2026_11_26/synthesis/final_46/human_review_packet/README.md#xác-nhận-hai-phiếu-đối-chiếu-nguồn) records the lead reviewer's endorsement of the assessments used for the R1 entries and the lead reviewer's confirmation of R2's endorsement of the assessments used for the R2 entries. The manuscript Acknowledgment identifies the tools used. For these CSVs, R1 endorsed assessments from the eligibility-checking tool and reported that R2 endorsed assessments from the tool that suggested preliminary screening decisions. The earlier RQ5 audit used assisted source checks and had no independent duplicate human extraction. The dated cross-check for R0157 and R0113 is documented below. The two original CSVs are held in the project, with their paths listed in the archive’s `PROJECT_ONLY_LINKS.md`. They document source verification for that synthesis. The [12 priority decisions](../../restart_2026_11_26/integrity/source_review_887/r1_r2_reconciliation/author_decisions.csv) summarized in S3 record the lead reviewer's rulings after checking the original PDFs.

R1’s attestation in the HK261 correspondence, dated 1 December 2026 (Asia/Ho_Chi_Minh), records direct checks of all 244 rows in the four source-check workbook tabs by R1 and direct human checks of all 460 engineering appraisal judgments against the original PDFs. The completed D01–D10 workbook records the appraisal verifier and review date per judgment. The 1 December attestation followed the 30 November checks.

| Evidence group | Documented direct-check coverage |
| --- | --- |
| RQ5 and Table VI | The earlier R1 workbook records 97 RQ5 rows and 9 contrasts, with an R1 verdict, date (30 November 2026), PDF locator, and evidence per row. The [pre-restriction extraction ledger](../../restart_2026_11_26/synthesis/final_46/outcomes.csv) retains 96 of those 97 outcome IDs. R0090-Q05 is held because the figure does not identify its test setting. The ledger adds R0157-Q01 and R0157-Q02, for 98 results before the R0121 restriction. |
| Tables III–IV | The same workbook records 46 Table III study rows and 92 Table IV coding items with the same provenance fields. See the approved corrections and source locators above. |
| Engineering appraisal | The [rationale ledger](../../restart_2026_11_26/synthesis/final_46/appraisal_rationale.csv) records judgments and locators for 480 study-domain pairs. The [12 priority decisions in S3](../sn_computer_science/supplement_s3.md#twelve-priority-decisions) include three appraisal items. The [completed D01–D10 workbook](../../restart_2026_11_26/synthesis/final_46/human_source_audit/HK261_Phieu_kiem_tra_D01-D10_460.xlsx) records R1 and 30 November 2026 for all 460 rows, alongside the archived judgment, original PDF identifier and physical locator. It covers 46 studies and ten domains per study. |

The [joint D04 decision in S3](../sn_computer_science/supplement_s3.md#joint-review-of-two-baseline-comparability-judgments) records the two ratings that R1 and R2 changed to Partial on 2 December 2026. The verification index links the current decisions while preserving the older workbook entries. Table VII and Fig. 5 use 4 Yes and 44 Partial ratings out of 48. This focused appraisal decision leaves the RQ5 outcome set unchanged.

For the two later inclusions, the project-held two-study source-check workbook records core coding, outcome evidence, and the 20 additional D01–D10 judgments. Nguyen Minh Hieu (R1) directly checked all 34 entries against the two original PDFs on 30 November 2026, as documented in the 2 December attestation. Of the 34 entries, 18 cover R0157 and 16 cover R0113. They include 20 appraisal judgments, 12 coding items and two retained R0157 numerical results. The original instructions tab (`Hướng dẫn!A14`) dates the separate original-PDF cross-check to 1 December 2026. It names R1 and R2 as assigned reviewers and records no sign-off. Section II-D reports R1’s direct verification. The joint screening record documents the eligibility decisions separately, and R1’s attestation records the final eligibility set. The workbook’s R0113 worksheet preserves printed values and flags the uncertainty about which results use simulation or hardware-in-the-loop evaluation. Its R0157 worksheet distinguishes component measurements from the integrated two-UAV demonstration. The engineering appraisal contains 480 judgments across 48 reports. The completed D01–D10 workbook documents human verification for the original 460 judgments.

The archived source-check workbook is at `restart_2026_11_26/synthesis/final_46/human_source_audit/submitted/HK261_Phieu_doi_chieu_ket_qua(R1).xlsx`. It is retained in the project. The [item-level verification index](human_source_verification_index.csv) maps the current synthesis to workbook tabs and rows. It records the original PDF locator and workbook verdict. For the 34 entries from the two-study workbook, the index records R1 and the verification date of 30 November 2026 based on R1's separate attestation (HK261-R1-34). Quantitative rows also give the recorded unit or measurement conditions. Workbook paths are relative to this supplement. The archive contains the 460-row appraisal workbook. The two-study original stays in the project and its path is in the archive’s `PROJECT_ONLY_LINKS.md`. A recorded verdict belongs to the workbook check and can differ from the current manuscript wording.

The index covers 98 pre-restriction RQ5 entries, 9 Table VI contrasts, architecture and evaluation coding for all 48 studies, and 480 D01–D10 judgments. The 98 entries link to 96 rows from the original RQ5 workbook and two R0157 rows from the two-study workbook. R0090-Q05 and the five R0113 results remain outside the retained set. For Tables III–IV, the original workbook supplies 46 study rows and 92 field checks. The two-study workbook supplies four architecture entries and two evaluation entries for each added study.

Table III now follows the two-study workbook for R0157. The original PDF describes ResNet collision and steering outputs on physical pp. 3–5 (§2.2, Fig. 4 and §4.2) and identifies server-side YOLOv5 person detection on physical p. 6 (§4.2, Figs. 7–8). The evaluation describes distinct scenarios and a two-UAV demonstration with complementary roles. The coding and eligibility decisions remain unchanged. R0157 reports methods, device benchmarks and a two-UAV indoor demonstration in the full proceedings paper (physical pp. 3–6, §§2.2–4.2). The difference from an excluded demo extended abstract is the substantive methods and evaluated results in the assessed version.

| Evidence group | Current index for follow-up |
| --- | --- |
| 97 RQ5 rows in the earlier workbook and nine illustrative contrasts | Start with `human_source_audit/rq5_97_source_checks.csv` and `human_source_audit/table_vi_9_contrasts.csv`. Cross-reference the completed R1 workbook to identify direct checks. Record report, outcome or contrast ID, verifier, date, PDF page and locator, values, units, conditions, and verdict. |
| Tables III–IV and core classifications | Start with `human_source_audit/classification_46_source_checks.csv` for the 46 studies and use the R1 correction list above as documented evidence within its stated scope. Record the verified field, the evidence and the applicable coding criterion. |
| Engineering appraisal | Use [appraisal rationale](../../restart_2026_11_26/synthesis/final_46/appraisal_rationale.csv) for the 480 study-domain judgments. Join by report ID and domain to the [completed D01–D10 workbook](../../restart_2026_11_26/synthesis/final_46/human_source_audit/HK261_Phieu_kiem_tra_D01-D10_460.xlsx) for the original 460 judgments and the two-study workbook above for the 20 additional judgments. The publisher PDF links resolve in the full project checkout under its access conditions. |

The original workbooks and author attestation document direct checks for the earlier set. R1's separate attestation covers the 34 indexed entries for the two additions. The 34 checks document source verification for those entries. Text matches in the automated indexes remain locating aids. Independent data extraction and formal study-level risk-of-bias assessment are separate methods.

## IEEE manuscript claims with bounded evidence

| IEEE location | Source and evidence boundary |
| --- | --- |
| §II-C, p. 3 (R0082/R0019 linkage) | [Source review](../../restart_2026_11_26/synthesis/final_46/r0082_review.md). R0019 §IV, physical p. 14 (printed 8198), Figs. 16–17. Shared-run provenance remains unresolved. |
| Reference 22, p. 18 (R0082, LLHR) | [IEEE conference paper](https://doi.org/10.1109/WCNC55385.2023.10118908), WCNC 2023, pp. 1–6. The [IEEE bibliography](references_ieee.bib) abbreviates the proceedings title. The DOI and cited version are unchanged. |
| §IV-A–IV-B, pp. 4–5 and 7 (R0223/R0145) | R0223 §3.2 and Fig. 3 describe the roles and data flow. §4.2 and Table 2 (physical p. 7) compare planning-system response time and task success across orchestration configurations. R0145 §§3.1 and 6.2, Figs. 2 and 7–10, describe local or cloud assignment and compare use policies. Use the report IDs in the [S2 register](../sn_computer_science/supplement_s2_eligibility.csv) and [S3 sensitivity](../sn_computer_science/supplement_s3.md#unified-coding-and-scope-sensitivity). |
| §IV-D, p. 7 (layer-cut and hover co-design, [28]) | [Coding ledger](../sn_computer_science/technical_coding.psv) classifies R0006 as hybrid. The mathematical paragraph refers to the hover-position subproblem. |
| §V-A, p. 8, and Table IV, p. 12 (Mid-Air) | R0003 and R0010 describe Mid-Air-driven simulations. R0059 [20], on original physical p. 3, uses it to specify UAV motion. These are simulation inputs. |
| §V-A, p. 8, and §V-B, p. 11 (R0014, ASAP) | Original physical p. 4, Fig. 3 and p. 6, §IV.B describe spatial subtasks within layer pipelines. Pp. 10–12, §VIII separate outdoor five-UAV evaluation, indoor testing and the head-disconnection result. The review assigns the primary spatial partition code. |
| §V-B, p. 11, and Table IV, p. 12 (R0118, NetMoE) | Original physical pp. 7–8, Algorithms 1–2 distinguish the trajectory response from expert routing. The mission metrics in Tables VIII and XI do not specify recovery times. |
| §V-B, p. 11, Fig. 4, p. 8, and Table IV, pp. 12–13 (R0019) | Original physical p. 15 (printed 8199), Fig. 19. PPO reward reconverges after modeled active-set changes. Transfer in progress and time to the first correct resumed inference output are unreported. [S3 continuity rationale](../sn_computer_science/supplement_s3.md#historical-continuity-correction-for-r0019). |
| §VI-B, p. 16 (policy implications) | The discussion proposes documenting recovery under representative workloads and node or link failures for procurement and operational acceptance. The evidence does not establish an outdoor acceptance threshold. |
| §V-C, pp. 11, 14, and Tables V–VI, p. 15 (RQ5) | [RQ5 source map](../../restart_2026_11_26/synthesis/final_46/rq5_claim_sources.csv) and the contrast map above. The current analysis includes 94 entries: 48 matched and 46 descriptive. The source map documents the earlier extraction set. The nine illustrative contrasts are a separate table selection. |
| §§II-C–II-D, III-A and VI-D, pp. 2–4 and 16–17 | See the screening workflow below and [S2 reviewer roles](../sn_computer_science/supplement_s2_adjudication.md#author-statement-on-reviewer-responsibilities). Table VIII (p. 17) summarizes the final decisions for the nine cases flagged in the joint re-review. The [form history](#post-reconciliation-screening-form-comparison) includes the [archived-form agreement](#agreement-between-the-archived-screening-forms). The [joint re-review](#joint-r1r2-re-review-on-1-december-2026) documents a later stage. The two archived source-verification forms record checks for the original 46-study synthesis. See [human verification coverage](#human-verification-coverage) for the independent extraction workflow and its documentation limits. See Section II-C and the [screening workflow](#screening-workflow-provenance) for the preliminary dispositions and checks at each stage. |

### Comparison of two extraction workbooks

A separate comparison workbook, `HK261_Doi_chieu_trich_xuat_R1_R2.xlsx`, identifies its inputs by SHA-256: the populated R1 copy of `HK261_Trich_xuat_doc_lap_R1.xlsx` and the R2 working copy `HK261_Trich_xuat_R2_ban_ra_soat.xlsx`. Both forms record 30 November 2026 as the date of the review work. The local copies were last modified on 2 December 2026 at 13:38:08 for R1, 13:08:43 for R2, and 13:41:43 for the comparison (UTC+07:00). The original submission versions and times remain unverified.

The comparison pairs 1,152 main keys by report ID and field across the 48 included reports: 384 technical classification, 288 RQ5 and 480 D01–D10 keys. It also lists 10 supplementary RQ5 rows from R1 and 12 from R2. The supplementary rows use reviewer-specific identifiers and are reported separately from the paired-key counts. The R2 workbook marks 357 D01–D10 entries as not assessed. Pairing by key shows the fields covered by the comparison. A recorded difference can reflect wording, status or measurement context.

R1's form records that R1 had not seen the other form, the finalized data or the manuscript before extracting. R1’s 3 December 2026 attestation records that R2 used only the original PDFs before completing the extraction form and corrects the contrary note in the comparison workbook. The original workbook remains on file. The comparison documents recorded differences. The reviewers resolved differences by agreement. The [two D04 decisions in S3](../sn_computer_science/supplement_s3.md#joint-review-of-two-baseline-comparability-judgments) document the decisions in that focused appraisal check.

## Data items and preparation for synthesis

Section II-D and the [RQ5 outcome rule](../../restart_2026_11_26/extraction/rq5_uniform/rule.md) specify the outcome and context fields and the first-result rule. The [report coverage](../../restart_2026_11_26/synthesis/final_46/report_coverage.csv) and the [outcome ledger](../../restart_2026_11_26/synthesis/final_46/outcomes.csv) record the ambiguity when the report omits a condition or denominator. For example, the test setting remains unresolved for R0090-Q05 and the printed R0113 outcomes. These entries are held outside the retained counts.

### Other data items

[Restart protocol P08](../../restart_2026_11_26/protocol_restart.md#p08--new-extraction-step11) defines the scope below. The study, system and evaluation descriptors can be traced through the [study-characteristics ledger](../../restart_2026_11_26/synthesis/final_46/study_characteristics.csv) and [S3](../sn_computer_science/supplement_s3.md).

| Group | Variables sought |
| --- | --- |
| Study and report | Identity, publication type and date. |
| Inference and system | UAV count, roles and topology; inference task, model and dataset; partition granularity and assignment; decision variables, objectives, constraints and solution; compute and radio configuration. |
| Evaluation | Mobility, channel and intermittent links; fault and recovery scenarios; simulator, hardware or traces; comparators, workloads and reported variability or sensitivity. |
| Study reporting | Availability of code and data, funding, conflicts and author-reported limitations. |

P08 uses `NOT_REPORTED` when full-text inspection confirms that the report omits a field. The extraction record identifies the pages or sections checked. P08 uses `NOT_YET_ASSESSED` for fields that still need review. The archived ledgers record published values, missing context and unresolved cases. The extraction instructions flag unclear fields as unresolved and record the missing detail. The [primary coding examples](#primary-coding-boundaries) show how the review used evidence for a study-level code while recording uncertainty about the setting of an individual result.

### Synthesis and presentation

For synthesis, the ledger uses original metrics, units and scales and preserves reported uncertainty with its type. The review keeps results with distinct denominators descriptive when their measurement context is sufficient. Results whose essential setting or boundary cannot be resolved remain held. Plots without exact labels are tracked as plot-only. Tables II–IV group studies by their primary technical codes. Tables V–VI report outcome coverage and selected within-study comparisons. Figures 2 and 4 show study counts by primary code, and Figure 5 displays the engineering appraisal. The review used descriptive synthesis because workloads, comparators and measurement boundaries differed. The review did not pool effects or investigate causes of heterogeneity. S4 records the sensitivity analyses that omit planning studies and later inclusions.

## Primary coding boundaries

Section II-E defines the reporting unit for the primary codes used in Tables II–IV and Figs. 2 and 4. These examples explain the existing assignments. Existing primary codes were retained. The group counts incorporate R0113 and R0157.

| Boundary case | Primary code and evidence |
| --- | --- |
| R0075 [36], CIDER | Trace/profile. Original physical pp. 8–9 and Table I use Jetson TX2 compute profiles as simulation inputs with modeled radio links. |
| R0063 [48] | Bench/emulation. Original physical pp. 11–12, §5.1, describe separate inference deployment on workstation and embedded hardware. The scenario and link tests use simulation. |
| R0090 [53], AeroAgriNet | Bench/emulation at study level. Original physical pp. 4–6, §V, describe both prototype and simulation. Fig. 5 labels 91% task completion at 20 UAVs. Its test setting remains unclear. |
| R0137 [55] | Bench/emulation. Original physical pp. 10–11, §V-A and Tables II–IV, report a three-UAV testbed and physical measurements used to parameterize simulation. The communication model uses probabilistic path loss. |
| R0071 [50] | Air–edge or air–edge–cloud. Original physical pp. 2–4 distinguish the airborne RUAV and SUAV roles. The airborne qualifier describes where the tiers run. |
| R0118 [9], NetMoE | Learning-led for expert routing. Original physical pp. 7–8 distinguish the per-step trajectory planner from the PPO router. Pp. 13–14, §VI-E and Table IX, compare routers under the same planner. |
| R0095 [38], PPO-DMCP | Hybrid. Original physical pp. 5–8, §§3.4–4 and Algorithm 1, link the cache heuristic to PPO outputs and feed cache and delay observations back into the decision process. |

## Post hoc scope sensitivity

Section IV-B (physical pp. 4–5 and 7) reports the omission scenarios. The [planning-only sensitivity](../sn_computer_science/supplement_s3.md#unified-coding-and-scope-sensitivity) predates the two added scenarios. Recompute the study denominator and the `request` and `layer` counts from the [primary coding ledger](../sn_computer_science/technical_coding.psv) after removing the listed report IDs. Within `layer`, group by primary evaluation setting. Filter the [94-row analysis dataset](rq5_synthesis_v1_2.csv) by the same IDs. All rows are matched or descriptive. Count numerical contributors as distinct report IDs among those retained rows.

| Scenario | Reports omitted | Dispatch studies / studies | Sequential group (simulation + trace, bench, outdoor) | Studies with numerical entries | Matched | Descriptive | Total entries |
| --- | --- | ---: | --- | ---: | ---: | ---: | ---: |
| Full synthesis | None | 11/48 | 17 (15, 2, 0) | 36 | 48 | 46 | 94 |
| Omit R0145 | R0145 | 10/47 | 17 (15, 2, 0) | 36 | 48 | 46 | 94 |
| Omit R0223 | R0223 | 10/47 | 17 (15, 2, 0) | 35 | 48 | 44 | 92 |
| Omit both planning studies | R0223, R0145 | 9/46 | 17 (15, 2, 0) | 35 | 48 | 44 | 92 |
| Omit both joint inclusions | R0113, R0157 | 9/46 | 17 (15, 2, 0) | 35 | 47 | 45 | 92 |
| Omit all four | R0113, R0157, R0223, R0145 | 7/44 | 17 (15, 2, 0) | 34 | 47 | 43 | 90 |

The unchanged sequential group contains 11 simulation, four trace/profile and two bench/emulation studies. These are descriptive analyses of the existing codes and retained rows. The eligibility register and PRISMA counts remain unchanged.

## Post-reconciliation screening-form comparison

R2 personally read all 136 original PDFs and made all 136 eligibility decisions. R1 and R2 each read and decided independently of the other reviewer before discussion, and R2 did not consult S2 during that screening. R1’s 1 December 2026 account identifies the 30 November workbook submitted at 20:41 (UTC+07:00) as the record of R2’s individual decisions. The archived workbook titles and version history document how the decisions were recorded.

| Record | Version and role |
| --- | --- |
| [Original R1 workbook](../../restart_2026_11_26/synthesis/final_46/human_review_packet/R1/submitted/HK261_phieu_sang_loc_doc_lap_R1_136_filled.xlsx) | Sheet `Sàng lọc toàn văn`, rows 7–142, columns A (HKF ID) and C (disposition). R1 personally reviewed the reports on 26 November 2026, as recorded in R1’s attestation. SHA-256 `621927bba73ecef6a539269cfb3b796fee43cf2a734c406d5d641d8e11be501a`. |
| Initial R2 form received on 28 November | Preserved separately and used by the [historical comparison CSV](../../restart_2026_11_26/synthesis/final_46/human_review_packet/submitted_pair_comparison/r1_r2_comparison.csv). |
| Separate 30 November recheck of the screening records | `HK261_R2_truoc_doi_chieu_2026-11-30.xlsx` records a separate recheck conducted after consultation of the earlier R2 form. See the Acknowledgment for the provenance of this recheck. The subtitle and process note identify the recheck, and the file records 46 include, 88 exclude and two defer labels across 136 reports. The local copy was last modified at 19:31:27 (UTC+07:00). This version documents only the recheck. The first comparison in Section III-A used the R2 workbook in the next row. The file and process note are held outside S1–S4. |
| [30 November R2 workbook used for the first comparison reported in the manuscript](../../restart_2026_11_26/synthesis/final_46/human_review_packet/R2/submitted/HK261_R2_doi_chieu_lan_dau_2026-11-30.xlsx) | Sheet `Sàng lọc R2`, rows 5–140, columns A and C. Column H identifies R2 on all 136 rows. The original internal subtitle still reads “Sau đối chiếu” (“After comparison”). R1’s attestation identifies this workbook as the input to the first comparison, as stated in the corrected filename. SHA-256 `3290d271ce42957f82d4a95d7bf957eff90c375dd9cb7c5de4cf60882bf5e712`. |

### Agreement between the archived screening forms

The original R1 and 30 November R2 workbooks contain the same 136 unique HKF IDs. R1’s 2 December 2026 attestation records that both reviewers saved their forms before seeing each other’s decisions. The subsequent version clarification identifies this R2 workbook as the input to the first comparison reported in Section III-A and explains the misleading original filename. The workbook was renamed without changing its contents. Both workbooks are held in the project. The packaged [paired dispositions CSV](archived_screening_agreement_pairs.csv) transcribes columns A and C from the two sheets named above and contains only `hkf_id`, `r1_disposition` and `r2_disposition`. `AWAITING_CLASSIFICATION` is the deferred category in the cross-tabulation. We joined the forms by that ID and compared the three recorded dispositions. We kept the 16 R1 deferrals as a separate category and compared dispositions without considering exclusion reason codes.

| R1 disposition | R2 include | R2 exclude | R2 defer | R1 total |
| --- | ---: | ---: | ---: | ---: |
| Include | 29 | 4 | 0 | 33 |
| Exclude | 6 | 81 | 0 | 87 |
| Defer | 11 | 5 | 0 | 16 |
| R2 total | 46 | 90 | 0 | 136 |

Section III-A (physical p. 4) reports the following descriptive comparison separately from the 47-report joint re-review. The forms agree on **110/136 reports (80.9%)** and differ on **26/136 reports (19.1%)**. Observed agreement is (29 + 81) / 136. Expected agreement from the marginal counts is (33 × 46 + 87 × 90 + 16 × 0) / 136². Unweighted Cohen’s κ is (observed agreement − expected agreement) / (1 − expected agreement) = **0.6134674246** (0.613 to three decimal places). To reproduce it from the CSV, count the paired labels and their marginals, then substitute those counts in the formulas above. The earlier historical CSV uses the 28 November R2 form and yields 45 agreements. The versions answer different questions.

The 30 November version record lists three cases checked against the earlier S2 register. HKF-005 remained excluded. HKF-016 and HKF-081 changed from defer to exclude between the intermediate and author-confirmed workbooks. The separate recheck workbook and its process note document this intermediate step. R1’s attestation identifies R2 as responsible for all 136 reviewer decisions. The 126 reports without a separate author entry belong to the earlier disposition audit. Whether the reviewers saw preliminary suggestions before deciding could not be reconstructed. S2 and S3 preserve the history of the earlier audit.

The later audit of the confirmed R2 workbook against the earlier S2 register identified six disposition differences and nine primary-exclusion-code differences. The six disposition differences and the nine exclusion-code differences concern 15 distinct reports. At that historical step, R1 resolved these reports using the archived R1 decisions. At that stage, dispositions stayed the same (46 included, 90 excluded, and zero awaiting), and three primary exclusion reasons changed. See the [reason-update register](../sn_computer_science/s2_author_reason_updates.csv).

The original forms and attestations are retained in the project under `restart_2026_11_26/synthesis/final_46/human_review_packet/`. The source notes are `R1/submitted/README.md`, `R2/submitted/R2_fulltext_review_provenance_2026-11-30.md`, and `submitted_pair_comparison/R2_vs_S2_pdf_audit_2026-11-30.md`.

## Joint R1/R2 re-review on 1 December 2026

R1 and R2 discussed 47 reports in the [joint-review record](../../restart_2026_11_26/synthesis/final_46/human_review_packet/submitted_pair_comparison/Phan_quyet_doc_lap_HK261_R1_R2_2026-12-01.md). They agreed on 19 inclusions and 26 exclusions. Two reports required further checks. The 47 comprised six priority decisions, four further eligibility decisions, 16 reports initially deferred on R1’s form, nine prior reason-code checks and 12 further cases with the same screening disposition and a different reason code.

R1 subsequently verified and excluded R0028 (E3) and R0081 (E7). The joint screening record documents the decision to include R0157 and R0113. The final outcome for the 47 reports was 19 included, 28 excluded and zero pending. The [47-row decision ledger](../../restart_2026_11_26/synthesis/final_46/human_review_packet/submitted_pair_comparison/R1_R2_consensus_s2_decisions.csv) links the outcomes to the joint record and the verification for previously unresolved cases. The table compares these nine flagged reports with the prior S2 register. Two dispositions and four primary exclusion codes changed across the 47 reports. The remaining 41 retain their prior disposition and, for exclusions, primary code.

| Report IDs | Prior S2 | Final decision and basis |
| --- | --- | --- |
| R0157, R0113 | E3 | Include. The project-held two-study source-check workbook records coding, outcome evidence and appraisal from both original PDFs. |
| R0028. A. Caruso, C. Grasso, and G. Schembra, “Closing the Loop: Link-Aware Dataset Generation and Edge Learning in UAV-Based Inference Aerial Platforms,” in *Proc. IEEE NetSoft*, 2026, pp. 490–496, [doi: 10.1109/NetSoft70012.2026.11603504](https://doi.org/10.1109/NetSoft70012.2026.11603504). | E3 | E3. The field results confirm detection on one UAV. The evaluation does not establish that multiple nodes jointly process the same inference workload (physical pp. 3–6). |
| R0081. H. Sun, C. Dong, Y. Qu, F. Wu, L. Zhang, and Q. Wu, “Demo: IDEA: Intelligent Divine Eye on Air through Multi-UAV Collaborative Inference,” in *Proc. ACM MobiSys*, 2022, pp. 642–643, [doi: 10.1145/3498361.3538674](https://doi.org/10.1145/3498361.3538674). | E7 | E7. ACM identifies the assessed version as a demo extended abstract (physical pp. 1–2 and the [ACM MobiSys 2022 accepted demos](https://www.sigmobile.org/mobisys/2022/accepted-demos.html)). |
| R0271 | E3 | E3 after source verification. UAVs are targets in the live drone-show evaluation, and the observer processes the LiDAR data (physical pp. 6–7, §5.1 and Fig. 10). |
| R0023 | E3 | E2. The edge testbed evaluates no UAV setup (physical pp. 4–6). |
| R0170 | E3 | E7 for the assessed arXiv v1 (physical p. 1). |
| R0308 | E3 | R1 approved E3 after the indexed MobiSys report was checked. Two UAV targets fly simultaneously in one scenario (physical p. 7, §4.1), and multi-UAV tracking uses central ground processing (p. 12, §4.5, Fig. 24). The evaluation does not establish collaborative inference under E3. [Indexed report](https://doi.org/10.1145/3745756.3809186). |
| R0007 | E4 | E7 for the assessed IEEE MASS demo abstract (physical pp. 1–2). |

**R0113 publication verification (1 December 2026).** The [article page](https://ajaccm.com/journal/index.php/ajaccm/article/view/771), [issue record](https://ajaccm.com/journal/index.php/ajaccm/issue/view/21), and [publisher PDF](https://ajaccm.com/journal/index.php/ajaccm/article/download/771/716) confirm the published version (vol. 6, no. 1, pp. 448–464). The publisher PDF matches the archived source byte for byte. The article page and [publisher OAI record](https://ajaccm.com/journal/index.php/ajaccm/oai?verb=GetRecord&metadataPrefix=oai_dc&identifier=oai:ojs2.ajaccm.com:article/771) display only the DOI prefix `10.64751/`. The [Crossref ISSN inventory](https://api.crossref.org/journals/3069-0102/works?rows=1000) returned no matching article across 310 deposits checked. An exact-title DataCite query returned zero records, and [OpenAlex W7217862547](https://api.openalex.org/works/W7217862547) has a null DOI field. An article DOI could not be verified. The publisher states a journal-level [peer-review policy](https://ajaccm.com/journal/index.php/ajaccm/about/submissions), and the PDF footer reports received, accepted and published dates. No article-level review report or handling record was located in the public sources checked. The eligibility decision remains in S2. All five R0113 outcomes remain outside the retained RQ5 count because measurement conditions could not be established for those results.

After checking the original sources, R1 retained E3 for R0271 and R0308 and changed R0238 from E2 to E3. R0238 models interactions among multiple UAVs, while the graph-based recognition runs in a single computing environment (physical p. 3, Table 1 and p. 5, §6). The [source-verification record](../../restart_2026_11_26/synthesis/final_46/human_review_packet/submitted_pair_comparison/published_source_verification/README.md) documents these three follow-up decisions.

The [active S2 register](../sn_computer_science/supplement_s2_eligibility.csv) and the [PRISMA flow](prisma_flow.pdf) use these decisions: 48 included studies, 88 excluded reports and zero awaiting classification. The original review record is retained as provenance. The outcomes after discussion cannot estimate agreement before discussion.

## Screening workflow provenance

| Round | Roles recorded in the logs | Decision ledger and project log locator |
| --- | --- | --- |
| Title and abstract | Seven batches covered 465 unique records with one preliminary disposition per record. Checks covered record coverage, criteria, and source excerpts before batch acceptance. | [465-record ledger](../../restart_2026_11_26/title_abstract_screening.csv). Project log `restart_2026_11_26/step07_screening_summary.md` indexes the seven batch acceptance records. |
| Full text, initial batches | Preliminary dispositions covered the initial 44 reports. Checks covered report evidence, eligibility criteria, and dispositions before batch acceptance. | Project-held 44-report ledger, listed in the archive’s `PROJECT_ONLY_LINKS.md`. Project log `restart_2026_11_26/fulltext_screening/step09_screening_summary.md`. |
| Full text, supplemental batches | The supplemental ledger contains 91 batch dispositions and one previously verified exclusion (R0070). Checks covered source locators and criterion application. | [92-report ledger](../../restart_2026_11_26/supplemental_screening/screening_decisions.csv). Project log `restart_2026_11_26/supplemental_screening/screening_closeout.md`. |

The ledgers above record intermediate screening. The [S2 final register](../sn_computer_science/supplement_s2_eligibility.csv) records the final decisions for all 136 full texts after the joint re-review and follow-up checks. The register gives a reason and source locator for each report. In the original disposition audit, ten decisions had separate author entries and four changed the initial classification. The other 126 reports had no separate entry in that audit. The earlier reason-code updates and the joint re-review are documented above. R1 subsequently confirmed directly screening the titles and abstracts of the 465 records. The manuscript Acknowledgment identifies the roles in preliminary screening.

## S2 audit derivations

| Original S2 audit result | Input and calculation |
| --- | --- |
| 136 assessed reports | Count unique `report_id` values in the S2 CSV and match the PRISMA retrieved ID set. |
| Historical S2 contained 46 included and 90 excluded | [S2 endorsement](../sn_computer_science/supplement_s2_adjudication.md#screening-and-adjudication-history) and the historical S2 audit. |
| Ten separate final decisions, zero deferrals | The original S2 disposition audit has seven inclusions (R0001, R0082, R0121, R0125, R0145, R0223, R0292) and three exclusions (R0081, R0113, R0132). Case details are in [S2](../sn_computer_science/supplement_s2_adjudication.md). |
| 126 without a separate entry in the original audit | 136 assessed − 10 separately documented final decisions = 126. The approved S2 register supplies a decision, reason and source locator for each of these 126 reports. |
| 4/10 processed and 4/10 final changed | R0081 and R0132 awaiting→exclude, R0113 include→exclude, R0082 awaiting→include. Four changed statuses divided by ten separately documented reports, all of which have a final decision. |
| 0 / 0 reviewer decisions and 0 verified independent pairs in the original audit | Both reviewer-decision columns in the frozen S2 adjudication log are empty. The later forms are outside the original audit and remain descriptive. |
| 48 included, 88 excluded, 0 awaiting after the joint re-review and follow-up | Read the [active PRISMA counts](../../restart_2026_11_26/prisma/prisma_counts.json) and the [47-row decision ledger](../../restart_2026_11_26/synthesis/final_46/human_review_packet/submitted_pair_comparison/R1_R2_consensus_s2_decisions.csv). 48 + 88 + 0 = 136. |

### Historical and current updates to full-text exclusion reasons

The [historical reason-update register](../sn_computer_science/s2_author_reason_updates.csv)
retains the three primary-code updates R1 approved on 30 November 2026. Those decisions left
the dispositions at that stage unchanged. The 1 December re-review superseded the historical
R0308 code. The current exclusion counts are E1 (12), E2 (29), E3 (38), E6 (one), and E7
(eight). The [active S2 register](../sn_computer_science/supplement_s2_eligibility.csv)
records the final primary code and source location for each exclusion.
