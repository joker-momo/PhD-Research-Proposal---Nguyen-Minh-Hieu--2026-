# S4. Evidence and reproduction record for the IEEE manuscript

Unless specified otherwise, page references are one-based physical pages of the [English IEEE journal PDF](main.pdf). LaTeX labels and links refer to the IEEE sources. Shared input ledgers retain their original report IDs and PDF locators. Figure labels and tables use the same Times Roman family as the IEEE body text.

| Evidence | Source |
| --- | --- |
| Search and eligibility | [S1](../sn_computer_science/supplement_search_strategies.md), [S2](../sn_computer_science/supplement_s2_adjudication.md), [IEEE PRISMA checklist](prisma_2020_checklist.md) and [reconciled counts](../../restart_2026_11_26/prisma/prisma_counts.json). |
| Per-study source locators | [48-study table row map](../sn_computer_science/s4_study_row_sources.csv), [report identity and checksums](../../restart_2026_11_26/synthesis/final_46/synthesis_input_index.csv) and [study characteristics](../../restart_2026_11_26/synthesis/final_46/study_characteristics.csv). |
| Appraisal and numerical synthesis | [S3](../sn_computer_science/supplement_s3.md), [appraisal rationale](../../restart_2026_11_26/synthesis/final_46/appraisal_rationale.csv), [outcomes](../../restart_2026_11_26/synthesis/final_46/outcomes.csv) and [claim source matrix](../../restart_2026_11_26/synthesis/final_46/claim_source_matrix.csv). |
| Rebuild both IEEE PDFs | [Build instructions](README.md). |

The archive rebuilds both IEEE PDFs from the supplied LaTeX and provides the analysis ledgers for tracing results. The upstream Python commands in `build_technical_survey.py` and `build_editorial_evidence.py` require the full repository checkout and their historical Springer paths and inputs.

