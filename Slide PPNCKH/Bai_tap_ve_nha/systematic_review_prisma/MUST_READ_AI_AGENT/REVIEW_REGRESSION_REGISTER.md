# HK261 — Sổ nhận xét và kiểm tra lỗi tái diễn

Sổ duy nhất để tra các nhận xét về bản thảo, bộ dữ liệu và gói nộp HK261. Mốc khởi tạo là bản IEEE Anh–Việt ở `b90dda6` ngày 01/12/2026. Tên `main_*.pdf` do người góp ý dùng chỉ nhận diện bản họ xem. Git xác định bản thực sự được kiểm tra. Các đề xuất trong tài liệu lưu là ý kiến để đối chiếu. Quyết định nghiên cứu căn cứ vào protocol, tài liệu gốc và xác nhận được ghi nhận của tác giả.

## Chỉ mục

- [Dòng thời gian có căn cứ](REVIEW_CASE_HISTORY.md#dòng-thời-gian-có-căn-cứ)
- [Hồ sơ theo mã](REVIEW_CASE_HISTORY.md#hồ-sơ-theo-mã)
- [Nguồn góp ý F01–F23](#nguồn-nhận-xét)
- [Từng ý trong nhận xét F21, bản main_13](REVIEW_CASE_HISTORY.md#chỉ-mục-f21)
- [Đối chiếu sau sửa F21](REVIEW_CASE_HISTORY.md#đối-chiếu-sau-sửa-f21)
- [Đối chiếu sau sửa F22, bản main_15](REVIEW_CASE_HISTORY.md#đối-chiếu-sau-sửa-f22)
- [Đối chiếu sau sửa F23](REVIEW_CASE_HISTORY.md#đối-chiếu-sau-sửa-f23)
- [Mẫu ghi phạm vi sửa và kiểm tra độc lập](REVIEW_CASE_HISTORY.md#phạm-vi-sửa-và-kiểm-tra-độc-lập)
- [Nhật ký chạy kiểm](#nhật-ký-chạy-kiểm)

Bấm mã ở cột đầu để mở phần phản biện, cách xử lý, kết quả và điều kiện đóng.

## Cách dùng mỗi lần sửa

1. Trước khi sửa, chọn các mã bị ảnh hưởng theo nội dung, đầu vào và đầu ra. Đọc các nhận xét nguồn, ghi mốc Git và mục PRISMA bị ảnh hưởng. Nếu góp ý lặp lại, dùng lại mã cũ và thêm nguồn. Nếu có vấn đề mới cần phép kiểm khác, cấp mã mới.
2. Ghi đánh giá từng ý, mức đồng ý và lý do, hướng xử lý, tiêu chí đạt và căn cứ trong [hồ sơ theo mã](REVIEW_CASE_HISTORY.md#hồ-sơ-theo-mã). Tách ý có kết luận khác nhau thành mã con.
3. Với việc sửa paper, trước khi sửa lưu phạm vi đã giao theo từng vị trí. Sau khi sửa, ghi kết quả của subagent độc lập theo [quy tắc khóa phạm vi](03_WORKFLOW_AND_GATES.md#manuscript-edit-scope-and-independent-check). Chỉ tiếp tục khi kiểm đủ yêu cầu và phạm vi đều PASS. Chạy lại phép kiểm cho các mã bị ảnh hưởng. Với bản dự định nộp, rà toàn bộ mục đang mở và chạy toàn bộ phép kiểm áp dụng, kể cả các mục đã đóng. Đối chiếu hai PDF đã biên dịch, checklist và bản S1–S4 đóng gói thực tế khi các sản phẩm đó bị ảnh hưởng. Chạy [cổng phát hành PRISMA 2020](PRISMA_2020_RULE.md#prisma-2020-release-gate).
4. Ghi việc đã làm và kết luận bao phủ trong hồ sơ theo mã. Ghi lần kiểm bên dưới với mã, commit hoặc SHA-256 của bản kiểm, ngày, người kiểm, kết quả và bằng chứng. Ghi trang PDF vật lý, tệp và khóa dòng khi phù hợp. Khi thất bại, mở lại đúng mã cũ. Chỉ ghi **Đã xử lý** cho toàn bộ mã khi đã đối chiếu đủ mọi ý ban đầu. Ghi rõ ý nào còn mở hoặc đã được giải trình. Giữ lịch sử các lần kiểm.
5. Dùng trạng thái **Mở** khi đã xác minh lỗi, **Cần kiểm** khi còn phải đối chiếu, **Đã xử lý** khi có bằng chứng, **Giới hạn đã nêu** khi phạm vi hoặc dữ liệu hiện tại chưa cho phép kết luận mạnh hơn, và **Chờ tác giả** cho thông tin hoặc quyết định cần xác nhận. Mỗi lần kiểm ghi PASS, FAIL hoặc N/A kèm lý do. N/A cần lý do theo đúng phạm vi bản sửa.

## Phương pháp, dữ liệu và tính nhất quán

| Mã | Nhận xét hoặc lỗi cần theo dõi | Trạng thái, mốc và nguồn | Phép kiểm chống tái diễn |
|---|---|---|---|
| [HK-P01](REVIEW_CASE_HISTORY.md#hk-p01) | Lệch lý do loại E4/E6 giữa Hình 1 và §III-A. | **Đã xử lý**. [Kiểm F21.01](REVIEW_CASE_HISTORY.md#đối-chiếu-sau-sửa-f21) xác nhận hai hình tr. 5 hiển thị E6 = 1 và khớp §III-A, S2 và gói. | PRISMA 16a–b. So từng **cặp mã–nhãn–số lượng** với [S2](../manuscript/sn_computer_science/supplement_s2_eligibility.csv) và [PRISMA](../restart_2026_11_26/prisma/prisma_counts.json) từ Hình 1 đã render, §III-A và gói nộp. Mốc này E1=12, E2=29, E3=38, E6=1, E7=8; E4=0. |
| [HK-P02](REVIEW_CASE_HISTORY.md#hk-p02) | Các mốc 25/44, 46/90/0 và 48/88/0 từng cùng xuất hiện; kết quả đồng thuận từng nằm song song với S2. | **Đã xử lý** ở `34290ac` cho bản IEEE hiện hành. F01–F07, F20–F21. Các số cũ vẫn có chức năng lịch sử trong S4. | PRISMA 16a–b, 17. Tách bản ghi, báo cáo và nghiên cứu; kiểm 693 − 228 = 465, 465 − 328 = 137, 137 − 1 = 136, 48 + 88 + 0 = 136; 48 báo cáo đưa vào tương ứng 48 nghiên cứu riêng ở mốc này. Mọi số lịch sử phải có nhãn. |
| [HK-P03](REVIEW_CASE_HISTORY.md#hk-p03) | Lệch trường truy vấn, phạm vi bộ sưu tập, độ phủ và đóng góp riêng giữa nguồn; ACM thu tay và có thể có bản ghi kỷ yếu; cần tái hiện lần chạy. | **Giới hạn đã nêu**. F01–F03, F05, F14–F18. S1 và [manifest bản khóa](../restart_2026_11_26/search_dataset_manifest.json) là căn cứ. | PRISMA 6–7. So lệnh nguyên văn, trường, bộ sưu tập, bộ lọc, mốc ngày, số hiển thị/xuất và số bản ghi hợp lệ. Phân biệt số khóa 26/11 với đối chứng sau đó. Mốc thô IEEE 63, Scopus 110, ACM 404, OpenAlex 116; số cao/thấp riêng lẻ không xác nhận độ bao phủ hoặc nguyên nhân chênh. |
| [HK-P04](REVIEW_CASE_HISTORY.md#hk-p04) | DistInference 2021 ngoài bản xuất khóa, chưa rà WoS/gold set/citation chaining toàn bộ hay định lượng recall. | **Giới hạn đã nêu**. F03, F05, F14–F17, F19. Các đề xuất chạy thêm, ước lượng recall và lập nhánh other methods được giữ trong nguồn. | PRISMA 6–7, 16a, 23b. Dùng số năm 2021 cho tập đã chọn. Chỉ mở nhánh phương pháp bổ sung hoặc xét thêm báo cáo khi thực sự chạy, ghi nhật ký và xử lý theo tiêu chí. |
| [HK-P05](REVIEW_CASE_HISTORY.md#hk-p05) | Thời điểm protocol, thay đổi truy vấn/điều kiện báo cáo, đăng ký và kiểm chứng gói PRISMA. | **Giới hạn đã nêu**. F01–F03, F05–F07, F14–F18. [Checklist IEEE](../manuscript/ieee_journal/prisma_2020_checklist.md), §II-A và S1. | PRISMA 5–7, 24a–c, 27 và 12 mục Abstract. So ngày protocol và từng sửa đổi với lần chạy tương ứng. Không gán đăng ký hoặc DOI kho lưu trữ khi chưa có. |
| [HK-P06](REVIEW_CASE_HISTORY.md#hk-p06) | Phạm vi và định danh báo cáo biên: đúng phiên bản, nhiều UAV và cùng tải suy luận, báo cáo đầy đủ so với demo, các họ nghiên cứu và công trình từng rời corpus. | **Cần kiểm** khi đụng phạm vi. F03, F05–F09, F12–F13, F16–F17, F21. S2, protocol và S4. | PRISMA 5, 16b, 17. Kiểm đúng PDF vật lý và mã báo cáo. Dùng R0028, R0081, R0271, R0308, R0238 làm ca thử E2/E3/E7; kiểm R0023, R0170, R0007 đúng phiên bản. Theo dõi SwarmChain, UAV-as-client, bench không UAV, LLM planning, bản arXiv/kỷ yếu và liên kết họ nghiên cứu riêng. |
| [HK-P07](REVIEW_CASE_HISTORY.md#hk-p07) | R0113 được đưa vào, mục RQ5 chưa thể giữ và câu hỏi về DOI/tình trạng xuất bản. | **Cần kiểm** metadata; quyết định chọn đã ghi ở `34290ac`. F21 II.2; [đối chiếu RQ5](../restart_2026_11_26/extraction/rq5_uniform/r0113_r0090_review_2026-12-01.md). | PRISMA 5, 16b, 10a, 19, 23b. Tách quyết định chọn, thông tin thư mục và khả năng dùng từng số đo. So sổ R1/R2 và phiếu nguồn cho quyết định chọn; mọi nhận xét về chỉ mục/tình trạng xuất bản cần nguồn riêng. Không suy từ thiếu DOI ra thiếu bình duyệt hoặc quyết định loại. |
| [HK-R01](REVIEW_CASE_HISTORY.md#hk-r01) | Mô tả nhầm vai trò người/AI, kể ngôi thứ ba, hoặc đem 10/126 và 4/10 của kiểm toán lịch sử sang vòng R1/R2. | **Đã xử lý** về trình tự ở `b62e51c`, `9d0e6a4`, `34290ac`. F01, F06–F12, F14, F16–F21. | PRISMA 8–9. So Abstract, §II-C, §III-A, §VI-D, Bảng VIII, khai báo AI, S2/S4. Phân biệt R1 sàng lọc 465 tiêu đề/tóm tắt, hai người đọc 136 PDF và vai trò đề xuất của Gemini/đối soát của Codex trong lượt trước. |
| [HK-R02](REVIEW_CASE_HISTORY.md#hk-r02) | Nhầm tính độc lập tự báo cáo với cặp quyết định gốc khóa trước đối chiếu. Phép tính 33,1%, 95 mục chờ và 90/95 thiếu vị trí của phiếu cũ từng được đọc như đồng thuận chính thức. | **Giới hạn đã nêu**. F09, F11–F12, F14, F16–F21; [S4](../manuscript/ieee_journal/supplement_s4.md), §VI-D tại `b90dda6`. | PRISMA 8, 23c và Abstract. Phân biệt hai người không xem quyết định của nhau, khả năng họ đã tiếp xúc gợi ý AI, và tính kiểm toán được của phiếu gốc. So vai trò trong Abstract với §VI-D. Không dùng số sau thảo luận, phiếu lịch sử hay tỷ lệ 45/47 để tính kappa. |
| [HK-R03](REVIEW_CASE_HISTORY.md#hk-r03) | Nguồn gốc 47 hồ sơ, 45 thống nhất khi thảo luận, hai ca xác minh sau. | **Đã xử lý**. [Kiểm F21.05](REVIEW_CASE_HISTORY.md#đối-chiếu-sau-sửa-f21) xác nhận §II-C của cả hai bản nêu đủ năm nhóm trong S4. | PRISMA 8, 16a. Đối chiếu S4 và sổ 47: 6 + 4 + 16 + 9 + 12; 19 đưa vào và 26 loại khi thảo luận, 2 còn cần xác minh (R0028, R0081); sau xác minh 19/28/0. Không gọi 47 là toàn bộ bất đồng hoặc mẫu ngẫu nhiên. |
| [HK-R04](REVIEW_CASE_HISTORY.md#hk-r04) | Bảng VIII có chín ca gắn cờ; ba đổi mã trong bảng, ca thứ tư R0238 ngoài bảng; cần dễ tra hai ca giữ nguyên sau xác minh và hai ca đưa vào. | **Đã xử lý** về đồng bộ quyết định ở `34290ac` và cách trình bày ở [lần kiểm F21.06–08](REVIEW_CASE_HISTORY.md#đối-chiếu-sau-sửa-f21). | PRISMA 8, 16b. So từng hàng Bảng VIII với biên bản và S4. Ghi rõ 2 ca thêm R0157/R0113, 3 đổi mã R0023/R0170/R0007, 1 đổi mã ngoài bảng R0238 E2 → E3. Phân biệt chốt chung với xác minh có sau. Dùng khóa trích dẫn theo tên bài, hiện [57]/[31], tránh gõ tay số trích dẫn. |
| [HK-R05](REVIEW_CASE_HISTORY.md#hk-r05) | Diễn giải quá số lượng người trực tiếp kiểm chứng, hoặc nhầm số mục AI đối soát với số mục người đã xem PDF. | **Giới hạn đã nêu** cho các thủ tục không có hồ sơ, và đã có bằng chứng cho phạm vi nêu trong S4. F01, F06–F12, F14, F16–F19. | PRISMA 9, 10, 11, 23c. So attestation và các dòng đã ký của 244 mục trong bốn tab, sổ 460 phán định và hồ sơ hai nghiên cứu mới với phần thẩm định 480 mục. Giữ 887 mục và 12 đối chiếu ưu tiên theo đúng đợt lịch sử. Kiểm dấu vết người, ngày và vị trí trước mọi tuyên bố độ phủ. |
| [HK-R06](REVIEW_CASE_HISTORY.md#hk-r06) | Script S2 có thể đếm ô nhãn AI trống là đổi, ghép sai mã ổn định hoặc kết luận quá dữ liệu từ xác nhận gộp. | **Cần kiểm** nếu sửa công cụ; F04. | PRISMA 8, 16b. Chạy test với nhãn trống, trạng thái thay đổi rõ ràng, khóa thiếu/trùng và bản ghi lịch sử. So denominator của mỗi loại quyết định với log có chữ ký hoặc xác nhận. |
| [HK-Q01](REVIEW_CASE_HISTORY.md#hk-q01) | Kho định lượng từng chỉ phủ 25 bài, hoặc lẫn số dòng với số nghiên cứu, plot-only, mục giữ lại và mục chưa giải quyết. | **Đã xử lý** tại `34290ac`, `b90dda6`. F01–F03, F05–F07, F14, F16–F17, F19, F21. | PRISMA 10a, 13a–b, 19. So từng report/outcome ID; ở `b90dda6` là 98 dòng được tổng hợp = 52 đối sánh + 46 mô tả, từ 36/48 nghiên cứu. Đếm riêng 11 chỉ có đồ thị và 1 nghiên cứu unresolved; không tái dùng 97 hoặc 99 mà thiếu mốc. |
| [HK-Q02](REVIEW_CASE_HISTORY.md#hk-q02) | R0113 và R0090 có thể biết thiết lập chung của bài nhưng chưa nối được từng giá trị với điều kiện đo; dễ nhầm có số với đủ điều kiện RQ5. | **Đã xử lý** ở `826043c`, `b90dda6`. F16–F17, F19, F21; [kiểm theo từng dòng](../restart_2026_11_26/extraction/rq5_uniform/r0113_r0090_review_2026-12-01.md). | PRISMA 10a, 13b, 19. Năm dòng R0113 không vào tổng RQ5 được giữ; R0090-Q05 không vào tổng, giữ nguyên giá trị nguồn; bốn dòng R0090 còn lại giữ theo điều kiện nguồn của từng dòng. Đối chiếu bảng/hình thật, loại kết quả và điều kiện. |
| [HK-Q03](REVIEW_CASE_HISTORY.md#hk-q03) | Quy tắc chọn số đầu tiên, thiếu thứ bậc outcome, đồ thị chưa số hóa, chưa liên hệ tác giả và rủi ro chọn lọc kết quả. | **Giới hạn đã nêu**. F05–F07, F14, F16–F17, F19. | PRISMA 10a, 13b, 14, 21, 23b. So mô tả phương pháp với [luật RQ5](../restart_2026_11_26/extraction/rq5_uniform/rule.md). Cần ghi đúng các bước đã làm. Chỉ thêm số từ đồ thị nếu có quy trình và độ chính xác giải trình được. |
| [HK-Q04](REVIEW_CASE_HISTORY.md#hk-q04) | Đọc quá mức chín so sánh, lẫn CI và SD, đơn vị/phần trăm, baseline, số seed và workload. | **Cần kiểm** ở mỗi bản nộp; các sửa cụ thể ghi ở `ad3c4dc`, `0ccb8a9`, `41b9c19`. F07–F08, F16–F19, F21. | PRISMA 10a, 12–13, 19. So chín dòng Bảng VI với PDF, đơn vị, điều kiện và comparator; kiểm [50] mô tả trung bình có CI chồng, [3] là SD, [35] thời gian không tự suy accuracy, ASAP 2,32/1,32 s trên 4/20 thiết bị. Kiểm R0118-Q05 0,57/12,17 ms tại §VI.H, Bảng XIV. Không tính tỷ lệ thắng/pooling thiếu căn cứ. |
| [HK-Q05](REVIEW_CASE_HISTORY.md#hk-q05) | Phân tích độ nhạy và diễn giải mức đại diện khi có hai nghiên cứu planning, cụm nhóm tác giả và nhiều báo cáo liên quan. | **Giới hạn đã nêu** cho độ nhạy planning hiện có. F06–F07, F16–F17, F21. | PRISMA 13e–f, 17, 20d. So đúng các nghiên cứu bị bỏ, mẫu số và kết quả còn lại sau mỗi lần bỏ. Những đề xuất về core/adjacent, nhóm tác giả, họ báo cáo và loại comparator cần kiểm riêng trước khi khẳng định có độc lập hay tính đại diện. |
| [HK-C01](REVIEW_CASE_HISTORY.md#hk-c01) | Hai bộ mã song song; độ nhất quán phân loại R0019/R0082, tiêu chí chọn một nhãn ưu tiên và độ hạt taxonomy. | **Đã xử lý** mâu thuẫn bộ mã ở các mốc `8105b06`, `41b9c19`, `34290ac`; các mở rộng taxonomy là góp ý. F06–F09, F12, F16–F17, F21. | PRISMA 10b, 13a, 17. So cùng một study ID trong §II-E, Bảng II–IV và Hình 4; kiểm base của R0019 và liên kết R0082. Kiểm các trục execution/partitioning/solver/modality/continuity riêng; mức bằng chứng phải khớp nhãn chính, có dấu vết khi nhãn phụ bị gộp. |
| [HK-C02](REVIEW_CASE_HISTORY.md#hk-c02) | Ranh giới Trace/Profile so với Bench/Emulation giữa [35], [47], [54], [52], đặc biệt khi phần cứng có thật và liên kết hoặc workload là mô phỏng. | **Đã xử lý** tiêu chí ở `41548a1` và [S4](../manuscript/ieee_journal/supplement_s4.md); từng kết quả chưa rõ vẫn phải ghi giới hạn. F16–F19. | PRISMA 10a–b, 13a, 17. Tách modality cấp study và từng outcome, so PDF gốc cho bốn ca thử. Một profile thiết bị chưa xác nhận hệ phối hợp thực thi trên phần cứng. So §II-E, Bảng IV, Hình 2(d), §V-A/C. |
| [HK-C03](REVIEW_CASE_HISTORY.md#hk-c03) | Ranh giới Learning-led/Hybrid trong NetMoE [9], PPO + cache heuristic [37], và các quyết định R0068/R0044/R0118. | **Đã xử lý** tiêu chí ở `41548a1`, mã theo `f6a5e01`. F16–F19, F21. | PRISMA 10b, 13a, 17. Dùng quy tắc theo vai trò của khâu quyết định, đọc bằng chứng bộ giải và kiểm cả trường hợp có heuristic hỗ trợ. R0068 RL, R0044 Hybrid, R0118 RL ở mốc này. |
| [HK-C04](REVIEW_CASE_HISTORY.md#hk-c04) | Mười miền tự xây, N/A và khả năng áp dụng với báo cáo ngắn/mô hình giải tích, trần/sàn, độ tái lập, không lẫn với RoB hoặc certainty. | **Giới hạn đã nêu**. F01–F03, F05–F07, F16–F17, F19, F21. | PRISMA 11, 14–15, 18, 21–22. So định nghĩa D01–D10, lý do từng mã, bằng chứng gốc, 48 × 10 = 480 và D09 41/48 not reported với Bảng VII, Hình 5, S3/S4. Không mô tả engineering appraisal như RoB hay GRADE. |
| [HK-S01](REVIEW_CASE_HISTORY.md#hk-s01) | Thiếu đại diện corpus trong thân bài, Bảng I về khảo sát liên quan hạn chế, nhầm dấu ✓/△ khi trích chữ, đề cương nghiên cứu thiên về hướng cá nhân. | **Cần kiểm** khi rút gọn hoặc tái cấu trúc. F01–F03, F05–F07, F16–F17. | PRISMA 3–4, 13a, 17, 23. So ma trận liên quan với tài liệu đọc đủ, kiểm dấu từ PDF render, mạng nối của các trích dẫn, phạm vi thảo luận và giới hạn của mẫu khảo sát. Bảo toàn độ phủ báo cáo và bảng kỹ thuật khi đổi template. |
| [HK-S02](REVIEW_CASE_HISTORY.md#hk-s02) | Điều kiện đo continuity/benchmark, Eq. (1)–(3), tiêm lỗi, tiêu chí đầu ra hợp lệ, false failover, warm-up, lặp lại và phạm vi thí điểm. | **Giới hạn đã nêu** cho benchmark đề xuất. F02, F04–F08, F16–F17, F21. | PRISMA 10a–b, 13, 23. So định nghĩa ký hiệu và đơn vị; phân biệt mô tả yêu cầu benchmark với benchmark đã chạy. Kiểm trần kết luận khi reliability chỉ nằm trong mô hình hay có bằng chứng phục hồi thực tế. |
| [HK-S03](REVIEW_CASE_HISTORY.md#hk-s03) | Lỗi locator hoặc diễn giải nguồn sau khi sửa một bảng nhưng chưa đồng bộ hình, tóm tắt hay phụ lục. | **Cần kiểm** cho mọi thay đổi số liệu; các sửa có mốc `475c66d`, `41b9c19`, `5bce52b`, `34290ac`. F06–F09, F16–F17, F21. | PRISMA 10, 17, 19, 27. So khóa study/outcome và trang nguồn, gồm R0223, R0019, R0118 và các dòng Bảng III–IV tác giả chốt. Kiểm các vector toàn tập ở dưới với bảng/hình và dữ liệu sinh bảng. |
| [HK-X01](REVIEW_CASE_HISTORY.md#hk-x01) | Tên/thứ tự tác giả, cơ quan, email, CRediT, tài trợ, xung đột, khai báo AI, quyền truy cập gói và chính sách tạp chí. | **Chờ tác giả** cho trường còn pending ở bản IEEE; việc thiếu kho công khai là đề xuất riêng. F03, F05–F12, F14–F15, F18–F21. | PRISMA 25–27 và Abstract. So trang đầu và declarations trong hai PDF, metadata nộp và gói. Xác nhận nội dung do tác giả cung cấp; không suy đoán tài trợ, xung đột, tên đồng nghiệp, DOI kho hoặc điều kiện của tạp chí. |

## Trình bày, song ngữ và tài liệu tham khảo

Các số trang và số trích dẫn trong cột nhận xét dưới đây theo bản người góp ý xem. Đối chiếu tên bài/khóa BibTeX trước khi dùng số đó ở bản khác. Với lỗi báo từ luồng trích chữ, xem trang render trước khi sửa.

| Mã | Nhận xét hoặc lỗi cần theo dõi | Trạng thái, mốc và nguồn | Phép kiểm chống tái diễn |
|---|---|---|---|
| [HK-V01](REVIEW_CASE_HISTORY.md#hk-v01) | Hình 1–5 về bố cục, cỡ chữ, độ rõ, mốc cắt, nhãn head và chú thích. | **Đã xử lý** theo `119423e`, `99bf41b`, `6c9999e`; lệch lý do Hình 1 ở HK-P01 vẫn mở. Nguồn Git và F02, F05–F08, F21. | Render hai PDF, so font và trường dữ liệu của mọi hình/bảng. Hình 2(a) có mốc 2026, chú thích dùng mẫu số hiện hành từng khung. Hình 3(b) có một head và (c) đủ khoảng cách; chú thích mô tả đúng đường nối. |
| [HK-V02](REVIEW_CASE_HISTORY.md#hk-v02) | §II-E tr. 3, cụm “workload- orkload-specific”; các lỗi cũ như `SAC2reports` hoặc chỉ số trông như `Amathrminf`. | **Cần kiểm** trên render, nguồn chữ `b90dda6` có “workload-specific”. F17 III, F21 III. | Tìm đúng vị trí trong hai layout, đọc sang dòng kế; kiểm ký hiệu khoảng trắng và hiển thị trước khi sửa LaTeX. |
| [HK-V03](REVIEW_CASE_HISTORY.md#hk-v03) | Bảng III tr. 8–9: ngoặc năm [7], dấu tách ILP/PPO [29], “Event-driven” [31], “air-edge-cloud” [55]; cột Solver của [26], [32], [8], [9]. | **Cần kiểm**. F21 III. F07–F08, F15, F19 còn có lỗi bảng lịch sử. | Render từng hàng cắt qua trang, so khóa tác giả/năm và cột Solver với tệp sinh bảng; kiểm gạch nối, phân dấu và tràn cột. |
| [HK-V04](REVIEW_CASE_HISTORY.md#hk-v04) | §V-A mất gạch phạm vi [27]–[32]; §V-D sau 42/48 và 45/48; phạm vi [22]–[24] và công thức (1) ở bản cũ. | **Cần kiểm** trên render hiện hành. F15, F19, F21. `ec7af1b` đã sửa dấu cuối (1). | So trình biên dịch IEEE, thứ tự danh mục và văn bản quanh dấu câu. Nhìn trực tiếp dấu gạch phạm vi và chỉ số dưới toán tử min trước khi kết luận lỗi. |
| [HK-V05](REVIEW_CASE_HISTORY.md#hk-v05) | Bảng IV tr. 12–13: ngoặc năm [37], [9], [49]; ngắt [56]; Wi-Fi [26]; “Mid-Air-driven”/“Profile-driven” ở [19], [2], [42]; dấu tách giữa prototype và điều kiện thử [53]. | **Cần kiểm**. F15, F19, F21 III; lỗi gạch nối từng xuất hiện ở các bản trước. | Kiểm từng locator trực quan và đọc cả hàng. So nhãn và mô tả với PDF gốc khi sửa làm đổi ý nghĩa của modality. |
| [HK-V06](REVIEW_CASE_HISTORY.md#hk-v06) | Bảng V cột Plot only dễ bị đọc dính với Studies; Bảng VI Comm-Min, dấu ±, UAVs và dấu gạch chéo ở ~2/~3. | **Cần kiểm**. F05, F07–F08, F15–F17, F19, F21. | Nhìn render và đường căn cột, so số với bảng sinh từ dữ liệu. Kiểm SD/CI và ý nghĩa của mỗi số trước khi chuẩn hóa. |
| [HK-V07](REVIEW_CASE_HISTORY.md#hk-v07) | Bảng VII 3/48 = 6,25%, hiển thị 6,2% theo làm tròn nửa về số chẵn; đề xuất hiển thị 6,3%. Công thức (3) cần kiểm bố cục. | **Cần kiểm** quy ước hiển thị; cả hai nguồn TeX tại `b90dda6` ghi 6,2. F16–F17, F21. | Kiểm cùng hàm làm tròn ở cả hai bản (đặc biệt đúng điểm nửa), ghi chính sách trước khi đổi. Kiểm dấu trừ, chỉ số và định nghĩa của công thức (3) trên render. |
| [HK-V08](REVIEW_CASE_HISTORY.md#hk-v08) | Tài liệu tham khảo: dấu phẩy tập/số/trang [14], JIOT trong DOI [11]/[23]/[45], số trang/mã bài [57], DOI còn thiếu của R0113; các lỗi WCNC tại [2]/[22], Early Access và dấu câu của bản cũ. | **Đã xử lý** về số trang [57] theo [F21.30](REVIEW_CASE_HISTORY.md#đối-chiếu-sau-sửa-f21). DOI cấp bài của R0113 chưa xác minh. WCNC có mốc `ed946b1`, `ec7af1b`. F01, F03, F05–F08, F15–F16, F19, F21. | So metadata được xác minh với .bib, mục xuất PDF và phiên bản nhà xuất bản. Kiểm glyph bằng render, DOI bằng khóa chứ không dựa vào OCR, và kiểm trích dẫn nội văn sau khi đổi số. |
| [HK-V09](REVIEW_CASE_HISTORY.md#hk-v09) | Lỗi câu tóm tắt, từ trùng, lời kết mạnh hơn kết quả, thiếu trích dẫn/đứt bảng, tên nội bộ lộ ở đoạn văn, sai template hoặc lệch Anh–Việt. | **Cần kiểm** khi thay prose/template. F01–F03, F05–F08, F15–F17, F19, F21. Sửa giọng văn có mốc `1e95c59`, `514b14e`. | So Abstract, §V-C, Conclusion và bản dịch với dữ liệu và mức kết luận. Dùng mã báo cáo nơi cần tra như Bảng VIII. Rà lỗi render cụ thể trong các bản lưu nguyên văn, nhất là §III/IV, tài liệu tham khảo, footnote/caption và dấu vết mẫu học phần trên bản nộp tạp chí. |
| [HK-AB01](REVIEW_CASE_HISTORY.md#hk261-abbr-01--define-abbreviations-at-first-use-and-in-exhibits) | Chữ viết tắt xuất hiện trước định nghĩa hoặc thiếu chú giải riêng ở bảng/hình. | Rà theo nhận xét biên tập bản IEEE Anh. | Kiểm lần xuất hiện đầu trong Abstract và thân bài, tên R1/R2 ở §II-C, nhãn HIL ở Hình 2, NR ở Bảng III và kiểm thử âm/dương. Mã nguồn và thứ tự đọc PDF đều phải đạt. |
| [HK-V10](REVIEW_CASE_HISTORY.md#hk-v10) | Tệp phụ lục, checklist, locator và số dùng để viết có thể đồng bộ trong thư mục nhưng lệch trong ZIP phát hành. | **Đã xử lý** tại `b90dda6` cho các kiểm SHA-256 và build di động đã ghi. F03, F14–F17, F19, F21 và Git. | PRISMA 24, 27. Xem danh sách và checksum thực tế trong ZIP, thử giải nén ở thư mục sạch, so mục checklist với hai PDF và kiểm link/locator. Chỉ ghi DOI hoặc kho mở khi đã xác minh. |

### Số đối chứng tại mốc khởi tạo

Các số dưới đây là mốc kiểm tra, không dùng làm hằng số khi có quyết định đổi
tập đã được duyệt. Tạo giá trị mới từ đầu vào cùng phiên bản và giữ lịch sử.

| Kết quả | Mốc đối chiếu | Nguồn đầu vào và nơi cần so |
|---|---|---|
| Kiến trúc | 16 / 14 / 18 | [Bảng tổng hợp](../restart_2026_11_26/synthesis/final_46/recomputed_counts.json), §IV-A, Hình 4(a) |
| Phân mảnh/điều phối | 17 / 8 / 6 / 6 / 11 | Bảng II, V, §IV-B, Hình 4(b) |
| Tối ưu hóa | 4 / 11 / 17 / 10 / 6 | §IV-D, Hình 2(c), 4(c) |
| Mức độ thực nghiệm | 1 / 28 / 10 / 8 / 1; mô phỏng + trace 38/48 | Bảng II, §V-A, Hình 2(d) |
| Tính liên tục dịch vụ | 5 / 3 / 5 / 3 / 5 / 27 | §V-B, Hình 4(d) |
| Năm và loại ấn phẩm | 2021–2026 lần lượt 0 / 1 / 6 / 5 / 15 / 21; 29 tạp chí + 19 hội nghị | §III-B, Hình 2(a) |
| Thẩm định | 480 phán định; mỗi miền 48; D09 41/48 không báo cáo | [Giải trình](../restart_2026_11_26/synthesis/final_46/appraisal_rationale.csv), Bảng VII, Hình 5 |
| RQ5 | 98 = 52 đối sánh + 46 mô tả; 36/48 có số, 11 chỉ có đồ thị, 1 chưa giải quyết | [Kho dòng đo](../restart_2026_11_26/synthesis/final_46/outcomes.csv), [tổng hợp](../restart_2026_11_26/synthesis/final_46/recomputed_counts.json), Abstract, §V-C, Bảng V |

## Nguồn nhận xét

Bản lưu nguyên văn dùng để tra mọi chi tiết, kể cả góp ý tích cực, đề xuất chưa
được chấp nhận và lỗi trình bày chỉ thuộc bản cũ. Các ghi chú chỉ tồn tại trong
trao đổi được đại diện bằng các mốc Git và các mục nghiệp vụ tương ứng. Khi phục
hồi được nguồn cũ khác, bổ sung vào đây và gắn với mã đang có.

| Nguồn | Bản lưu | Mã tra nhanh |
|---|---|---|
| F01 | [Tìm kiếm và thẩm định, bản đầu](history/reviewer_feedback/early-search-and-appraisal.txt) | HK-P02–P05, HK-R01/R05, HK-C04, HK-S01, HK-V08–V09 |
| F02 | [Đề cương kỹ thuật sau main_2](history/reviewer_feedback/main02-technical-outline.txt) | HK-P02, HK-S01–S02, HK-V01 |
| F03 | [Độ phủ và truy xuất, main_2](history/reviewer_feedback/main02-coverage.txt) | HK-P02–P06, HK-Q01, HK-X01, HK-V08–V10 |
| F04 | [Rà công cụ đối chiếu S2](history/reviewer_feedback/s2-audit-script-review.txt) | HK-R06 |
| F05 | [Phản biện kỹ thuật, main_3](history/reviewer_feedback/main03-technical-review.txt) | HK-P02–P06, HK-Q01/Q03, HK-S01–S02, HK-V01/V06–V09 |
| F06 | [Phản biện phương pháp, main_4](history/reviewer_feedback/main04-methods-review.txt) | HK-P02/P05–P06, HK-R01/R05, HK-Q01/Q03/Q05, HK-C01/C04, HK-V01/V08–V09 |
| F07 | [Phạm vi và hai hệ mã, main_5](history/reviewer_feedback/main05-scope-and-coding.txt) | HK-P02/P05–P06, HK-R01/R05, HK-C01, HK-S03, HK-V01/V03/V06/V08–V09 |
| F08 | [Vai trò người/AI và dàn trang, main_6](history/reviewer_feedback/main06-reviewer-roles.txt) | HK-R01/R05, HK-X01, HK-V03/V06/V08–V09 |
| F09 | [Phương án thẩm định của người](history/reviewer_feedback/human-verification-plan.txt) | HK-P06, HK-R01–R02/R05, HK-X01 |
| F10 | [Giọng tác giả và mô tả vai trò](history/reviewer_feedback/reviewer-wording-feedback.txt) | HK-R01/R05, HK-X01 |
| F11 | [Khai báo việc dùng AI](history/reviewer_feedback/ai-disclosure-feedback.txt) | HK-R01/R05, HK-X01 |
| F12 | [Phương án thẩm định, bản bổ sung](history/reviewer_feedback/human-verification-plan-variant.txt) | HK-P06, HK-R01–R02/R05, HK-X01 |
| F13 | [Bản góp ý song hành về tìm kiếm và thẩm định](history/reviewer_feedback/early-search-and-appraisal-variant.txt) | HK-P02–P06, HK-R01/R05, HK-C04, HK-S01, HK-V08–V09 |
| F14 | [Kiểm trước khi nộp, main_7](history/reviewer_feedback/main07-pre-submission.txt) | HK-P03–P05, HK-R01–R02/R05, HK-Q01/Q03, HK-X01, HK-V10 |
| F15 | [Biên tập, main_7](history/reviewer_feedback/main07-editorial-review.txt) | HK-P03–P05, HK-R01–R02, HK-X01, HK-V03–V10 |
| F16 | [Phản biện IEEE vòng 1](history/reviewer_feedback/ieee-referee-round1.txt) | HK-P03–P06, HK-R01–R02/R05, HK-Q01–Q05, HK-C01–C04, HK-S01–S03, HK-V06/V08–V10 |
| F17 | [Phản biện IEEE vòng 2, kể cả N1–N3](history/reviewer_feedback/ieee-referee-round2.txt) | HK-P03–P06, HK-R01–R02/R05, HK-Q01–Q05, HK-C01–C04, HK-S01–S03, HK-V02/V06/V09–V10 |
| F18 | [Rà đặc tả hoàn tất PRISMA](history/reviewer_feedback/prisma-completion-spec-review.txt) | HK-P02–P05, HK-X01, HK-V09–V10 |
| F19 | [Biên tập IEEE về R1/R2 và mã hóa](history/reviewer_feedback/ieee-editorial-review-r1-r2.txt) | HK-R01–R02/R05, HK-Q01–Q04, HK-C02–C04, HK-X01, HK-V03–V10 |
| F20 | [Tường thuật R1/R2, main_12](history/reviewer_feedback/main12-r1-r2.txt) | HK-P02, HK-R01–R04, HK-X01 |
| F21 | [Biên tập main_13](history/reviewer_feedback/main13-editorial-review.txt) | HK-P01–P02/P06–P07, HK-R01–R04, HK-Q01–Q02/Q04–Q05, HK-C04, HK-S02–S03, HK-X01, HK-V01–V10 |
| F22 | [Biên tập main_15](history/reviewer_feedback/main15-editorial-review.txt) | HK-R01–R02, HK-Q02, HK-P07, HK-V02/V09–V10, HK-X01 |
| F23 | [Biên tập main_12, nguồn nhận sau F22](history/reviewer_feedback/main12-post-f22-editorial-review.txt) | HK-R02, HK-P07, HK-V02/V08–V10, HK-X01 |
| F24 | [Phản biện IEEE Anh trên nền d91ea61](history/reviewer_feedback/ieee-d91ea61-editorial-review.txt) | HK-R01–R02, HK-C02–C04, HK-Q02, HK-S03, HK-V03/V09–V10 |
| F25 | [Nhận xét IEEE sau F24](history/reviewer_feedback/ieee-post-f24-editorial-review.txt) | HK-P07, HK-Q01–Q02, HK-V08, HK-V10 |

### Hồ sơ đối chiếu trong repo

- [Bản xử lý nhận xét Springer 29 → 30 trang](../restart_2026_11_26/synthesis/final_46/editorial_response.md) — HK-R01/R05, HK-P06, HK-C01–C02, HK-S03, HK-V03/V06/V08. Lỗi dẫn Promise tại Level 2, trôi bảng và các vị trí chi tiết có trong bảng đối chiếu gốc.
- [Rà bản phát hành 46 nghiên cứu](../restart_2026_11_26/synthesis/final_46/release_review.md) — HK-P02, HK-C01, HK-Q01, HK-V10. Dùng để tái hiện mốc cũ, nhất là R0019/R0082 và trạng thái plot-only.
- [S4 IEEE](../manuscript/ieee_journal/supplement_s4.md) và [nhật ký xác minh](../automation/decision_log.jsonl) — tra lịch sử theo mã báo cáo, đầu ra, SHA và quyết định khi các số trong nhận xét cũ khác số hiện hành.

## Nhật ký chạy kiểm

Các lần kiểm trong bảng này tra theo mã. Mở [hồ sơ phản biện](REVIEW_CASE_HISTORY.md#hồ-sơ-theo-mã)
để xem mức đồng ý, việc đã sửa, các điểm được giải trình và việc còn lại.

| Ngày | Bản kiểm | Người kiểm | Mã | Kết quả và bằng chứng |
|---|---|---|---|---|
| 2026-12-01 | `b90dda6` | Codex | HK-P01 | **FAIL**. PyMuPDF, hai PDF vật lý tr. 4–5; §III-A ghi E6 (một), Hình 1 ghi E4 (một). [Nguồn hình Anh](../manuscript/ieee_journal/prisma_flow_ieee.tex), [nguồn hình Việt](../manuscript/ieee_journal/vi/prisma_flow.tex) và đếm PRISMA đối chiếu cùng mốc. |
| 2026-12-01 | `b90dda6` | Codex | HK-R03 | **FAIL** về mức tự giải thích của §II-C. Tập 47 có giải thích thành phần ở S4, chưa có tại nơi giới thiệu trong hai bản. |
| 2026-12-01 | `b90dda6` | Codex | HK-P02, HK-Q01, HK-V10 | **PASS** cho số và gói tại mốc này theo [nhật ký xác minh](../automation/decision_log.jsonl), quyết định `hk261-r1-r2-authoritative-v1` và `hk261-ieee-r0090-q05-outside-rq5-v1`. PASS số lượng không bao trùm cặp nhãn–số của HK-P01. |
| 2026-12-01 14:12 (+07) | Nền `97e77b8`, [SHA-256 đầu ra](REVIEW_CASE_HISTORY.md#đối-chiếu-sau-sửa-f21) | Codex | HK-P01, HK-R03–R04, HK-V08, HK-V10 | **PASS** cho các sửa đổi F21 được giao. Hai PDF tr. 2–5, 16 và 18. Checklist mục 8, 16, S4 và 111/111 mã băm trong ZIP khớp. Hai bản dựng lại từ ZIP khớp đủ trang. S2 giữ nguyên, PRISMA 48/88/0. |
| 2026-12-01 14:19 (+07) | Nền `bfbc462`, [SHA-256 đầu ra](REVIEW_CASE_HISTORY.md#xác-minh-bổ-sung-f21) | Codex | HK-P07, HK-R02, HK-V10 | **PASS** cho xác minh bản xuất bản R0113, bổ sung giới hạn tính κ ở tr. 1 hai bản và tái dựng từ ZIP. DOI cấp bài và hồ sơ phản biện riêng còn thiếu bằng chứng công khai. S2, PRISMA 48/88/0 và RQ5 giữ nguyên. |
| 2026-12-01 14:54 (+07) | Nền `891449b`, [SHA-256 đầu ra](REVIEW_CASE_HISTORY.md#đối-chiếu-sau-sửa-f22) | Codex | HK-R01–R02, HK-Q02, HK-P07, HK-V02/V09–V10, HK-X01 | **PASS** cho sửa cách trình bày, đối chiếu bảng chéo, bản dựng, checklist và gói. Chờ tác giả về hồ sơ nộp. |
| 2026-12-01 15:00 (+07) | Nền `d26b12e`, [kiểm độc lập phạm vi F22](REVIEW_CASE_HISTORY.md#kiểm-độc-lập-phạm-vi-f22) | Codex và subagent độc lập | F22, HK-V10 | **FAIL → PASS**. Bổ sung trang 5 vào checklist mục 13, đồng bộ ZIP. Đủ vị trí sửa, 0 thay đổi ngoài phạm vi. |
| 2026-12-01 15:09 (+07) | Nền `bbcd4c1`, [đối chiếu F23](REVIEW_CASE_HISTORY.md#đối-chiếu-sau-sửa-f23) | Codex và subagent độc lập | F23, HK-V08, HK-V10 | **PASS**. S4 9 số trích dẫn và 4 vị trí; hai PDF và README ghi ngoại lệ R0308; 111/111 mã băm ZIP khớp. 0 thay đổi ngoài phạm vi. S2 và PRISMA 48/88/0 giữ nguyên. |
| 2026-12-01 15:15 (+07) | Nền `dc31d25`, [tách nguồn IEEE](REVIEW_CASE_HISTORY.md#tách-nguồn-latex-ieee-anhviệt) | Codex và subagent độc lập | HK-V08, HK-V10 | **PASS** sau khi xác minh lại mã băm quy tắc Git và kiểm lại vị trí dòng phân cách LaTeX. Hai nguồn ghép ngược khớp từng byte, đủ 5 đích S4, 133/133 mã băm ZIP, S2 và PRISMA 48/88/0 giữ nguyên. |
| 2026-12-03 09:58 (+07) | Nền `32ed80f`, [hồ sơ và SHA-256 đầu ra](REVIEW_CASE_HISTORY.md#hk261-ieee-report-id--study-identifiers-in-english-manuscript-prose) | Codex và subagent độc lập | HK-R04, HK-R05, HK-V08, HK-V10 | **PASS**. Đủ 11 vị trí trên PDF Anh tr. 3, 4, 16, 17. Lint 0 lỗi, giữ 126 đích và 572 liên kết PDF. 134/134 mã băm trong ZIP khớp. Mục 9 và 19 vẫn Partial. S2 giữ 48/88/0, R0121 chỉ dùng cặp 200 B. |

## Kiểm thử chống tái diễn trong linter

Chạy [linter HK261](../scripts/lint_manuscript.sh) và giữ ca kiểm trong
[bộ kiểm thử CLI](../scripts/test_lint_manuscript.py). Các ca kiểm dưới đây
được rút từ sổ phản biện. Khi nhận xác nhận một lỗi mới, ghi mã, phiên bản
và vị trí, giữ ví dụ tái hiện và thêm ca hợp lệ gần giống nếu có thể kiểm
bằng mã. Với lỗi cần phán đoán hoặc đọc PDF, ghi rõ nơi kiểm và bằng chứng
cần đối chiếu.

| Hồ sơ | Ca hồi quy tự động | Phần kiểm theo hồ sơ |
|---|---|---|
| HK-R01, HK-R05, HK-X01, [SUB-07](REVIEW_CASE_HISTORY.md#hk261-sub-07--chi-tiết-vận-hành-trong-bản-diễn-giải-của-zip), [AI-SHORT](REVIEW_CASE_HISTORY.md#hk261-ai-short--concise-english-disclosure) | `VOICE`, `AI_WORKFLOW`, `AI_AUTHOR` kiểm câu kể thay người rà, lời nhận xét thay tác giả, dấu vết sàng lọc/trích xuất và byline. Ca hợp lệ giữ câu mô tả thủ tục thật, nội dung nghiên cứu về AI và đoạn khai báo. | So hồ sơ xác minh với phạm vi người rà đã thực hiện. Đọc khai báo AI để xác nhận trách nhiệm và mức độ hỗ trợ. |
| HK-V09, [SUB-06](REVIEW_CASE_HISTORY.md#hk261-sub-06--nguồn-gốc-phiếu-r0157r0113-theo-a14), [nhận xét IEEE vòng 2](history/reviewer_feedback/ieee-referee-round2.txt) | `ARTIFACT`, `EVIDENCE_ARTIFACT` và `REPORT_ID` kiểm ô tính, đường dẫn hay mã lộ trong văn bản. `TYPO` có ca cho `SAC2reports`, `Amathrminf` và lỗi từ ghép đã ghi. | Giữ nguyên phiếu A14 và đích minh chứng. So trang PDF gốc khi cần phân biệt lỗi render và lỗi trích văn bản. |
| HK-P01, HK-P02, HK-R02 | `PRISMA` kiểm số, mã báo cáo, trạng thái mục 9, 19 và liên kết. | So cặp nhãn–số tại Hình 1. Đọc bản phiếu, thời điểm lưu và lịch sử đối chiếu trước khi diễn giải κ. |
| HK-V08, HK-V10 | `DOI`, `PDF` và `HCMUT_CITE_KEY` kiểm chuỗi DOI, đích DOI, và khóa BibTeX được gọi trực tiếp. Lint đọc nội dung văn bản và ô tính trong ZIP. | Kiểm checksum ZIP bằng `archive_checks` trong `audit_sources.py`. So bản phát hành, trang mục, liên kết và quyền truy cập từ nguồn đã duyệt. |
| HK-V01–V07, HK-V09 | Giữ ca từ ghép, ký tự toán, khoảng trắng đơn vị và số từ Abstract đã có. | Mở PDF để so bảng, hình, nhãn, dấu, font, ngắt trang và khả năng đọc ở cỡ in. So nội dung giữa các bản Anh–Việt khi cập nhật bài. |
| HK-V01, HK-V03, HK-V05, HK-V08–V09 và quy tắc Hard-Gate HK261 | Chế độ nghiêm ngặt kiểm `AUDIT_VOICE`, `INTERNAL_DATE`, `TABLE_YEAR`, `TABLE_TYPO`, `CYRILLIC`, `FIGURE_EXPORT` và văn bản PDF. Ca kiểm phân biệt ngày dò ngược cần báo cáo với ngày thao tác và kiểm nhãn Hình 5 ngay trên trang có chú thích của hình. | Mở tr. 4, 5, 15, 16 và 17 của PDF 19 trang để kiểm κ, Bảng II, Bảng VI, Hình 5 và dấu sao Bảng VIII. Đối chiếu ngày với S1/S4 và giữ lời khai AI đã khóa. Chỉ ghi đã duyệt bản cuối khi có xác nhận. |
