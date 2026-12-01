# Thử nghiệm văn phong tiếng Anh HK261

Bản đối chứng là IEEE tiếng Anh tại commit `3b85359dd8cb7edfc2e4a4fc26e592ce36aa5599`. Ngày mở thử nghiệm 01/12/2026.

- Phạm vi nguồn cho phép gồm văn xuôi ở Abstract và §§I–VII trong `sections/en/`. Biên tập trên bản sao. Giữ nguyên số liệu, mẫu số, mức độ kết luận, cách phân loại, trích dẫn và đối chiếu nguồn.
- Khóa toàn bộ S2, gói S1–S4, PRISMA 48/88/0, nội dung mô tả vai trò R1/R2, khai báo AI, bản tiếng Việt, bảng, hình, chú thích và định nghĩa kỹ thuật LaTeX.
- Đầu ra riêng gồm PDF thử nghiệm, patch và báo cáo đối chiếu. Các tệp chính thức chờ tác giả chọn phương án.
- Tiêu chí cố định trước biên tập gồm độ tự nhiên, độ rõ, giữ đúng nghĩa khoa học và phạm vi thay đổi. Một subagent chỉ đọc xem từng thay đổi bằng cùng tiêu chí. Các thay đổi có nguy cơ làm lệch nghĩa phải được khôi phục hoặc đánh dấu rõ trong báo cáo.

## Danh mục đối chiếu

Các dòng dưới đây ghi lại đúng những vị trí được biên tập trong bản thử nghiệm. Các mục PRISMA gần nhất là 2 (Abstract), 10b (quy tắc lấy dữ liệu), 13d (cách tổng hợp), 16a (kết quả chọn nghiên cứu) và 23 (diễn giải/giới hạn). Checklist và dữ liệu không thuộc phạm vi biên tập.

| ID | Vị trí | Giữ ý của câu bắt đầu bằng | Câu dùng thử |
|---|---|---|---|
| H01 | Abstract · `sections/en/abstract.tex` | We synthesized outcomes descriptively because workloads, comparators, and measurement boundaries differed | Because workloads, comparators, and measurement boundaries differed, we synthesized outcomes descriptively. The engineering appraisal covered ten domains. |
| H02 | Abstract · `sections/en/abstract.tex` | Three studies were assigned to the controlled-disconnection evidence category | Three studies fell into the controlled-disconnection evidence category. |
| H03 | §I-A · `sections/en/introduction.tex` | What matters at the application level depends on the workload | For a classification batch, throughput and the share of requests that meet their deadlines help assess performance. For tracking, evaluators also need to check whether successive outputs remain usable across an interruption. |
| H04 | §II-D/E · `sections/en/methodology.tex` | A result was matched when the workload, operating conditions, and outcome denominator were shared | We classified results as matched when they shared the workload, operating conditions, and outcome denominator. We kept results with sufficient context as descriptive if the denominators differed or if no matched comparator was available. |
| H05 | §II-D/E · `sections/en/methodology.tex` | We used a structured narrative synthesis with study counts and explicit denominators | We used a structured narrative synthesis and reported study counts with their denominators. |
| H06 | §III-B · `sections/en/study-selection.tex` | The 2026 column is bounded by the November cutoff and cannot establish a full-calendar-year trend | The 2026 column covers only the period through the November cutoff and cannot establish a trend for the full calendar year. |
| H07 | §III-B · `sections/en/study-selection.tex` | It was absent from the locked exports, and its eligibility assessment was deferred to a future update | The report was absent from the locked exports, and we deferred its eligibility assessment to a future update. |
| H08 | §IV-A · `sections/en/architectures.tex` | If the path uses an additional tier, the transfer to that tier adds a link term | Using an additional tier adds a link term for the transfer to that tier. |
| H09 | §V-C/D · `sections/en/evaluation.tex` | For the remaining study, numerical results were printed, but their evaluation conditions were unresolved | The remaining study reported numerical results whose evaluation conditions could not be established. |
| H10 | §V-C/D · `sections/en/evaluation.tex` | The appraisal suggests concrete reporting checks | To support reproduction, report data versions, splits, seeds, and configuration. |
| H11 | §VI-C/D · `sections/en/discussion.tex` | A controlled test can test whether compression, early exits, or link scheduling affect feature traffic, accuracy, and completion when workloads share a link | Use a controlled test to determine whether compression, early exits, or link scheduling affect feature traffic, accuracy, and completion when workloads share a link. |
| H12 | §VI-C/D · `sections/en/discussion.tex` | We coded the accepted evidence | Studies that combine several designs may fit more than one primary label. The coding ledger records how we assigned the labels counted in the figures using the accepted evidence. |
| H13 | §VII · `sections/en/conclusion.tex` | The nine numerical comparisons apply to the configurations reported, and the engineering appraisal identified gaps in descriptions of settings, comparators, and artifacts | The nine numerical comparisons apply to the reported configurations. The engineering appraisal identified gaps in descriptions of settings, comparators, and artifacts. |