Publisher PDFs are identified by report ID and physical locator. Access to the original reports is subject to their distribution terms. Readers may request project-held materials from the corresponding author, subject to applicable access restrictions. The package includes the CC BY 4.0 ACM MobiSys version of R0308 for the [eligibility check documented below](#joint-r1r2-re-review-on-1-december-2026).

## Reference metadata and formatting

The [English bibliography](references_ieee.bib) retains all 57 citations in their original order. The [metadata audit](reference_metadata_audit.csv) links 56 DOI records to their publishers’ deposits and links R0113 [31] to the journal article page. The archived publisher PDF confirms the issue and pages for R0113. Its article DOI remains unverified.

Six IEEE entries use the early-access year and DOI. Their archived accepted manuscripts and publisher deposits did not establish final issue pagination or the day of publication. The audit distinguishes those records from R0145 [56], which ACM lists as an accepted manuscript available online. The Vietnamese reading copy uses its archived bibliography to preserve reproducibility.

## Protocol changes and follow-up

| Stage | Change or follow-up and reason | Effect |
| --- | --- | --- |
| Restart protocol, after the initial searches and before fresh screening | Clarified report type to require a peer-reviewed full report with substantive methods and evaluated results. See [S1 changes before screening](../sn_computer_science/supplement_search_strategies.md#restart-changes-before-screening) and [restart protocol](../../restart_2026_11_26/protocol_restart.md). | The clarified eligibility rule governed the restart. |
| Query audit before dataset lock | Revised the complementary OpenAlex query to preserve the intended terms, wildcards, Boolean structure, and filters. See [S1](../sn_computer_science/supplement_search_strategies.md#restart-changes-before-screening). | The revised export replaced the earlier snapshot. |
| Editorial reread | Fixed the [post-protocol RQ5 rule](../../restart_2026_11_26/extraction/rq5_uniform/rule.md) before retaining outcomes under it. The rule selects the first eligible numerical result per report and domain, with explicit measurement conditions. | Originally applied to 46 reports, then used for the two later inclusions. It changes which results count toward RQ5 and leaves review eligibility separate. |
| 1 December 2026 | R1 and R2 held a [targeted joint re-review](#joint-r1r2-re-review-on-1-december-2026) to resolve flagged decisions and reason codes. R1 verified and excluded R0028 (E3) and R0081 (E7) after discussion. The joint screening record documents the decision to include R0157 and R0113. | Two reports moved from excluded to included. Final S2 and the PRISMA flow record 48 included, 88 excluded, and zero awaiting classification. |
| Targeted backward reference check | Checked the DistInference reference cited in R0068. The original check date is unrecorded. | The report was absent from the locked exports. The [2 December published-version check](#follow-up-source-check-on-2-december-2026) found it eligible and confirmed a separate E3 exclusion for the IEEE version of R0170. The locked set is unchanged. |

## Abstract evidence

The abstract on p. 1 uses 465 deduplicated title-and-abstract records from [the reconciled PRISMA counts](../../restart_2026_11_26/prisma/prisma_counts.json). The abstract states that two reviewers independently assessed all 136 original full texts before discussion. Section II-C records the lead reviewer’s account. The [archived-form comparison](#agreement-between-the-archived-screening-forms) explains why the archive cannot verify that both screening forms were locked before comparison. Table VII and the [appraisal rationale](../../restart_2026_11_26/synthesis/final_46/appraisal_rationale.csv) give 44/48 Partial ratings for configuration reproducibility (D03), 45/48 Partial for network and mobility realism (D07), and 41/48 Not reported for artifact availability (D09). Section VI-B and Eq. 3 define the proposed recovery interval from disruption onset to the first correct output at the declared observation point.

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
| Table VIII `tab:adjudication_audit` (PDF p. 16) | The [IEEE table](adjudication_audit_table.tex) records the final decisions for nine cases flagged in the joint re-review. Three code changes appear in the table. The fourth was R0238 (E2 to E3), traced in the S4 decision record. The table marks R0028 and R0081 as verified after discussion and cites the two additions, R0157 and R0113. The [joint re-review and final decisions](#joint-r1r2-re-review-on-1-december-2026) trace each resolution. The report locators refer to the original evidence. For E2AR (R0157, reference [57]), the [publisher-deposited Crossref record](https://api.crossref.org/works/10.1145/3769102.3774247) gives proceedings pages 1–7. |
| Eq. 1 `eq:objective` (PDF p. 7) | [LaTeX](sections/en/architectures.tex#L48). This review's synthesized objective defines a feasible decision tuple and weights latency, energy, quality and recovery cost across scenarios. The quality measure is task-specific. Its negative sign suits minimization. The expectation averages costs over scenarios. A deadline probability bound is a separate constraint. Weights carry unit conversions and recovery cost must have a distinct boundary from end-to-end delay unless deliberate weighting is explained. See R0001/R0006/R0058/R0080 and RQ2 for examples of subproblems. The review did not fit weights or compute a pooled objective. |
| Eq. 2 `eq:link` (PDF p. 7) | [LaTeX](sections/en/architectures.tex#L57). The serialization duration in seconds follows from payload size in bits divided by effective rate in bits per second. Queueing and protocol time are additive for the stated non-overlapping accounting boundary. R0121 and R0092 provide context for link accounting, with exact assumptions in their extraction. This equation is a schematic decomposition. |
| Eq. 3 `eq:recovery` (PDF p. 14) | [LaTeX](sections/en/discussion.tex#L15). Use elapsed wall time from event onset to the first correct output at the declared observation point. Compute it separately for requests pending at onset and post-onset arrivals. Apply the declared arrival window, observation cutoff, and quality criterion. Count runs without a correct output by the cutoff as failed recoveries and use runs with eligible requests as the denominator for each cohort. Phase timing and false failovers are diagnostic records. R0038/R0062/R0014 are motivating examples. This is a proposed measurement definition. No recovery values were computed with it. |

### Vietnamese edition

The [Vietnamese PDF](main_vi.pdf) and [XeLaTeX source](main_vi.tex) are the author’s reading copy from the English revision at `19c52cb`, with the updated abstract, Figure 3 caption, continuity coding in Section II-E, lead-ins to Equations 1–2, and the revised extraction and acknowledgment text translated from earlier approved English revisions. They share the citation numbering, study IDs, quantitative cells, and figure, table, and equation numbering. Figure captions, plot labels, and table text are translated. The PRISMA counts and exclusion categories are shared with the reconciled flow. The [Vietnamese figure source](vi/prisma_flow.tex) reproduces the flow in translation. The five figures occur on physical pages 5, 6, 6, 8, and 16. Tables I–VIII occur on pages 2, 5, 9–10, 12–13, 15, 15, 16, and 16, respectively. Equations 1–3 occur on pages 7, 7, and 14. The Vietnamese Acknowledgment is on page 17. The Vietnamese reading copy predates the addition of Nguyen Hoang Dung to the English byline. The PRISMA checklist links to the English edition.

### R1-approved corrections to Tables III–IV

R1 submitted a source-check workbook dated 30 November 2026 with 9 Table VI contrasts, 97 RQ5 results, 46 Table III study rows and 92 Table IV coding rows completed. In the subsequent HK261 chat, R1 approved the 16 corrections below. The row numbers are worksheet rows in the archived workbook under `restart_2026_11_26/synthesis/final_46/human_source_audit/submitted/`. This correction record supplements the baseline extraction. The table lists physical PDF pages. The 1 December attestation below documents the scope of direct review separately.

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

The full English-language IEEE IWCMC 2021 proceedings paper on DistInference [25] (printed pp. 1954–1959, DOI [10.1109/IWCMC51323.2021.9498967](https://doi.org/10.1109/IWCMC51323.2021.9498967)) met E1–E7 in the supplementary assessment. Section III-A and Fig. 2 (printed pp. 1955–1956) describe collaborative CNN inference across UAVs. Section III-C and Algorithm 1 (pp. 1957–1958) specify how DistInference assigns CNN layers to UAVs. Section IV (pp. 1958–1959, Figs. 3–6) reports multi-UAV simulation, including latency and shared data. The [publication record](https://researchportal.hkust.edu.hk/en/publications/efficient-real-time-image-recognition-using-collaborative-swarm-o/) identifies it as peer reviewed. The study remains outside the locked synthesis. The original backward-check date is unrecorded.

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

## Human verification coverage

The lead reviewer confirmed on 2 December 2026 that R1 and Nguyen Hoang Dung (R2) independently extracted data from the study reports. The extent of duplicate extraction per report, how extraction differences were resolved, and whether primary investigators were contacted remain undocumented. The author also confirmed that the review received no funding or institutional support.

The two project-held source-verification CSVs associated with R1 and R2 use the same 887 keys across the original 46 studies. The source packet groups them into 276 technical field groups, 105 numerical items (retained, held, or linked), 46 coverage judgments, and 460 engineering appraisal judgments. Each key combines the packet ID, check type, and check key. These CSVs record a source-check workflow separate from the independently performed extraction. The [packet record for 27 November 2026](../../restart_2026_11_26/synthesis/final_46/human_review_packet/README.md#xác-nhận-hai-phiếu-đối-chiếu-nguồn) records the lead reviewer's endorsement of the assessments used for the R1 entries and the lead reviewer's confirmation of R2's endorsement of the assessments used for the R2 entries. The manuscript Acknowledgment identifies how the assessments were produced. The two original CSVs are held in the project, with their paths listed in the archive’s `PROJECT_ONLY_LINKS.md`. They document source verification for that synthesis. The [12 priority decisions](../../restart_2026_11_26/integrity/source_review_887/r1_r2_reconciliation/author_decisions.csv) summarized in S3 record the lead reviewer's rulings after checking the original PDFs.

On 1 December 2026 (Asia/Ho_Chi_Minh), in the HK261 chat, R1 answered “1. đúng” and “2. đúng” to the two questions on direct PDF verification. R1 confirmed personally opening the original PDFs and checking all 244 rows in the four source-check workbook tabs. R1 also confirmed that the human reviewers directly checked all 460 engineering appraisal judgments against the original PDFs. The completed D01–D10 workbook records the appraisal verifier and review date per judgment. The 1 December attestation followed the 30 November checks.

| Evidence group | Documented direct-check coverage |
| --- | --- |
| RQ5 and Table VI | The archived R1 workbook records 97 RQ5 results and 9 contrasts, with an R1 verdict, date (30 November 2026), PDF locator, and evidence per row. |
| Tables III–IV | The same workbook records 46 Table III study rows and 92 Table IV coding items with the same provenance fields. See the approved corrections and source locators above. |
| Engineering appraisal | The [rationale ledger](../../restart_2026_11_26/synthesis/final_46/appraisal_rationale.csv) records judgments and locators for 480 study-domain pairs. The [12 priority decisions in S3](../sn_computer_science/supplement_s3.md#twelve-priority-decisions) include three appraisal items. The [completed D01–D10 workbook](../../restart_2026_11_26/synthesis/final_46/human_source_audit/HK261_Phieu_kiem_tra_D01-D10_460.xlsx) records R1 and 30 November 2026 for all 460 rows, alongside the archived judgment, original PDF identifier and physical locator. It covers 46 studies and ten domains per study. |

The [joint D04 decision in S3](../sn_computer_science/supplement_s3.md#joint-review-of-two-baseline-comparability-judgments) records the two ratings that R1 and R2 changed to Partial on 2 December 2026. The verification index links the current decisions while preserving the older workbook entries. Table VII and Fig. 5 use 4 Yes and 44 Partial ratings out of 48. This focused appraisal decision leaves the RQ5 outcome set unchanged.

For the two later inclusions, the project-held two-study source-check workbook records core coding, outcome evidence, and the 20 additional D01–D10 judgments. On 2 December 2026, Nguyen Minh Hieu (R1) confirmed personally checking all 34 entries against the two original PDFs on 30 November 2026. Of the 34 entries, 18 cover R0157 and 16 cover R0113. They include 20 appraisal judgments, 12 coding items and two retained R0157 numerical results. The original instructions tab (`Hướng dẫn!A14`) dates the separate original-PDF cross-check described in the Acknowledgment to 1 December 2026. It names R1 and R2 as assigned reviewers and records no sign-off. Section II-D reports R1’s direct verification. The joint screening record documents the eligibility decisions separately, and R1 confirmed the final eligibility set. The workbook’s R0113 worksheet preserves printed values and flags the uncertainty about which results use simulation or hardware-in-the-loop evaluation. Its R0157 worksheet distinguishes component measurements from the integrated two-UAV demonstration. The engineering appraisal contains 480 judgments across 48 reports. The completed D01–D10 workbook documents human verification for the original 460 judgments.

The archived source-check workbook is at `restart_2026_11_26/synthesis/final_46/human_source_audit/submitted/HK261_Phieu_doi_chieu_ket_qua(R1).xlsx`. It is retained in the project. The [item-level verification index](human_source_verification_index.csv) maps the current synthesis to workbook tabs and rows. It records the original PDF locator and workbook verdict. For the 34 entries from the two-study workbook, the index records R1 and the verification date of 30 November 2026 based on R1's separate attestation (HK261-R1-34). Quantitative rows also give the recorded unit or measurement conditions. Workbook paths are relative to this supplement. The archive contains the 460-row appraisal workbook. The two-study original stays in the project and its path is in the archive’s `PROJECT_ONLY_LINKS.md`. A recorded verdict belongs to the workbook check and can differ from the current manuscript wording.

The index covers 98 retained RQ5 entries, 9 Table VI contrasts, architecture and evaluation coding for all 48 studies, and 480 D01–D10 judgments. The 98 entries link to 96 rows from the original RQ5 workbook and two R0157 rows from the two-study workbook. R0090-Q05 and the five R0113 results remain outside the retained set. For Tables III–IV, the original workbook supplies 46 study rows and 92 field checks. The two-study workbook supplies four architecture entries and two evaluation entries for each added study.

Table III now follows the two-study workbook for R0157. The original PDF describes ResNet collision and steering outputs on physical pp. 3–5 (§2.2, Fig. 4 and §4.2) and identifies server-side YOLOv5 person detection on physical p. 6 (§4.2, Figs. 7–8). The evaluation describes distinct scenarios and a two-UAV demonstration with complementary roles. The coding and eligibility decisions remain unchanged. R0157 reports methods, device benchmarks and a two-UAV indoor demonstration in the full proceedings paper (physical pp. 3–6, §§2.2–4.2). The difference from an excluded demo extended abstract is the substantive methods and evaluated results in the assessed version.

| Evidence group | Current index for follow-up |
| --- | --- |
| 97 originally retained RQ5 outcomes and nine illustrative contrasts | Start with `human_source_audit/rq5_97_source_checks.csv` and `human_source_audit/table_vi_9_contrasts.csv`. Cross-reference the completed R1 workbook to identify direct checks. Record report, outcome or contrast ID, verifier, date, PDF page and locator, values, units, conditions, and verdict. |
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
| §V-C, pp. 11, 14, and Tables V–VI, p. 15 (RQ5) | [RQ5 source map](../../restart_2026_11_26/synthesis/final_46/rq5_claim_sources.csv) and the contrast map above. The 98 retained entries include 52 matched entries and 46 descriptive entries. The nine illustrative contrasts are a separate table selection. |
| §§II-C–II-D, III-A and VI-D, pp. 2–4 and 16 | See the screening workflow below and [S2 reviewer roles](../sn_computer_science/supplement_s2_adjudication.md#author-statement-on-reviewer-responsibilities). Table VIII summarizes the final decisions for the nine cases flagged in the joint re-review. The [form history](#post-reconciliation-screening-form-comparison) includes the [archived-form agreement](#agreement-between-the-archived-screening-forms). The [joint re-review](#joint-r1r2-re-review-on-1-december-2026) documents a later stage. The two archived source-verification forms record checks for the original 46-study synthesis. See [human verification coverage](#human-verification-coverage) for the independent extraction workflow and its documentation limits. See the manuscript Acknowledgment for the roles in preliminary screening and source verification. |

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

Section IV-B (physical pp. 5 and 7) reports the omission scenarios. The [planning-only sensitivity](../sn_computer_science/supplement_s3.md#unified-coding-and-scope-sensitivity) predates the two added scenarios. Recompute the study denominator and the `request` and `layer` counts from the [primary coding ledger](../sn_computer_science/technical_coding.psv) after removing the listed report IDs. Within `layer`, group by primary evaluation setting. Filter the [outcome ledger](../../restart_2026_11_26/synthesis/final_46/outcomes.csv) by the same IDs, retaining only `matched` and `descriptive` rows. Count numerical contributors as distinct report IDs among those retained rows.

| Scenario | Reports omitted | Dispatch studies / studies | Sequential group (simulation + trace, bench, outdoor) | Studies with numerical entries | Matched | Descriptive | Total entries |
| --- | --- | ---: | --- | ---: | ---: | ---: | ---: |
| Full synthesis | None | 11/48 | 17 (15, 2, 0) | 36 | 52 | 46 | 98 |
| Omit both planning studies | R0223, R0145 | 9/46 | 17 (15, 2, 0) | 35 | 52 | 44 | 96 |
| Omit both joint inclusions | R0113, R0157 | 9/46 | 17 (15, 2, 0) | 35 | 51 | 45 | 96 |
| Omit all four | R0113, R0157, R0223, R0145 | 7/44 | 17 (15, 2, 0) | 34 | 51 | 43 | 94 |

The unchanged sequential group contains 11 simulation, four trace/profile and two bench/emulation studies. These are descriptive analyses of the existing codes and retained rows. The eligibility register and PRISMA counts remain unchanged.

## Post-reconciliation screening-form comparison

The lead reviewer confirmed that R2, a colleague, personally read all 136 original PDFs and made all 136 eligibility decisions. R1 and R2 each read and decided independently of the other reviewer before discussion, and R2 did not consult S2 during that screening. On 1 December 2026, the lead reviewer identified the 30 November workbook submitted at 20:41 (UTC+07:00) as the record of R2’s individual decisions. This is the lead reviewer’s account of who made the decisions. The archived workbook titles and version history document how the decisions were recorded.

| Record | Version and role |
| --- | --- |
| [Original R1 workbook](../../restart_2026_11_26/synthesis/final_46/human_review_packet/R1/submitted/HK261_phieu_sang_loc_doc_lap_R1_136_filled.xlsx) | Sheet `Sàng lọc toàn văn`, rows 7–142, columns A (HKF ID) and C (disposition). R1 confirmed personally reviewing the reports on 26 November 2026. SHA-256 `621927bba73ecef6a539269cfb3b796fee43cf2a734c406d5d641d8e11be501a`. |
| Initial R2 form received on 28 November | Preserved separately and used by the [historical comparison CSV](../../restart_2026_11_26/synthesis/final_46/human_review_packet/submitted_pair_comparison/r1_r2_comparison.csv). |
| [Author-confirmed 30 November R2 workbook](../../restart_2026_11_26/synthesis/final_46/human_review_packet/R2/submitted/HK261_R2_sau_doi_chieu_2026-11-30.xlsx) | Sheet `Sàng lọc R2`, rows 5–140, columns A and C. Column H identifies R2 on all 136 rows. The workbook subtitle reads “Sau đối chiếu” (“After comparison”). SHA-256 `3290d271ce42957f82d4a95d7bf957eff90c375dd9cb7c5de4cf60882bf5e712`. |

### Agreement between the archived screening forms

This comparison describes the two archived forms. The selected R2 workbook bears a post-comparison subtitle, and the archive does not establish a matched pair of forms locked before comparison. The original R1 and author-confirmed 30 November R2 workbooks contain the same 136 unique HKF IDs. Both workbooks are held in the project. The packaged [paired dispositions CSV](archived_screening_agreement_pairs.csv) transcribes columns A and C from the two sheets named above and contains only `hkf_id`, `r1_disposition` and `r2_disposition`. `AWAITING_CLASSIFICATION` is the deferred category in the cross-tabulation. We joined the forms by that ID and compared the three recorded dispositions. We kept the 16 R1 deferrals as a separate category and compared dispositions without considering exclusion reason codes.

| R1 disposition | R2 include | R2 exclude | R2 defer | R1 total |
| --- | ---: | ---: | ---: | ---: |
| Include | 29 | 4 | 0 | 33 |
| Exclude | 6 | 81 | 0 | 87 |
| Defer | 11 | 5 | 0 | 16 |
| R2 total | 46 | 90 | 0 | 136 |

Section III-A (physical p. 4) reports the following descriptive comparison separately from the 47-report joint re-review. The forms agree on **110/136 reports (80.9%)** and differ on **26/136 reports (19.1%)**. Observed agreement is (29 + 81) / 136. Expected agreement from the marginal counts is (33 × 46 + 87 × 90 + 16 × 0) / 136². Unweighted Cohen’s κ is (observed agreement − expected agreement) / (1 − expected agreement) = **0.6134674246** (0.613 to three decimal places). To reproduce it from the CSV, count the paired labels and their marginals, then substitute those counts in the formulas above. The earlier historical CSV uses the 28 November R2 form and yields 45 agreements. The versions answer different questions.

The 30 November version record lists three cases checked against the earlier S2 register. HKF-005 remained excluded. HKF-016 and HKF-081 changed from defer to exclude between the intermediate and author-confirmed workbooks. The intermediate sheet and its process note document an intermediate recheck of the R2 workbook. The lead reviewer confirmed that R2 was responsible for all 136 reviewer decisions. The 126 reports without a separate author entry belong to the earlier disposition audit. Whether the reviewers saw preliminary suggestions before deciding could not be reconstructed. S2 and S3 preserve the history of the earlier audit.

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

After original-source checks, R1 confirmed E3 for R0271 and R0308 and changed R0238 from E2 to E3. R0238 models interactions among multiple UAVs, while the graph-based recognition runs in a single computing environment (physical p. 3, Table 1 and p. 5, §6). The [source-verification record](../../restart_2026_11_26/synthesis/final_46/human_review_packet/submitted_pair_comparison/published_source_verification/README.md) documents these three follow-up decisions.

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
