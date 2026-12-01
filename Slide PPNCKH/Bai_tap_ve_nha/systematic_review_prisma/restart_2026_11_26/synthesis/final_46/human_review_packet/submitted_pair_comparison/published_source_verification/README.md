# Checks against source PDFs for E2 and E3

The locators below use one-based physical PDF pages. Text was extracted with
Poppler 26.11.0. For R0308, the text, §4.5 and Fig. 24 were also checked in
the rendered publication page. The 1 December 2026 joint minutes remain
the historical record. The [eligibility decision register](../R1_R2_consensus_s2_decisions.csv)
records any later author closure.

## R0308

Meng et al., *Needle in a Haystack: Tracking UAVs from Massive Noise in
Real-World 5G-A Base Station Data*, ACM MobiSys 2026,
[DOI 10.1145/3745756.3809186](https://doi.org/10.1145/3745756.3809186).
The [local published copy](R0308_mobisys_2026.pdf) came from the
[author-hosted publication](https://hechenming.github.io/assets/pdf/BSense.pdf).
Its first page identifies the DOI and a CC BY 4.0 license. SHA-256
`88558ca267bdfff4baa99344e84516589b1f6113cbe711f9572d5bc9e2997dad`.

- Physical p. 3, §3 and Fig. 4 depict the point, object and trajectory
  processing pipeline.
- Physical p. 7, §4.1 reports one evaluation case in which two UAVs fly
  simultaneously.
- Physical p. 12, §4.5 and Fig. 24 show the tracking results for those
  two UAVs. They are sensed targets. The sensing-infrastructure pipeline
  performs trajectory inference.

The author closed the published report as E3 on 1 December 2026
after this check. The
[retrieval archive PDF](../../../../../fulltext_retrieval/pdf/R0308.pdf)
is the separate arXiv v1 copy, SHA-256
`bac26eae80af07587aff0fd01d2a15efdd415c7b76945ce9c9802e08110b90f6`.

## R0271

Abir et al., *Detection and Tracking of Drone Swarms using LiDAR*, ACM
MobiSys 2025, [DOI 10.1145/3711875.3729156](https://doi.org/10.1145/3711875.3729156).
The [archived PDF](../../../../../fulltext_retrieval/pdf/R0271.pdf) has SHA-256
`fd99cbcb9214ed3ddd790c91d44216a074b1681a8508af2acc9d39d20b6ee08c`.

Physical pp. 6–7, §5.1 and Fig. 10 describe observations at two live drone
shows with 150 and 500 UAVs, and say the LiDAR data are processed on a
Linux-based compute node with an NVIDIA A100 GPU and CPU cores. This
directly establishes that multiple UAVs are present in the evaluation.
The UAVs are sensed targets, and inference is performed at the observer.
The author confirmed E3 on 1 December 2026. That code reflects the
absence of collaborative neural inference across the UAVs.

## R0238

Wang, Wu and Liu, *A Method for Dynamic Knowledge Graph and Two-Stage
Subgraph Matching for Pattern Recognition and Risk Assessment in
Situation Awareness*, ACM MLNN 2026,
[DOI 10.1145/3821725.3821803](https://doi.org/10.1145/3821725.3821803).
The [archived PDF](../../../../../fulltext_retrieval/pdf/R0238.pdf) has SHA-256
`d49e6382bfa1a1b8f40da587c2ecf70cb6df3fcf791cc1b0fe6b47502afce8cc`.

Physical p. 3, Table 1 lists a multi-UAV approach pattern with multiple UAV
entities and a coordination relation. Physical p. 5, §§6.1–6.3 reports
evaluation on 700 simulated scenarios and names the multi-UAV approach
among the generated patterns. The recognition and risk-assessment pipeline
runs in one computing environment. The multiple UAVs are scenario entities.
The author confirmed E3 on 1 December 2026. That code reflects the
absence of collaborative neural inference across the UAVs in the
evaluated synthetic multi-UAV case.
