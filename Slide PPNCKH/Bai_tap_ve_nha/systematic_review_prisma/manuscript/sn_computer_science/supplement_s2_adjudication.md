# S2. Full-text eligibility and resolution of reviewer differences

## Final decisions and author endorsement

The [final eligibility register](supplement_s2_eligibility.csv) covers all
136 assessed full-text reports. It records the decision, basis and source
locator for each report under the
[frozen eligibility protocol](../../restart_2026_11_26/protocol_restart.md#p03--eligibility-all-e1e7-must-be-established-for-include).
The active selection includes 48 reports representing 48 studies, excludes
88 reports, and leaves zero reports awaiting classification. The primary
exclusion counts are E1 (12), E2 (29), E3 (38), E6 (1) and E7 (8).
The single unretrieved report, R0116, remains separate.

The [1 December 2026 review record](../../restart_2026_11_26/synthesis/final_46/human_review_packet/submitted_pair_comparison/Phan_quyet_doc_lap_HK261_R1_R2_2026-12-01.md)
documents the joint re-review of 47 flagged reports by R1 and R2. The
[final decision register for those 47 reports](../../restart_2026_11_26/synthesis/final_46/human_review_packet/submitted_pair_comparison/R1_R2_consensus_s2_decisions.csv)
applies the joint decisions and the author's subsequent report-specific
closures. R0157 and R0113 were brought into the review. R0028 was
closed as E3 because the field results establish detector execution on one
UAV. R0081 was closed as E7 because the assessed version is an ACM demo
extended abstract. Four other exclusions were retained with revised primary
codes: R0007 and R0170 under E7, R0023 under E2, and R0238 under E3.
The author approved E3 for R0308, R0271 and R0238 after a source check
clarified the role of the UAVs in each evaluated setting. Their UAVs are tracked
targets or scenario entities. The inference or recognition workload is
processed centrally. The
[published-source check](../../restart_2026_11_26/synthesis/final_46/human_review_packet/submitted_pair_comparison/published_source_verification/README.md)
identifies the reviewed PDF, pages and sections for each report.

The `original_pdf` and `original_pdf_sha256` columns identify the archived
retrieval files. For R0082, R0302 and R0308, the source and locator fields
identify the proceedings versions used in the re-review, separately from
the archived preprints. The last column dates a documented author decision
where one is used as the immediate source for the active row. The joint
review source date is recorded in the linked review record.

Run `python3 -B build_s2_eligibility.py --check` from this directory to
verify the register. The [PRISMA count ledger](../../restart_2026_11_26/prisma/prisma_counts.json)
can be checked with `python3 -B ../../restart_2026_11_26/prisma/reconcile.py --check`.

## Author statement on reviewer responsibilities

R1 directly screened titles and abstracts. The author reported that at
full text R1 and R2 each read all 136 PDFs and made eligibility decisions
without seeing the other's decisions or discussing the reports before
making their own decisions. R2 did not consult S2 during screening. The
47-report re-review documented here took place after screening. Its counts
describe the joint re-review and subsequent closures.

The [review log](human_adjudication_log.csv) retains the preliminary
AI-assisted decisions and later author adjudication. Gemini and Codex
supported preliminary assessment and evidence checking. The human
screening forms and joint review have separate records. Likewise, the
historical Codex-assisted and Gemini-assisted source-verification sheets
concern extraction and appraisal of the original 46-study synthesis.

## Screening and adjudication history

The [previous author decision log](human_adjudication_log.csv) records
136 report IDs, original archived PDF paths and checksums, and the ten
earlier report-specific author decisions. On 28 November 2026, the author
endorsed that earlier set of 46 inclusions and 90 exclusions. Three later
[reason updates](s2_author_reason_updates.csv) were incorporated into that
set before the 1 December re-review. The
[baseline exclusions ledger](supplement_fulltext_exclusions.csv) retains
its 87 original exclusions. These earlier records are preserved for
traceability. The active 88 exclusions and their reasons are in the final
eligibility register.

## S2 appendix. R1 source-verification record

The [historical Codex-assisted source-verification sheet](../../restart_2026_11_26/synthesis/final_46/human_review_packet/R1/source_verification.csv)
records 887 evidence checks for the original 46-study synthesis.
The [report-to-packet key](../../restart_2026_11_26/synthesis/final_46/human_review_packet/coordinator/key.csv)
links report IDs to these source checks. The active eligibility decisions
are documented above and synthesis and appraisal are described in [S3](supplement_s3.md).

## S2 appendix. R2 source-verification record

The [historical Gemini-assisted source-verification sheet](../../restart_2026_11_26/synthesis/final_46/human_review_packet/R2/source_verification.csv)
records 887 evidence checks for the original 46-study synthesis. Its role
and provenance are described in the
[verification packet](../../restart_2026_11_26/synthesis/final_46/human_review_packet/README.md#xác-nhận-hai-phiếu-đối-chiếu-nguồn).

## Historical priority review

The table preserves the earlier author review. Its R0113 exclusion was superseded by the 1 December 2026 inclusion in the final eligibility register. PDF pages are physical and one-based.

| Report | Source and finding | Author disposition |
| --- | --- | --- |
| R0081, Sun et al., IDEA | Original pp. 1–2, §§1–3 describes model splitting and prototype results. The [MobiSys accepted demos](https://www.sigmobile.org/mobisys/2022/accepted-demos.html) list the report. The [Call for Demos](https://www.sigmobile.org/mobisys/2022/demos.html) specifies a demo extended abstract and selection for audience interest. | **Author confirmed EXCLUDE (E7), 27 November 2026.** The official ACM demo category and its extended-abstract format establish the publication type. |
| R0082, LLHR | [IEEE WCNC DOI](https://doi.org/10.1109/WCNC55385.2023.10118908). In the author-supplied IEEE copy, physical p. 1 gives the DOI and proceedings identity. Physical p. 2 (§II, Fig. 1) and pp. 5–6 (§IV, Figs. 2–5) identify the collaboration and the evaluation. The [version cross-check](../../restart_2026_11_26/synthesis/final_46/r0082_publisher_crosscheck.json) matches the archived arXiv locators against the IEEE copy. | **Author confirmed INCLUDE, 27 November 2026.** It is counted once as the IEEE proceedings paper. The earlier S2 row used the document available at that point. |
| R0132 | Original p. 10, §§8.1–8.2, and pp. 17–20, including Table 12, describe system-level simulation, HIL replay and component metrics. They do not tie a specific evaluated multi-UAV workload to shared neural inference across those UAVs. The [DataCite deposit record](https://api.datacite.org/dois/10.5281/zenodo.20445205) links a separate version DOI ending 20445206 and journal ISSN 3051-3820. This establishes publication metadata, while E7 remains to be confirmed. | **Author confirmed EXCLUDE (E3), 27 November 2026.** Figures 12–13 place Transformer fusion at the edge and show the UAV in a sensing role. Table 12 reports HIL and component benchmarks. These do not establish an evaluated neural workload executed collaboratively within the multi-UAV system. E3 is the sole primary exclusion code. |
| R0223, Wang and Deng | Physical pp. 3–5 and 7, §§3.2 and 4.2, Figs. 3 and 7, Table 2. | **Author confirmed INCLUDE.** The system-level experiment evaluates configurations of server and UAV neural model orchestration. |
| R0113, Hemasri and Reddy | [Original PDF](../../restart_2026_11_26/fulltext_retrieval/pdf/R0113.pdf), physical pp. 7–9 and 12–13 (printed pp. 454–456 and 459–460), including the methodology flow chart and Table 4. | **Author confirmed EXCLUDE (E3), 27 November 2026.** The paper describes inter-UAV embedding exchange and reports an ablation with graph coordination. The cited sections do not establish which inference operation uses a received embedding in the evaluated configuration. E3 is the sole primary exclusion code. |
| R0145, Xiao et al. | Physical pp. 6 and 17–18, §§3.1 and 6.2, Figs. 2 and 7–10. | **Author confirmed INCLUDE.** Whole LLM requests are assigned locally or to cloud according to connectivity. The study evaluates three assignment schemes. |
| R0292, Kim et al. | Physical p. 1 ([ACM DOI](https://doi.org/10.1145/3711875.3737661)), p. 4 (§4.1 and Fig. 3), and p. 5 (§5.2, Table 3 and Fig. 5). [DroNet 2025 Submissions](https://sites.google.com/view/dronet2025/submissions) describes single-blind review. The [official programme](https://sites.google.com/view/dronet2025/program) lists the article in Session 3. | **Author confirmed INCLUDE, 27 November 2026.** The second UAV takes over neural tracking and the paper reports hardware-in-the-loop evaluation. The workshop policy and programme establish the peer-review route and article identity. |
| R0001, Dong et al. | Physical pp. 2–3, §§II.A–B and III.A, Figs. 2–3, and the official ICWS WIP programme and author policy. | **Author confirmed INCLUDE.** Evaluated DNN partitioning and a substantive peer-reviewed WIP report. |
| R0121, Kasianchuk and Lastivka | [Original PDF](../../restart_2026_11_26/fulltext_retrieval/pdf/R0121.pdf), physical pp. 4–5 (printed pp. 147–148), system model and three-phase inference; pp. 5–8 (printed pp. 148–151), Eqs. (5)–(7), Tables 2–4, Fig. 3 and §7. | **Author confirmed INCLUDE, 28 November 2026.** Six modeled neighbors produce intermediate activations that a node aggregates before running the remaining layers. Evaluation is mathematical: single-hop transport of a reference YOLO-family tensor and the probability of reaching the aggregation quorum. The full-cycle latency is formulated without a numerical full-cycle result. No simulation or empirical validation is reported. The provenance of the probability input remains unresolved. |
| R0125, Allahham and Hassanein | [Original PDF](../../restart_2026_11_26/fulltext_retrieval/pdf/R0125.pdf), physical pp. 2–3, §§II.A–D and III.B–D; p. 3, §§IV.A–B, Table I and Fig. 1; p. 4, §IV.F and Table III. | **Author confirmed INCLUDE, 28 November 2026.** Separate processes on one workstation represent UAV workers. The orchestrator assigns frame tiles to YOLO11m workers and merges their detections. Throughput and detection metrics apply to the software prototype. These tests do not validate a physical UAV swarm or wireless link. The two-worker throughput contrast also increases the total allocated threads. |

The [five-record author review report](../../restart_2026_11_26/integrity/borderline_author_review/report.md)
contains the original sources and the evidence used for these decisions.

The historical [46-row evidence map](../../restart_2026_11_26/synthesis/desk_reject_evidence_map.csv)
locates the evaluated assignment and evaluation for every included report.
It is a triage aid for the full author audit.
