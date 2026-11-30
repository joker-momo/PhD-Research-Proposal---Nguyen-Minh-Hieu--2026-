# HK261 · Dàn ý số liệu để viết bản thảo
**Phiên bản nguồn** IEEE 8c0d001. Dàn ý gồm dữ liệu đã lưu phục vụ bài HK261, kèm điều kiện đo và trạng thái sử dụng. Tên chỉ số, đối chứng và vị trí trong phụ lục giữ cách ghi của sổ nguồn để tra cứu chính xác.
**Cách tra** Rxxxx = báo cáo, Sxxx = nghiên cứu, Rxxxx-Qxx = mục kết quả, D01–D10 = miền đánh giá, HKF = mã che tên dùng trên phiếu. Trang trong bảng chi tiết là trang vật lý của PDF gốc. Dấu — biểu thị trường trống hoặc không áp dụng. Kết quả chỉ có trên đường cong được giữ ở mức bao phủ, không đọc ngược thành giá trị chính xác.

**Chọn phần để viết**

- **Phương pháp** — Mục 1–2. Tìm kiếm, PRISMA và cách ghi nhận phê duyệt.
- **Kết quả** — Mục 3–5. Phân loại, độ nhạy, so sánh định lượng và đánh giá kỹ thuật.
- **Tra từng báo cáo, từng kết quả và từng đánh giá** — Mục 6–8.
- **Hồ sơ đối chiếu và dữ liệu bổ sung** — Mục 9. Từng quyết định, vị trí và điều kiện kỹ thuật.

## 1. Phương pháp và luồng PRISMA

- Cửa sổ xuất bản **01/01/2021–26/11/2026**. Có **4** cơ sở dữ liệu và **8** lượt được chọn, **2** mỗi nguồn. Khóa tập xuất vào **2026-11-26T18:42:41+07:00**.
- ACM thu thập thủ công, bộ lọc theo tháng đến **30/11/2026**, rồi áp mốc **26/11/2026** khi sàng lọc. Web of Science Core Collection không có trong tập chạy. Độ thu hồi tìm kiếm chưa được kiểm chứng độc lập.
- DistInference **2021** [25] được phát hiện khi lần ngược trích dẫn sau khi khóa tập. Trạng thái **chờ xét trong một lần cập nhật**.

| Nguồn | Lượt | Số nguồn báo | Dòng chọn | Giờ ghi | Phiên bản truy vấn |
| --- | --- | --- | --- | --- | --- |
| IEEE Xplore | high_recall | 42 | 42 | 2026-11-26T14:13:05+07:00 | 1.3 |
| IEEE Xplore | complementary | 21 | 21 | 2026-11-26T14:15:41+07:00 | 1.3 |
| Scopus | high_recall | 77 | 77 | 2026-11-26T14:08:35+07:00 | 1.3 |
| Scopus | complementary | 33 | 33 | 2026-11-26T14:09:24+07:00 | 1.3 |
| OpenAlex | high_recall | 85 | 85 | 2026-11-26T14:54:14+07:00 | 1.4-openalex-1 |
| OpenAlex | complementary | 31 | 31 | 2026-11-26T18:41:10+07:00 | 1.4-openalex-2 |
| ACM Digital Library | high_recall | 79 | 79 | 2026-11-26T13:50:14+07:00 | 1.3 |
| ACM Digital Library | complementary | 325 | 325 | 2026-11-26T13:50:14+07:00 | 1.3 |

| Nguồn | Dòng thô | Mã sàng lọc liên kết | Báo cáo đưa vào liên kết | Báo cáo đưa vào chỉ có từ nguồn này |
| --- | --- | --- | --- | --- |
| IEEE Xplore | 63 | 56 | 18 | 1 |
| Scopus | 110 | 98 | 37 | 4 |
| ACM Digital Library | 404 | 327 | 3 | 3 |
| OpenAlex | 116 | 106 | 37 | 5 |
| Hợp | 693 | 465 | 46 | 13 |

Các cột theo nguồn có giao nhau. Hàng hợp đếm mỗi mã một lần.

| Bước | Số |
| --- | --- |
| Bản ghi xác định | 693 |
| Bản ghi trùng loại trước sàng lọc | 228 |
| Sàng lọc tiêu đề/tóm tắt | 465 |
| Loại tiêu đề/tóm tắt | 328 |
| Tìm toàn văn | 137 |
| Không lấy được toàn văn | 1 |
| Đánh giá toàn văn | 136 |
| Loại toàn văn | 90 |
| Chờ phân loại | 0 |
| Báo cáo đưa vào | 46 |
| Nghiên cứu riêng biệt đưa vào | 46 |

- 693 − 228 = 465. 465 − 328 = 137. 137 − 1 = 136. 136 = 46 + 90 + 0.
- Tìm được **136/137 (99,3%)**. **44** ở lượt đầu, **92/93** ở lượt bổ sung. **R0116** là báo cáo không lấy được.
- Nhật ký tiêu đề/tóm tắt có **465** trạng thái trong **7** lô. Sổ toàn văn ban đầu có **44** báo cáo. Sổ bổ sung có **92** báo cáo gồm **91** quyết định theo lô và **1** ngoại lệ đã kiểm (R0070).

| Mã lý do chính | Tiêu đề/tóm tắt (n=328) | Toàn văn (n=90) | Tỷ lệ trên 90 |
| --- | --- | --- | --- |
| E1 · Thứ cấp/không phải nghiên cứu gốc | 96 | 12 | 13,3% |
| E2 · Chưa đánh giá hệ thống nhiều UAV | 12 | 29 | 32,2% |
| E3 · Thiếu suy luận cộng tác | 50 | 41 | 45,6% |
| E4 · Thiếu bằng chứng đánh giá | 0 | 1 | 1,1% |
| E6 · Ngôn ngữ | 0 | 1 | 1,1% |
| E7 · Báo cáo thiếu hoặc sai loại | 170 | 6 | 6,7% |

Nguồn [search_dataset_manifest.json](<../../search_dataset_manifest.json>), [records_normalized.csv](<../../records_normalized.csv>), [dedup_map.csv](<../../dedup_map.csv>), [prisma_counts.json](<../../prisma/prisma_counts.json>), [supplement_search_strategies.md](<../../../manuscript/sn_computer_science/supplement_search_strategies.md>), [prisma_2020_checklist.md](<../../../manuscript/ieee_journal/prisma_2020_checklist.md>).

## 2. Phê duyệt đủ điều kiện và đối chiếu phiếu

- **28/11/2026** tác giả chốt tập **136** báo cáo, **46/90/0**.
- **10** báo cáo có quyết định ghi riêng (**7** đưa vào, **3** loại, **0** hoãn). **126** báo cáo còn lại được chốt ở cấp tập. **4/10** đổi trạng thái so với sổ ban đầu có AI hỗ trợ.
- Kiểm toán S2 gốc có **0** cặp quyết định người đánh giá độc lập đã xác minh. Tỷ lệ đồng thuận, κ và khoảng tin cậy chưa được ước tính.

| Báo cáo | Quyết định | Lý do | Ngày ghi riêng | Chuyển trạng thái | Vị trí gốc |
| --- | --- | --- | --- | --- | --- |
| R0001 | Đưa vào | — | 2026-11-27 | Giữ trạng thái | Physical pp. 2–3, §§II.A–B and III.A, Figs. 2–3 |
| R0081 | Loại | E7 | 2026-11-27 | AWAITING_CLASSIFICATION -> EXCLUDE | Physical pp. 1–2 (printed pp. 642–643), title, §§1–3, Figs. 1, 2 and 4 |
| R0082 | Đưa vào | — | 2026-11-27 | AWAITING_CLASSIFICATION -> INCLUDE | arXiv v1: physical p. 1 (version stamp), pp. 2 and 5 (§§I–II and IV) &#124; IEEE WCNC 2023 DOI 10.1109/WCNC55385.2023.10118908 (publication identity; no IEEE page locator in the project) |
| R0113 | Loại | E3 | 2026-11-27 | INCLUDE -> EXCLUDE | Physical pp. 7–8 (printed pp. 454–455), Methodology and flow chart &#124; physical p. 9 (printed p. 456), Implementation and Results &#124; physical pp. 12–13 (printed pp. 459–460), scalability discussion and Table 4 |
| R0121 | Đưa vào | — | 2026-11-28 | Giữ trạng thái | Physical pp. 4–5, System model and three-phase inference; pp. 5–8, Eq. (5)–(7), Tables 2–4, Fig. 3 and §7 |
| R0125 | Đưa vào | — | 2026-11-28 | Giữ trạng thái | Physical p. 2, §II.A–D; p. 3, §III.B–D and §IV.A–B, Table I and Fig. 1; p. 4, §IV.F and Table III |
| R0132 | Loại | E3 | 2026-11-27 | AWAITING_CLASSIFICATION -> EXCLUDE | Physical p. 10 (printed p. 62), §§8.1–8.2, Table 4; physical pp. 17–20 (printed pp. 69–72), §§10.1–10.3, Figs. 12–13 and Table 12 |
| R0145 | Đưa vào | — | 2026-11-27 | Giữ trạng thái | Physical pp. 6, 17–18 and 22, §§3.1 and 6.2, Figs. 2 and 7–10, article history |
| R0223 | Đưa vào | — | 2026-11-27 | Giữ trạng thái | Physical pp. 3–5 and 7, §§3.2 and 4.2, Figs. 3 and 7, Table 2 |
| R0292 | Đưa vào | — | 2026-11-27 | Giữ trạng thái | Physical p. 1 (ACM DOI 10.1145/3711875.3737661) &#124; physical p. 4, §4.1 and Fig. 3 &#124; physical p. 5, §5.2, Table 3 and Fig. 5 &#124; DroNet 2025 Submissions, opening paragraph (https://sites.google.com/view/dronet2025/submissions) &#124; DroNet 2025 Technical Program, Session #3 (https://sites.google.com/view/dronet2025/program) |

| R1 / R2 | Đưa vào | Loại | Chờ | Tổng R1 |
| --- | --- | --- | --- | --- |
| Đưa vào | 5 | 2 | 26 | 33 |
| Loại | 0 | 29 | 58 | 87 |
| Chờ | 3 | 2 | 11 | 16 |
| Tổng R2 | 8 | 33 | 95 | 136 |

- Hai phiếu sau khi khóa S2 trùng trạng thái **45/136 (33,1%)**, khác trạng thái **91/136 (66,9%)**. Trong **29** trường hợp cả hai cùng loại, **6** khác mã lý do. Còn **39** dòng trùng trạng thái ngoài 6 dòng đó.
- R2 tạm hoãn **95** báo cáo. Trong đó **90** vừa ghi trích xuất văn bản bị cắt vừa thiếu cả trang vật lý và mục nguồn. R1 tự điền ngày **26/11/2026** theo xác nhận của người đánh giá chính. Phiếu R2 ghi ngày **27/11/2026**. Danh tính, cách truy cập toàn văn và độc lập của R2 chưa được xác minh.
- Hai phiếu kiểm chứng nguồn S2 là bộ hồ sơ riêng, mỗi phiếu **887** mục trên **46** nghiên cứu, gồm **276** mục kỹ thuật (46 × 6), **105** mục kết quả, **46** đánh giá bao phủ và **460** đánh giá kỹ thuật (46 × 10). Có **12** mục bằng chứng ưu tiên được tác giả xử lý. Hai phiếu kiểm nguồn thêm **0** quyết định đủ điều kiện.

Nguồn [supplement_s2_eligibility.csv](<../../../manuscript/sn_computer_science/supplement_s2_eligibility.csv>), [audit_summary.json](<../../../manuscript/sn_computer_science/audit_summary.json>), [r1_r2_comparison.csv](<human_review_packet/submitted_pair_comparison/r1_r2_comparison.csv>), [source_verification.csv](<human_review_packet/R1/source_verification.csv>), [source_verification.csv](<human_review_packet/R2/source_verification.csv>), [supplement_s3.md](<../../../manuscript/sn_computer_science/supplement_s3.md>).

## 3. RQ1–RQ4 · Phân loại và môi trường của 46 nghiên cứu

| Năm thư mục | Tạp chí | Hội nghị | Tổng |
| --- | --- | --- | --- |
| 2021 | 0 | 0 | 0 |
| 2022 | 0 | 1 | 1 |
| 2023 | 2 | 4 | 6 |
| 2024 | 3 | 2 | 5 |
| 2025 | 6 | 8 | 14 |
| 2026 | 17 | 3 | 20 |
| Tổng | 28 | 18 | 46 |

Năm 2026 tính tới 26/11. Năm thư mục có thể khác mốc xuất bản trực tuyến dùng để sàng lọc.

### Cấu trúc thực thi

| Nhóm | Mã phân loại | Số / 46 | Tỷ lệ | Mã báo cáo |
| --- | --- | --- | --- | --- |
| Ngang hàng trong đàn | peer | 15 | 32,6% | R0003 R0006 R0010 R0015 R0019 R0059 R0062 R0068 R0073 R0074 R0077 R0082 R0092 R0121 R0292 |
| Cụm/đầu đàn–nút xử lý | cluster | 14 | 30,4% | R0002 R0014 R0022 R0029 R0043 R0048 R0075 R0083 R0095 R0106 R0110 R0118 R0125 R0223 |
| Không–biên hoặc không–biên–đám mây | tier | 17 | 37,0% | R0001 R0009 R0036 R0038 R0044 R0045 R0054 R0058 R0063 R0064 R0071 R0080 R0089 R0090 R0107 R0137 R0145 |

### Họ mô hình

| Nhóm | Mã phân loại | Số / 46 | Tỷ lệ | Mã báo cáo |
| --- | --- | --- | --- | --- |
| Phân loại CNN | cnn | 24 | 52,2% | R0002 R0003 R0009 R0010 R0014 R0015 R0019 R0022 R0029 R0038 R0043 R0045 R0058 R0059 R0068 R0071 R0075 R0080 R0082 R0083 R0089 R0090 R0092 R0118 |
| Phát hiện | detector | 5 | 10,9% | R0036 R0048 R0062 R0125 R0137 |
| Mô hình ngôn ngữ | language | 5 | 10,9% | R0063 R0074 R0110 R0145 R0223 |
| Nhiều họ | mixed | 4 | 8,7% | R0044 R0073 R0095 R0107 |
| Mô hình xác định khác | other | 1 | 2,2% | R0292 |
| Chung/tham chiếu | generic | 7 | 15,2% | R0001 R0006 R0054 R0064 R0077 R0106 R0121 |

### Đơn vị chia/điều phối

| Nhóm | Mã phân loại | Số / 46 | Tỷ lệ | Mã báo cáo |
| --- | --- | --- | --- | --- |
| Lớp/giai đoạn tuần tự | layer | 17 | 37,0% | R0001 R0002 R0006 R0009 R0010 R0019 R0038 R0045 R0062 R0068 R0071 R0073 R0082 R0083 R0092 R0095 R0106 |
| Ô, mảnh hoặc truyền tensor | spatial | 8 | 17,4% | R0014 R0015 R0043 R0044 R0074 R0110 R0121 R0125 |
| Đồ thị/thoát sớm | branch | 6 | 13,0% | R0022 R0029 R0048 R0075 R0077 R0089 |
| Thích ứng mô hình/biểu diễn | adaptive | 6 | 13,0% | R0003 R0054 R0059 R0063 R0080 R0107 |
| Chuyên gia/yêu cầu/trạng thái | request | 9 | 19,6% | R0036 R0058 R0064 R0090 R0118 R0137 R0145 R0223 R0292 |

### Tối ưu

| Nhóm | Mã phân loại | Số / 46 | Tỷ lệ | Mã báo cáo |
| --- | --- | --- | --- | --- |
| Toán học | math | 5 | 10,9% | R0044 R0074 R0080 R0082 R0083 |
| Heuristic/đấu giá | heuristic | 11 | 23,9% | R0002 R0003 R0014 R0015 R0036 R0043 R0058 R0062 R0077 R0089 R0125 |
| Dựa vào học | rl | 15 | 32,6% | R0010 R0019 R0022 R0029 R0063 R0064 R0071 R0073 R0075 R0092 R0106 R0107 R0118 R0137 R0223 |
| Lai | hybrid | 10 | 21,7% | R0001 R0006 R0009 R0045 R0048 R0054 R0059 R0068 R0095 R0110 |
| Quy tắc/mô tả | rule | 5 | 10,9% | R0038 R0090 R0121 R0145 R0292 |

### Môi trường đánh giá chính

| Nhóm | Mã phân loại | Số / 46 | Tỷ lệ | Mã báo cáo |
| --- | --- | --- | --- | --- |
| Giải tích | analytical | 1 | 2,2% | R0121 |
| Mô phỏng phần mềm | sim | 27 | 58,7% | R0002 R0006 R0015 R0019 R0022 R0043 R0044 R0045 R0054 R0058 R0064 R0068 R0071 R0073 R0074 R0077 R0080 R0082 R0083 R0089 R0095 R0106 R0107 R0110 R0118 R0145 R0223 |
| Mô phỏng theo vết/hồ sơ đo | trace | 10 | 21,7% | R0001 R0003 R0009 R0010 R0029 R0036 R0048 R0059 R0075 R0092 |
| Bệ thử/giả lập/HIL | bench | 7 | 15,2% | R0038 R0062 R0063 R0090 R0125 R0137 R0292 |
| Nhiều UAV ngoài trời | flight | 1 | 2,2% | R0014 |

### Bằng chứng duy trì

| Nhóm | Mã phân loại | Số / 46 | Tỷ lệ | Mã báo cáo |
| --- | --- | --- | --- | --- |
| Mô hình độ tin cậy/thử tải | analytic | 5 | 10,9% | R0019 R0029 R0074 R0121 R0137 |
| Phân công hoặc bàn giao theo kế hoạch | proactive | 3 | 6,5% | R0045 R0068 R0292 |
| Gián đoạn liên kết | link | 5 | 10,9% | R0044 R0058 R0063 R0092 R0118 |
| Ngắt có kiểm soát | bench | 3 | 6,5% | R0014 R0038 R0062 |
| Nút mất khả dụng | node | 5 | 10,9% | R0002 R0073 R0090 R0106 R0110 |
| Chưa có bằng chứng đạt tiêu chí | none | 25 | 54,3% | R0001 R0003 R0006 R0009 R0010 R0015 R0022 R0036 R0043 R0048 R0054 R0059 R0064 R0071 R0075 R0077 R0080 R0082 R0083 R0089 R0095 R0107 R0125 R0145 R0223 |

### 3.1 Bảng chéo

| Đơn vị chia/điều phối | Ngang hàng trong đàn | Cụm/đầu đàn–nút xử lý | Không–biên hoặc không–biên–đám mây | Tổng |
| --- | --- | --- | --- | --- |
| Lớp/giai đoạn tuần tự | 8 | 4 | 5 | 17 |
| Ô, mảnh hoặc truyền tensor | 3 | 4 | 1 | 8 |
| Đồ thị/thoát sớm | 1 | 4 | 1 | 6 |
| Thích ứng mô hình/biểu diễn | 2 | 0 | 4 | 6 |
| Chuyên gia/yêu cầu/trạng thái | 1 | 2 | 6 | 9 |
| Tổng | 15 | 14 | 17 | 46 |

| Đơn vị chia/điều phối | Giải tích | Mô phỏng phần mềm | Mô phỏng theo vết/hồ sơ đo | Bệ thử/giả lập/HIL | Nhiều UAV ngoài trời | Tổng |
| --- | --- | --- | --- | --- | --- | --- |
| Lớp/giai đoạn tuần tự | 0 | 11 | 4 | 2 | 0 | 17 |
| Ô, mảnh hoặc truyền tensor | 1 | 5 | 0 | 1 | 1 | 8 |
| Đồ thị/thoát sớm | 0 | 3 | 3 | 0 | 0 | 6 |
| Thích ứng mô hình/biểu diễn | 0 | 3 | 2 | 1 | 0 | 6 |
| Chuyên gia/yêu cầu/trạng thái | 0 | 5 | 1 | 3 | 0 | 9 |
| Tổng | 1 | 27 | 10 | 7 | 1 | 46 |

- Nhóm lớp/giai đoạn tuần tự **17**. Mô phỏng thông thường **11**, mô phỏng theo vết **4** (tổng **15/17**), bệ thử **2/17**, ngoài trời **0/17**. Toàn tập có **1/46** thử nhiều UAV ngoài trời, R0014 thuộc nhóm ô/mảnh.
- **3** báo cáo dùng Mid-Air cho mô phỏng hình học hoặc chuyển động: R0003, R0010, R0059.
- R0019 mô phỏng LeNet **5 lớp**, tập hoạt động đổi **3 → 4 → 2 UAV**. Phân loại đã sửa chuyển mô hình độ tin cậy/thử tải **4 → 5**, bàn giao theo kế hoạch **4 → 3**. Vị trí R0019 trang vật lý **15** (trang in **8199**), Hình **19**. Chưa báo cáo thời gian tới đầu ra suy luận đúng sau gián đoạn.

### 3.2 Độ nhạy khi bỏ hai trường hợp lập kế hoạch

| Phương án | Nghiên cứu | Nhóm điều phối | Nghiên cứu có số | Nghiên cứu có đối sánh | Dòng đối sánh | Dòng mô tả | Dòng giữ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Tập đầy đủ | 46 | 9 | 35 | 23 | 51 | 46 | 97 |
| Bỏ R0223 | 45 | 8 | 34 | 23 | 51 | 44 | 95 |
| Bỏ R0145 | 45 | 8 | 35 | 23 | 51 | 46 | 97 |
| Bỏ cả hai | 44 | 7 | 34 | 23 | 51 | 44 | 95 |

Nguồn [technical_coding.psv](<../../../manuscript/sn_computer_science/technical_coding.psv>), [technical_macros.tex](<../../../manuscript/ieee_journal/technical_macros.tex>), [supplement_s4.md](<../../../manuscript/ieee_journal/supplement_s4.md>), [supplement_s3.md](<../../../manuscript/sn_computer_science/supplement_s3.md>).

## 4. RQ5 · Kết quả định lượng

- **46** báo cáo được đọc theo cùng quy tắc. **35/46** có kết quả số được giữ, **11/46** chỉ có đồ thị theo quy tắc, **0/46** bị treo ở cấp nghiên cứu. R0082 trong nhóm chỉ đồ thị, **0** mục định lượng giữ lại.
- **105** dòng nguồn = **51** đối sánh cùng điều kiện + **46** mô tả + **3** treo + **3** tham chiếu chéo + **2** số benchmark tham chiếu. **97** dòng giữ từ **35** nghiên cứu. **51** dòng đối sánh từ **23** nghiên cứu.
- Đơn vị đếm trong mục này là dòng kết quả hoặc nghiên cứu có dòng kết quả. Các môi trường, tải, mẫu số, đơn vị và cả phạm vi độ trễ khác nhau theo từng dòng.

| Miền | Đối sánh | Mô tả | Treo | Chéo | Tham chiếu | Giữ lại | Tổng dòng |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Độ trễ | 23 | 13 | 1 | 1 | 2 | 36 | 40 |
| Năng lượng | 4 | 4 | 1 | 0 | 0 | 8 | 9 |
| Truyền thông | 4 | 4 | 0 | 0 | 0 | 8 | 8 |
| Độ chính xác | 6 | 7 | 0 | 0 | 0 | 13 | 13 |
| Độ tin cậy/hoàn thành | 11 | 9 | 0 | 1 | 0 | 20 | 21 |
| Mở rộng | 3 | 8 | 1 | 1 | 0 | 11 | 13 |
| Chỉ số tổng hợp | 0 | 1 | 0 | 0 | 0 | 1 | 1 |
| Tổng | 51 | 46 | 3 | 3 | 2 | 97 | 105 |

| Cơ chế chính | Số nghiên cứu | Có số giữ | Chỉ đồ thị | Treo cấp nghiên cứu | Số dòng giữ |
| --- | --- | --- | --- | --- | --- |
| Lớp/giai đoạn tuần tự | 17 | 11 | 6 | 0 | 31 |
| Ô, mảnh hoặc truyền tensor | 8 | 6 | 2 | 0 | 18 |
| Đồ thị/thoát sớm | 6 | 4 | 2 | 0 | 13 |
| Thích ứng mô hình/biểu diễn | 6 | 6 | 0 | 0 | 13 |
| Chuyên gia/yêu cầu/trạng thái | 9 | 8 | 1 | 0 | 22 |
| Tổng | 46 | 35 | 11 | 0 | 97 |

Nguồn [outcomes.csv](<outcomes.csv>), [report_coverage.csv](<report_coverage.csv>), [mechanisms.csv](<mechanisms.csv>), [rq5_claim_sources.csv](<rq5_claim_sources.csv>), [rule.md](<../../extraction/rq5_uniform/rule.md>).

### 4.1 Chín dòng đối chiếu ở Bảng VI IEEE

| Mã | Chỉ số | A | B | Điều kiện đo và mẫu số | Trang/vị trí nguồn |
| --- | --- | --- | --- | --- | --- |
| R0080 | Top-1 (%) | Chính sách đề xuất: 90.4 ± 0.5 | GSUP: 89.5 ± 0.5 | CIFAR-10, ResNet-18 biên/ResNet-101 đám mây, 100 Mb/s, 3 seed. Trung bình ± nửa độ rộng CI Student-t 95%. | 5, Bảng I; băng thông ở trang 6 |
| R0080 | Độ trễ (ms) | Chính sách đề xuất: 120 ± 3 | GSUP: 117 ± 3 | Cùng bộ dữ liệu, cấu hình và CI. Phạm vi: xử lý biên + truyền + xử lý đám mây. | 5, Bảng I |
| R0092 | Yêu cầu đạt hạn (%) | DDCI: 71.6 ± 3.4 | Comm-Min: 64.4 ± 4.3 | Mô phỏng 2 UAV, VGG-16, mọi yêu cầu đến. Trung bình ± SD qua 30 lượt cùng bộ seed. | 13, Bảng V |
| R0075 | Tính toán + vô tuyến (ms) | CIDER: 26.85 | Full Final Exit: 38.81 | CIFAR-10, hồ sơ đo thiết bị và liên kết mô hình hóa, phạm vi quyết định định tuyến, bộ định tuyến cố định khi thử. | 10, Bảng III |
| R0074 | Prefill (ms) | Orion: 8,864 | Cloud-Edge-Opt: 46,522 | Mô phỏng 4 nút, Llama-2 7B FP16, 64 token, 1,000 Mb/s giữa UAV, 200 Mb/s không–đất. | 16, §4.2 và Hình 4 |
| R0074 | Prefill (ms) | Orion: 8,864 | Edge-Solo: 8,047 | Cùng cấu hình. Mô hình vừa bộ nhớ của một thiết bị ở cấu hình này. | 16, §4.2 và Hình 4 |
| R0014 | Độ dài chuỗi tác vụ / 100 (s/tác vụ) | ASAP 20 thiết bị: 1.32 | ASAP 4 thiết bị: 2.32 | Trong nhà, ResNet-152, video 720 × 1280. Tỷ số tốc độ khoảng 1.76× = 2.32/1.32. | 11 §VIII.B, 12 Bảng III |
| R0062 | Tốc độ (fps) | 3 UAV khả dụng: ≈2 | 4 UAV khả dụng: ≈3 | Luồng Faster R-CNN trên nguyên mẫu nhúng. Gán lại giai đoạn sau khi vô hiệu hóa phần mềm liên lạc của một UAV. | 6, mục Effect of UAV Unavailability |
| R0125 | Tốc độ (fps) | 4 nút: 22.4 | 1 nút: 6.9 | YOLO11m, 4 luồng/nút, tổng 16 so với 4 luồng. | 3, Bảng I và §IV.B |

### 4.2 Các số khác trong phần diễn giải hoặc cần giữ giới hạn

| Báo cáo | Số và chỉ số | Điều kiện, giới hạn | Nguồn PDF gốc |
| --- | --- | --- | --- |
| R0092 | DDCI 1.477 ± 0.054 Wh; Comm-Min 1.502 ± 0.048 Wh | Tổng năng lượng tính toán và liên lạc, VGG-16, trung bình ± SD, 30 lượt cùng bộ seed. | 13, Bảng V và Energy overhead |
| R0110 | RDI-LLM 30/30, ≈0.8 s/token. Orion-DP 22/30, ≈0.3 s/token. | Llama-2 70B mô phỏng, 30 nhiệm vụ có seed mỗi cách. Thời gian chỉ tính trên các nhiệm vụ hoàn thành của từng cách. | 13, Bảng IV |
| R0125 | 12.8 fps với 2 nút; 6.9 fps với 1 nút; 1.85× theo báo cáo. | 4 luồng/nút. Dòng Q01 tham chiếu chéo, điểm 2 nút đã hiện trong Q02. | 3, Bảng I và §IV.A–B |
| R0036 | Độ phủ giám sát tích lũy +22% | SAC² so với Random-to-upload, 20 Mb/s. | 12, §VI, Hình 8(a) và đoạn thảo luận |
| R0080 | Văn bản ghi +0.9% so với GSUP, +1.5% so với Raw-Only. | 20 UAV, 100 MHz. Chưa rõ phần trăm tương đối hay điểm phần trăm, và nhãn GSUP trong văn bản/GDUP trên hình. Khác thiết lập 100 Mb/s của Bảng I. Dòng treo. | 5–6, §IV.C, Hình 3 |
| R0090 | 91% ở 20 UAV; văn bản cũng nêu thông lượng >90%. | 91% là nhãn tỷ lệ hoàn thành tác vụ ở Hình 5, được ghi mô tả. Cách hiểu thông lượng >90% và môi trường tương ứng chưa được xác minh. | 5, Hình 5, Performance Parameters, §H |
| R0145 | TTFT 0.68 s (17/25 s) và 0.19 s (19/100 s); TPOT 1/53 s và 1/246 s. | Theo thứ tự DeepSeek-R1-Distill-Llama-8B và LLaMA-3.2-3B. Là benchmark tham chiếu, chưa xác minh là số đo cục bộ. | 8 §3.4, 15 Hình 4 |
| R0145 | 20 kịch bản sinh ngẫu nhiên | Đối chiếu độ nhạy, số lượt lặp độc lập và độ phân tán trong cấu hình cố định chưa báo cáo. | 18–19, §6.3 và Hình 12 |
| R0121 | Xem từng dòng R0121 trong sổ mục 7 | Kết quả giải tích tầng liên kết. Chưa xác minh căn cứ của đầu vào xác suất. | 7–8, Bảng 3, Hình 3, Bảng 4 |
| R0082 | 0 mục số giữ. 6 vị trí trích xuất, 10 vị trí appraisal và 4 chú thích hình khớp giữa hai bản. | LLHR biểu diễn độ trễ/công suất phát bằng đường cong. Bản IEEE WCNC và arXiv v1. | 5–6, §IV, Hình 2–5 và hồ sơ đối chiếu phiên bản |

Nguồn [main.tex](<../../../manuscript/ieee_journal/main.tex>), [supplement_s4.md](<../../../manuscript/ieee_journal/supplement_s4.md>), [rq5_claim_sources.csv](<rq5_claim_sources.csv>), [supplement_s3.md](<../../../manuscript/sn_computer_science/supplement_s3.md>).

## 5. Đánh giá kỹ thuật · 10 miền × 46 nghiên cứu

| Miền | Đạt | Một phần | Chưa báo cáo | Không đạt | N/A | Mẫu số | Đạt (%) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| D01 · Câu hỏi và mô hình hệ thống | 45 | 1 | 0 | 0 | 0 | 46 | 97,8% |
| D02 · Giả định và ràng buộc | 38 | 8 | 0 | 0 | 0 | 46 | 82,6% |
| D03 · Tái lập cấu hình | 4 | 42 | 0 | 0 | 0 | 46 | 8,7% |
| D04 · Đối chứng so sánh được | 6 | 40 | 0 | 0 | 0 | 46 | 13,0% |
| D05 · Chỉ số phù hợp mục tiêu | 26 | 20 | 0 | 0 | 0 | 46 | 56,5% |
| D06 · Lặp, biến thiên hoặc độ nhạy | 5 | 41 | 0 | 0 | 0 | 46 | 10,9% |
| D07 · Tính thực tế mạng và di chuyển | 3 | 43 | 0 | 0 | 0 | 46 | 6,5% |
| D08 · Phạm vi kết luận | 20 | 25 | 0 | 1 | 0 | 46 | 43,5% |
| D09 · Mã, dữ liệu hoặc hiện vật nghiên cứu | 2 | 3 | 40 | 1 | 0 | 46 | 4,3% |
| D10 · Giới hạn và khai báo | 5 | 38 | 3 | 0 | 0 | 46 | 10,9% |
| Tổng số lượt đánh giá | 154 | 261 | 43 | 2 | 0 | 460 | 33,5% |

Dòng tổng đếm lượt đánh giá miền. Số nghiên cứu vẫn là 46. Đây là đánh giá tình trạng báo cáo và thiết kế kỹ thuật. Chưa có đánh giá nguy cơ sai lệch chính thức hoặc phân hạng độ chắc chắn.

Nguồn [appraisal_table.csv](<appraisal_table.csv>), [appraisal_rationale.csv](<appraisal_rationale.csv>), [appraisal_summary.csv](<appraisal_summary.csv>).

## 6. Danh mục đủ 46 nghiên cứu và độ bao phủ kết quả từng báo cáo

Mã nhóm dùng đúng như mục 3. Cột DOI và tên bài để tìm nhanh. Xem hai bảng IEEE III/IV hoặc sổ vị trí dưới bảng để tra chi tiết hệ thống.

| Báo cáo | Nghiên cứu | Năm | Tên bài | DOI | Cấu trúc | Họ mô hình | Cơ chế | Tối ưu | Đánh giá | Duy trì | Số dòng giữ | Bao phủ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R0001 | S001 | 2026 | Adaptive Partition and Resource Allocation for Collaborative Inference Services in UAV Swarm | 10.1109/ICWS72778.2026.00154 | tier | generic | layer | hybrid | trace | none | 0 | PLOT_ONLY |
| R0002 | S002 | 2026 | Promise: Predictive and Cost-Optimal Migrations for Service-Continuous Edge Intelligence in Multi-UAV Networks | 10.1109/ICWS72778.2026.00067 | cluster | cnn | layer | heuristic | sim | node | 0 | PLOT_ONLY |
| R0003 | S003 | 2023 | Dynamic DNN Model Switching for Collaborative Edge Intelligence in UAV Swarm | 10.1109/WCSP58612.2023.10405273 | peer | cnn | adaptive | heuristic | trace | none | 2 | VERIFIED_EXACT |
| R0006 | S004 | 2025 | Joint UAV Deployment and Model Partition for Efficient Collaborative Inference | 10.1109/ICPADS67057.2025.11322921 | peer | generic | layer | hybrid | sim | none | 3 | VERIFIED_EXACT |
| R0009 | S005 | 2026 | Deep Reinforcement Learning-Based Task Offloading With Collaborative Inference in UAV-Assisted Mobile Edge Computing Networks | 10.1109/TITS.2025.3629117 | tier | cnn | layer | hybrid | trace | none | 3 | VERIFIED_EXACT |
| R0010 | S006 | 2024 | Efficient Pipeline Collaborative DNN Inference in Resource-Constrained UAV Swarm | 10.1109/WCNC57260.2024.10570535 | peer | cnn | layer | rl | trace | none | 2 | VERIFIED_EXACT |
| R0014 | S026 | 2024 | All-Sky Autonomous Computing in UAV Swarm | 10.1109/TMC.2024.3427420 | cluster | cnn | spatial | heuristic | flight | bench | 1 | VERIFIED_EXACT |
| R0015 | S007 | 2023 | Energy-Efficient Collaborative DNN Inference in UAV Swarm | 10.1109/BIGCOM61073.2023.00034 | peer | cnn | spatial | heuristic | sim | none | 3 | VERIFIED_EXACT |
| R0019 | S008 | 2023 | Deep Reinforcement Learning for Trajectory Path Planning and Distributed Inference in Resource-Constrained UAV Swarms | 10.1109/JIOT.2022.3231341 | cluster | cnn | layer | rl | sim | analytic | 2 | VERIFIED_EXACT |
| R0022 | S009 | 2025 | Multi-UAV Collaborative Model Inference Based on Hierarchical Reinforcement Learning | 10.1109/ICCT67417.2025.11374232 | cluster | cnn | branch | rl | sim | none | 0 | PLOT_ONLY |
| R0029 | S010 | 2022 | Reliable DNN Partitioning for UAV Swarm | 10.1109/IWCMC55113.2022.9824945 | cluster | cnn | branch | rl | trace | analytic | 1 | VERIFIED_EXACT |
| R0036 | S027 | 2026 | Wider Eyes in the Sky: Scene-Adaptive Video Analytics in Low-Altitude Surveillance Networks | 10.1109/TCCN.2025.3641511 | tier | detector | request | heuristic | trace | none | 1 | VERIFIED_EXACT |
| R0038 | S028 | 2025 | On Convolutional Neural Networks for Mini UAV Swarms | 10.1109/WINCOM65874.2025.11313424 | tier | cnn | layer | rule | bench | bench | 3 | VERIFIED_EXACT |
| R0043 | S029 | 2023 | Multi-UAV Maritime Search and Rescue with DNN Inference Acceleration | 10.1109/Ucom59132.2023.10257649 | cluster | cnn | spatial | heuristic | sim | none | 0 | PLOT_ONLY |
| R0044 | S011 | 2024 | DNN-Based Task Partitioning and Offloading with Reliability Guarantees in Multi-UAV-Assisted MEC System | 10.1109/ISPCE-ASIA64773.2024.10756252 | tier | mixed | spatial | math | sim | link | 0 | PLOT_ONLY |
| R0045 | S012 | 2026 | DNN Task Partitioning and Migration Strategies in Multi-UAV-Assisted Mobile Edge Computing | 10.1109/JIOT.2026.3685675 | tier | cnn | layer | hybrid | sim | proactive | 0 | PLOT_ONLY |
| R0048 | S013 | 2026 | Toward Inference Latency Optimization for Scalable Collaborative Multi-UAV Analytics | 10.1109/TGCN.2025.3625726 | cluster | detector | branch | hybrid | trace | none | 3 | VERIFIED_EXACT |
| R0054 | S014 | 2026 | Heading-Coupled STAR-RIS Assisted Multi-UAV Networks for Semantic ISCC | 10.1109/LWC.2026.3743641 | tier | generic | adaptive | hybrid | sim | none | 4 | VERIFIED_EXACT |
| R0058 | S030 | 2026 | Efficient AI Inference Offloading for UAVs via Distributed Auctions in Dynamic Edge Environments | 10.1142/S0218126626440020 | tier | cnn | request | heuristic | sim | link | 3 | VERIFIED_EXACT |
| R0059 | S015 | 2025 | Adaptive model switching of collaborative inference for multi-CNN streams in UAV swarm | 10.1016/j.cja.2025.103564 | peer | cnn | adaptive | hybrid | trace | none | 2 | VERIFIED_EXACT |
| R0062 | S016 | 2024 | Elastic Collaborative Edge Intelligence for UAV Swarm: Architecture, Challenges, and Opportunities | 10.1109/MCOM.002.2300129 | peer | detector | layer | heuristic | bench | bench | 1 | VERIFIED_EXACT |
| R0063 | S017 | 2026 | A cognitive synergetic hierarchical framework for UAV swarm combat via speculative inference and role-decoupled reinforcement learning | 10.3389/fnbot.2026.1799054 | tier | language | adaptive | rl | bench | link | 2 | VERIFIED_EXACT |
| R0064 | S031 | 2025 | Joint optimization of data sensing and computing in the air–ground collaborative inference framework: A multi-agent hybrid-action DRL approach | 10.1016/j.comnet.2025.111540 | tier | generic | request | rl | sim | none | 1 | VERIFIED_EXACT |
| R0068 | S018 | 2025 | Multi-Agent Meta Reinforcement Learning for Reliable and Low-Latency Distributed Inference in Resource-Constrained UAV Swarms | 10.1109/ACCESS.2025.3572036 | peer | cnn | layer | hybrid | sim | proactive | 0 | PLOT_ONLY |
| R0071 | S019 | 2025 | LE-MHAPPO-Enhanced DNN Task Partitioning in Energy-Harvesting Heterogeneous UAV Swarms | 10.1109/ICC52391.2025.11162059 | tier | cnn | layer | rl | sim | none | 1 | VERIFIED_EXACT |
| R0073 | S020 | 2024 | End-to-End Latency Optimization for Resilient Distributed Convolutional Neural Network Inference in Resource-Constrained Unmanned Aerial Vehicle Swarms | 10.3390/app142310832 | peer | mixed | layer | rl | sim | node | 0 | PLOT_ONLY |
| R0074 | S021 | 2026 | Orion: A Collaborative Edge Inference Framework for Large Language Models Processing Multi-Sensor Data in UAV Swarms | 10.3390/drones10060410 | peer | language | spatial | math | sim | analytic | 3 | VERIFIED_EXACT |
| R0075 | S032 | 2026 | CIDER: Collaborative Inference with Distilled Early-Exit Routing for Multi-UAV Edge Networks | 10.1109/JIOT.2026.3746980 | cluster | cnn | branch | rl | trace | none | 7 | VERIFIED_EXACT |
| R0077 | S033 | 2026 | Distributed split computing using diffusive metrics for UAV swarms | 10.1016/j.sysarc.2026.103804 | peer | generic | branch | heuristic | sim | none | 0 | PLOT_ONLY |
| R0080 | S034 | 2025 | Edge-Cloud Collaborative Model Inference for Aerial Networks with Distributionally Diverse Data | 10.1109/VTC2025-Fall65116.2025.11310097 | tier | cnn | adaptive | math | sim | none | 2 | VERIFIED_EXACT |
| R0082 | S047 | 2023 | LLHR: Low Latency and High Reliability CNN Distributed Inference for Resource-Constrained UAV Swarms | 10.1109/WCNC55385.2023.10118908 | peer | cnn | layer | math | sim | none | 0 | PLOT_ONLY |
| R0083 | S022 | 2025 | Distributed inference in IoT-based aerial network of UAVs | 10.1016/j.iot.2024.101479 | cluster | cnn | layer | math | sim | none | 3 | VERIFIED_EXACT |
| R0089 | S023 | 2023 | A hybrid fast inference approach with distributed neural networks for edge computing enabled UAV swarm | 10.1016/j.phycom.2023.102129 | tier | cnn | branch | heuristic | sim | none | 2 | VERIFIED_EXACT |
| R0090 | S035 | 2025 | Aeroagrinet: Swarm-Enabled Flying Edge Framework for Real-Time Agricultural Intelligence | 10.1109/ICoEIT63558.2025.11457712 | tier | cnn | request | rule | bench | node | 3 | VERIFIED_EXACT |
| R0092 | S036 | 2026 | A DRL-Assisted Decentralized Framework for UAV Swarm Collaborative Inference | 10.1109/JIOT.2026.3740035 | peer | cnn | layer | rl | trace | link | 7 | VERIFIED_EXACT |
| R0095 | S024 | 2026 | Multi-UAV cooperative inference for IoVs: Dynamic partitioning and caching optimization | 10.1016/j.adhoc.2026.104347 | cluster | mixed | layer | hybrid | sim | none | 4 | VERIFIED_EXACT |
| R0106 | S037 | 2025 | Robust Group Target Awareness Inference in Multi-UAV-Enabled ISCC Networks Based on Split Deep Reinforcement Learning | 10.1109/TWC.2025.3573654 | cluster | generic | layer | rl | sim | node | 2 | VERIFIED_EXACT |
| R0107 | S038 | 2026 | Joint Semantic Compression and Resource Allocation for Multi-UAV Networks: A Knowledge-Guided Reinforcement Learning Approach | 10.1109/TVT.2026.3733130 | tier | mixed | adaptive | rl | sim | none | 1 | VERIFIED_EXACT |
| R0110 | S039 | 2026 | RDI-LLM: A Resilient Distributed Inference Framework for LLMs in Resource-Constrained UAV Swarms | 10.1109/tvt.2026.3755123 | cluster | language | spatial | hybrid | sim | node | 3 | VERIFIED_EXACT |
| R0118 | S041 | 2026 | NetMoE: Joint Trajectory Planning and Distributed Mixture-of-Experts Inference for UAV Swarms | 10.1109/jiot.2026.3755315 | cluster | cnn | request | rl | sim | link | 5 | VERIFIED_EXACT |
| R0121 | S025 | 2026 | A LINK-LAYER MODEL OF A UAV SWARM MESH NETWORK WITH ENCAPSULATION OF INTERMEDIATE DEEP NEURAL NETWORK ACTIVATIONS: ANALYTICAL EVALUATION OF LATENCY AND TRAFFIC VOLUME | 10.23939/ictee2026.02.144 | peer | generic | spatial | rule | analytical | analytic | 5 | VERIFIED_EXACT |
| R0125 | S042 | 2026 | UAV Extreme Edge Computing for Real Time AI Inference: A Distributed Processing Approach | 10.1109/sm69703.2026.11614110 | cluster | detector | spatial | heuristic | bench | none | 3 | VERIFIED_EXACT |
| R0137 | S043 | 2026 | MARL-based Reliability-aware Video Analytics in Multi-UAV-Assisted MEC Systems | 10.1109/tcsvt.2026.3745821 | tier | detector | request | rl | bench | analytic | 2 | VERIFIED_EXACT |
| R0145 | S044 | 2025 | LLM-based UAV Path Planning for Autonomous and Adaptive Industry Systems | 10.1145/3774655 | tier | language | request | rule | sim | none | 0 | PLOT_ONLY |
| R0223 | S045 | 2025 | Outdoor Multi-UAV Collaborative Task Planning System Based on Multi-Agent and Improved PPO Algorithm | 10.1145/3760269.3760299 | cluster | language | request | rl | sim | none | 2 | VERIFIED_EXACT |
| R0292 | S046 | 2025 | Continuous Marine Monitoring via Autonomous UAV Handoff | 10.1145/3711875.3737661 | peer | other | request | rule | bench | proactive | 5 | VERIFIED_EXACT |

| Báo cáo | Trang PDF | Trang kiểm kết quả | Mục/Bảng/Hình | Khối kết quả | Dạng nguồn | Dòng treo | Giới hạn |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R0001 | 3 | 3 | III.A; Figs. 2–3 | Composite latency–energy reward by episode and weight | PLOT_ONLY | 0 | Only reward curves are shown. Setup values and the weight are not separate outcome measurements. |
| R0002 | 9 | 7–8 | VII.A–B; Figs. 3–5 | Task success, migration cost and classification accuracy over load | PLOT_ONLY | 0 | Bench/simulation layout described. Case-specific performance appears in plots without exact point labels. |
| R0003 | 7 | 5–7 | V.A–B; Table 1(a–b), Figs. 2–4 | Latency and classification accuracy; utility by task demand and number of UAVs | MIXED | 0 | Exact table. Utility curves are retained as plotted. The source uses inconsistent top-k wording. |
| R0006 | 8 | 6–8 | V.B–D; Figs. 3–6 | Inference latency and area coverage; UAV, model-depth and threshold sweeps | MIXED | 0 | Explicit statements support bounded exact comparisons. Remaining sweep values are plotted. |
| R0009 | 11 | 8–10 | V.A–B; Figs. 5–8 | Energy and processing latency by coverage radius, user count and time | MIXED | 0 | Specific scenarios are described numerically. Distinguish the simulated coverage radius sweep from the user-count sweep. |
| R0010 | 6 | 4–6 | V.A–B; Figs. 3–5 | Convergence and latency by compute capacity, model and request count | MIXED | 0 | Body prints selected reductions and ranges; individual task-count points are graphical. |
| R0014 | 17 | 11–13 | VIII.B–C; Table III, Figs. 13–16 | Latency by model/node count; compute and memory overhead; scheduling | MIXED | 0 | Indoor node-count results and five-UAV outdoor results are distinct. Relative results describe report-defined workloads. |
| R0015 | 8 | 5–7 | IV.A–B; Table II, Figs. 3–5 | Inference latency, scheduling runtime and data-rate sensitivity | MIXED | 0 | Solver runtime differs from inference time. Link capacity is a condition. |
| R0019 | 17 | 11–13 | IV; Figs. 6–14 | Constraint satisfaction, inference latency, shared data and QoS by scale | MIXED | 0 | Constraint-satisfaction terminology and absolute delays are explicit. Shared-data curves have no tabulated values at the anchor. |
| R0022 | 6 | 5–6 | IV; Table I, Figs. 3–5 | Reward, energy and time vs bandwidth | PLOT_ONLY | 0 | Table I is setup. The axes and qualitative comparisons do not establish exact plotted outcomes. |
| R0029 | 6 | 5–6 | IV.A–B; Figs. 4–5 | Energy across deadlines, CNNs and modeled failure conditions | MIXED | 0 | Condition-specific relative energy reductions are printed. Failure rates specified in setup are conditions. |
| R0036 | 16 | 10–13 | VI; Figs. 6–8 and Table II | Effective coverage, choices under target mix, and resource/capacity effects | MIXED | 0 | Explicit coverage improvement for one bandwidth. Table II specifies simulation setup, not outcomes for all panels. |
| R0038 | 6 | 4–5 | V.A–B; Table II, Fig. 3 | Per-stage latency, aircraft classification and restart after disconnection | MIXED | 0 | Per-stage times and recovery are explicit. Approximate 108-ms aggregate reconciliation remains unclear. |
| R0043 | 6 | 5–6 | IV.B; Fig. 3(a–d) | Total inference time across four CNNs and task counts | PLOT_ONLY | 0 | Only plots identify the workload-level comparison. The abstract's numerical range lacks a matched model, task count and baseline in the results. |
| R0044 | 8 | 6–8 | IV.A–B; Figs. 3–8 | Delay and transmission power under several DNNs, bandwidths and reliability thresholds | PLOT_ONLY | 0 | Evaluated values appear as bars/curves. The reliability threshold is an input, not observed task success. |
| R0045 | 12 | 9–11 | IV.A–C; Figs. 4–10 | Reward, weighted energy under scale and partition sweeps, trajectories and migration | PLOT_ONLY | 0 | The abstract gives a maximum relative gain without a source-resolved operating point. Results plots do not print exact experiment values. |
| R0048 | 14 | 10–12 | VII.A–B; Table III, Figs. 3–11 | Latency, energy and throughput over UAV counts, training variants and conversion efficiency | MIXED | 0 | Table III exact 60-UAV rows verified on rendered p. 12. Different UAV scales are plotted. |
| R0054 | 5 | 4–5 | IV; main results, Fig. 3 and Table I | Cost, admission and completion metrics; matched holdout and stress checks | MIXED | 0 | Source names the serviceable denominator and uncertainty. Aggregate normalized cost has mixed constituents. |
| R0058 | 25 | 19–22 | 6.1–6.3; Figs. 2–4 | Inference latency and accuracy by CPU frequency and fleet size; task success with mobility | MIXED | 0 | Same 1500 MHz comparison separates latency and accuracy. The 13 m/s success comparison belongs to a different sweep. |
| R0059 | 13 | 7–11 | §5.2; Algorithm 3 discussion, Tables 2–5, Figs. 3–6 | Model switching, execution and scheduling runtime, partition latency, coordination traffic | MIXED | 0 | Text reports average reductions; a separate calculation estimates coordination bytes. Tables and plots vary workload/resources. |
| R0062 | 7 | 5–7 | Effect of UAV Unavailability; experimental evaluation | Inference speed in a component/embedded prototype and after a node is unavailable | MIXED | 0 | Approximate outage-period FPS is printed. Same speed is cross-referenced under reliability without counting another anchor. |
| R0063 | 22 | 12–16 | §§5.2–5.3; Tables 4, 6–9 | Task-performance results, inference sequence timing and communication overhead in software | MIXED | 0 | The inference-interface inventory uses generic processing and communication measures; application outcomes have different boundaries. |
| R0064 | 13 | 9–11 | 5.2.1–5.2.7; Figs. 6–12 | Inference delay, modeled accuracy, fairness and sensing tasks by policy and resources | MIXED | 0 | Body has exact relative delay at discrete bandwidths; modeled accuracy is not measured classifier accuracy. |
| R0068 | 15 | 10–13 | VI.B; Figs. 4–9, Table 3 | Reward, constraint satisfaction, shared data, latency and power under resource/availability sweeps | PLOT_ONLY | 0 | Table 3 gives inputs. Abstract averages do not identify exact operating points used for the plots. |
| R0071 | 6 | 5–6 | IV; Figs. 2–3 and Tables I–II | Task delay, energy and weighted reward by policy and timing settings | MIXED | 0 | The ≥13.8% anchor is a composite, while individual time and energy values remain plotted. |
| R0073 | 15 | 10–12 | 5.2; Figs. 4–6 and Table 2 | End-to-end latency by model, workload, memory and inoperable UAV count | PLOT_ONLY | 0 | Table 2 reports parameters. Hard memory capacity boundaries are described; exact comparative latency points are graphical. |
| R0074 | 26 | 15–19 | 4.2–4.6; Figs. 4–8 and Table 1 | Latency by model size, tokens, and links; out-of-memory failures; inference ablation | MIXED | 0 | Latency among successful runs differs from feasibility. Setup table identifies fixed network capacities. |
| R0075 | 15 | 10–13 | IV.B–E; Tables III–XVI and Figs. 4–6 | Accuracy, routing-controlled latency, component time and resource/ablation effects | MIXED | 0 | Fixed CIFAR-10/100 comparisons and separate variants. This latency boundary excludes other stages and control overhead. |
| R0077 | 13 | 8–12 | §5.1–5.4; Table 2 and Figs. 4–7 | Latency, energy, modeled exit quality and fairness across load and worker count | PLOT_ONLY | 0 | Table 2 and excerpted exit accuracies are inputs. RQ5 experiment values are plotted with confidence bands. |
| R0080 | 6 | 5–6 | IV.A–C; Table I and Figs. 2–3 | Classification accuracy and end-to-end latency; threshold and fleet-size sensitivity | MIXED | 1 | Table I metric units, 95% CIs and common setup support anchor comparisons. §IV.C writes MHz and uses ambiguous percent differences. |
| R0082 | 6 | 5–6 | §IV; Figs. 2–5 | Average latency; average minimum radio transmit power | PLOT_ONLY | 0 | Figures present curves without retained exact numerical outcome values. Setup values are not outcomes; no figure point was read off. |
| R0083 | 10 | 6–9 | §§3–4.2; Figs. 2–6 | Optimizer wall time, request latency, energy under battery differences, and longevity | MIXED | 0 | Reported extreme reductions are bounds. Split simulation outcomes from runtime of the optimizer. |
| R0089 | 12 | 8–10 | 5.1–5.3; Figs. 4–6 | Upload ratio and system accuracy over radio, demand and device compute | MIXED | 0 | Some baselines and approximations are explicitly described. Full policy curves cannot support exact point estimates. |
| R0090 | 7 | 4–6 | IV.E–F, V.G–L; Figs. 5–8 | Latency, energy, coverage, packet loss and mission completion | MIXED | 2 | Fig. 5 reports 91% task completion at 20 UAVs. Prose throughput above 90% and figure-specific modality attribution remain unresolved. Energy attribution also remains unresolved. |
| R0092 | 16 | 11–14 | V.D–I; Tables V–VIII, Figs. 5–6 | Latency, deadline satisfaction, energy, failure categories and scaling | MIXED | 0 | Table V reports mean ± SD across common-seed runs, energy in Wh and all-arrived-task satisfaction. Keep other sweeps distinct. |
| R0095 | 13 | 9–11 | 5.3–5.4; Table 2 and Figs. 7–12 | Cumulative latency, completion and decision time; scale and cache ablation | MIXED | 0 | Exact sensitivity table. The completion claim at a 1.5 s limit is from a separate experiment. |
| R0106 | 15 | 11–13 | V.B–D; Figs. 6–10 | Completion over target load and D-UAV count; explicit simulated outages | MIXED | 0 | Specific points appear in results text. Sensing workload completion is not classifier accuracy. |
| R0107 | 14 | 10–12 | VI.B–F; Figs. 4–9 and Table II | Semantic task accuracy and convergence under architecture and controller variations | MIXED | 0 | Approximate convergence values are explicit. Table II lists expert resource characteristics, not comparative task performance. |
| R0110 | 16 | 11–14 | V.B–D; Tables IV–V and Figs. 5–9 | Completion, latency/token, energy/token, TTFT and resource sensitivity | MIXED | 0 | Includes all seeded missions for completion. Timing and energy condition on completed missions and omit failures. |
| R0118 | 18 | 10–16 | VI.A–G; Tables III–XII, Figs. 3–5 | Accuracy, task completion, latency, PDR, resources and planner scaling | MIXED | 0 | Same centralized planner across Table V variants. Workload complexity and active model path differ. Modeled resources are separate. |
| R0121 | 11 | 6–8 | §6; Tables 2–4 and Figs. 1–3 | Analytical header burden, transmission time, complete delivery and quorum | MIXED | 0 | Explicit single-hop calculations; no swarm/flight measurements. Conditions include packet success assumption and quantization. |
| R0125 | 5 | 3–5 | IV.A–G; Tables I–IV and Figs. 1–3 | Worker throughput, latency, detection performance, resource heterogeneity and communication overhead | MIXED | 0 | Host emulation. Per-worker resources are fixed in the scaling experiment, so total compute varies. |
| R0137 | 14 | 10–12 | VI.A–C; Tables II–IV and Figs. 3–6 | Component accuracy/time; system inference delay, reliability and original vs completion-adjusted accuracy | MIXED | 0 | Profiles support component values. Policy outcomes mostly plotted using modeled communication, separate from physical deployment. |
| R0145 | 22 | 8, 14–20 | §3.4 and §§6.1–6.4; Figs. 4–13 | Model TTFT and TPOT; completion, processing latency and cost in path-planning scenarios | MIXED | 0 | Fig. 4 provides two labeled reference benchmark entries. They are archived outside retained study outcomes. Eligible task-level comparisons are plot-only under the extraction rule. Attribution of reference values to local measurement remains unresolved. |
| R0223 | 8 | 4–7 | §4; Tables 1–2 and Figs. 5–8 | Path/planning and collaborative task completion outcomes | MIXED | 0 | Table 2 identifies the collaborative workload. Task-level outcomes are kept as descriptive alongside the R0223 boundary flag. |
| R0292 | 6 | 4–6 | §5; Tables 1–3 and Figs. 4–6 | Tracking accuracy, loss duration and matching; on-device inference and power | MIXED | 0 | Table 3 matches recorded footage. HIL power is separate from footage-based tracking and any physical flight inference. |

Nguồn [study_characteristics.csv](<study_characteristics.csv>), [s4_study_row_sources.csv](<../../../manuscript/sn_computer_science/s4_study_row_sources.csv>), [synthesis_input_index.csv](<synthesis_input_index.csv>), [technical_architecture.tex](<../../../manuscript/ieee_journal/technical_architecture.tex>), [technical_evaluation.tex](<../../../manuscript/ieee_journal/technical_evaluation.tex>), [report_coverage.csv](<report_coverage.csv>).

## 7. Sổ 105 dòng kết quả · đơn vị, đối chứng, điều kiện, vị trí

Các nhóm dưới đây không cộng chồng. Dữ liệu được chép theo sổ RQ5. Giá trị nằm trong cột đối chứng là số gốc đi kèm và có thể lặp giữa các mục.

### Đối sánh · 51 dòng

| Mã mục | Báo cáo | Miền | Chỉ số | Giá trị | Đơn vị | Phương pháp | Đối chứng | Điều kiện và mẫu số | Môi trường | Trang | Vị trí |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R0003-Q02 | R0003 | latency | average latency | 22.67 | s | DMS | GA-uniform 26.09, GA-random 28.73, Small-only 7.25, Large-only 60.66 s | 7 VGG16 + AlexNet requests; 5 heterogeneous UAVs; Mid-Air traces | simulation | 6 | Table 1(a) |
| R0006-Q01 | R0006 | latency | inference completion time | 899 | ms | AirInfer | initial 1543 ms | co-optimization convergence example in §V.B; not Fig. 5 baseline comparison | simulation | 6 | V.B, Fig. 3(a) |
| R0006-Q02 | R0006 | reliability | critical area coverage | 87.0 | % | AirInfer | initial 47.0% | critical-area coverage; threshold 0.8; not task completion | simulation | 6 | V.B, Figs. 3(b), 4 |
| R0006-Q03 | R0006 | latency | inference latency | 527 | ms | Two-Stage AirInfer | Greedy+SCA 1292, DP+RW 1643, Joint-PSO 1239 ms | shared simulation comparison with common initialization | simulation | 7 | V.C, Fig. 5 |
| R0009-Q01 | R0009 | energy | total system energy | 1536.9 | J | DPDTS | 22.6%, 35.5%, 17.6%, 54.2% lower than DTS, RAT, EE-PPO and DPRT respectively | 50 m UAV coverage radius; modeled task processing | simulation | 9 | V.B, Fig. 5(a) |
| R0009-Q02 | R0009 | latency | mean processing delay per user | 253.7 | ms | DPDTS | reported 24.8%, 36.8%, 19.26%, 49.1% faster than other schemes | 50 m UAV coverage radius; no absolute comparator values printed in the paragraph | simulation | 9 | V.B, Fig. 5(b) |
| R0010-Q01 | R0010 | latency | relative latency reduction | 2.78 / 7.61 | % | proposed partition and assignment | CoDNN denominator | 5 UAVs, 30 VGG-16 tasks, high / low computing power respectively | simulation | 5 | V.B, Fig. 4 |
| R0014-Q01 | R0014 | latency | relative average latency reduction | 43.1 | % | ASAP 20 nodes | ASAP 4 nodes | ResNet152 and high-resolution input; 100 tasks; different devices from the separate outdoor five-UAV experiment | bench | 11 | VIII.B.1, Table III |
| R0015-Q01 | R0015 | latency | relative inference latency reduction | 4.55 | % | EECIA | DistInference | 3 UAVs, AlexNet, 72.2 Mbps | simulation | 6 | IV.B, Fig. 3(a) |
| R0015-Q02 | R0015 | latency | relative inference latency reduction on ResNet152 | 7.57 | % | EECIA | DistInference | five UAVs, 72.2 Mbps; same evaluation as AlexNet with different workload | simulation | 6 | IV.B, Fig. 3 |
| R0019-Q02 | R0019 | latency | mean total batch latency | 5.22 / 10.68 | s | proposed RL | highest / lowest device-capacity profiles | 20 LeNet requests; highest / lowest correspond to 560 / 256 profiles per p. 12 and Fig. 11 | simulation | 13 | IV, Fig. 11 |
| R0029-Q01 | R0029 | energy | relative energy reduction | 45.5 / 36.8 / 36.0 | % | DQN | RA / PSO / GA respectively | AlexNet, 700 ms deadline; simulated failures and latency constraints | simulation | 5 | IV.B, Fig. 4(a) |
| R0036-Q01 | R0036 | reliability | relative accumulated surveillance coverage improvement | 22 | % | SAC2 | Random-to-upload (RU) | 20 Mbps communication rate under the simulation conditions of Fig. 8(a); RU mean over 20 trials per setting | simulation | 12 | VI, Fig. 8(a) |
| R0054-Q03 | R0054 | reliability | active-queue admission | 85.2 ± 3.6 | % | GAT-HSMAO | No-GAT 83.1 ± 8.2%; additional ablations in table | same five-seed holdout; Student-t 95% CI; admission outcome distinct from completion | simulation | 5 | IV, Table I, Active adm. |
| R0054-Q04 | R0054 | reliability | target admission | 72.0 ± 2.8 | % | GAT-HSMAO | No-GAT 70.2 ± 4.5%; additional ablations in table | same five-seed holdout; Student-t 95% CI; target admission is a separate denominator | simulation | 5 | IV, Table I, Target adm. |
| R0058-Q01 | R0058 | accuracy | inference classification accuracy | 91.5 | % | DADAO (US) | MWBS 89.6% | simulated image classification; 1500 MHz server frequency | simulation | 20 | 6.2, Fig. 2(a) |
| R0058-Q02 | R0058 | latency | inference latency | 19 | ms | DADAO | MWBS 29 ms | simulation; 1500 MHz server frequency | simulation | 20 | 6.2, Fig. 2(b) |
| R0058-Q03 | R0058 | reliability | task success rate | approximately 0.89 | fraction | DADAO | MWBS approximately 0.84 | 13 m/s UAV speed; simulation | simulation | 22 | 6.3, Fig. 4 |
| R0059-Q02 | R0059 | latency | relative mean latency reduction | 38.3 / 28.9 / 8.3 | % | AMSM | Big-only / Random-selection / GA respectively | simulation of model switching with common partition policy | simulation | 8 | 5.2.1, Fig. 3 |
| R0064-Q01 | R0064 | latency | simulated relative average inference delay decrease | 9.28 / 16.8 / 19.54 / 20.45 / 25.62 / 39.05 | % | MAPPO-HA | MAPPO-DA, MADQN, SFSC, FFT, OEC, OLC respectively | 2 MHz uplink; 50 test episodes; report gives point-specific relative mean delay differences | simulation | 9 | 5.2.2, Fig. 7 |
| R0074-Q01 | R0074 | latency | inference latency | 8864 | ms | Orion | Edge-Solo 8047; Cloud-Edge-Opt 46522; Jupiter 11260; EdgeShard 24629 ms | Llama-2 7B, 64 sensor tokens, 1000 Mb/s inter-UAV, 200 Mb/s air-to-ground | simulation | 16 | 4.2, Fig. 4 |
| R0074-Q02 | R0074 | scalability | inference latency at 13B scale | 11,824 | ms | Orion | Cloud-Edge-Even 54,485; Cloud-Edge-Opt 53,166; Jupiter 16,870; EdgeShard 29,045 ms | Llama-2 13B at same fixed network and sensor-log length; Edge-Solo OOM | simulation | 16 | 4.2, Fig. 4 |
| R0074-Q03 | R0074 | scalability | inference latency at 70B scale | 18,665 | ms | Orion | Jupiter 27264; EdgeShard 43058 ms; other paths OOM as described pp.16–17 | Llama-2 70B and same fixed networks/64 tokens; latency conditional on successful execution | simulation | 17 | 4.2, Fig. 4 |
| R0075-Q01 | R0075 | accuracy | classification accuracy | 89.09 | % | CIDER | Full Final Exit 91.30% | CIFAR-10; fixed Table III aerial collaboration configuration; other baselines at locator | simulation | 10 | IV.B, Table III |
| R0075-Q02 | R0075 | accuracy | classification accuracy | 71.04 | % | CIDER | Full Final Exit 74.02%; COBEE 72.05% | CIFAR-100; table bounds same configuration across methods | simulation | 10 | IV.B, Table III, CIFAR-100 |
| R0075-Q03 | R0075 | communication | communication time component | 8.94 | ms | CIDER | Full Final Exit 17.90 ms | CIFAR-10; same fixed scenario; communication time, not data volume | simulation | 10 | IV.B, Table III |
| R0075-Q04 | R0075 | communication | communication time component | 8.73 | ms | CIDER | Full Final Exit 16.16 ms; COBEE 12.54 ms | CIFAR-100 same scenario; source reports time, not data volume | simulation | 10 | IV.B, Table III, CIFAR-100 |
| R0075-Q05 | R0075 | latency | routing-controlled computation plus communication latency | 26.85 | ms | CIDER | Full Final Exit 38.81 ms | CIFAR-10; excludes other sensing-to-output components and control overhead; p. 13 §IV.E | simulation | 10 | IV.B, Table III |
| R0075-Q06 | R0075 | latency | routing-controlled computation plus communication latency | 25.56 | ms | CIDER | Full Final Exit 36.71 ms; COBEE 28.40 ms | CIFAR-100; excludes other sensing-to-output components and control overhead | simulation | 10 | IV.B, Table III, CIFAR-100 |
| R0080-Q01 | R0080 | accuracy | top-1 classification accuracy | 90.4 ± 0.5 | % | Ours | GSUP 89.5 ± 0.5%; Raw-Only 89.3 ± 0.6%; Feat-Only 86.0 ± 0.8% | ResNet-18/101, synthesized CIFAR-10 inputs, 100 Mb/s; mean ± 95% Student-t CI across three seeds | simulation | 5 | IV.B, Table I |
| R0080-Q02 | R0080 | latency | mean simulated end-to-end time per sample | 120 ± 3 | ms | Ours | GSUP 117 ± 3; Raw-Only 238 ± 4; Feat-Only 89 ± 3 ms | same 100 Mb/s ResNet-18/101 arrangement; includes edge, transfer and cloud time; 95% CI across three seeds | simulation | 5 | IV.B, Table I |
| R0092-Q01 | R0092 | scalability | deadline satisfaction by fleet scale | 58.5 → 81.3 | % | DDCI | Comm-Min 56.1–77.7% | fleet sweep N=6 to N=20; model VGG-16 and reported synthetic workload | simulation | 11 | V.E, Fig. 5(a) |
| R0092-Q02 | R0092 | energy | system-total compute and communication energy | 1.477 ± 0.054 | Wh | DDCI | Comm-Min 1.502 ± 0.048 Wh | VGG-16, shared two-UAV substrate, system-total compute plus communication energy. Mean ± SD over 30 common-seed simulation episodes. No per-task energy is implied. | simulation | 13 | Table V, VGG-16, Energy (Wh); Energy overhead |
| R0092-Q03 | R0092 | energy | reported energy | 1.794 ± 0.062 | Wh | DDCI | Comm-Min 1.834 ± 0.063 Wh | YOLOv5m, same simulator and episodes; Table V uses Wh | simulation | 13 | V.D, Table V, YOLOv5m |
| R0092-Q04 | R0092 | latency | end-to-end P50 latency | 0.594 ± 0.03 | s | DDCI | Comm-Min 0.630 ± 0.03 s | VGG-16, shared two-UAV inference substrate; mean ± SD over 30 common-seed episodes; comparator policy differs | simulation | 13 | V.D, Table V |
| R0092-Q05 | R0092 | latency | end-to-end P50 latency | 0.852 ± 0.05 | s | DDCI | Comm-Min 1.075 ± 0.06 s; Local 0.852 ± 0.05 s | YOLOv5m, 30 common-seed simulation episodes; mean ± SD; local comparator not same collaborative policy | simulation | 13 | V.D, Table V, YOLOv5m |
| R0092-Q06 | R0092 | reliability | deadline satisfaction | 71.6 ± 3.4 | % | DDCI | Comm-Min 64.4 ± 4.3% | VGG-16 on matched substrate; all arrived tasks; mean ± SD over 30 common-seed episodes | simulation | 13 | V.D, Table V |
| R0092-Q07 | R0092 | reliability | deadline satisfaction | 38.6 ± 1.8 | % | DDCI | Comm-Min 26.3 ± 2.8%; Local 39.0 ± 2.0% | YOLOv5m, strict all-arrived-task denominator, mean ± SD over 30 common-seed episodes | simulation | 13 | V.D, Table V, YOLOv5m |
| R0095-Q03 | R0095 | latency | average single-decision time | 31.9287 | ms | PPO-DMCP | Layer-PPO 117.1472 ms; Prop 1.78 μs | measured decision overhead in scheme comparison, distinct from cumulative inference latency | simulation | 10 | 5.4.2, Fig. 9(c) |
| R0110-Q03 | R0110 | reliability | completed missions | 30/30 | missions per seeded set | RDI-LLM | AoI-GWO-TP 30/30; Orion-DP 22/30 | same default point; all 30 seeded missions counted | simulation | 13 | V.C, Table IV |
| R0118-Q02 | R0118 | communication | packet delivery ratio | 94.60 ± 0.98 | % | NetMoE | layer-wise 91.18 ± 1.29% | same centralized planner, 3 × 100 episodes; mean ± 95% CI | simulation | 12 | VI, Table V |
| R0118-Q03 | R0118 | latency | average latency per target | 24.26 ± 3.57 | s | NetMoE | layer-wise 28.14 ± 4.04 s | same centralized planner; 3 × 100 simulated episodes; mean ± 95% CI; Welch ns | simulation | 12 | VI, Table V |
| R0118-Q04 | R0118 | reliability | task completion rate | 90.60 ± 1.43 | % | NetMoE | layer-wise 89.33 ± 1.63% | same centralized planner, 3 × 100 episodes; mean ± 95% CI; Welch ns | simulation | 12 | VI, Table V |
| R0121-Q01 | R0121 | communication | header/encapsulation overhead share | 22.5 | % | SwarmNS-MAC L2 | L2–L7 32.0% | analytical; 200-byte payload, different stack encapsulation | analytical | 6 | 6, Fig. 1 discussion |
| R0121-Q02 | R0121 | latency | transmission time for reference tensor | 4911 | ms | SwarmNS-MAC L2 | L2–L7 5332 ms | single hop, 12 Mbit/s, 256×80×80 tensor quantized FP32 | analytical | 7 | 6, Table 3 FP32 |
| R0121-Q03 | R0121 | latency | transmission time for reference tensor | 1228 | ms | SwarmNS-MAC L2 | L2–L7 1333 ms | same tensor and one hop at 12 Mbit/s, 8 bits per element | analytical | 7 | 6, Table 3 INT8 |
| R0121-Q04 | R0121 | latency | transmission time for reference tensor | 122.8 | ms | SwarmNS-MAC L2 | L2–L7 133.5 ms | same tensor and one hop at 12 Mbit/s, 0.8 bits per element | analytical | 7 | 6, Table 3 ADT |
| R0121-Q05 | R0121 | reliability | modeled complete tensor delivery probability | 0.70 | fraction | SwarmNS-MAC L2 | L2–L7 0.57 | same INT8 reference tensor, independent frame successes at p_f = 0.9995 | analytical | 7 | 6, text below Fig. 2 |
| R0125-Q03 | R0125 | accuracy | detection F1 | 0.824 | fraction | four workers | single worker 0.829; two workers 0.827 | identical video sequences and annotations; emulated worker processes | host_emulation | 4 | IV.F, Table III |
| R0292-Q01 | R0292 | accuracy | tracking intersection over union | 0.612 | fraction | OSTrack | MixFormer 0.655; other trackers at table | recorded footage and tracker evaluation, separate from handoff | recorded_footage | 4 | 5.1, Table 1 |
| R0292-Q02 | R0292 | reliability | longest sequence lacking a valid track | 251 | frames | OSTrack | MixFormer 511 frames | same recorded-video benchmark; this row concerns tracker persistence rather than autonomous handoff availability | recorded_footage | 4 | 5.1, Table 2 |

### Mô tả · 46 dòng

| Mã mục | Báo cáo | Miền | Chỉ số | Giá trị | Đơn vị | Phương pháp | Đối chứng | Điều kiện và mẫu số | Môi trường | Trang | Vị trí |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R0003-Q01 | R0003 | accuracy | average accuracy | 87.73 | % | DMS | GA-uniform 87.73, GA-random 87.73, Small-only 84.60, Large-only 91.90% | same 7 requests; method text invokes top-5 and the AlexNet example invokes top-1 | simulation | 6 | Table 1(a) |
| R0009-Q03 | R0009 | scalability | mean processing delay per ground user at scale | 389 | ms | DPDTS | reported 20.0%, 41.2%, 24.2%, 68.5% faster than other schemes | 80 ground users; user-count sweep distinct from coverage-radius sweep | simulation | 9 | V.B, Fig. 6(b) |
| R0010-Q02 | R0010 | scalability | reported range of latency improvement | 21.1–36.1 | % | proposed partition and assignment | other benchmarks; no one-to-one denominator for range printed | task quantity sweep across AlexNet, GoogleNet and VGG-16 | simulation | 5 | V.B, Fig. 5 |
| R0015-Q03 | R0015 | scalability | solver execution time across model and UAV counts | 0.0019 / 0.0020 | s | EECIA | OPT 0.0708 / 4.2267 s | AlexNet, 3 / 5 UAVs; algorithm runtime separate from inference latency | simulation | 6 | IV.B, Table II |
| R0019-Q01 | R0019 | accuracy | constraint-satisfaction accuracy | 96.45 / 91.23 / 82.50 | % | proposed RL | network variants, no separate method at these values | LeNet / AlexNet / VGG16; constraint satisfaction, not inference top-1 | simulation | 12 | IV, Fig. 8 |
| R0038-Q01 | R0038 | accuracy | aircraft classification accuracy range | 82–88 | % | distributed CNN | complete CNN 87–92%; range dependent on sampled images | 100-image bench experiment; paired input provenance and uncertainty not established | bench | 5 | V.B.1 |
| R0038-Q02 | R0038 | latency | average initial ingestion stage time | 33 | ms/image | distributed containerized CNN | none for this stage | 100 images at 255 × 255, indoor separated devices; processing stage only | bench | 5 | V.B.1, Fig. 3 |
| R0038-Q03 | R0038 | reliability | approximate service redeployment time | approximately 40 | s | Docker Swarm recovery | no interruption comparator for redeployment time | intentional Pi disconnection at 30 s; reused Redis checkpoint on another node | bench | 5 | V.B.2 |
| R0048-Q01 | R0048 | energy | energy consumption | 778.7 / 670.8 / 596.1 | J | MAPDP | three conversion-efficiency levels | 60 UAVs; energy conversion efficiency 0.6 / 0.7 / 0.8 | simulation | 12 | Table III |
| R0048-Q02 | R0048 | latency | inference latency | 0.515 / 0.511 / 0.513 | s | MAPDP | three conversion-efficiency levels | 60 UAVs; energy conversion efficiency 0.6 / 0.7 / 0.8; values exclusively from Table III | simulation | 12 | Table III |
| R0048-Q03 | R0048 | latency | throughput at fixed 60-UAV scale by energy efficiency | 116.6 / 117.4 / 117.1 | inferences/s | MAPDP | conversion efficiency 0.6 / 0.7 / 0.8; the distinct fleet-size sweep is plotted | same simulated video analytics system at 60 UAVs; no fleet effect claimed from this row | simulation | 12 | Table III |
| R0054-Q01 | R0054 | latency | P50 / P95 decision runtime | 30.92 / 50.56 | ms | GAT-HSMAO | other methods in Fig. 3(f); exact values not stated in sentence | frozen policy; 10000 decisions per scheme; controller runtime rather than inference delay | simulation | 5 | IV, Generalization and runtime, Fig. 3(f) |
| R0054-Q02 | R0054 | reliability | completion-to-serviceable ratio | 98.8 ± 0.4 | % | GAT-HSMAO | No-GAT 99.1 ± 0.8%; additional ablations in table | holdout under five independent training seeds; Student-t 95% CI; denominator serviceable requests | simulation | 5 | IV, Table I, Comp./serv. |
| R0059-Q01 | R0059 | communication | coordination overhead estimate | 28 | bytes/step | AMSM Task UAV 1 | 4096 bytes for smallest VGG16 output; comparison of different quantities | algorithm coordination example, not measured transfer for entire system | analytical | 7 | Algorithm 3 discussion |
| R0062-Q01 | R0062 | latency | collaborative inference speed | approximately 2 | FPS | prototype collaborative inference | stage 1 normal and stage 3 recovery; no stage 1 point imported here | one UAV becomes unavailable; hardware bench | bench | 6 | Effect of UAV Unavailability, stage 2 |
| R0063-Q01 | R0063 | latency | sequence inference latency | 520 | ms | Synergy | 70B base 1450 ms; 7B draft 185 ms | source-defined inference sequence; software evaluation | simulation | 15 | 5.3.1, Table 7 |
| R0063-Q02 | R0063 | communication | modeled serialized communication rate | 11.4 | KB/s | compressed encoding | raw 45.2 KB/s | reported six-per-group software workload; excludes inference compute | simulation | 16 | 5.3.2, Table 8 |
| R0071-Q01 | R0071 | composite | weighted task-delay and energy reduction | at least 13.8 | % | LE-MHAPPO | MHAPPO | ResNet-18 partitioning under simulation V and slot-length sweeps; weighted sum cannot be disaggregated | simulation | 6 | IV, Fig. 3 |
| R0075-Q07 | R0075 | scalability | accuracy across student-model counts | 86.61 / 86.18 / 89.09 / 87.45 | % | CIDER | 2 / 3 / 4 / 5 students in table, within-method | CIFAR-10 in student-count sweep; corresponding latency 21.29 / 23.04 / 26.85 / 25.13 ms in Table IV | simulation | 11 | IV.C, Table IV |
| R0083-Q01 | R0083 | scalability | Python solver wall-clock time across sizes | 5.96 / 26.01 / 59.41 / 118.17 | s | proposed solver | no external runtime comparator | N = 5 / 10 / 15 / 20; optimization time, not per-inference latency | simulation | 6 | 3, algorithm complexity discussion |
| R0083-Q02 | R0083 | energy | reported bound on energy reduction per device | up to 90 | % | proposed policy | NN as reported | 10 UAVs with homogeneous full-capacity batteries; bound rather than average effect | simulation | 7 | 4.2, Fig. 4 |
| R0083-Q03 | R0083 | latency | reported bound on end-to-end latency reduction | up to 88 | % | proposed policy | NN and HRE as named; LO separately up to 77% | 10-UAV simulation, 100 m² area, bound across requests; individual maxima not imported | simulation | 7 | 4.2, Fig. 3 |
| R0089-Q01 | R0089 | communication | task upload ratio | 0 | % | local-only AL baseline | other upload policies are plotted | radio-resource sweep; AL sends all inference locally by design; no learned policy point taken from curves | simulation | 9 | 5.1, Fig. 4(a) |
| R0089-Q02 | R0089 | accuracy | system accuracy | around 79 | % | PLUTU | other schemes plotted; no matched absolute point extracted | simulated local compute sweep; source says sufficient drone compute without assigning an exact operating point | simulation | 10 | 5.3, Fig. 6(b) |
| R0090-Q02 | R0090 | latency | reported average latency reduction | ~60 | % | AeroAgriNet | cloud-based solutions; absolute comparator not given in this claim | explicitly stated as simulation; result not assigned to the field prototype | simulation | 5 | Overview before §V |
| R0090-Q04 | R0090 | reliability | task completion under emulated packet loss | above 93 | % | AeroAgriNet | none for this explicit bound | NS-3 emulated packet loss; missing precise denominator and loss level in this claim | emulation | 5 | Overview before §V |
| R0090-Q05 | R0090 | scalability | task completion rate | 91 | % | AeroAgriNet | Cloud-Based and Traditional are labeled separately in Fig. 5 | 20 UAVs in the fleet-size sweep. Rate denotes the share of tasks completed within a mission. Figure-specific evaluation modality is unassigned. | mixed_unspecified | 5 | Fig. 5, 20-UAV column; Performance Parameters; V.H |
| R0095-Q01 | R0095 | latency | cumulative inference latency | 21.017 / 19.377 / 19.539 / 20.428 / 19.278 | s | PPO-DMCP | weight settings (0.5,1), (1,0.5), (1,1), (1,2), (2,1) | sensitivity experiment with reward weights alpha/beta; cumulative latency rather than decision time | simulation | 9 | Table 2 |
| R0095-Q02 | R0095 | reliability | task completion rate | 100 / 100 / 100 / 96.5 / 98.5 | % | PPO-DMCP | same alpha/beta settings listed for latency | reward-weight sensitivity; not the deadline comparison in Fig. 9 | simulation | 9 | Table 2 |
| R0095-Q04 | R0095 | reliability | task completion rate | 100 | % | PPO-DMCP | baselines in figure; exact absolute rates not annotated there | maximum completion time 1.5 s; distinct from the alpha/beta sensitivity table | simulation | 10 | 5.4.2, Fig. 9(b) |
| R0106-Q01 | R0106 | reliability | group target sensing task completion at eight simulated unavailable UAVs | 100 | % | proposed scheduling method | alternate splitting schemes; exact comparator points are plotted | N_FU_TOTAL = 8 in the maximum-unavailable-UAV sweep; distinct from Fig. 10 mission case | simulation | 11 | V.B, Fig. 6(a) |
| R0106-Q02 | R0106 | reliability | group target sensing task completion | 100 / 94.68 / 80.54 | % | proposed scheduling method | no failure / one failed UAV / two failed UAVs | 20-s modeled mission; failure at 10 s; task completion covers sensing and inference | simulation | 12 | V.D, Fig. 10 |
| R0107-Q01 | R0107 | accuracy | training-stage task accuracy | approximately 0.82 / nearly 0.90 | fraction | SFT then RL | SFT stage reference and later two-stage training respectively; intermediate dip | training/convergence in software, different stages; not external test-set comparison | simulation | 10 | VI.B.1, Fig. 4 |
| R0110-Q01 | R0110 | energy | energy per token among successful missions | ≈30 | J/token | RDI-LLM | AoI-GWO-TP ≈330; Orion-DP ≈68 J/token | same default point, conditional on completion | simulation | 13 | V.C, Table IV |
| R0110-Q02 | R0110 | latency | latency per token among successful missions | ≈0.8 | s/token | RDI-LLM | AoI-GWO-TP ≈2.6; Orion-DP ≈0.3 s/token | Llama-2-70B, N=16, −90 dBm, 40 MHz, 30 seeds; conditioning differs with each method's completion | simulation | 13 | V.C, Table IV |
| R0118-Q01 | R0118 | accuracy | per-task top-1 accuracy | 94.21 | % | NetMoE | layer-wise 90.46%; iso-difficulty monolith 96.61% separately identified | CIFAR-100 in four domains; specialist active path and monolith have differing cost and difficulty | simulation | 11 | VI, Table IV |
| R0118-Q05 | R0118 | scalability | planner and hop-matrix wall-clock time | 0.57 / 12.17 | ms per control step | NetMoE | N=6 / N=50; within-method scale endpoints | fixed workload; 500 ms control step; single-threaded measurements separate from target latency | simulation | 16 | VI.H, Table XIV |
| R0125-Q02 | R0125 | scalability | throughput across worker counts | 12.8 / 18.1 / 22.4 | FPS | 2 / 3 / 4 worker processes | single four-thread worker baseline; same host | four threads per worker and fixed input; results combine number of workers and total thread budget | host_emulation | 3 | IV.B, Fig. 1 |
| R0125-Q04 | R0125 | communication | network transfer component per frame | 4.1 | ms | four workers | no same metric comparator; 9.3% reported share of frame processing | workstation emulation, four-worker processing-time breakdown | host_emulation | 5 | IV.G, Table IV |
| R0137-Q01 | R0137 | accuracy | reported original accuracy across resolution settings | 0.4256 / 0.4098 / 0.3911 / 0.3845 / 0.3508 | fraction | Faster R-CNN MobileNet 320 | 1080p / 720p / 480p / 360p / 240p within same model | component profile used by system; not completion-adjusted accuracy of offloading | component_profile | 10 | VI.A, Table II |
| R0137-Q02 | R0137 | latency | component computing time at 1080p | 0.451 / 0.032 | s | Faster R-CNN MobileNet 320 | UAV device / EC server profiles; hardware differs | component profiling, excludes network and end-to-end policy latency | component_profile | 10 | VI.A, Tables III–IV |
| R0223-Q01 | R0223 | latency | plan-response time | 1.97 | s | Centralization | Parallelism 1.69, Distribution 1.71, Master 4.56 s | same Wind Farm scenario; planner-response time, no isolated model-execution result | software_scenario | 7 | 4.2, Table 2 |
| R0223-Q02 | R0223 | reliability | coordinated task success | 95.1 | % | Centralization | Parallelism 88.5%, Distribution 69.4%, Master 94.2% | Wind Farm scenario; task-level planner outcomes, no isolated inference timing | software_scenario | 7 | 4.2, Table 2 |
| R0292-Q03 | R0292 | latency | end-to-end processing-loop rate | 4–5 | Hz | OSTrack HIL loop | none | image capture through trajectory adjustment in 180-second system test; excludes separate flight controller loop | bench | 5 | 5.2, Fig. 5 HIL discussion |
| R0292-Q04 | R0292 | reliability | target coverage at matched template padding | 82.98 | % | two-stage cross-view matching, 70 px | 30 px 68.37%; 50 px 80.21%; different template rather than independent system | recorded cross-view footage; handoff matching outcome; no live fleet reliability estimate | recorded_footage | 5 | 5.2, Table 3 |
| R0292-Q05 | R0292 | energy | average measured power | 7.4 | W | reported flight-compute setup | no comparator; peak 8.9 W reported separately | HIL with ROS flight node and MAVROS; no outdoor swarm power measurement | bench | 6 | 5.2, Fig. 5(b–d) hardware-in-the-loop discussion |

### Đang treo · 3 dòng

| Mã mục | Báo cáo | Miền | Chỉ số | Giá trị | Đơn vị | Phương pháp | Đối chứng | Điều kiện và mẫu số | Môi trường | Trang | Vị trí |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R0080-Q03 | R0080 | scalability | accuracy differences as stated in prose at 20 UAVs | 0.9 / 1.5 | % as written | Ours | GSUP in prose (GDUP in legend) / Raw-Only | ResNet-18/101 at 100 MHz. Difference scale and GSUP/GDUP correspondence unresolved. Table I uses 100 Mbps. | simulation | 6 | IV.C, Fig. 3 |
| R0090-Q01 | R0090 | energy | reported energy savings per mission | 22–27 | % | AeroAgriNet | cloud-based alternatives | flight plus compute energy; attribution to simulator vs prototype remains unclear | mixed_unspecified | 5 | V.I, Fig. 6 |
| R0090-Q03 | R0090 | latency | average edge inference time | 85 | ms | AeroAgriNet lightweight CNN | cloud-server processing delay over 800 ms includes network round trips | Raspberry Pi/Edge TPU component path; modalities and time boundaries are unequal | mixed_unspecified | 5 | V.J, Fig. 7 |

### Tham chiếu chéo · 3 dòng

| Mã mục | Báo cáo | Miền | Chỉ số | Giá trị | Đơn vị | Phương pháp | Đối chứng | Điều kiện và mẫu số | Môi trường | Trang | Vị trí |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R0014-Q02 | R0014 | scalability | latency across resource scale | 43.1 | % | ASAP 20 nodes | ASAP 4 nodes | same ResNet152 result; see latency row for measurement boundary | bench | 11 | VIII.B.1, Table III |
| R0062-Q02 | R0062 | reliability | inference continued after single node became unavailable | approximately 2 | FPS | prototype collaborative inference | no independent outage comparator | same single-node failure; continued execution, not an availability percentage | bench | 6 | Effect of UAV Unavailability |
| R0125-Q01 | R0125 | latency | video inference throughput | 12.8 | FPS | two worker processes | 6.9 FPS, one four-thread worker (Table I); 1.85× as reported | YOLO11m, 1080p video, two workstation-emulated workers at four threads each versus one at four threads. Cross-reference R0125-Q02. Table I separately reports 12.8 FPS for one worker at 16 threads. | host_emulation | 3 | IV.A, Table I (4-thread baseline), and IV.B, Fig. 1 |

### Số tham chiếu · 2 dòng

| Mã mục | Báo cáo | Miền | Chỉ số | Giá trị | Đơn vị | Phương pháp | Đối chứng | Điều kiện và mẫu số | Môi trường | Trang | Vị trí |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R0145-Q01 | R0145 | latency | reference time to first token | 0.68 / 0.19 | s | DeepSeek-R1-Distill-Llama-8B / LLaMA-3.2-3B | No matched runtime comparison between deployment roles | Reference benchmark data for the selected models, per Fig. 4 and the external platform cited as [3] in §3.4. Local hardware, attribution to local measurement, and repeated trials are unverified. | reference_benchmark | 15 | §3.4 (p. 8) and §6.2, Fig. 4 (p. 15) |
| R0145-Q02 | R0145 | latency | reference time per output token | 1/53 / 1/246 | s | DeepSeek-R1-Distill-Llama-8B / LLaMA-3.2-3B | No matched runtime comparison between deployment roles | Reference benchmark data for the selected models, per Fig. 4 and the external platform cited as [3] in §3.4. Local hardware, attribution to local measurement, and repeated trials are unverified. | reference_benchmark | 15 | §3.4 (p. 8) and §6.2, Fig. 4 (p. 15) |

Nguồn [outcomes.csv](<outcomes.csv>).

## 8. Ma trận 460 đánh giá và vị trí nguồn

Mỗi ô là một đánh giá cuối. Dưới ma trận là vị trí nguồn khớp với đánh giá cuối. Một ô có thể có nhiều vị trí, nên tổng số dòng trong sổ lý do gốc không bằng 460.

| Báo cáo | Nghiên cứu | D01 | D02 | D03 | D04 | D05 | D06 | D07 | D08 | D09 | D10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R0001 | S001 | YES | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | NOT_REPORTED | PARTIAL |
| R0002 | S002 | YES | YES | PARTIAL | PARTIAL | YES | PARTIAL | PARTIAL | PARTIAL | NOT_REPORTED | PARTIAL |
| R0003 | S003 | YES | YES | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | YES | NOT_REPORTED | PARTIAL |
| R0006 | S004 | YES | YES | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | NOT_REPORTED | PARTIAL |
| R0009 | S005 | YES | YES | PARTIAL | PARTIAL | YES | PARTIAL | PARTIAL | YES | NOT_REPORTED | PARTIAL |
| R0010 | S006 | YES | YES | PARTIAL | PARTIAL | YES | PARTIAL | PARTIAL | PARTIAL | NOT_REPORTED | PARTIAL |
| R0014 | S026 | YES | PARTIAL | PARTIAL | PARTIAL | YES | PARTIAL | PARTIAL | YES | PARTIAL | PARTIAL |
| R0015 | S007 | YES | YES | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | NOT_REPORTED | PARTIAL |
| R0019 | S008 | YES | YES | PARTIAL | PARTIAL | YES | PARTIAL | PARTIAL | PARTIAL | NOT_REPORTED | PARTIAL |
| R0022 | S009 | YES | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | YES | NOT_REPORTED | PARTIAL |
| R0029 | S010 | YES | YES | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | NOT_REPORTED | PARTIAL |
| R0036 | S027 | YES | YES | PARTIAL | PARTIAL | YES | PARTIAL | PARTIAL | YES | NOT_REPORTED | PARTIAL |
| R0038 | S028 | YES | PARTIAL | PARTIAL | PARTIAL | YES | PARTIAL | PARTIAL | PARTIAL | NOT_REPORTED | PARTIAL |
| R0043 | S029 | YES | YES | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | NOT_REPORTED | PARTIAL |
| R0044 | S011 | YES | YES | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | NOT_REPORTED | NOT_REPORTED |
| R0045 | S012 | YES | YES | PARTIAL | PARTIAL | YES | PARTIAL | PARTIAL | PARTIAL | NOT_REPORTED | PARTIAL |
| R0048 | S013 | YES | YES | PARTIAL | PARTIAL | YES | PARTIAL | PARTIAL | YES | NOT_REPORTED | PARTIAL |
| R0054 | S014 | YES | YES | PARTIAL | PARTIAL | YES | YES | YES | YES | NOT_REPORTED | PARTIAL |
| R0058 | S030 | YES | YES | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | NOT_REPORTED | NOT_REPORTED |
| R0059 | S015 | YES | YES | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | YES | NOT_REPORTED | YES |
| R0062 | S016 | YES | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | NOT_REPORTED | PARTIAL |
| R0063 | S017 | YES | YES | PARTIAL | PARTIAL | YES | PARTIAL | PARTIAL | YES | PARTIAL | YES |
| R0064 | S031 | YES | YES | YES | PARTIAL | PARTIAL | PARTIAL | PARTIAL | YES | NOT_REPORTED | YES |
| R0068 | S018 | YES | YES | PARTIAL | PARTIAL | YES | PARTIAL | PARTIAL | PARTIAL | NOT_REPORTED | PARTIAL |
| R0071 | S019 | YES | YES | PARTIAL | PARTIAL | YES | PARTIAL | PARTIAL | PARTIAL | NOT_REPORTED | PARTIAL |
| R0073 | S020 | YES | YES | PARTIAL | PARTIAL | YES | PARTIAL | PARTIAL | YES | NOT_REPORTED | YES |
| R0074 | S021 | YES | YES | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | NO | PARTIAL | YES |
| R0075 | S032 | YES | YES | YES | YES | YES | PARTIAL | PARTIAL | YES | NOT_REPORTED | PARTIAL |
| R0077 | S033 | YES | YES | PARTIAL | YES | PARTIAL | YES | PARTIAL | YES | NOT_REPORTED | PARTIAL |
| R0080 | S034 | YES | YES | PARTIAL | YES | YES | PARTIAL | PARTIAL | PARTIAL | NOT_REPORTED | PARTIAL |
| R0082 | S047 | YES | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | NOT_REPORTED | PARTIAL |
| R0083 | S022 | YES | YES | PARTIAL | PARTIAL | YES | PARTIAL | PARTIAL | PARTIAL | NOT_REPORTED | PARTIAL |
| R0089 | S023 | YES | YES | PARTIAL | PARTIAL | YES | PARTIAL | PARTIAL | PARTIAL | NO | PARTIAL |
| R0090 | S035 | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | NOT_REPORTED | NOT_REPORTED |
| R0092 | S036 | YES | YES | YES | YES | YES | YES | YES | YES | YES | PARTIAL |
| R0095 | S024 | YES | YES | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | YES | NOT_REPORTED | PARTIAL |
| R0106 | S037 | YES | YES | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | NOT_REPORTED | PARTIAL |
| R0107 | S038 | YES | YES | PARTIAL | PARTIAL | YES | PARTIAL | PARTIAL | YES | NOT_REPORTED | PARTIAL |
| R0110 | S039 | YES | YES | PARTIAL | YES | PARTIAL | YES | YES | YES | NOT_REPORTED | PARTIAL |
| R0118 | S041 | YES | YES | YES | PARTIAL | YES | PARTIAL | PARTIAL | YES | YES | PARTIAL |
| R0121 | S025 | YES | YES | PARTIAL | YES | YES | YES | PARTIAL | YES | NOT_REPORTED | PARTIAL |
| R0125 | S042 | YES | YES | PARTIAL | PARTIAL | YES | PARTIAL | PARTIAL | PARTIAL | NOT_REPORTED | PARTIAL |
| R0137 | S043 | YES | YES | PARTIAL | PARTIAL | YES | PARTIAL | PARTIAL | YES | NOT_REPORTED | PARTIAL |
| R0145 | S044 | YES | YES | PARTIAL | PARTIAL | YES | PARTIAL | PARTIAL | PARTIAL | NOT_REPORTED | PARTIAL |
| R0223 | S045 | YES | YES | PARTIAL | PARTIAL | YES | PARTIAL | PARTIAL | PARTIAL | NOT_REPORTED | PARTIAL |
| R0292 | S046 | YES | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | PARTIAL | NOT_REPORTED | PARTIAL |

| Báo cáo | Miền | Đánh giá cuối | Trang/mục khớp |
| --- | --- | --- | --- |
| R0001 | D01 | YES | 1 / II; 2 / II.D |
| R0001 | D02 | PARTIAL | 2 / II.D; 2 / II.E; 3 / III.A |
| R0001 | D03 | PARTIAL | 3 / III.A |
| R0001 | D04 | PARTIAL | 3 / III.A Simulation Setup |
| R0001 | D05 | PARTIAL | 2 / II.E PPO-Based Online Orchestration; 3 / III.A Simulation Setup |
| R0001 | D06 | PARTIAL | 3 / III.A |
| R0001 | D07 | PARTIAL | 2 / II.B Latency Model; 3 / III.A Simulation Setup |
| R0001 | D08 | PARTIAL | 3 / III.A Simulation Setup |
| R0001 | D09 | NOT_REPORTED | 3 / III.A Simulation Setup; 3 / IV. ACKNOWLEDGEMENTS and REFERENCES |
| R0001 | D10 | PARTIAL | 2 / II.B Latency Model; 3 / III.A-IV and front matter; 3 / IV. ACKNOWLEDGEMENTS |
| R0002 | D01 | YES | 2 / II. SCHEMA OF PROMISE; 6 / VI. PDBH-BASED SOLUTION |
| R0002 | D02 | YES | 3 / III.B UAV Migration Model; 5 / V.A Problem Formulation |
| R0002 | D03 | PARTIAL | 5 / IV.B; 7 / VII.A; 7 / VII.A (Fig. 2(b)) |
| R0002 | D04 | PARTIAL | 7 / VII.B Evaluation of Promise |
| R0002 | D05 | YES | 5 / V.A Problem Formulation; 8 / VII.B Evaluation of Promise, Figs. 3-5 |
| R0002 | D06 | PARTIAL | 7 / VII.A Experimental Settings; 8 / VII.B Evaluation of Promise, Figs. 3-5 |
| R0002 | D07 | PARTIAL | 7 / VII.A |
| R0002 | D08 | PARTIAL | 7 / VII.A; 8 / VII.B; 9 / VIII |
| R0002 | D09 | NOT_REPORTED | 7 / VII.A; 9 / VIII and end matter |
| R0002 | D10 | PARTIAL | 9 / ACKNOWLEDGEMENT; 9 / ACKNOWLEDGEMENT and front matter; 9 / VIII. CONCLUSION |
| R0003 | D01 | YES | 2 / III; 4 / IV |
| R0003 | D02 | YES | 3 / III.C Problem Formulation; 4 / III.C Problem Formulation |
| R0003 | D03 | PARTIAL | 5 / V.A Simulation Settings |
| R0003 | D04 | PARTIAL | 5 / V.A Simulation Settings |
| R0003 | D05 | PARTIAL | 3 / III. SYSTEM MODEL; 5 / V.A Simulation Settings |
| R0003 | D06 | PARTIAL | 6 / V.B Results Analysis; 6 / V.B Results Analysis, Figs. 2-3 and Table 1 |
| R0003 | D07 | PARTIAL | 2 / III; 5 / V.A |
| R0003 | D08 | YES | 6 / V.B Results Analysis; 7 / VI. CONCLUSIONS |
| R0003 | D09 | NOT_REPORTED | 5 / V.A Simulation Settings; 7 / VI. CONCLUSIONS and ACKNOWLEDGEMENT |
| R0003 | D10 | PARTIAL | 7 / ACKNOWLEDGEMENT; 7 / ACKNOWLEDGEMENT and front matter; 7 / VI. CONCLUSIONS |
| R0006 | D01 | YES | 1 / I. INTRODUCTION; 4 / IV. SOLUTION |
| R0006 | D02 | YES | 3 / III.A Energy Consumption Model; 4 / III.B Problem Formulation |
| R0006 | D03 | PARTIAL | 6 / V.A Experimental Setup |
| R0006 | D04 | PARTIAL | 6 / V.A Experimental Setup |
| R0006 | D05 | PARTIAL | 6 / V.B Effectiveness of the Proposed Algorithm; 7 / V.C-D, Figs. 5-6 |
| R0006 | D06 | PARTIAL | 6 / V.A Experimental Setup; 7 / V.C-D, Figs. 5-6 |
| R0006 | D07 | PARTIAL | 2 / III.A; 3 / III.A; 6 / V |
| R0006 | D08 | PARTIAL | 6 / §V.B, Fig. 3b, critical-area coverage for the five-UAV ten-layer simulation; 6 / §V.B, coverage description after Fig. 4 |
| R0006 | D09 | NOT_REPORTED | 6 / V.A Experimental Setup; 8 / VI. CONCLUSION and ACKNOWLEDGMENT |
| R0006 | D10 | PARTIAL | 6 / V. EXPERIMENTAL EVALUATION; 8 / ACKNOWLEDGMENT; 8 / VI. CONCLUSION and front matter |
| R0009 | D01 | YES | 3 / III. SYSTEM MODEL AND PROBLEM FORMULATION; 5 / IV. ALGORITHM DESIGN |
| R0009 | D02 | YES | 3 / III; 4 / III; 5 / III |
| R0009 | D03 | PARTIAL | 8 / V. SIMULATION RESULTS, Table I; 8 / V.A Simulation Settings |
| R0009 | D04 | PARTIAL | 8 / V.A; 8 / V.B |
| R0009 | D05 | YES | 4 / III; 8 / V.B; 9 / V.B |
| R0009 | D06 | PARTIAL | 8 / V.B Performance Evaluation; 9 / V.B Performance Evaluation, Figs. 5-7 |
| R0009 | D07 | PARTIAL | 10 / VI; 3 / III |
| R0009 | D08 | YES | 10 / VI. CONCLUSION |
| R0009 | D09 | NOT_REPORTED | 10 / VI. CONCLUSION and end matter; 8 / V.A Simulation Settings |
| R0009 | D10 | PARTIAL | 1 / Title Footnote; 10 / VI. CONCLUSION; 11 / End matter and Title Footnote |
| R0010 | D01 | YES | 2 / III.A System Model; 3 / III.B Problem Formulation; 3 / IV. SOLUTION |
| R0010 | D02 | YES | 2 / III.A System Model; 3 / III.B Problem Formulation |
| R0010 | D03 | PARTIAL | 5 / V.A Simulation Settings; 5 / V.A–V.B Simulation Settings and Results Analysis; 5 / V.B Results Analysis |
| R0010 | D04 | PARTIAL | 5 / V.A Simulation Settings; 5 / V.A–V.B Simulation Settings and Results Analysis; 5 / V.B Results Analysis |
| R0010 | D05 | YES | 3 / III.B Problem Formulation; 5 / V.B Results Analysis |
| R0010 | D06 | PARTIAL | 5 / V.A–V.B Simulation Settings and Results Analysis; 5 / V.B Results Analysis, Fig. 3; 6 / V.B Results Analysis, Fig. 5 |
| R0010 | D07 | PARTIAL | 2 / III.A System Model; 5 / V.A Simulation Settings; 6 / VI. CONCLUSION |
| R0010 | D08 | PARTIAL | 6 / VI. CONCLUSION |
| R0010 | D09 | NOT_REPORTED | 5 / V.A Simulation Settings; 6 / VI. CONCLUSION and ACKNOWLEDGEMENT |
| R0010 | D10 | PARTIAL | 6 / ACKNOWLEDGEMENT; 6 / ACKNOWLEDGEMENT and front/end matter; 6 / VI. CONCLUSION |
| R0014 | D01 | YES | 4 / Section III |
| R0014 | D02 | PARTIAL | 6 / Section IV-A; 6 / Section IV-B |
| R0014 | D03 | PARTIAL | 10 / Section VIII-A; 11 / Section VIII-A |
| R0014 | D04 | PARTIAL | 11 / Section VIII.A, DL Models; 11 / Section VIII.B, Overall Performance |
| R0014 | D05 | YES | 11 / Section VIII-B; 12 / Section VIII-B |
| R0014 | D06 | PARTIAL | 11 / Section VIII-B; 14 / Section VIII-E |
| R0014 | D07 | PARTIAL | 10 / Section VIII-A; 11 / Section VIII-A |
| R0014 | D08 | YES | 15 / Section IX |
| R0014 | D09 | PARTIAL | 11 / Section VIII.A, Source Data; 3 / Section I, Introduction; 9 / Section VII, Implementation |
| R0014 | D10 | PARTIAL | 1 / Section I; 15 / Section IX; 17 / Biographies |
| R0015 | D01 | YES | 3 / III.A System Model; 4 / III.B Problem Formulation; 5 / III.C Online Heuristic |
| R0015 | D02 | YES | 4 / III.B Problem Formulation; 6 / IV.A Simulation Settings |
| R0015 | D03 | PARTIAL | 6 / IV.A Simulation Settings; 6 / IV.B Results Analysis |
| R0015 | D04 | PARTIAL | 6 / IV.A Simulation Settings; 6 / IV.A–IV.B Simulation Settings and Results Analysis; 6 / IV.B Results Analysis |
| R0015 | D05 | PARTIAL | 4 / III.B Problem Formulation; 6 / IV.B Results Analysis, Table II; 7 / IV.B Results Analysis |
| R0015 | D06 | PARTIAL | 6 / IV.A–IV.B Simulation Settings and Results Analysis; 7 / IV.B Results Analysis, Fig. 4; 7 / IV.B Results Analysis, Fig. 5 |
| R0015 | D07 | PARTIAL | 6 / IV.A Simulation Settings; 7 / V. CONCLUSION |
| R0015 | D08 | PARTIAL | 6 / IV.B Results Analysis; 7 / IV.B Results Analysis; 7 / V. CONCLUSION |
| R0015 | D09 | NOT_REPORTED | 6 / IV.A Simulation Settings; 7 / V. CONCLUSION and ACKNOWLEDGEMENT |
| R0015 | D10 | PARTIAL | 7 / ACKNOWLEDGEMENT; 7 / ACKNOWLEDGEMENT and front/end matter; 7 / V. CONCLUSION |
| R0019 | D01 | YES | 4 / III.A System Model; 7 / III.C Reinforcement Learning |
| R0019 | D02 | YES | 5 / III.A System Model; 6 / III.B Problem Formulation |
| R0019 | D03 | PARTIAL | 11 / IV. SIMULATION RESULTS AND ANALYSIS; 11 / IV. SIMULATION RESULTS AND ANALYSIS, Table II |
| R0019 | D04 | PARTIAL | 10 / IV. SIMULATION RESULTS AND ANALYSIS; 14 / IV. SIMULATION RESULTS AND ANALYSIS |
| R0019 | D05 | YES | 11 / IV. SIMULATION RESULTS AND ANALYSIS |
| R0019 | D06 | PARTIAL | 11 / IV. SIMULATION RESULTS AND ANALYSIS; 11 / IV. SIMULATION RESULTS AND ANALYSIS, Fig. 4; 13 / IV. SIMULATION RESULTS AND ANALYSIS, Fig. 13 |
| R0019 | D07 | PARTIAL | 15 / V. CONCLUSION; 5 / III.A System Model; 5 / III.A System Model, Eq. (5) |
| R0019 | D08 | PARTIAL | 11 / IV. SIMULATION RESULTS AND ANALYSIS; 15 / V. CONCLUSION |
| R0019 | D09 | NOT_REPORTED | 10 / III.C.5 PPO Algorithm; IV. SIMULATION RESULTS AND ANALYSIS; 11 / IV. SIMULATION RESULTS AND ANALYSIS; 15 / ACKNOWLEDGMENT; 15 / V. CONCLUSION; 9 / III.C.4 RL Agent Design; III.C.5 PPO Algorithm |
| R0019 | D10 | PARTIAL | 1 / Title Footnote; 15 / ACKNOWLEDGMENT and front/end matter; 15 / V. CONCLUSION |
| R0022 | D01 | YES | 2 / II. SYSTEM MODEL; 3 / III.A Architecture |
| R0022 | D02 | PARTIAL | 2 / II.B Collaborative UAV Swarm Framework; 3 / II.D Problem Formulation; 6 / IV. PERFORMANCE EVALUATION |
| R0022 | D03 | PARTIAL | 5 / III.C–IV Algorithm and Performance Evaluation; 5 / IV. PERFORMANCE EVALUATION; 5 / IV. PERFORMANCE EVALUATION, Table I |
| R0022 | D04 | PARTIAL | 5 / IV. PERFORMANCE EVALUATION |
| R0022 | D05 | PARTIAL | 3 / II.D Problem Formulation; 5 / IV. PERFORMANCE EVALUATION, Figs. 4–5; 6 / IV. PERFORMANCE EVALUATION, Fig. 6 |
| R0022 | D06 | PARTIAL | 5 / IV. PERFORMANCE EVALUATION; 5 / IV. PERFORMANCE EVALUATION, Fig. 3; 6 / IV. PERFORMANCE EVALUATION, Fig. 6 |
| R0022 | D07 | PARTIAL | 5 / IV. PERFORMANCE EVALUATION; 6 / V. CONCLUSION |
| R0022 | D08 | YES | 5 / IV. PERFORMANCE EVALUATION; 6 / V. CONCLUSION |
| R0022 | D09 | NOT_REPORTED | 5 / IV. PERFORMANCE EVALUATION; 6 / V. CONCLUSION and ACKNOWLEDGMENT |
| R0022 | D10 | PARTIAL | 6 / ACKNOWLEDGMENT; 6 / ACKNOWLEDGMENT and front/end matter; 6 / V. CONCLUSION |
| R0029 | D01 | YES | 2 / II. SYSTEM MODEL; 3 / II.A Reliability Model; 4 / II.C Problem Formulation |
| R0029 | D02 | YES | 3 / II.A Reliability Model; 3 / II.B Latency Model; 4 / II.C Problem Formulation |
| R0029 | D03 | PARTIAL | 5 / III–IV.A Algorithm and Simulation Setup; 5 / IV.A Simulation Setup |
| R0029 | D04 | PARTIAL | 5 / IV.A Simulation Setup; 5 / IV.A–IV.B Simulation Setup and Experiments Analysis |
| R0029 | D05 | PARTIAL | 4 / II.C Problem Formulation; 5 / IV.B Experiments Analysis, Fig. 4; 5 / IV.B Experiments Analysis, Figs. 4–5 |
| R0029 | D06 | PARTIAL | 5 / IV.A–IV.B Simulation Setup and Experiments Analysis; 5 / IV.B Experiments Analysis, Fig. 4; 5 / IV.B Experiments Analysis, Fig. 5 |
| R0029 | D07 | PARTIAL | 3 / II.A Reliability Model; 5 / IV.A Simulation Setup |
| R0029 | D08 | PARTIAL | 6 / V. CONCLUSION |
| R0029 | D09 | NOT_REPORTED | 5 / IV.A Simulation Setup; 6 / V. CONCLUSION and ACKNOWLEDGMENT |
| R0029 | D10 | PARTIAL | 6 / ACKNOWLEDGMENT; 6 / ACKNOWLEDGMENT and front/end matter; 6 / V. CONCLUSION |
| R0036 | D01 | YES | 3 / Section III; 5 / Section III-A |
| R0036 | D02 | YES | 5 / Section III-B; 6 / Section III-C |
| R0036 | D03 | PARTIAL | 10 / Section VI, Performance Evaluation; 8 / Section V.B, Scene-Adaptive Accuracy Profiler |
| R0036 | D04 | PARTIAL | 10 / Section VI; 12 / Section VI |
| R0036 | D05 | YES | 12 / Section VI, Performance Evaluation; 5 / Section III.C, Problem Formulation |
| R0036 | D06 | PARTIAL | 12 / Section VI, Performance Evaluation |
| R0036 | D07 | PARTIAL | 10 / Section VI |
| R0036 | D08 | YES | 13 / Section VII |
| R0036 | D09 | NOT_REPORTED | 10 / Section VI; 13 / Section VII |
| R0036 | D10 | PARTIAL | 1 / Page 1 footnote; 13 / Pages 13-16, Appendix, References, and Biographies; 13 / Section VII, Conclusion and Future Work |
| R0038 | D01 | YES | 3 / Section III-B; 3 / Section IV-A |
| R0038 | D02 | PARTIAL | 4 / Section IV-C; 5 / Section V-A |
| R0038 | D03 | PARTIAL | 3 / Section III.B, System Model; 5 / Section V.A, Experimental Setup |
| R0038 | D04 | PARTIAL | 5 / Section V.B.1, Inference Time; 5 / Section V.B.2, System Robustness |
| R0038 | D05 | YES | 5 / Section V-B1; 5 / Section V-B2 |
| R0038 | D06 | PARTIAL | 5 / Section V-B1; 5 / Section V-B2 |
| R0038 | D07 | PARTIAL | 5 / Section V-A; 5 / Section V-B1 |
| R0038 | D08 | PARTIAL | 5 / Section V.B.2, System Robustness; 6 / Section VI, Conclusion |
| R0038 | D09 | NOT_REPORTED | 5 / Section V.B.1, Inference Time; 6 / Section VI, Acknowledgment, and References |
| R0038 | D10 | PARTIAL | 6 / Acknowledgment; 6 / Acknowledgment and References; 6 / Section VI, Conclusion |
| R0043 | D01 | YES | 2 / Section II-A; 2 / Section II-B |
| R0043 | D02 | YES | 2 / Section II-A; 3 / Section II-C |
| R0043 | D03 | PARTIAL | 5 / Section IV.A, Simulation Setup; 5 / Table I and Section IV.A, Simulation Setup |
| R0043 | D04 | PARTIAL | 5 / Section IV-A; 5 / Section IV-B |
| R0043 | D05 | PARTIAL | 3 / Section II-C; 6 / Section V |
| R0043 | D06 | PARTIAL | 5 / Section IV.B, Experiment Result; 6 / Figure 3, Section IV.B |
| R0043 | D07 | PARTIAL | 2 / Section II-A; 5 / Section IV-A |
| R0043 | D08 | PARTIAL | 6 / Section V |
| R0043 | D09 | NOT_REPORTED | 5 / Section IV.A, Simulation Setup; 6 / Section V, Acknowledgment, and References |
| R0043 | D10 | PARTIAL | 6 / Acknowledgment; 6 / End matter, Page 6; 6 / Section V, Conclusion |
| R0044 | D01 | YES | 2 / II.A System Overview; 3 / II.C DNN Partitioning and Offloading |
| R0044 | D02 | YES | 2 / II.B Relibility-Guaranteed Communication; 3 / II.C.1 Offload to UAV; 4 / II.C DNN Partitioning and Offloading |
| R0044 | D03 | PARTIAL | 6 / IV.A Simulation Setup and Pameters |
| R0044 | D04 | PARTIAL | 7 / IV.A Simulation Setup and Pameters; 7 / IV.B Numerical Results |
| R0044 | D05 | PARTIAL | 5 / III.C Joint optimization of two subproblems; 7 / IV.B Numerical Results |
| R0044 | D06 | PARTIAL | 7 / IV.B Numerical Results, Figs. 3-7; 8 / IV.B Numerical Results, Fig. 8 |
| R0044 | D07 | PARTIAL | 2 / II.B Relibility-Guaranteed Communication; 6 / IV.A Simulation Setup and Pameters |
| R0044 | D08 | PARTIAL | 7 / IV.B Numerical Results; 8 / V. CONCLUSION |
| R0044 | D09 | NOT_REPORTED | 6 / IV.A Simulation Setup and Pameters; 8 / V. CONCLUSION and REFERENCES |
| R0044 | D10 | NOT_REPORTED | 1 / Title block and author footnotes; 8 / V. CONCLUSION and REFERENCES |
| R0045 | D01 | YES | 3 / II.A System Model; 6 / III. PROPOSED APPROACH |
| R0045 | D02 | YES | 3 / II.A System Model; 5 / II.F Problem Formulation; 6 / II.F Problem Formulation |
| R0045 | D03 | PARTIAL | 9 / IV.A Simulation Settings |
| R0045 | D04 | PARTIAL | 9 / IV. SIMULATION RESULTS; 9 / IV.A Simulation Settings; 9 / IV.B.1 Convergence |
| R0045 | D05 | YES | 10 / IV.B.2 Performance Comparison Among Different Algorithms; 5 / II.F Problem Formulation |
| R0045 | D06 | PARTIAL | 10 / IV.B.2 Performance Comparison Among Different Algorithms, Fig. 6; 11 / IV.C Sensitivity Analysis of Migration Thresholds, Fig. 10; 9 / IV.B.1 Convergence, Fig. 4(b) |
| R0045 | D07 | PARTIAL | 3 / II.A System Model; 4 / II.D.1 User-UAV Links; 5 / II.E.2 Edge Offloading Model |
| R0045 | D08 | PARTIAL | 11 / V. CONCLUSION; 3 / I.B Contributions and Organization |
| R0045 | D09 | NOT_REPORTED | 11 / V. CONCLUSION; 12 / REFERENCES and Author Biographies; 9 / IV.A Simulation Settings |
| R0045 | D10 | PARTIAL | 1 / Title Footnote; 11 / V. CONCLUSION; 12 / REFERENCES and Author Biographies |
| R0048 | D01 | YES | 4 / III.C.1 The UCAA Model; 5 / IV.A Network Modeling |
| R0048 | D02 | YES | 5 / IV.A Network Modeling; 6 / V.A Problem Formulation; 8 / VI.B Algorithm |
| R0048 | D03 | PARTIAL | 9 / VII. NUMERICAL RESULTS; 9 / VII.A.2 Simulation Setup and Table II |
| R0048 | D04 | PARTIAL | 10 / VII.A.3 Baselines; 9 / VII.A.2 Simulation Setup |
| R0048 | D05 | YES | 10 / §VII.A.4; 10 / §VII.B; 6 / §V.A |
| R0048 | D06 | PARTIAL | 10 / VII.B Ablation Study, Fig. 4; 11 / VII.C Sensitivity Analysis, Fig. 9; 12 / VII.C Sensitivity Analysis, Table III |
| R0048 | D07 | PARTIAL | 12 / VIII. CONCLUSION; 8 / VI.B Algorithm |
| R0048 | D08 | YES | 10 / VII.B Ablation Study; 12 / VIII. CONCLUSION |
| R0048 | D09 | NOT_REPORTED | 12 / VIII. CONCLUSION; 14 / Author Biographies; 9 / VII. NUMERICAL RESULTS |
| R0048 | D10 | PARTIAL | 1 / Title Footnote; 12 / VIII. CONCLUSION; 14 / Author Biographies |
| R0054 | D01 | YES | 1 / I. INTRODUCTION; 4 / III.A Outer-Layer Multi-Agent Control |
| R0054 | D02 | YES | 3 / II.B ISCC Metrics and Optimization Problem |
| R0054 | D03 | PARTIAL | 4 / IV. NUMERICAL RESULTS |
| R0054 | D04 | PARTIAL | 4 / §IV Protocol; 5 / Fig. 3 caption |
| R0054 | D05 | YES | 3 / II.B ISCC Metrics and Optimization Problem; 4 / IV. NUMERICAL RESULTS |
| R0054 | D06 | YES | 4 / IV. NUMERICAL RESULTS; 5 / IV. NUMERICAL RESULTS, Fig. 3 |
| R0054 | D07 | YES | 1 / II.A Network and Heading-Coupled Star-RIS Model; 2 / II.A Network and Heading-Coupled Star-RIS Model |
| R0054 | D08 | YES | 4 / II.B ISCC Metrics and Optimization Problem; 5 / V. CONCLUSION |
| R0054 | D09 | NOT_REPORTED | 4 / IV. NUMERICAL RESULTS; 5 / V. CONCLUSION and REFERENCES |
| R0054 | D10 | PARTIAL | 1 / Title Footnote; 4 / II.B ISCC Metrics and Optimization Problem; 5 / V. CONCLUSION and REFERENCES |
| R0058 | D01 | YES | 5 / Section 3.1; 9 / Section 4 |
| R0058 | D02 | YES | 5 / Section 3.1, Inference offloading model; 8 / Section 3.4, Problem formulation |
| R0058 | D03 | PARTIAL | 19 / 6.1. Simulation settings |
| R0058 | D04 | PARTIAL | 20 / Section 6.1, Baseline Schemes; 20 / Section 6.2, Comparison of inference latency and accuracy |
| R0058 | D05 | PARTIAL | 20 / Section 6.2, Comparison of inference latency and accuracy; 23 / Section 7, Conclusion |
| R0058 | D06 | PARTIAL | 19 / Section 6.1, Simulation settings; 21 / Section 6.3, Performance evaluation in dynamic environments |
| R0058 | D07 | PARTIAL | 19 / 6.1. Simulation settings; 21 / 6.3. Performance evaluation in dynamic environments |
| R0058 | D08 | PARTIAL | 23 / Section 7, Conclusion |
| R0058 | D09 | NOT_REPORTED | 19 / 6.1. Simulation settings; 23 / 7. Conclusion; 23 / ORCID |
| R0058 | D10 | NOT_REPORTED | 1 / Page 1, Title and Author Matter; 23 / Section 7, Conclusion, and ORCID |
| R0059 | D01 | YES | 3 / 3. System model; 6 / 4. Algorithm design |
| R0059 | D02 | YES | 5 / 3.2. Latency model; 5 / 3.3. Problem formulation |
| R0059 | D03 | PARTIAL | 8 / 5.1. Simulation settings; 8 / 5.1. Simulation settings, Table 1 |
| R0059 | D04 | PARTIAL | 8 / 5.1. Simulation settings; 8 / 5.2.1. Evaluation for model selection algorithm |
| R0059 | D05 | PARTIAL | 5 / 3.3. Problem formulation; 8 / 5.2.1. Evaluation for model selection algorithm |
| R0059 | D06 | PARTIAL | 10 / 5.2.2. Evaluation for model partitioning algorithm, Fig. 5; 9 / 5.2.1. Evaluation for model selection algorithm, Table 4; 9 / 5.2.2. Evaluation for model partitioning algorithm, Fig. 4 |
| R0059 | D07 | PARTIAL | 2 / §1; 7 / §4.3; 8 / §5.1 |
| R0059 | D08 | YES | 11 / 6. Conclusions; 2 / 1. Introduction |
| R0059 | D09 | NOT_REPORTED | 11 / 6. Conclusions and Acknowledgements; 8 / 5.1. Simulation settings |
| R0059 | D10 | YES | 11 / 6. Conclusions; 11 / Acknowledgements; 11 / Declaration of Competing Interest |
| R0062 | D01 | YES | 4 / Architecture Overview; 5 / Experiment Setup |
| R0062 | D02 | PARTIAL | 4 / Architecture Overview; 5 / Experiment Setup |
| R0062 | D03 | PARTIAL | 5 / Experiment Setup; 6 / Effect of UAV Unavailability |
| R0062 | D04 | PARTIAL | 6 / Effect of Number of UAVs, Fig. 5; 6 / Effect of UAV Unavailability |
| R0062 | D05 | PARTIAL | 6 / Effect of Number of UAVs; 6 / Effect of UAV Unavailability |
| R0062 | D06 | PARTIAL | 6 / Effect of Number of UAVs, Fig. 5; 6 / Effect of UAV Unavailability, Fig. 6 |
| R0062 | D07 | PARTIAL | 5 / Performance Evaluation; 6 / Challenges and Research Directions — Main Technical Challenges; 6 / Effect of UAV Unavailability |
| R0062 | D08 | PARTIAL | 5 / Performance Evaluation; 6 / Challenges and Research Directions — Main Technical Challenges; 7 / Conclusion |
| R0062 | D09 | NOT_REPORTED | 5 / Experiment Setup; 7 / Conclusion and Acknowledgments |
| R0062 | D10 | PARTIAL | 6 / Main Technical Challenges; 7 / Acknowledgments; 7 / Acknowledgments and Biographies |
| R0063 | D01 | YES | 5 / 4.1 Cognitive synergetic hierarchical architecture; 8 / 4.5.2 Speculative Inference Synergy |
| R0063 | D02 | YES | 11 / 5.1.1 Simulation platform, Table 1, Flight platform row; 4 / 3.1 Heterogeneous swarm modeling and RPG representation |
| R0063 | D03 | PARTIAL | 12 / 5.1.5 Configurations; 9 / 4.6.4 Decoupled hierarchical training procedure |
| R0063 | D04 | PARTIAL | 11 / 5.1.3 Baseline algorithms; 13 / 5.2.1 Swarm combat effectiveness |
| R0063 | D05 | YES | 12 / 5.1.4 Metrics; 15 / 5.3.1 Latency and speedup analysis, Table 7 |
| R0063 | D06 | PARTIAL | 12 / 5.1.5 Configurations; 13 / 5.2.1 Swarm combat effectiveness; 13 / Table 4 |
| R0063 | D07 | PARTIAL | 11 / 5.1.1 Simulation platform; 20 / 6 Conclusion |
| R0063 | D08 | YES | 20 / 6 Conclusion |
| R0063 | D09 | PARTIAL | 12 / 5.1.5 Configurations; 20 / Data availability statement |
| R0063 | D10 | YES | 20 / 6 Conclusion; 20 / Conflict of interest; 20 / Funding |
| R0064 | D01 | YES | 3 / Section 3; 4 / Section 3 |
| R0064 | D02 | YES | 4 / Section 3.1.1; 6 / Section 3.5 |
| R0064 | D03 | YES | 8 / Section 5.1; 9 / Section 5.1 |
| R0064 | D04 | PARTIAL | 10 / Section 5.2.4; 9 / Section 5.1 |
| R0064 | D05 | PARTIAL | 12 / 6. Discussion; 8 / 5.1. Simulation setup; 9 / 5.2.2. Impact of communication bandwidth |
| R0064 | D06 | PARTIAL | 9 / Section 5.1, Simulation setup; 9 / Section 5.2.2, Impact of communication bandwidth |
| R0064 | D07 | PARTIAL | 12 / Section 6; 5 / Section 3.3.2 |
| R0064 | D08 | YES | 12 / Section 6; 12 / Section 7 |
| R0064 | D09 | NOT_REPORTED | 12 / Data availability; 8 / 5.1. Simulation setup |
| R0064 | D10 | YES | 12 / Acknowledgments; 12 / Declaration of competing interest; 12 / Section 6 |
| R0068 | D01 | YES | 4 / III. System Model; 8 / V-B. Deep Reinforcement Learning-Based Meta-RL Solution |
| R0068 | D02 | YES | 5 / III-C. Data Rate; 6 / IV. Problem Formulation |
| R0068 | D03 | PARTIAL | 10 / VI-A. Simulations Setup; 10 / VI. Simulation Results and Analysis; 11 / VI-B, Table 3 |
| R0068 | D04 | PARTIAL | 10 / VI-A. Simulations Setup; 10 / VI. Simulation Results and Analysis |
| R0068 | D05 | YES | 11 / VI-B.2 Effect of Bandwidths, Fig. 5; 11 / VI-B.3 Comparing Reliable Shared Data, Fig. 6(a) |
| R0068 | D06 | PARTIAL | 10 / VI-A Simulations Setup; 10 / VI-B-1 Convergence to the Maximum Rewards; 11 / Figure 4 |
| R0068 | D07 | PARTIAL | 5 / III-C. Data Rate; 9 / V-B.3 Actions |
| R0068 | D08 | PARTIAL | 10 / VI. Simulation Results and Analysis; 11 / VI-B-2 Effect of Bandwidths; 13 / VII. Conclusion |
| R0068 | D09 | NOT_REPORTED | 10 / VI-A. Simulations Setup; 15 / References and Biographies |
| R0068 | D10 | PARTIAL | 1 / Title/Author Footnote; 13 / VII. Conclusion; 15 / End Matter; 15 / End Matter (Conflict of Interest) |
| R0071 | D01 | YES | 2 / II. System Model and Problem Formulation; 3 / III-A. P-MDP Formulation |
| R0071 | D02 | YES | 2 / II-A. Task Reception and DNN Partition Inference Model; 3 / II-C. Computation Model |
| R0071 | D03 | PARTIAL | 5 / IV. Simulation Results and Discussion; 5 / IV. Simulation Results and Discussion, Table II; 5 / IV. Simulation Results and Discussion, Table II, Number of test time slots N row |
| R0071 | D04 | PARTIAL | 6 / IV. Simulation Results and Discussion |
| R0071 | D05 | YES | 5 / IV. Simulation Results and Discussion, Fig. 2; 6 / IV. Simulation Results and Discussion, Fig. 3 |
| R0071 | D06 | PARTIAL | 5 / IV. Simulation Results and Discussion; 6 / IV. Simulation Results and Discussion, Fig. 3 |
| R0071 | D07 | PARTIAL | 2 / II. System Model and Problem Formulation; 3 / II-C. Computation Model |
| R0071 | D08 | PARTIAL | 6 / V. Conclusion |
| R0071 | D09 | NOT_REPORTED | 5 / IV. Simulation Results and Discussion; 6 / V. Conclusion and Acknowledgment |
| R0071 | D10 | PARTIAL | 6 / Acknowledgment; 6 / Acknowledgment and References; 6 / V. Conclusion |
| R0073 | D01 | YES | 3 / 2. System Model; 7 / 4. Deep Reinforcement Learning Model for Layer Distribution |
| R0073 | D02 | YES | 3 / 2. System Model; 5 / 3. Problem Formulation |
| R0073 | D03 | PARTIAL | 10 / 5.1. Simulation Settings; 10 / 5.1. Simulation Settings, Table 2, noise power spectral density row; 9 / 5.1. Simulation Settings |
| R0073 | D04 | PARTIAL | 10 / 5.2. Performance Evaluation; 11 / 5.2. Performance Evaluation |
| R0073 | D05 | YES | 11 / 5.2. Performance Evaluation; 9 / 5.1. Simulation Settings |
| R0073 | D06 | PARTIAL | 10 / 5.2. Performance Evaluation, Fig. 3; 12 / 5.2. Performance Evaluation, Figs. 5–6 |
| R0073 | D07 | PARTIAL | 13 / 6. Conclusions; 4 / 2. System Model, Communications Model for U2U and U2G Link |
| R0073 | D08 | YES | 12 / 6. Conclusions; 13 / 6. Conclusions |
| R0073 | D09 | NOT_REPORTED | 13 / Data Availability Statement; 9 / 5.1. Simulation Settings |
| R0073 | D10 | YES | 10 / 5.2. Performance Evaluation; 13 / Conflicts of Interest; 13 / Funding |
| R0074 | D01 | YES | 6 / Section 3, Proposed Solution; 7 / Section 3.1.1, System Model |
| R0074 | D02 | YES | 11 / Section 3.2.2, Min-Max DP; 7 / Section 3.1.1, Optimization Objective |
| R0074 | D03 | PARTIAL | 14 / Section 4.1, Experimental Setup; 15 / Section 4.1, Table 1, Hardware row; 16 / Section 4.1, Table 1 Cont., Model row |
| R0074 | D04 | PARTIAL | 15 / Section 4.1, Experimental Setup; 18 / Section 4.4, Varying Air-to-Ground Bandwidths |
| R0074 | D05 | PARTIAL | 10 / Section 3.2.1, Quadratic Inference Cost Model; 15 / Section 4.1, Experimental Setup |
| R0074 | D06 | PARTIAL | 16 / 4.2. Latency on Llama-2 Models of Varying Scales, inspected replication and dispersion reporting; 20 / 4.7. Investigation of Prediction Accuracy on End-to-End Latency; 21 / 4.8. Robustness Analysis Under Environmental Uncertainty |
| R0074 | D07 | PARTIAL | 15 / Section 4.1, Experimental Setup; 23 / Section 5.5, Real-System Deployment |
| R0074 | D08 | NO | 16 / 4.2. Latency on Llama-2 Models of Varying Scales; 17 / 4.2. Latency on Llama-2 Models of Varying Scales; 23 / 5.5. Real-System Deployment and Physical Validation; 3 / 1. Introduction |
| R0074 | D09 | PARTIAL | 14 / Section 4.1, Experimental Setup; 24 / Data Availability Statement |
| R0074 | D10 | YES | 23 / Section 5.4, Extension to Multi-Modal Sensor Data; 24 / Conflicts of Interest; 24 / Funding |
| R0075 | D01 | YES | 4 / Section III.A, Task Definition; 4 / Section III.B, Framework Overview |
| R0075 | D02 | YES | 4 / Section III-A; 7 / Section III-D3 |
| R0075 | D03 | YES | 12 / Section IV-D; 8 / Section IV-A |
| R0075 | D04 | YES | 9 / Section IV.A, Communication Environment; 9 / Section IV.A, Evaluation Metrics |
| R0075 | D05 | YES | 9 / Section IV-A; 9 / Table II |
| R0075 | D06 | PARTIAL | 10 / Table III; 11 / Section IV-C |
| R0075 | D07 | PARTIAL | 13 / Section IV-E; 8 / Section IV-A |
| R0075 | D08 | YES | 13 / Section IV-E; 14 / Section V |
| R0075 | D09 | NOT_REPORTED | 14 / References and Biographies, Pages 14-15; 9 / Section IV.A, Dataset and Model Configurations |
| R0075 | D10 | PARTIAL | 1 / Section I; 13 / Section IV-E; 15 / Biographies |
| R0077 | D01 | YES | 4 / 3.1. Task Computation Model |
| R0077 | D02 | YES | 5 / 3.2. Communication Model |
| R0077 | D03 | PARTIAL | 9 / 5. Performance Evaluation |
| R0077 | D04 | YES | 8 / 5. Performance Evaluation |
| R0077 | D05 | PARTIAL | 9 / 5. Performance Evaluation |
| R0077 | D06 | YES | 8 / 5. Performance Evaluation |
| R0077 | D07 | PARTIAL | 12 / 6. Conclusion; 5 / 3.2. Communication Model; 8 / 5. Performance Evaluation |
| R0077 | D08 | YES | 12 / 6. Conclusion |
| R0077 | D09 | NOT_REPORTED | 12 / Acknowledgment; 8 / 5. Performance Evaluation |
| R0077 | D10 | PARTIAL | 1 / Front Matter; 12 / 6. Conclusion; 12 / Acknowledgment |
| R0080 | D01 | YES | 2 / II. SYSTEM MODEL AND PROBLEM FORMULATION |
| R0080 | D02 | YES | 3 / III. ANALYTICAL INSIGHTS AND OPTIMAL SOLUTIONS |
| R0080 | D03 | PARTIAL | 5 / IV. EXPERIMENTS |
| R0080 | D04 | YES | 5 / IV.A. Experimental Setup; 5 / IV.B. Experiment Results; 6 / IV.B. Experiment Results |
| R0080 | D05 | YES | 5 / IV. EXPERIMENTS |
| R0080 | D06 | PARTIAL | 5 / IV.A. Experimental Setup; 5 / IV.B. Experiment Results; 6 / Fig. 3; 6 / IV.B. Experiment Results |
| R0080 | D07 | PARTIAL | 2 / II. SYSTEM MODEL AND PROBLEM FORMULATION |
| R0080 | D08 | PARTIAL | 5 / IV.A. Experimental Setup; 6 / V. CONCLUSION |
| R0080 | D09 | NOT_REPORTED | 5 / IV. EXPERIMENTS; 6 / ACKNOWLEDGEMENT |
| R0080 | D10 | PARTIAL | 1 / Front Matter; 6 / ACKNOWLEDGEMENT; 6 / V. CONCLUSION |
| R0082 | D01 | YES | 2 / §II, Fig. 1 |
| R0082 | D02 | PARTIAL | 3 / §II.B, Eqs. 4–5 |
| R0082 | D03 | PARTIAL | 5 / §IV, setup and Fig. 3 |
| R0082 | D04 | PARTIAL | 6 / §IV, Fig. 5 |
| R0082 | D05 | PARTIAL | 6 / §IV, Figs. 4–5 |
| R0082 | D06 | PARTIAL | 6 / §IV, Figs. 4–5 |
| R0082 | D07 | PARTIAL | 3 / §II.B, Eqs. 4–5 |
| R0082 | D08 | PARTIAL | 6 / §V |
| R0082 | D09 | NOT_REPORTED | 6 / §§I–V, Acknowledgment and References (physical pp. 1–6) |
| R0082 | D10 | PARTIAL | 6 / §V and Acknowledgment |
| R0083 | D01 | YES | 2 / Section 1, Introduction; 3 / Section 3.1.2, Deployment process |
| R0083 | D02 | YES | 4 / Section 3.3, Transmission model; 5 / Section 3.5, Energy consumption |
| R0083 | D03 | PARTIAL | 6 / Section 4.1, Simulation setup |
| R0083 | D04 | PARTIAL | 7 / 4.2. Simulation results; 8 / 4.2. Simulation results |
| R0083 | D05 | YES | 5 / Section 3.5, Energy consumption; 8 / Section 4.2, Simulation results |
| R0083 | D06 | PARTIAL | 6 / Section 4.1, Simulation setup; 7 / Section 4.2, Figure 3 |
| R0083 | D07 | PARTIAL | 4 / Section 3.3, Transmission model; 8 / Section 5, Conclusion |
| R0083 | D08 | PARTIAL | 2 / Section 1, Introduction; 9 / Section 5, Conclusion |
| R0083 | D09 | NOT_REPORTED | 6 / Section 3.6 and Section 4.1; 9 / Data availability |
| R0083 | D10 | PARTIAL | 9 / Acknowledgment; 9 / Declaration of competing interest; 9 / Section 5, Conclusion |
| R0089 | D01 | YES | 3 / Section 3.1, Fast inference; 4 / Section 3.1, Fast inference |
| R0089 | D02 | YES | 1 / Section 1, Introduction; 6 / Section 3.4, Problem formulation |
| R0089 | D03 | PARTIAL | 8 / 5. Simulation and numerical results; 8 / 5. Simulation and numerical results, inspected absolute bandwidth, noise spectral density, channel distances, intermediate data sizes, and heuristic threshold values; 9 / 5.1. Available radio resource; 9 / 5.1. Available radio resource, inspected absolute channel bandwidth and noise power spectral density values |
| R0089 | D04 | PARTIAL | 8 / Section 4.2, Edge balance policy; 8 / Section 5, Simulation and numerical results |
| R0089 | D05 | YES | 6 / Section 3.4, Problem formulation; 8 / Section 5, Simulation and numerical results |
| R0089 | D06 | PARTIAL | 8 / Section 5, Simulation and numerical results; 9 / Section 5.1, Figure 4 |
| R0089 | D07 | PARTIAL | 11 / Section 6, Conclusion and future work; 8 / Section 5, Simulation and numerical results |
| R0089 | D08 | PARTIAL | 11 / Section 6, Conclusion and future work |
| R0089 | D09 | NO | 11 / Data availability; 8 / Section 5, Simulation and numerical results |
| R0089 | D10 | PARTIAL | 11 / Acknowledgments; 11 / Declaration of competing interest; 11 / Section 6, Conclusion and future work |
| R0090 | D01 | PARTIAL | 2 / II. SYSTEM ARCHITECTURE: AEROAGRINET; 3 / III. COMMUNICATION AND TASK DISTRIBUTION PROTOCOL |
| R0090 | D02 | PARTIAL | 4 / V.E. Simulations and Prototype Deployment on Test Fields |
| R0090 | D03 | PARTIAL | 4 / V. EXPERIMENTAL SETUP AND SIMULATION |
| R0090 | D04 | PARTIAL | 5 / V. RESULTS AND DISCUSSION |
| R0090 | D05 | PARTIAL | 5 / V. RESULTS AND DISCUSSION |
| R0090 | D06 | PARTIAL | 5 / V. RESULTS AND DISCUSSION; 5 / V.H. Scalability under Load; 6 / V.K. Swarm Resilience |
| R0090 | D07 | PARTIAL | 4 / V.E. Simulations and Prototype Deployment on Test Fields; 5 / V.F. Performance Evaluation Metrics; 5 / V.G-V.J |
| R0090 | D08 | PARTIAL | 6 / V.L. Discussion Summary; 6 / VI. CONCLUSION |
| R0090 | D09 | NOT_REPORTED | 4 / V. EXPERIMENTAL SETUP AND SIMULATION; 6 / VI. CONCLUSION |
| R0090 | D10 | NOT_REPORTED | 1 / Front Matter; 6 / VI. CONCLUSION; 7 / REFERENCES |
| R0092 | D01 | YES | 3 / III. SYSTEM MODEL AND PROBLEM FORMULATION |
| R0092 | D02 | YES | 6 / III. SYSTEM MODEL AND PROBLEM FORMULATION |
| R0092 | D03 | YES | 15 / V. EXPERIMENTAL EVALUATION |
| R0092 | D04 | YES | 10 / V.B. Baselines and Metrics; 13 / Table V |
| R0092 | D05 | YES | 10 / V. EXPERIMENTAL EVALUATION |
| R0092 | D06 | YES | 12 / V. EXPERIMENTAL EVALUATION |
| R0092 | D07 | YES | 3 / III. SYSTEM MODEL AND PROBLEM FORMULATION |
| R0092 | D08 | YES | 9 / IV. DDCI: DRL-ASSISTED DECENTRALIZED COLLABORATIVE INFERENCE |
| R0092 | D09 | YES | 15 / V. EXPERIMENTAL EVALUATION |
| R0092 | D10 | PARTIAL | 1 / I. INTRODUCTION; 15 / VI. CONCLUSION |
| R0095 | D01 | YES | 3 / Section 3, System model; 6 / Section 4.1, Problem decomposition |
| R0095 | D02 | YES | 5 / Section 3.5, Main problem formulation; 8 / Section 5.1, Experimental environment |
| R0095 | D03 | PARTIAL | 8 / Section 5.1, Experimental environment; 8 / Section 5.1, Table 1, Cache row |
| R0095 | D04 | PARTIAL | 8 / Section 5.2, Sensitivity analysis; 9 / Section 5.4.1, Comparison of RL algorithms; 9 / Section 5.4.2, Comparison of partitioning schemes |
| R0095 | D05 | PARTIAL | 10 / 5.4.2. Comparison of partitioning schemes; 8 / 5.1. Experimental environment and parameter settings; 9 / 5.3. Performance indicators |
| R0095 | D06 | PARTIAL | 10 / Section 5.4.2, Figure 9; 8 / Section 5, Experiment and result analysis |
| R0095 | D07 | PARTIAL | 11 / Section 6, Conclusion; 3 / Section 3.1, UAV model; 8 / Section 5.1, Experimental environment |
| R0095 | D08 | YES | 12 / Section 6, Conclusion; 7 / Section 4.5, Complexity and scalability analysis |
| R0095 | D09 | NOT_REPORTED | 12 / Data availability; 8 / Section 5.1, Experimental environment |
| R0095 | D10 | PARTIAL | 1 / Footnote, Page 1; 11 / Section 6, Conclusion; 12 / Declaration of competing interest |
| R0106 | D01 | YES | 3 / III. SYSTEM MODEL AND PROBLEM FORMULATION |
| R0106 | D02 | YES | 6 / III. SYSTEM MODEL AND PROBLEM FORMULATION |
| R0106 | D03 | PARTIAL | 10 / V. SIMULATION RESULTS |
| R0106 | D04 | PARTIAL | 10 / V. SIMULATION RESULTS |
| R0106 | D05 | PARTIAL | 10 / V. SIMULATION RESULTS; 11 / V.B. Group Target Sensing Task Completion Rate Analysis; 13 / V.D. Overall Situation Awareness Analysis |
| R0106 | D06 | PARTIAL | 10 / V. SIMULATION RESULTS; 10 / V.A. Convergence Analysis; 11 / V.B. Group Target Sensing Task Completion Rate Analysis; 12 / V.B. Group Target Sensing Task Completion Rate Analysis |
| R0106 | D07 | PARTIAL | 4 / III. SYSTEM MODEL AND PROBLEM FORMULATION |
| R0106 | D08 | PARTIAL | 14 / VI. CONCLUSION AND FUTURE WORK; 14 / VII. DISCUSSION |
| R0106 | D09 | NOT_REPORTED | 10 / V. SIMULATION RESULTS; 14 / VII. DISCUSSION |
| R0106 | D10 | PARTIAL | 1 / I. INTRODUCTION; 14 / VII. DISCUSSION |
| R0107 | D01 | YES | 3 / III.A. Multi-UAV Network Model |
| R0107 | D02 | YES | 5 / III. SYSTEM MODEL AND PROBLEM FORMULATIONS |
| R0107 | D03 | PARTIAL | 12 / VI.F. Sensitivity Analysis of Key Hyperparameters; 9 / VI.A. Experimental Setup |
| R0107 | D04 | PARTIAL | 10 / VI. SIMULATIONS AND RESULTS ANALYSIS |
| R0107 | D05 | YES | 11 / VI. SIMULATIONS AND RESULTS ANALYSIS |
| R0107 | D06 | PARTIAL | 12 / VI. SIMULATIONS AND RESULTS ANALYSIS |
| R0107 | D07 | PARTIAL | 9 / VI. SIMULATIONS AND RESULTS ANALYSIS |
| R0107 | D08 | YES | 12 / VII. CONCLUSION |
| R0107 | D09 | NOT_REPORTED | 12 / VII. CONCLUSION; 9 / VI. SIMULATIONS AND RESULTS ANALYSIS |
| R0107 | D10 | PARTIAL | 12 / VII. CONCLUSION; 13 / REFERENCES |
| R0110 | D01 | YES | 3 / III. SYSTEM MODEL AND PROBLEM FORMULATION |
| R0110 | D02 | YES | 3 / III. SYSTEM MODEL AND PROBLEM FORMULATION |
| R0110 | D03 | PARTIAL | 10 / Table III; 6 / IV.B. Stage 1: Offline Affinity-Aware Static Deployment; 9 / V.A. Simulation Setup |
| R0110 | D04 | YES | 10 / V. NUMERICAL RESULTS |
| R0110 | D05 | PARTIAL | 11 / V-C. Online Execution Results |
| R0110 | D06 | YES | 9 / V. NUMERICAL RESULTS |
| R0110 | D07 | YES | 5 / III. SYSTEM MODEL AND PROBLEM FORMULATION |
| R0110 | D08 | YES | 7 / IV. THE RDI-LLM SOLVER FRAMEWORK |
| R0110 | D09 | NOT_REPORTED | 14 / VII. CONCLUSION; 9 / V. NUMERICAL RESULTS |
| R0110 | D10 | PARTIAL | 1 / I. INTRODUCTION; 14 / VI. LIMITATIONS |
| R0118 | D01 | YES | 3 / III. SYSTEM MODEL; 7 / V-B. NetMoE Hierarchical Control Architecture |
| R0118 | D02 | YES | 5 / III-D. Modeling Assumptions; 6 / IV-B. Optimization Objective |
| R0118 | D03 | YES | 10 / TABLE III; 9 / VI. PERFORMANCE EVALUATION |
| R0118 | D04 | PARTIAL | 9 / VI.B. Evaluation Results |
| R0118 | D05 | YES | 9 / VI.B. Evaluation Results |
| R0118 | D06 | PARTIAL | 17 / VII. CONCLUSION; 9 / VI.B. Evaluation Results |
| R0118 | D07 | PARTIAL | 17 / VII. CONCLUSION |
| R0118 | D08 | YES | 17 / VII. CONCLUSION |
| R0118 | D09 | YES | 9 / VI. PERFORMANCE EVALUATION |
| R0118 | D10 | PARTIAL | 17 / ACKNOWLEDGMENT; 17 / VII. CONCLUSION |
| R0121 | D01 | YES | 3 / Section 3, Purpose and Problem Statement; 4 / Section 4, SwarmNS-MAC Frame Format Specification |
| R0121 | D02 | YES | 5 / 5. An Analytical Model of Delay and Traffic Volume; 6 / 6. Numerical Results and Their Discussion; 8 / 7. Limitations of the research; 9 / 7. Limitations of the research |
| R0121 | D03 | PARTIAL | 6 / 6. Numerical Results and Their Discussion; 7 / 6. Numerical Results and Their Discussion; 9 / Conclusions |
| R0121 | D04 | YES | 5 / Section 5, Analytical Model; 7 / Section 6, Table 3, Title |
| R0121 | D05 | YES | 3 / 3. Purpose and Problem Statement; 6 / 6. Numerical Results and Their Discussion; 8 / 7. Limitations of the research |
| R0121 | D06 | YES | 7 / Section 6, Figure 2; 8 / Section 6, Figure 3 |
| R0121 | D07 | PARTIAL | 8 / 7. Limitations of the research; 9 / 7. Limitations of the research |
| R0121 | D08 | YES | 9 / Conclusions |
| R0121 | D09 | NOT_REPORTED | 6 / Section 6, Numerical Results; 9 / Conclusions and References |
| R0121 | D10 | PARTIAL | 1 / Front matter; 8 / Section 7, Limitations of the research; 9 / Conclusions and end matter |
| R0125 | D01 | YES | 2 / II-A. Overview; 2 / II-B. Spatial Frame Decomposition |
| R0125 | D02 | YES | 2 / II.B. Spatial Frame Decomposition; 3 / III.D. Experimental Configuration |
| R0125 | D03 | PARTIAL | 3 / III-B. Model Selection; 3 / III-D. Experimental Configuration |
| R0125 | D04 | PARTIAL | 3 / IV.A. Single Worker Baseline; 3 / IV.B. Distributed Inference Scalability |
| R0125 | D05 | YES | 4 / IV.B. Distributed Inference Scalability; 4 / IV.F. Detection Quality Preservation |
| R0125 | D06 | PARTIAL | 4 / IV-C. Latency Distribution Analysis; 4 / IV-E. Dynamic Thread Adaptation |
| R0125 | D07 | PARTIAL | 3 / III.D. Experimental Configuration; 5 / IV.G. Communication Overhead Analysis |
| R0125 | D08 | PARTIAL | 5 / IV.G. Communication Overhead Analysis; 5 / V. CONCLUSION |
| R0125 | D09 | NOT_REPORTED | 3 / III-A. System Components; 5 / ACKNOWLEDGMENT; 5 / REFERENCES |
| R0125 | D10 | PARTIAL | 5 / ACKNOWLEDGMENT; 5 / IV.G. Communication Overhead Analysis; 5 / V. CONCLUSION |
| R0137 | D01 | YES | 6 / IV.A. Problem Formulation |
| R0137 | D02 | YES | 5 / III-B. Reliability Model; 6 / IV-A. Problem Formulation |
| R0137 | D03 | PARTIAL | 10 / VI.A Experimental Setup; 12 / VI.B Performance Analysis |
| R0137 | D04 | PARTIAL | 11 / VI-A. Experimental Setup; 12 / VI-C. Ablation Experiments |
| R0137 | D05 | YES | 11 / VI-B. Performance Analysis; 6 / IV-A. Problem Formulation |
| R0137 | D06 | PARTIAL | 11 / VI.B Performance Analysis; 12 / VI.B Performance Analysis |
| R0137 | D07 | PARTIAL | 10 / VI.A Experimental Setup; 11 / VI.A Experimental Setup; 12 / VI.B Performance Analysis |
| R0137 | D08 | YES | 10 / VI-A. Experimental Setup; 13 / VII. CONCLUSIONS |
| R0137 | D09 | NOT_REPORTED | 10 / VI-A. Experimental Setup; 13 / ACKNOWLEDGMENTS; 14 / REFERENCES |
| R0137 | D10 | PARTIAL | 10 / VI-A. Experimental Setup; 13 / ACKNOWLEDGMENTS |
| R0145 | D01 | YES | 6 / 3.1 System Overview |
| R0145 | D02 | YES | 6 / 3.2 UAV Control Model; 9 / 3.5 Formulation of the Problem |
| R0145 | D03 | PARTIAL | 14 / 6.1 Experiment settings |
| R0145 | D04 | PARTIAL | 17 / 6.2 Performance Comparison of Different LLMs; 17 / 6.3 Performance Comparison of Different Methods |
| R0145 | D05 | YES | 17 / 6.2 Performance Comparison of Different LLMs; 19 / 6.3 Performance Comparison of Different Methods |
| R0145 | D06 | PARTIAL | 18 / 6.3 Performance Comparison of Different Methods; 19 / 6.3 Performance Comparison of Different Methods |
| R0145 | D07 | PARTIAL | 14 / 6.1 Experiment settings |
| R0145 | D08 | PARTIAL | 18 / 6.3 Performance Comparison of Different Methods; 20 / 7 CONCLUSION |
| R0145 | D09 | NOT_REPORTED | 14 / 6.1 Experiment settings; 20 / 7 CONCLUSION; 22 / REFERENCES |
| R0145 | D10 | PARTIAL | 1 / Title Page; 18 / 6.3 Performance Comparison of Different Methods; 22 / REFERENCES |
| R0223 | D01 | YES | 3 / 3.1.2 Joint Policy Sharing and CTDE Mechanism; 3 / 3.2 Multi-Agent Collaborative Task Planning |
| R0223 | D02 | YES | 3 / 3.2 Multi-Agent Collaborative Task Planning; 5 / 4.1 Reinforcement Learning-Based Path Planning Experiments |
| R0223 | D03 | PARTIAL | 4 / 4 Experience; 5 / 5 Conclusion |
| R0223 | D04 | PARTIAL | 5 / 4.1 Reinforcement Learning-Based Path Planning Experiments; 7 / Figure 7 |
| R0223 | D05 | YES | 5 / 4.1 Reinforcement Learning-Based Path Planning Experiments; 5 / 4.2 Multi-Agent Cooperative Task Planning Experiments |
| R0223 | D06 | PARTIAL | 5 / 4.2 Multi-Agent Cooperative Task Planning Experiments; 6 / Figure 5; 7 / Table 2 |
| R0223 | D07 | PARTIAL | 4 / 4 Experience |
| R0223 | D08 | PARTIAL | 5 / 4.2 Multi-Agent Cooperative Task Planning Experiments; 5 / 5 Conclusion |
| R0223 | D09 | NOT_REPORTED | 4 / 4 Experience; 5 / 5 Conclusion; 8 / References |
| R0223 | D10 | PARTIAL | 1 / Title Page; 5 / 5 Conclusion |
| R0292 | D01 | YES | 1 / ABSTRACT; 3 / 4 COOPERATIVE CONTINUOUS TRACKING |
| R0292 | D02 | PARTIAL | 3 / 4 COOPERATIVE CONTINUOUS TRACKING; 4 / 4.1 Handoff Protocol |
| R0292 | D03 | PARTIAL | 5 / 5.2 UAV Data Handover; 5 / Table 3 |
| R0292 | D04 | PARTIAL | 4 / 5.1 Tracking Performance; 5 / 5.2 UAV Data Handover |
| R0292 | D05 | PARTIAL | 4 / 5.1 Tracking Performance; 6 / 5.2 UAV Data Handover |
| R0292 | D06 | PARTIAL | 3 / 3.2 Dataset; 4 / 5.1 Tracking Performance; 5 / 5.2 UAV Data Handover |
| R0292 | D07 | PARTIAL | 3 / 3.2 Dataset; 5 / 5.2 UAV Data Handover |
| R0292 | D08 | PARTIAL | 5 / 5.2 UAV Data Handover; 6 / 6 CONCLUSION |
| R0292 | D09 | NOT_REPORTED | 3 / 3.2 Dataset; 6 / 6 CONCLUSION; 6 / REFERENCES |
| R0292 | D10 | PARTIAL | 1 / Front Matter; 5 / 5.1 Tracking Performance; 5 / 5.2 UAV Data Handover; 6 / 6 Conclusion and End Matter |

Nguồn [appraisal_table.csv](<appraisal_table.csv>), [appraisal_rationale.csv](<appraisal_rationale.csv>).

## 9. Phụ lục truy vết · quyết định, sàng lọc và sổ về trước

### 9.1 Mười hai quyết định ưu tiên về bằng chứng

| STT | Báo cáo | Trường | Xử lý | Căn cứ đã ghi | Trang | Mục |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | R0003 | D06 | PARTIAL | Có phân tích độ nhạy theo số yêu cầu suy luận và số UAV. Phần kết quả chưa báo cáo số lần chạy độc lập hoặc độ phân tán giữa các lần chạy cùng cấu hình. | 5–6 | §V.B, Hình 2–3, Bảng 1 |
| 2 | R0036 | Q01 | 22% so với RU tại 20 Mbps | Bài báo ghi mức cải thiện 22% về độ phủ tích lũy so với đối chứng Random-to-upload (RU) tại 20 Mbps. | 12 | §VI, Hình 8(a) và đoạn thảo luận |
| 3 | R0080 | Q03 | PARTIAL | Ở 20 UAV và 100 MHz, đoạn văn báo cáo 0,9% cao hơn GSUP và 1,5% cao hơn Raw-Only. Treo cách tính chênh lệch (phần trăm tương đối hay điểm phần trăm) và nhãn đối chứng GSUP trong đoạn văn so với GDUP ở chú giải Hình 3. Bảng I thuộc phép so sánh riêng. | 5–6 | §IV.C, Hình 3; Bảng I để phân biệt thiết lập |
| 4 | R0090 | Q05 | 91% tỷ lệ hoàn thành tác vụ ở 20 UAV; giữ treo throughput trên 90% | Hình 5 ghi AeroAgriNet đạt tỷ lệ hoàn thành tác vụ 91% ở 20 UAV. Mục H gọi kết quả là throughput trên 90%; bảng định nghĩa throughput là lượng dữ liệu xử lý trên một đơn vị thời gian và không có cách tính throughput theo phần trăm. | 5 | Hình 5; Performance Parameters; mục H. Scalability under Load |
| 5 | R0092 | Q02 | DDCI VGG-16: 1,477 ± 0,054 Wh toàn hệ thống; Comm-Min: 1,502 ± 0,048 Wh; 30 lượt mô phỏng | Bảng V ghi năng lượng toàn hệ thống gồm tính toán và truyền thông, tính bằng Wh. Kết quả là trung bình ± độ lệch chuẩn qua 30 lượt mô phỏng dùng chung bộ seed giữa các phương pháp. Bảng V không báo cáo Wh/tác vụ cho kết quả này. | 13 | Bảng V, nhóm VGG-16, cột Energy (Wh) và đoạn Energy overhead |
| 6 | R0118 | t2_workload | Phân loại ảnh CIFAR-100, giới hạn ở cấu hình mục VI.B | Mục VI.B mô tả cấu hình phân loại ảnh CIFAR-100 với các mô hình chuyên biệt MobileNetV3-Small và đối chứng ResNet-50. Phán định chỉ áp dụng cho cấu hình này. | 9 | §VI.B Evaluation Results |
| 7 | R0121 | t3_network_event_response | Mô hình phân tích; chưa kiểm chứng mô phỏng hay thực nghiệm; giữ treo cách gán xác suất | Hình 3 trình bày kết quả từ mô hình. Bảng 4 tự xếp công trình là mô hình phân tích và đặc tả sơ bộ, chưa kiểm chứng mô phỏng. Giữ treo cách gán tham số xác suất; chưa có kiểm chứng thực nghiệm. | 7–8 | Hình 3 và đoạn thảo luận; Bảng 4, hàng Maturity level |
| 8 | R0125 | D09 | NOT_REPORTED | Trong phạm vi PDF gốc, bài có mô tả công cụ và thiết lập thử nghiệm nhưng không nêu cách tiếp cận mã triển khai, video thử nghiệm hoặc hiện vật tái lập của nghiên cứu. | 1–5 | §III và phần cuối bài (trọng tâm trang 3 và 5) |
| 9 | R0125 | Q01 | 12,8 FPS với 2 worker × 4 luồng, so với 6,9 FPS ở 1 worker × 4 luồng (1,85×). Dẫn chéo Q02 để tính một lần. | Mục IV.B và Hình 1 ghi kết quả hai worker bốn luồng mỗi worker. Mục IV.A và Bảng I ghi đối chứng một worker bốn luồng; cùng bảng có phép đo riêng 12,8 FPS ở một worker 16 luồng. Điểm hai worker trong Q02 là cùng phép đo. | 3 | §IV.A và Bảng I; §IV.B và Hình 1 |
| 10 | R0145 | D06 | PARTIAL | Mục 6.3 và Hình 12 ghi kết quả trên 20 kịch bản edge-cloud được tạo ngẫu nhiên. Đây là minh chứng về biến thiên giữa các kịch bản. Chưa báo cáo số lần chạy độc lập hoặc độ phân tán khi lặp lại cùng một thiết lập. | 18–19 | §6.3 (trang 18), Hình 12 (trang 19) |
| 11 | R0145 | Q01 | TTFT 0,68 s và 0,19 s là số liệu tham chiếu theo mục 3.4; giữ treo quy kết đo tại chỗ | Hình 4 ghi DeepSeek-R1-Distill-Llama-8B 17/25 s (0,68 s) và LLaMA-3.2-3B 19/100 s (0,19 s). Mục 3.4 dẫn nền tảng chuẩn [3]. Hình 4 không xác lập phần cứng hay số lần đo cho hai giá trị này. | 8, 15 | §3.4 (trang 8), Hình 4 cột TTFT màu xanh (trang 15) |
| 12 | R0145 | Q02 | TPOT 1/53 s và 1/246 s là số liệu tham chiếu theo Hình 4 và mục 3.4; giữ treo quy kết đo tại chỗ | Hình 4 ghi DeepSeek-R1-Distill-Llama-8B 1/53 s và LLaMA-3.2-3B 1/246 s ở cột TPOT. Mục 3.4 định nghĩa TPOT và dẫn số liệu từ nền tảng chuẩn [3]. Hai giá trị được ghi là số liệu tham chiếu; quy kết đo tại chỗ vẫn để treo. | 8, 15 | §3.4 (trang 8), Hình 4 cột TPOT màu cam (trang 15) |

Nguồn [author_decisions.csv](<../../integrity/source_review_887/r1_r2_reconciliation/author_decisions.csv>), [author_decision_application.json](<author_decision_application.json>).

### 9.2 Đủ 136 quyết định toàn văn cuối theo S2

| Báo cáo | Quyết định | Mã loại | Vị trí | Ngày quyết định ghi riêng |
| --- | --- | --- | --- | --- |
| R0001 | Đưa vào | — | Physical pp. 2–3, §§II.A–B and III.A, Figs. 2–3 | 2026-11-27 |
| R0002 | Đưa vào | — | E2 restart_2026_11_26/fulltext_retrieval/pdf/R0002.pdf PDF p. 7 VII. EXPERIMENTS AND ANALYSIS / A. Experimental Settings &#124; E3 restart_2026_11_26/fulltext_retrieval/pdf/R0002.pdf PDF p. 7 VII. EXPERIMENTS AND ANALYSIS / A. Experimental Settings &#124; E4 restart_2026_11_26/fulltext_retrieval/pdf/R0002.pdf PDF p. 7 VII. EXPERIMENTS AND ANALYSIS / B. Evaluation of Promise | — |
| R0003 | Đưa vào | — | E2 restart_2026_11_26/fulltext_retrieval/pdf/R0003.pdf PDF p. 6 V. SIMULATION RESULTS / B. Results Analysis &#124; E3 restart_2026_11_26/fulltext_retrieval/pdf/R0003.pdf PDF p. 3 III. SYSTEM MODEL / B. Latency Model For Executing Large Complex Model &#124; E4 restart_2026_11_26/fulltext_retrieval/pdf/R0003.pdf PDF p. 5 V. SIMULATION RESULTS / A. Simulation Settings | — |
| R0006 | Đưa vào | — | E2 restart_2026_11_26/fulltext_retrieval/pdf/R0006.pdf PDF p. 6 V. EXPERIMENTAL EVALUATION / B. Effectiveness of the Proposed Algorithm &#124; E3 restart_2026_11_26/fulltext_retrieval/pdf/R0006.pdf PDF p. 1 I. INTRODUCTION &#124; E4 restart_2026_11_26/fulltext_retrieval/pdf/R0006.pdf PDF p. 6 V. EXPERIMENTAL EVALUATION / A. Experimental Setup | — |
| R0007 | Loại | E4 | E4 physical PDF p. 2, III.B Results | — |
| R0009 | Đưa vào | — | E2 restart_2026_11_26/fulltext_retrieval/pdf/R0009.pdf PDF p. 8 V. SIMULATION RESULTS / A. Simulation Settings &#124; E3 restart_2026_11_26/fulltext_retrieval/pdf/R0009.pdf PDF p. 3 III. SYSTEM MODEL AND PROBLEM FORMULATION &#124; E4 restart_2026_11_26/fulltext_retrieval/pdf/R0009.pdf PDF p. 8 V. SIMULATION RESULTS / B. Performance Evaluation | — |
| R0010 | Đưa vào | — | E2 restart_2026_11_26/fulltext_retrieval/pdf/R0010.pdf PDF p. 5 V. SIMULATION RESULTS AND EVALUATION / B. Results Analysis &#124; E3 restart_2026_11_26/fulltext_retrieval/pdf/R0010.pdf PDF p. 2 III. MODEL AND PROBLEM FORMULATION / A. System Model &#124; E4 restart_2026_11_26/fulltext_retrieval/pdf/R0010.pdf PDF p. 5 V. SIMULATION RESULTS AND EVALUATION / A. Simulation Settings | — |
| R0014 | Đưa vào | — | E2 physical PDF p. 10, VIII.A Evaluation Setup &#124; E3 physical PDF p. 2, I. INTRODUCTION &#124; E4 physical PDF p. 11, VIII.B Overall Performance | — |
| R0015 | Đưa vào | — | E2 restart_2026_11_26/fulltext_retrieval/pdf/R0015.pdf PDF p. 6 IV. SIMULATION RESULTS AND EVALUATION / B. Results Analysis &#124; E3 restart_2026_11_26/fulltext_retrieval/pdf/R0015.pdf PDF p. 3 III. MODEL AND PROBLEM FORMULATION / A. System Model &#124; E4 restart_2026_11_26/fulltext_retrieval/pdf/R0015.pdf PDF p. 6 IV. SIMULATION RESULTS AND EVALUATION / B. Results Analysis | — |
| R0019 | Đưa vào | — | E2 restart_2026_11_26/fulltext_retrieval/pdf/R0019.pdf PDF p. 15 IV. SIMULATION RESULTS AND ANALYSIS &#124; E3 restart_2026_11_26/fulltext_retrieval/pdf/R0019.pdf PDF p. 4 III. DISTRIBUTED CNN AND PATH PLANNING / A. System Model &#124; E4 restart_2026_11_26/fulltext_retrieval/pdf/R0019.pdf PDF p. 12 IV. SIMULATION RESULTS AND ANALYSIS | — |
| R0022 | Đưa vào | — | E2 restart_2026_11_26/fulltext_retrieval/pdf/R0022.pdf PDF p. 6 IV. PERFORMANCE EVALUATION &#124; E3 restart_2026_11_26/fulltext_retrieval/pdf/R0022.pdf PDF p. 2 II. SYSTEM MODEL &#124; E4 restart_2026_11_26/fulltext_retrieval/pdf/R0022.pdf PDF p. 5 IV. PERFORMANCE EVALUATION | — |
| R0023 | Loại | E3 | E3 physical PDF p. 6, V.E Useful Case Studies | — |
| R0024 | Loại | E3 | E3 physical PDF p. 2, II. QUALITY AWARE DATA AGGREGATOR (QADA) &#124; E3 physical PDF p. 3, II.C Data Aggregation Protocol | — |
| R0027 | Loại | E3 | E3 physical PDF p. 6, V.E Useful Case Studies | — |
| R0028 | Loại | E3 | E3 physical PDF p. 3, II.B Model Training and real-time inference &#124; E3 physical PDF p. 6, VI. Numerical Results | — |
| R0029 | Đưa vào | — | E2 restart_2026_11_26/fulltext_retrieval/pdf/R0029.pdf PDF p. 5 IV. EXPERIMENTS RESULTS AND ANALYSIS / A. Simulation Setup &#124; E3 restart_2026_11_26/fulltext_retrieval/pdf/R0029.pdf PDF p. 1 I. INTRODUCTION &#124; E4 restart_2026_11_26/fulltext_retrieval/pdf/R0029.pdf PDF p. 5 IV. EXPERIMENTS RESULTS AND ANALYSIS / B. Experiments Analysis | — |
| R0036 | Đưa vào | — | E2 physical PDF p. 11, VI. PERFORMANCE EVALUATION &#124; E3 physical PDF p. 4, III. SYSTEM DESCRIPTION AND PROBLEM FORMULATION &#124; E3 physical PDF p. 10, VI. PERFORMANCE EVALUATION &#124; E4 physical PDF p. 11, VI. PERFORMANCE EVALUATION | — |
| R0038 | Đưa vào | — | E2 physical PDF p. 5, A. Experimental Setup &#124; E3 physical PDF p. 3, System architecture &#124; E4 physical PDF p. 5, B. Experimental Results | — |
| R0043 | Đưa vào | — | E2 physical PDF p. 2, II. System Model &#124; E3 physical PDF p. 4, III.B Offloading Strategy Based on DIA-O &#124; E4 physical PDF p. 5, IV.A Simulation Setup | — |
| R0044 | Đưa vào | — | E2 restart_2026_11_26/fulltext_retrieval/pdf/R0044.pdf PDF p. 6 IV. SIMULATION RESULTS / A. Simulation Setup and Pameters &#124; E3 restart_2026_11_26/fulltext_retrieval/pdf/R0044.pdf PDF p. 2 II. SYSTEM MODEL AND PROBLEM FORMULATION / A. System Overview &#124; E4 restart_2026_11_26/fulltext_retrieval/pdf/R0044.pdf PDF p. 7 IV. SIMULATION RESULTS / B. Experiments Analysis | — |
| R0045 | Đưa vào | — | E2 restart_2026_11_26/fulltext_retrieval/pdf/R0045.pdf PDF p. 9 IV. SIMULATION RESULTS - Fig. 4 &#124; E3 restart_2026_11_26/fulltext_retrieval/pdf/R0045.pdf PDF p. 2 I.B. Contributions and Organization &#124; E4 restart_2026_11_26/fulltext_retrieval/pdf/R0045.pdf PDF p. 9 IV.A. Simulation Settings | — |
| R0047 | Loại | E3 | E3 restart_2026_11_26/fulltext_retrieval/pdf/R0047.pdf PDF p. 12 VI.A.1. Simulation parameters setting | — |
| R0048 | Đưa vào | — | E2 restart_2026_11_26/fulltext_retrieval/pdf/R0048.pdf PDF p. 10 VII. NUMERICAL RESULTS - B. Ablation Study &#124; E3 restart_2026_11_26/fulltext_retrieval/pdf/R0048.pdf PDF p. 4 III.A.2. Collaborative Video Analytics on UAVs &#124; E4 restart_2026_11_26/fulltext_retrieval/pdf/R0048.pdf PDF p. 9 VII. NUMERICAL RESULTS | — |
| R0052 | Loại | E3 | E3 physical PDF p. 3, A) System Overview and Architectural Design | — |
| R0054 | Đưa vào | — | E2 restart_2026_11_26/fulltext_retrieval/pdf/R0054.pdf PDF p. 1 II.A. Network and Heading-Coupled Star-RIS Model &#124; E3 restart_2026_11_26/fulltext_retrieval/pdf/R0054.pdf PDF p. 3 II.B. ISCC Metrics and Optimization Problem &#124; E4 restart_2026_11_26/fulltext_retrieval/pdf/R0054.pdf PDF p. 4 IV. NUMERICAL RESULTS | — |
| R0056 | Loại | E3 | E3 physical PDF p. 7, Section IV.B.1 | — |
| R0058 | Đưa vào | — | E3 physical PDF p. 19, 6.1 Simulation settings &#124; E4 physical PDF p. 19, 6.1 Simulation settings &#124; E2 physical PDF p. 19, 6.1. Simulation settings | — |
| R0059 | Đưa vào | — | E2 restart_2026_11_26/fulltext_retrieval/pdf/R0059.pdf PDF p. 9 5.2.2. Evaluation for model partitioning algorithm &#124; E3 restart_2026_11_26/fulltext_retrieval/pdf/R0059.pdf PDF p. 3 3. System model &#124; E4 restart_2026_11_26/fulltext_retrieval/pdf/R0059.pdf PDF p. 8 5.1. Simulation settings | — |
| R0061 | Loại | E3 | E3 restart_2026_11_26/fulltext_retrieval/pdf/R0061.pdf PDF p. 7 Algorithm 1 | — |
| R0062 | Đưa vào | — | E2 restart_2026_11_26/fulltext_retrieval/pdf/R0062.pdf PDF p. 5 EXPERIMENT SETUP &#124; E3 restart_2026_11_26/fulltext_retrieval/pdf/R0062.pdf PDF p. 4 ARCHITECTURE OVERVIEW &#124; E4 restart_2026_11_26/fulltext_retrieval/pdf/R0062.pdf PDF p. 6 EFFECT OF NUMBER OF UAVS | — |
| R0063 | Đưa vào | — | E2 restart_2026_11_26/fulltext_retrieval/pdf/R0063.pdf PDF p. 11 5.1 Experimental setup - 5.1.1 Simulation platform &#124; E3 restart_2026_11_26/fulltext_retrieval/pdf/R0063.pdf PDF p. 2 1 Introduction &#124; E4 restart_2026_11_26/fulltext_retrieval/pdf/R0063.pdf PDF p. 11 5.1.1. Simulation platform | — |
| R0064 | Đưa vào | — | E2 physical PDF p. 11, 5.2.5 Performance analysis versus number of UAVs &#124; E3 physical PDF p. 2, 1. Introduction &#124; E4 physical PDF p. 9, 5.2.2 Impact of communication bandwidth | — |
| R0068 | Đưa vào | — | E2 restart_2026_11_26/fulltext_retrieval/pdf/R0068.pdf PDF p. 12 VI.B.5. EFFECT OF ENVIRONMENT CHANGES &#124; E3 restart_2026_11_26/fulltext_retrieval/pdf/R0068.pdf PDF p. 7 V.A.2. LAYERS ALLOCATIONS OPTIMIZATIONS &#124; E4 restart_2026_11_26/fulltext_retrieval/pdf/R0068.pdf PDF p. 10 VI. SIMULATION RESULTS AND ANALYSIS | — |
| R0070 | Loại | E3 | PDF pp. 6–7, §3.5, generic task tuple; pp. 12–13, §5.1 and Table 3, generic periodic workload. DNN example in §1 does not identify a DNN inference workload in the evaluated method. | — |
| R0071 | Đưa vào | — | E2 restart_2026_11_26/fulltext_retrieval/pdf/R0071.pdf PDF p. 5 IV. SIMULATION RESULTS AND DISCUSSION &#124; E3 restart_2026_11_26/fulltext_retrieval/pdf/R0071.pdf PDF p. 2 II.A. Task Reception and DNN Partition Inference Model &#124; E4 restart_2026_11_26/fulltext_retrieval/pdf/R0071.pdf PDF p. 5 IV. SIMULATION RESULTS AND DISCUSSION | — |
| R0073 | Đưa vào | — | E2 restart_2026_11_26/fulltext_retrieval/pdf/R0073.pdf PDF p. 10 5.2. Performance Evaluation &#124; E3 restart_2026_11_26/fulltext_retrieval/pdf/R0073.pdf PDF p. 3 2. System Model &#124; E4 restart_2026_11_26/fulltext_retrieval/pdf/R0073.pdf PDF p. 9 5.1. Simulation Settings | — |
| R0074 | Đưa vào | — | {"E2":{"page":14,"section":"4.1. Experimental Setup","source":"restart_2026_11_26/fulltext_retrieval/pdf/R0074.pdf"},"E3":{"page":6,"section":"3. Proposed Solution: The Orion Framework","source":"restart_2026_11_26/fulltext_retrieval/pdf/R0074.pdf"},"E4":{"page":16,"section":"4.2. Latency on Llama-2 Models of Varying Scales","source":"restart_2026_11_26/fulltext_retrieval/pdf/R0074.pdf"}} | — |
| R0075 | Đưa vào | — | {"E5":{"page":0,"section":"Citation information / Publisher metadata","source":"restart_2026_11_26/fulltext_retrieval/pdf/R0075.pdf"}} | — |
| R0077 | Đưa vào | — | E2 physical PDF p. 1, Abstract &#124; E3 physical PDF p. 2, Section 1 &#124; E4 physical PDF p. 8, 5. Performance Evaluation | — |
| R0080 | Đưa vào | — | E2 physical PDF p. 5, IV.A Experimental Setup &#124; E3 physical PDF p. 2, II.A System Model &#124; E3 physical PDF p. 5, IV.A Experimental Setup &#124; E4 physical PDF p. 5, IV.B Experiment Results | — |
| R0081 | Loại | E7 | Physical pp. 1–2 (printed pp. 642–643), title, §§1–3, Figs. 1, 2 and 4 | 2026-11-27 |
| R0082 | Đưa vào | — | arXiv v1: physical p. 1 (version stamp), pp. 2 and 5 (§§I–II and IV) &#124; IEEE WCNC 2023 DOI 10.1109/WCNC55385.2023.10118908 (publication identity; no IEEE page locator in the project) | 2026-11-27 |
| R0083 | Đưa vào | — | {"E2":{"page":7,"section":"4.2. Simulation results","source":"restart_2026_11_26/fulltext_retrieval/pdf/R0083.pdf"},"E3":{"page":3,"section":"3.1.2. Deployment process","source":"restart_2026_11_26/fulltext_retrieval/pdf/R0083.pdf"},"E4":{"page":7,"section":"Section 4.2 Simulation results","source":"restart_2026_11_26/fulltext_retrieval/pdf/R0083.pdf"}} | — |
| R0089 | Đưa vào | — | {"E2":{"page":8,"section":"5. Simulation and numerical results","source":"restart_2026_11_26/fulltext_retrieval/pdf/R0089.pdf"},"E3":{"page":5,"section":"3.3. Model training","source":"restart_2026_11_26/fulltext_retrieval/pdf/R0089.pdf"},"E4":{"page":8,"section":"5. Simulation and numerical results","source":"restart_2026_11_26/fulltext_retrieval/pdf/R0089.pdf"}} | — |
| R0090 | Đưa vào | — | E2 physical PDF p. 5, V.H Scalability under Load &#124; E3 physical PDF p. 3, III.B Redundant Task Assignment and Fault Tolerance &#124; E4 physical PDF p. 5, V.J Model Inference Time | — |
| R0091 | Loại | E3 | E3 physical PDF p. 3, 3. Model description and problem formulation (fn. 2) &#124; E3 physical PDF p. 4, 3.2. Task partitioning model &#124; E3 physical PDF p. 6, 4.2. MADDPG-based framework | — |
| R0092 | Đưa vào | — | {"E5":{"page":0,"section":"Citation information / Publisher metadata","source":"restart_2026_11_26/fulltext_retrieval/pdf/R0092.pdf"}} | — |
| R0095 | Đưa vào | — | {"E2":{"page":8,"section":"5.1. Experimental environment and parameter settings","source":"restart_2026_11_26/fulltext_retrieval/pdf/R0095.pdf"},"E3":{"page":4,"section":"3.3. Dynamic model partitioning strategy","source":"restart_2026_11_26/fulltext_retrieval/pdf/R0095.pdf"},"E4":{"page":10,"section":"5.4.2. Comparison of partitioning schemes","source":"restart_2026_11_26/fulltext_retrieval/pdf/R0095.pdf"}} | — |
| R0096 | Loại | E3 | E3 physical PDF p. 3, 3.1.3 Cracks and Spalls Detection with YOLO &#124; E3 physical PDF p. 3, 3.3.2 Human Detection from Infrared Images with YOLO &#124; E3 physical PDF p. 6, 5 Conclusion | — |
| R0099 | Loại | E3 | E3 physical PDF p. 6, III.A. System Arcgitecture &#124; E3 physical PDF p. 8, IV.A. Experimental Setup | — |
| R0105 | Loại | E3 | E3 physical PDF p. 2, II.B Network Model &#124; E3 physical PDF p. 4, III.B Adaptive Resource Allocation Algorithm for Highly Dynamic Scenarios &#124; E3 physical PDF p. 4, III.A Markov Decision Process | — |
| R0106 | Đưa vào | — | E2 physical PDF p. 3, III. SYSTEM MODEL AND PROBLEM FORMULATION &#124; E3 physical PDF p. 4, A. SL-Enabled GTST Inference Scheme &#124; E4 physical PDF p. 10, V. SIMULATION RESULTS | — |
| R0107 | Đưa vào | — | E2 physical PDF p. 9, VI.A Experimental Setup &#124; E3 physical PDF p. 4, III.B Collaborative Semantic Representation and Fusion Model &#124; E4 physical PDF p. 9, VI.A Experimental Setup | — |
| R0108 | Loại | E3 | {"E3":{"page":5,"section":"III. PROPOSED METHODOLOGY","source":"restart_2026_11_26/fulltext_retrieval/pdf/R0108.pdf"}} | — |
| R0110 | Đưa vào | — | {"E5":{"page":0,"section":"Citation information / Publisher metadata","source":"restart_2026_11_26/fulltext_retrieval/pdf/R0110.pdf"}} | — |
| R0111 | Loại | E7 | {"E7":{"page":4,"section":"6 Results presentation and analysis template","source":"restart_2026_11_26/fulltext_retrieval/pdf/R0111.pdf"}} | — |
| R0113 | Loại | E3 | Physical pp. 7–8 (printed pp. 454–455), Methodology and flow chart &#124; physical p. 9 (printed p. 456), Implementation and Results &#124; physical pp. 12–13 (printed pp. 459–460), scalability discussion and Table 4 | 2026-11-27 |
| R0115 | Loại | E1 | E1 physical PDF p. 1, Title page | — |
| R0117 | Loại | E1 | {"E1":{"page":1,"section":"ABSTRACT","source":"restart_2026_11_26/fulltext_retrieval/pdf/R0117.pdf"}} | — |
| R0118 | Đưa vào | — | {"E5":{"page":1,"section":"Header","source":"restart_2026_11_26/fulltext_retrieval/pdf/R0118.pdf"}} | — |
| R0121 | Đưa vào | — | Physical pp. 4–5, System model and three-phase inference; pp. 5–8, Eq. (5)–(7), Tables 2–4, Fig. 3 and §7 | 2026-11-28 |
| R0122 | Loại | E3 | E3 physical PDF p. 2, 2 System Model and Problem Formulation &#124; E3 physical PDF p. 4, 3 Proposed Optimization Framework | — |
| R0125 | Đưa vào | — | Physical p. 2, §II.A–D; p. 3, §III.B–D and §IV.A–B, Table I and Fig. 1; p. 4, §IV.F and Table III | 2026-11-28 |
| R0126 | Loại | E1 | E1 physical PDF p. 1, Abstract | — |
| R0128 | Loại | E1 | E1 physical PDF p. 1, Abstract | — |
| R0130 | Loại | E3 | E3 physical PDF p. 4, 3.1 Edge Intelligent Digital Twin-Assisted Low-altitude Network | — |
| R0132 | Loại | E3 | Physical p. 10 (printed p. 62), §§8.1–8.2, Table 4; physical pp. 17–20 (printed pp. 69–72), §§10.1–10.3, Figs. 12–13 and Table 12 | 2026-11-27 |
| R0137 | Đưa vào | — | {"E5":{"page":1,"section":"Header","source":"restart_2026_11_26/fulltext_retrieval/pdf/R0137.pdf"}} | — |
| R0138 | Loại | E6 | {"E6":{"page":1,"section":"1 引言","source":"restart_2026_11_26/fulltext_retrieval/pdf/R0138.pdf"}} | — |
| R0139 | Loại | E2 | {"E2":{"page":4,"section":"4. Quantitative Experimental Results and Benchmark Analysis","source":"restart_2026_11_26/fulltext_retrieval/pdf/R0139.pdf"}} | — |
| R0142 | Loại | E1 | E1 physical PDF p. 1, Abstract | — |
| R0144 | Loại | E2 | E2 physical PDF p. 5, 3.2 Hardware Architecture &#124; E2 physical PDF p. 9, 5 Conclusion and Future Work | — |
| R0145 | Đưa vào | — | Physical pp. 6, 17–18 and 22, §§3.1 and 6.2, Figs. 2 and 7–10, article history | 2026-11-27 |
| R0148 | Loại | E3 | E3 physical PDF p. 4, 2.5 Problem Formulation &#124; E3 physical PDF p. 4, 3 The ODE Framework | — |
| R0157 | Loại | E3 | E3 physical PDF p. 4, 3.2 Energy-Efficient Augmented Reality (E2AR) &#124; E3 physical PDF p. 6, 4.2 Experimental Results | — |
| R0170 | Loại | E3 | E3 physical PDF p. 10, V.C | — |
| R0218 | Loại | E1 | {"E1":{"page":2,"section":"Abstract","source":"restart_2026_11_26/fulltext_retrieval/pdf/R0218.pdf"}} | — |
| R0220 | Loại | E3 | E3 physical PDF p. 4, 2.3 Factor Screening Method | — |
| R0221 | Loại | E3 | E3 physical PDF p. 7, Section 4.5 | — |
| R0223 | Đưa vào | — | Physical pp. 3–5 and 7, §§3.2 and 4.2, Figs. 3 and 7, Table 2 | 2026-11-27 |
| R0225 | Loại | E7 | E7 physical PDF p. 1, Left margin arXiv stamp | — |
| R0228 | Loại | E3 | E3 physical PDF p. 6, 6 CONCLUSION | — |
| R0229 | Loại | E3 | E3 physical PDF p. 2, 2.1 System architecture | — |
| R0230 | Loại | E3 | E3 physical PDF p. 4, 3.2.1 FL Preliminaries | — |
| R0231 | Loại | E2 | E2 physical PDF p. 6, 3.1 Two Timescales Optimization | — |
| R0232 | Loại | E2 | E2 physical PDF p. 4, 4 EXPERIMENTAL RESULTS | — |
| R0233 | Loại | E2 | {"E2":{"page":10,"section":"5.1 Setting","source":"restart_2026_11_26/fulltext_retrieval/pdf/R0233.pdf"}} | — |
| R0234 | Loại | E3 | E3 physical PDF p. 5, 3.1 Task and Computation Model | — |
| R0235 | Loại | E1 | E1 physical PDF p. 1, Abstract | — |
| R0238 | Loại | E2 | E2 physical PDF p. 5, 6.1 Experimental Environment and Dataset | — |
| R0239 | Loại | E3 | E3 physical PDF p. 14, 8 Related Work &#124; E3 physical PDF p. 1, 1 Introduction | — |
| R0240 | Loại | E3 | E3 physical PDF p. 2, 1 Introduction | — |
| R0241 | Loại | E1 | {"E1":{"page":1,"section":"Abstract","source":"restart_2026_11_26/fulltext_retrieval/pdf/R0241.pdf"}} | — |
| R0242 | Loại | E1 | E1 physical PDF p. 2, Section 1 | — |
| R0244 | Loại | E2 | E2 physical PDF p. 2, 3 Proposed Approach | — |
| R0245 | Loại | E2 | E2 physical PDF p. 3, §3.3 Solution | — |
| R0246 | Loại | E2 | E2 physical PDF p. 6, 4.1 UAV Implementation and Testbed Dataset | — |
| R0248 | Loại | E3 | E3 physical PDF p. 6, IV-A Transformer-Enhanced Distributed MADRL Framework | — |
| R0249 | Loại | E2 | E2 physical PDF p. 6, 5.1.2 Dataset | — |
| R0251 | Loại | E2 | E2 physical PDF p. 5, 6.2 Experimental Environment Setup | — |
| R0253 | Loại | E3 | E3 physical PDF p. 10, 4.2 First layer | — |
| R0255 | Loại | E2 | E2 physical PDF p. 1, 1 Introduction &#124; E2 physical PDF p. 2, 2.3 Embodied Agents in Interactive Spaces | — |
| R0257 | Loại | E2 | E2 physical PDF p. 20, 4.1.1 Dataset and Model | — |
| R0259 | Loại | E3 | E3 physical PDF p. 2, 2 Proposed Architecture | — |
| R0260 | Loại | E2 | E2 physical PDF p. 3, 3.3 Devices | — |
| R0261 | Loại | E3 | E3 physical PDF p. 3, 4.1 Distributed Anti-Jamming Architecture for UAV Swarms | — |
| R0262 | Loại | E1 | {"E1":{"page":1,"section":"Abstract","source":"restart_2026_11_26/fulltext_retrieval/pdf/R0262.pdf"}} | — |
| R0266 | Loại | E1 | E1 physical PDF p. 2, 1 Introduction | — |
| R0269 | Loại | E2 | E2 physical PDF p. 11, 6 SYSTEM PROTOTYPE & EVALUATION | — |
| R0271 | Loại | E3 | E3 physical PDF p. 4, 3.2.2 Classification Algorithms | — |
| R0272 | Loại | E3 | E3 physical PDF p. 14, 4 Solution | — |
| R0281 | Loại | E1 | E1 physical PDF p. 1, 1 Background and Motivation | — |
| R0288 | Loại | E3 | {"E3":{"page":6,"section":"4.1 PREUS System and Novel Designs","source":"restart_2026_11_26/fulltext_retrieval/pdf/R0288.pdf"}} | — |
| R0292 | Đưa vào | — | Physical p. 1 (ACM DOI 10.1145/3711875.3737661) &#124; physical p. 4, §4.1 and Fig. 3 &#124; physical p. 5, §5.2, Table 3 and Fig. 5 &#124; DroNet 2025 Submissions, opening paragraph (https://sites.google.com/view/dronet2025/submissions) &#124; DroNet 2025 Technical Program, Session #3 (https://sites.google.com/view/dronet2025/program) | 2026-11-27 |
| R0294 | Loại | E7 | E7 physical PDF p. 5, 4.2 Leveraging the UAV Mobility for a Self-Healing Aerial Network | — |
| R0298 | Loại | E3 | E3 physical PDF p. 3, 2.1 System Overview | — |
| R0299 | Loại | E2 | E2 physical PDF p. 5, 4.1 The Evaluation Indicator Comparison | — |
| R0302 | Loại | E3 | E3 physical PDF p. 19, 5.2 Routing | — |
| R0308 | Loại | E7 | E7 physical PDF p. 1, Left margin arXiv stamp | — |
| R0309 | Loại | E2 | E2 physical PDF p. 5, 3.1 Experimental dataset | — |
| R0317 | Loại | E2 | E2 physical PDF p. 10, V.A Experimental Setup | — |
| R0318 | Loại | E3 | E3 physical PDF p. 3, §3.2.1 and Figure 2, Ego Agent Pipeline &#124; E3 physical PDF p. 4, §3.3.2, Fusion | — |
| R0321 | Loại | E2 | E2 physical PDF p. 12, 5.1 Dataset | — |
| R0324 | Loại | E2 | E2 physical PDF p. 4, §4, Study Design | — |
| R0351 | Loại | E2 | E2 physical PDF p. 6, §3.2, Experimental Discussion | — |
| R0367 | Loại | E2 | E2 physical PDF p. 6, §3.2.1, The Proposed Model | — |
| R0373 | Loại | E3 | E3 physical PDF p. 11, §8.1, Service Implementation &#124; E3 physical PDF p. 12, §8.1, Service Implementation | — |
| R0384 | Loại | E2 | E2 physical PDF p. 7, 5.1 Setup | — |
| R0400 | Loại | E2 | E2 physical PDF p. 7, §4.2, Experimental Setup | — |
| R0402 | Loại | E2 | E2 physical PDF p. 4, Section 4 | — |
| R0409 | Loại | E2 | E2 physical PDF p. 14, 5 Evaluation | — |
| R0432 | Loại | E2 | E2 physical PDF p. 10, 5.1 Experimental Setup | — |
| R0438 | Loại | E3 | E3 physical PDF p. 8, §5, Preliminary Evaluation in the Field | — |
| R0445 | Loại | E2 | {"E2":{"page":10,"section":"V.A. Methodology","source":"restart_2026_11_26/fulltext_retrieval/pdf/R0445.pdf"}} | — |
| R0453 | Loại | E2 | E2 physical PDF p. 9, §4.1, Datasets | — |
| R0465 | Loại | E7 | E7 physical PDF p. 8, §6, Conclusions &#124; E7 CSA 2021, Submission Guidelines, https://2021.ares-conference.eu/workshops/csa-2021/index.html | — |

Nguồn [supplement_s2_eligibility.csv](<../../../manuscript/sn_computer_science/supplement_s2_eligibility.csv>).

### 9.3 Đủ 136 dòng đối chiếu R1–R2 theo mã HKF

| HKF | Dòng R1 | R1 | Mã R1 | Trang R1 | Mục R1 | Dòng R2 | R2 | Mã R2 | Trang R2 | Mục R2 | R2 thiếu cả trang/mục | R2 ghi trích đoạn bị cắt | Loại đối chiếu |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| HKF-001 | 131 | Chờ | E5 | 1 | Title and citation imprint | 133 | Đưa vào | — | 5, 10, 11 | p.5 III.E.1) DNN Model Partitioning; p.10 V.A. Simulation Setup; p.11 V.D. Multi-Network Performance Comparison | 0 | 0 | different_disposition |
| HKF-002 | 26 | Loại | E2 | 3 | Contribution description | 14 | Loại | E2 | 6 | p.6 3.1 Two Timescales Optimization | 0 | 0 | same_disposition |
| HKF-003 | 71 | Loại | E1 | 4 | §2.1 Survey Methodology | 31 | Loại | E1 | 2 | p.2 Abstract | 0 | 0 | same_disposition |
| HKF-004 | 34 | Loại | E2 | 5 | §4 Experiment and Performance Evaluation | 24 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-005 | 114 | Đưa vào | — | 4 | §3, Fig. 4 | 104 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-006 | 88 | Loại | E2 | 4 | §4.1 Experimental Setup | 9 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-007 | 57 | Loại | E2 | 14 | §4.2 trajectory and charging formulation | 73 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-008 | 120 | Đưa vào | — | 4 | §IV, illustration of collaboration | 76 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-009 | 130 | Loại | E4 | 2 | §III.B Results | 114 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-010 | 81 | Loại | E1 | 6 | Our Survey Contributions | 99 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-011 | 9 | Đưa vào | — | 4 | §III.A, Fig. 1 | 18 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-012 | 40 | Loại | E3 | 3 | §2.3 Federated learning model | 46 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-013 | 69 | Đưa vào | — | 2 | Contributions and §III.1 | 109 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-014 | 62 | Loại | E2 | 11 | §5 Introduction | 81 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-015 | 136 | Loại | E3 | 4 | §3.2 Detecting Individual Drones in a Swarm | 38 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-016 | 74 | Chờ | E3 | 17 | §10 Experimental Validation Framework | 19 | Chờ | E7 | — | — | 1 | 1 | same_disposition |
| HKF-017 | 45 | Loại | E3 | 6 | §4.1, anomaly detection | 124 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-018 | 92 | Chờ | E7 | 2 | §3 Demonstration & Results | 137 | Chờ | E7 | 1 | p.1 ABSTRACT | 0 | 0 | same_disposition |
| HKF-019 | 39 | Đưa vào | — | 3 | §II, neural computation model | 60 | Đưa vào | — | 3, 4 | p.3 II.B. ISCC Metrics and Optimization Problem; p.4 IV. NUMERICAL RESULTS | 0 | 0 | same_disposition |
| HKF-020 | 125 | Loại | E2 | 3 | §3.3 visual positioning model | 72 | Loại | E2 | 1 | p.1 ABSTRACT | 0 | 0 | same_disposition |
| HKF-021 | 35 | Loại | E2 | 5 | §5.3 Performance | 56 | Loại | E3 | 3 | p.3 4.1 Distributed Anti-Jamming Architecture for UAV Swarms | 0 | 0 | different_exclusion_criterion |
| HKF-022 | 29 | Đưa vào | — | 9 | Simulation Settings | 25 | Đưa vào | — | 1, 9 | p.1 Abstract; p.9 5.1. Simulation Settings | 0 | 0 | same_disposition |
| HKF-023 | 33 | Loại | E3 | 8 | §6 Experimental Setup | 7 | Loại | E3 | 14 | p.14 8 Related Work | 0 | 0 | same_disposition |
| HKF-024 | 77 | Đưa vào | — | 2 | Figure 1; collaborative DNN workflow | 96 | Đưa vào | — | 2, 5 | p.2 III.A. System Model; p.5 V.B. Results Analysis | 0 | 0 | same_disposition |
| HKF-025 | 13 | Loại | E2 | 14 | §5.1 Experiment Configuration | 103 | Loại | E2 | 6 | p.6 3.2.1 The Proposed Model | 0 | 0 | same_disposition |
| HKF-026 | 46 | Loại | E2 | 4 | §4, Fig. 2 | 63 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-027 | 32 | Loại | E3 | 12 | Experiment Setup | 69 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-028 | 99 | Đưa vào | — | 6 | §3.1 System Overview | 64 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-029 | 101 | Đưa vào | — | 7 | §4.2, Table 2 | 121 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-030 | 111 | Loại | E2 | 3 | §3.5 Performance Comparison across Aerial Detection Frameworks | 34 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-031 | 110 | Đưa vào | — | 6 | Performance Evaluation | 117 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-032 | 122 | Đưa vào | — | 6 | §IV, latency and accuracy results | 71 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-033 | 36 | Loại | E1 | 5 | Table II | 108 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-034 | 16 | Loại | E3 | 4 | §3 Performance Evaluation | 141 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-035 | 44 | Chờ | E5 | 2 | §III Worker definition | 139 | Chờ | E5 | 1 | p.1 Header | 0 | 0 | same_disposition |
| HKF-036 | 41 | Chờ | E3 | 5 | §IV Implementation | 11 | Loại | E3 | 3 | p.3 III.A) System Overview and Architectural Design | 0 | 0 | different_disposition |
| HKF-037 | 117 | Loại | E2 | 6 | figure/workflow | 10 | Loại | E1 | 1 | p.1 ABSTRACT | 0 | 0 | different_exclusion_criterion |
| HKF-038 | 108 | Đưa vào | — | 5 | Experimental Setup | 45 | Đưa vào | — | 2, 5 | p.2 II.A. System Model; p.5 IV.A. Experimental Setup | 0 | 0 | same_disposition |
| HKF-039 | 11 | Loại | E3 | 8 | method, decision model | 44 | Loại | E3 | 4 | p.4 3.1 Edge Intelligent Digital Twin-Assisted Low-altitude Network | 0 | 0 | same_disposition |
| HKF-040 | 126 | Loại | E3 | 6 | application case | 67 | Loại | E3 | 4 | p.4 IV.A. An Experimental Environment | 0 | 0 | same_disposition |
| HKF-041 | 83 | Loại | E3 | 12 | Discussion; swarm workload | 21 | Loại | E3 | 6 | p.6 Edge Intelligence-Enabled Autonomous Drone Swarm System | 0 | 0 | same_disposition |
| HKF-042 | 85 | Loại | E2 | 3 | Abstract | 122 | Loại | E2 | 5 | p.5 3.2 Hardware Architecture | 0 | 0 | same_disposition |
| HKF-043 | 64 | Đưa vào | — | 4 | Multi-UAV analytics system model | 27 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-044 | 104 | Đưa vào | — | 4 | SL-Enabled GTST Inference Scheme | 142 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-045 | 60 | Loại | E5 | 15 | Figure 5 discussion | 131 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-046 | 75 | Loại | E2 | 3 | Introduction | 17 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-047 | 127 | Loại | E3 | 3 | System model; task divisibility | 39 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-048 | 105 | Loại | E3 | 4 | Method name | 86 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-049 | 7 | Đưa vào | — | 2 | Approach; CNN layer distribution | 130 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-050 | 112 | Loại | E3 | 9 | Implementation | 91 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-051 | 42 | Đưa vào | — | 1 | Abstract | 112 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-052 | 14 | Loại | E1 | 1 | Abstract | 58 | Loại | E1 | 1 | p.1 Abstract | 0 | 0 | same_disposition |
| HKF-053 | 68 | Chờ | E5 | 1 | Publication masthead | 106 | Chờ | E5 | 1 | p.1 Header | 0 | 0 | same_disposition |
| HKF-054 | 28 | Loại | E5 | 6 | Results and discussions | 37 | Loại | E3 | 5 | p.5 III. PROPOSED METHODOLOGY | 0 | 0 | different_exclusion_criterion |
| HKF-055 | 67 | Loại | E6 | 9 | Body and figure caption | 113 | Loại | E6 | 1 | p.1 Citation | 0 | 0 | same_disposition |
| HKF-056 | 20 | Loại | E2 | 4 | Framework priorities | 89 | Loại | E2 | 8 | p.8 6 CONCLUSIONS | 0 | 0 | same_disposition |
| HKF-057 | 52 | Chờ | E5 | 3 | System design | 51 | Đưa vào | — | 3, 9 | p.3 III.A. Operational Semantics; p.9 V.A. Simulation Setup | 0 | 0 | different_disposition |
| HKF-058 | 25 | Đưa vào | — | 2 | Introduction; split execution | 85 | Chờ | E7 | 1 | p.1 Abstract | 0 | 1 | different_disposition |
| HKF-059 | 72 | Loại | E1 | 1 | Title page | 48 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-060 | 96 | Chờ | E5 | 9 | Evaluation workload | 129 | Chờ | E7 | — | — | 1 | 1 | same_disposition |
| HKF-061 | 140 | Chờ | E5 | 4 | System model | 52 | Chờ | E7 | — | — | 1 | 1 | same_disposition |
| HKF-062 | 107 | Đưa vào | — | 3 | System model; UAV swarm | 41 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-063 | 134 | Loại | E2 | 17 | Experiment 4: Division of Labor | 77 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-064 | 116 | Đưa vào | — | 2 | Task Reception and DNN Partition Inference Model | 90 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-065 | 19 | Loại | E1 | 3 | Emerging Convergence Technologies | 98 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-066 | 63 | Loại | E2 | 9 | Conclusion | 70 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-067 | 70 | Đưa vào | — | 3 | Figure 2 | 82 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-068 | 128 | Loại | E4 | 6 | Conclusion | 80 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-069 | 79 | Loại | E3 | 6 | Architecture | 40 | Loại | E3 | 1 | p.1 Abstract | 0 | 0 | same_disposition |
| HKF-070 | 141 | Loại | E3 | 5 | 3.1 Task and Computation Model | 53 | Loại | E3 | 5 | p.5 3.1 Task and Computation Model | 0 | 0 | same_disposition |
| HKF-071 | 22 | Loại | E2 | 4 | Experimental environment | 66 | Loại | E3 | 4 | p.4 IV.A. An Experimental Environment | 0 | 0 | different_exclusion_criterion |
| HKF-072 | 47 | Loại | E1 | 3 | Definition and dimensions | 92 | Loại | E1 | 1 | p.1 CCS Concepts | 0 | 0 | same_disposition |
| HKF-073 | 133 | Loại | E2 | 13 | CamVid comparison | 33 | Chờ | E7 | 1 | p.1 Abstract | 0 | 1 | different_disposition |
| HKF-074 | 91 | Loại | E3 | 2 | Spatial perturbations model | 8 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-075 | 73 | Loại | E3 | 7 | Experimental setup | 102 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-076 | 48 | Loại | E7 | 1 | Title page | 62 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-077 | 27 | Đưa vào | — | 2 | System model | 57 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-078 | 30 | Loại | E2 | 10 | Experiments using CMS traces | 42 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-079 | 106 | Đưa vào | — | 3 | System model | 13 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-080 | 56 | Đưa vào | — | 2 | Main contributions | 43 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-081 | 102 | Chờ | E5 | 6 | Onboard evaluation | 61 | Chờ | E7 | — | — | 1 | 1 | same_disposition |
| HKF-082 | 23 | Loại | E2 | 10 | 5.3.2 DroneTraceNet | 115 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-083 | 124 | Loại | E2 | 9 | Evaluation | 120 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-084 | 21 | Loại | E2 | 6 | UAV testbed and evaluation datasets | 87 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-085 | 10 | Đưa vào | — | 2 | Figure 1 | 93 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-086 | 103 | Chờ | E5 | 13 | Limitations | 32 | Đưa vào | — | 4, 10 | p.4 III.A. Task Definition; p.10 IV.B. Results Analysis | 0 | 0 | different_disposition |
| HKF-087 | 132 | Loại | E3 | 2 | System overview | 36 | Loại | E3 | 3 | p.3 3.3.2 Human Detection from Infrared Images with YOLO | 0 | 0 | same_disposition |
| HKF-088 | 84 | Đưa vào | — | 19 | Simulation settings | 95 | Loại | E3 | 9 | p.9 3.4. Problem formulation | 0 | 0 | different_disposition |
| HKF-089 | 76 | Loại | E2 | 5 | Experimental objectives | 75 | Loại | E2 | 5 | p.5 6.2 Experimental Environment Setup | 0 | 0 | same_disposition |
| HKF-090 | 82 | Loại | E2 | 5 | Experimental dataset | 83 | Loại | E2 | 5 | p.5 3.1 Experimental dataset | 0 | 0 | same_disposition |
| HKF-091 | 65 | Loại | E2 | 5 | Approach overview | 110 | Loại | E2 | 3 | p.3 1 INTRODUCTION | 0 | 0 | same_disposition |
| HKF-092 | 135 | Loại | E3 | 3 | Data Aggregation Protocol | 127 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-093 | 18 | Loại | E3 | 3 | Optional extension | 88 | Loại | E3 | 3, 4 | p.3 4.4 Edge computing collaboration and consistency; p.4 6 Results presentation and analysis template | 0 | 0 | same_disposition |
| HKF-094 | 80 | Chờ | E5 | 4 | System Model; frame processing | 55 | Chờ | E7 | — | — | 1 | 1 | same_disposition |
| HKF-095 | 94 | Loại | E3 | 3 | Trajectory planning related solutions | 132 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-096 | 123 | Loại | E7 | 1 | Preprint; title page | 123 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-097 | 17 | Loại | E3 | 3 | Cooperative factor graph | 116 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-098 | 54 | Loại | E2 | 3 | Decentralized learning model | 128 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-099 | 37 | Loại | E4 | 3 | Collaborative visual inference | 23 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-100 | 121 | Loại | E7 | 1 | Preprint; title page | 20 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-101 | 53 | Loại | E2 | 6 | LLM evaluation prompt | 101 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-102 | 12 | Loại | E2 | 4 | Dataset representation | 78 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-103 | 24 | Loại | E3 | 7 | Computational Efficiency and Inference Latency | 125 | Loại | E3 | 7 | p.7 4.5 Computational Efficiency and Inference Latency | 0 | 0 | same_disposition |
| HKF-104 | 86 | Đưa vào | — | 3 | Introduction; experimental summary | 68 | Đưa vào | — | 6, 16 | p.6 3.1. Optimal LLM Partitioning Strategy; p.16 4.2. Latency on Llama-2 Models of Varying Scales | 0 | 0 | same_disposition |
| HKF-105 | 61 | Loại | E1 | 10 | Testbeds | 138 | Loại | E1 | 2 | p.2 1 INTRODUCTION | 0 | 0 | same_disposition |
| HKF-106 | 8 | Loại | E3 | 31 | Experimental settings | 74 | Loại | E3 | 10 | p.10 4.2 First layer: Decentralized UAV Scheduling for Coarse-grained Data Collection | 0 | 0 | same_disposition |
| HKF-107 | 59 | Loại | E2 | 4 | Problem formulation | 140 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-108 | 118 | Đưa vào | — | 3 | System model | 111 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-109 | 95 | Chờ | E7 | 4 | Handoff Protocol | 136 | Chờ | E7 | — | — | 1 | 1 | same_disposition |
| HKF-110 | 115 | Loại | E3 | 2 | Flying Edge Intelligence Layer | 47 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-111 | 93 | Loại | E3 | 5 | Computation model | 84 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-112 | 142 | Đưa vào | — | 3 | System implementation | 28 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-113 | 58 | Loại | E3 | 5 | Performance limitations | 126 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-114 | 43 | Loại | E2 | 4 | Experimental setup | 54 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-115 | 97 | Loại | E7 | 1 | Preprint; title page | 118 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-116 | 90 | Chờ | E5 | 7 | Experimental settings | 12 | Chờ | E7 | — | — | 1 | 1 | same_disposition |
| HKF-117 | 98 | Loại | E3 | 4 | Figure; E2 and AR data path | 29 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-118 | 66 | Chờ | E5 | 3 | Simulation setup | 35 | Chờ | E7 | — | — | 1 | 1 | same_disposition |
| HKF-119 | 31 | Loại | E7 | 1 | Preprint; title page | 26 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-120 | 78 | Loại | E3 | 10 | DQN pricing | 50 | Loại | E7 | 1 | p.1 Header | 0 | 0 | different_exclusion_criterion |
| HKF-121 | 139 | Đưa vào | — | 4 | System model; edge inference | 16 | Loại | E3 | 4 | p.4 III. SYSTEM DESCRIPTION AND PROBLEM FORMULATION | 0 | 0 | different_disposition |
| HKF-122 | 50 | Chờ | E3 | 8 | Case study; Inference Server | 107 | Loại | E3 | 7 | p.7 IV.B.1) Case Study Implementation | 0 | 0 | different_disposition |
| HKF-123 | 100 | Loại | E2 | 6 | Experimental Scenario | 100 | Loại | E3 | 1 | p.1 ABSTRACT | 0 | 0 | different_exclusion_criterion |
| HKF-124 | 113 | Loại | E2 | 4 | Intent inference | 79 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-125 | 15 | Loại | E3 | 6 | PREUS design | 119 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-126 | 129 | Loại | E2 | 12 | Grouping method; feature map extraction | 49 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-127 | 137 | Đưa vào | — | 2 | Introduction; contributions | 59 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-128 | 109 | Đưa vào | — | 9 | System; inference data compressor | 22 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-129 | 49 | Loại | E3 | 4 | Experimental setup; FL updates | 15 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-130 | 38 | Đưa vào | — | 8 | Speculative inference method | 30 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-131 | 55 | Loại | E1 | 4 | Contributions | 105 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-132 | 51 | Loại | E3 | 4 | Offloading Decision Generation and Update | 97 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-133 | 119 | Loại | E2 | 3 | BING-based selection | 65 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-134 | 138 | Đưa vào | — | 11 | Conclusion | 94 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-135 | 87 | Loại | E3 | 3 | Delay and energy model | 134 | Chờ | E7 | — | — | 1 | 1 | different_disposition |
| HKF-136 | 89 | Loại | E2 | 3 | YOLOv5 target detection and ice layer | 135 | Chờ | E7 | — | — | 1 | 1 | different_disposition |

Nguồn [r1_r2_comparison.csv](<human_review_packet/submitted_pair_comparison/r1_r2_comparison.csv>).

### 9.4 Đủ 465 trạng thái tiêu đề/tóm tắt

| Bản ghi | Năm | Tiêu đề | Quyết định vòng này | Mã loại | Bản ghi nguồn |
| --- | --- | --- | --- | --- | --- |
| R0001 | 2026 | Adaptive Partition and Resource Allocation for Collaborative Inference Services in UAV Swarm | Tìm toàn văn vòng đầu | E3 | IEEE-HR:0001 |
| R0002 | 2026 | Promise: Predictive and Cost-Optimal Migrations for Service-Continuous Edge Intelligence in Multi-UAV Networks | Tìm toàn văn vòng đầu | E3 | IEEE-HR:0002 |
| R0003 | 2023 | Dynamic DNN Model Switching for Collaborative Edge Intelligence in UAV Swarm | Tìm toàn văn vòng đầu | E3 | IEEE-HR:0003 |
| R0004 | 2021 | Efficient Edge Intelligence under Clustering for UAV Swarm Networks | Loại | E3 | IEEE-HR:0004 |
| R0005 | 2026 | A Hybrid Multi-Objective Optimization Framework for Energy-Aware UAV Swarm Coordination in Dynamic Environments | Loại | E3 | IEEE-HR:0005 |
| R0006 | 2025 | Joint UAV Deployment and Model Partition for Efficient Collaborative Inference | Tìm toàn văn vòng đầu | E3 | IEEE-HR:0006 |
| R0007 | 2022 | CIOFL: Collaborative Inference-Based Online Federated Learning for UAV Object Detection | Chưa rõ, tìm toàn văn bổ sung | E3 | IEEE-HR:0007 |
| R0008 | 2023 | Green Edge Intelligence for Smart Management of a FANET in Disaster-Recovery Scenarios | Loại | E3 | IEEE-HR:0008 |
| R0009 | 2026 | Deep Reinforcement Learning-Based Task Offloading With Collaborative Inference in UAV-Assisted Mobile Edge Computing Networks | Tìm toàn văn vòng đầu | E3 | IEEE-HR:0009 |
| R0010 | 2024 | Efficient Pipeline Collaborative DNN Inference in Resource-Constrained UAV Swarm | Tìm toàn văn vòng đầu | E3 | IEEE-HR:0010 |
| R0011 | 2026 | Edge Intelligence for IoT Terminal Coordination: A Low-Power SoC-Embedded GNN Framework for UAV Swarm Task Allocation in Smart City Environments | Loại | E3 | IEEE-HR:0011 |
| R0012 | 2021 | Safeguarding Cluster Heads in UAV Swarm Using Edge Intelligence: Linear Discriminant Analysis-Based Cross-Layer Authentication | Loại | E3 | IEEE-HR:0012 |
| R0013 | 2025 | Research on Multi-Uav Buoy Deployment Based on Non-Fragile Consistent Control | Loại | E3 | IEEE-HR:0013 |
| R0014 | 2024 | All-Sky Autonomous Computing in UAV Swarm | Tìm toàn văn vòng đầu | E3 | IEEE-HR:0014 |
| R0015 | 2023 | Energy-Efficient Collaborative DNN Inference in UAV Swarm | Tìm toàn văn vòng đầu | E3 | IEEE-HR:0015 |
| R0016 | 2022 | A FANET to Provide Blockchain On Demand at the Extreme Edge of a 6G Network | Loại | E3 | IEEE-HR:0016 |
| R0017 | 2024 | Network Slice Admission Control for Enhanced Resource Utilization in 6G Multi-UAV Networks | Loại | E3 | IEEE-HR:0017 |
| R0018 | 2026 | Large Language Model-Based QoS-Aware Resource Allocation for Multi-UAV Cooperative Edge Computing Networks | Loại | E3 | IEEE-HR:0018 |
| R0019 | 2023 | Deep Reinforcement Learning for Trajectory Path Planning and Distributed Inference in Resource-Constrained UAV Swarms | Tìm toàn văn vòng đầu | E3 | IEEE-HR:0019 |
| R0020 | 2021 | Edge Intelligence Enabled Soft Decentralized Authentication in UAV Swarm | Loại | E3 | IEEE-HR:0020 |
| R0021 | 2023 | Joint Training and Resource Allocation Optimization for Federated Learning in UAV Swarm | Loại | E3 | IEEE-HR:0021 |
| R0022 | 2025 | Multi-UAV Collaborative Model Inference Based on Hierarchical Reinforcement Learning | Tìm toàn văn vòng đầu | E3 | IEEE-HR:0022 |
| R0023 | 2026 | Edge Agentic Systems Architecture (EASA): Design Patterns for Decentralized and Collaborative Edge Intelligence | Chưa rõ, tìm toàn văn bổ sung | E3 | IEEE-HR:0023 |
| R0024 | 2023 | Collaborative Smart Environmental Monitoring Using Flying Edge Intelligence | Chưa rõ, tìm toàn văn bổ sung | E3 | IEEE-HR:0024 |
| R0025 | 2023 | A New Way of Improving Network by Smart IoE with UAV | Loại | E1 | IEEE-HR:0025 |
| R0026 | 2025 | FL-Assisted Offloading and Resource Allocation in 6G NOMA-Based Low-Altitude Economy Networks | Loại | E3 | IEEE-HR:0026 |
| R0027 | 2026 | EASA: Distributed Agentic Framework for Scalable Federated Edge Intelligence | Chưa rõ, tìm toàn văn bổ sung | E3 | IEEE-HR:0027 |
| R0028 | 2026 | Closing the Loop: Link-Aware Dataset Generation and Edge Learning in UAV-Based Inference Aerial Platforms | Chưa rõ, tìm toàn văn bổ sung | E3 | IEEE-HR:0028 |
| R0029 | 2022 | Reliable DNN Partitioning for UAV Swarm | Tìm toàn văn vòng đầu | E3 | IEEE-HR:0029 |
| R0030 | 2026 | QoS-Driven User Offloading via IRS in UEC-6G Networks | Loại | E3 | IEEE-HR:0030 |
| R0031 | 2024 | Distributed Machine Learning for UAV Swarms: Computing, Sensing, and Semantics | Loại | E1 | IEEE-HR:0031 |
| R0032 | 2026 | Joint UAV Trajectory Optimization and Edge-End Resource Coordination via Lyapunov-Guided Multi-Agent DRL | Loại | E3 | IEEE-HR:0032 |
| R0033 | 2024 | Distributed DRL-Based Intelligent Over-the-Air Computation in Unmanned Aerial Vehicle Swarm-Assisted Intelligent Transportation System | Loại | E3 | IEEE-HR:0033 |
| R0034 | 2026 | Internet of Drones (IoD) for Environmental Monitoring: A Review of Applications, Challenges, and Simulation Methodologies | Loại | E1 | IEEE-HR:0034 |
| R0035 | 2026 | UAV-Based Target Detection, Tracking, and Prediction: A Survey From Classical Models to AI-RAN Intelligence | Loại | E1 | IEEE-HR:0035 |
| R0036 | 2026 | Wider Eyes in the Sky: Scene-Adaptive Video Analytics in Low-Altitude Surveillance Networks | Chưa rõ, tìm toàn văn bổ sung | E3 | IEEE-HR:0036 |
| R0037 | 2026 | Federated Multiagent Reinforcement Learning With Knowledge Reuse for Robust Cooperation in Edge-Intelligent IoT Systems | Loại | E3 | IEEE-HR:0037 |
| R0038 | 2025 | On Convolutional Neural Networks for Mini UAV Swarms | Tìm toàn văn vòng đầu | E3 | IEEE-HR:0038 |
| R0039 | 2026 | MUNINN: Multi-hop UAV Network for Intelligent Non-synchronous Nodes | Loại | E3 | IEEE-HR:0039 |
| R0040 | 2025 | Blockchain-Aided Digital Twin Offloading Mechanism in Space-Air-Ground Networks | Loại | E3 | IEEE-HR:0040 |
| R0041 | 2025 | AI-Enabled Cross-Layer QoS Routing Framework for Mission-Critical 5G/6G-Integrated MANETs and UAV Swarms | Loại | E3 | IEEE-HR:0041 |
| R0042 | 2025 | Research on Bipartite Synchronization of Multi-Agent Systems in Complex Networks Under Distributed Control Strategies | Loại | E2 | IEEE-HR:0042 |
| R0043 | 2023 | Multi-UAV Maritime Search and Rescue with DNN Inference Acceleration | Tìm toàn văn vòng đầu | E3 | IEEE-COMP:0002 |
| R0044 | 2024 | DNN-Based Task Partitioning and Offloading with Reliability Guarantees in Multi-UAV-Assisted MEC System | Tìm toàn văn vòng đầu | E3 | IEEE-COMP:0003 |
| R0045 | 2026 | DNN Task Partitioning and Migration Strategies in Multi-UAV-Assisted Mobile Edge Computing | Tìm toàn văn vòng đầu | E3 | IEEE-COMP:0006 |
| R0046 | 2026 | Intelligent 3D Trajectory Planning and Resource Allocation for Heterogeneous Multi-UAV Communications Using Deep Learning | Loại | E3 | IEEE-COMP:0010 |
| R0047 | 2026 | Joint UAV Placement and Dependent Task Offloading in Multi-UAV MEC Networks: A Graph Attention Enhanced DRL Approach | Tìm toàn văn vòng đầu | E3 | IEEE-COMP:0011 |
| R0048 | 2026 | Toward Inference Latency Optimization for Scalable Collaborative Multi-UAV Analytics | Tìm toàn văn vòng đầu | E3 | IEEE-COMP:0012 |
| R0049 | 2026 | Multi-UAV Interception Decision-Making via Meta Reinforcement Learning | Loại | E3 | IEEE-COMP:0014 |
| R0050 | 2024 | Knowledge Distillation-Based Robust UAV Swarm Communication Under Malicious Attacks | Loại | E3 | IEEE-COMP:0015 |
| R0051 | 2023 | A Review of Link Scheduling Strategies in Low Density Multi Relay UAVs-assisted FANET | Loại | E1 | IEEE-COMP:0016 |
| R0052 | 2025 | Energy-Efficient Decentralized AI-RFDE Drone Swarm Defense Using Transformer Perception, DRL Coordination, and Bayesian Risk Modeling | Chưa rõ, tìm toàn văn bổ sung | E3 | IEEE-COMP:0017 |
| R0053 | 2026 | AoI- and Energy-Efficient Multi-UAV Coordination via Hierarchical Deep Reinforcement Learning | Loại | E3 | IEEE-COMP:0018 |
| R0054 | 2026 | Heading-Coupled STAR-RIS Assisted Multi-UAV Networks for Semantic ISCC | Tìm toàn văn vòng đầu | E3 | IEEE-COMP:0019 |
| R0055 | 2026 | XGBoost with Temporal Features for Intra-Cluster Uplink Throughput Prediction in 3D Mobile Hierarchical FANET Scenarios | Loại | E3 | IEEE-COMP:0020 |
| R0056 | 2024 | Righteous: Automatic Right-Sizing for Complex Edge Deployments | Chưa rõ, tìm toàn văn bổ sung | E3 | IEEE-COMP:0021 |
| R0057 | 2026 | DeepSet-Enhanced Edge Reinforcement Learning for UAV Autonomous Landing and Takeoff at Portable Vertiports | Loại | E3 | SCOPUS-HR:0002 |
| R0058 | 2025 | Efficient AI Inference Offloading for UAVs via Distributed Auctions in Dynamic Edge Environments | Tìm toàn văn vòng đầu | E3 | SCOPUS-HR:0003 |
| R0059 | 2025 | Adaptive model switching of collaborative inference for multi-CNN streams in UAV swarm | Tìm toàn văn vòng đầu | E3 | SCOPUS-HR:0005 |
| R0060 | 2026 | Distributed Privacy-Preserving Fusion for Multi-UAV Target Localization via Free-Noise Masking | Loại | E3 | SCOPUS-HR:0008 |
| R0061 | 2025 | Autonomous Drone Swarms for Environmental Monitoring and Wildfire Detection Using Edge Intelligence | Chưa rõ, tìm toàn văn bổ sung | E3 | SCOPUS-HR:0011 |
| R0062 | 2024 | Elastic Collaborative Edge Intelligence for UAV Swarm: Architecture, Challenges, and Opportunities | Tìm toàn văn vòng đầu | E3 | SCOPUS-HR:0013 |
| R0063 | 2026 | A cognitive synergetic hierarchical framework for UAV swarm combat via speculative inference and role-decoupled reinforcement learning | Tìm toàn văn vòng đầu | E3 | SCOPUS-HR:0014 |
| R0064 | 2025 | Joint optimization of data sensing and computing in the air–ground collaborative inference framework: A multi-agent hybrid-action DRL approach | Tìm toàn văn vòng đầu | E3 | SCOPUS-HR:0016 |
| R0065 | 2026 | Data Poisoning Offensive and Defensive System in FL-Enabled Low-Altitude IoT Scenario: Unlearnable Example Attack and Model Similarity Defend | Loại | E3 | SCOPUS-HR:0017 |
| R0066 | 2026 | Adaptive Edge Intelligent Joint Optimization of UAV Computation Offloading and Trajectory Under Time-Varying Channels | Loại | E3 | SCOPUS-HR:0018 |
| R0067 | 2026 | Edge-Responsive Local-Repair Particle Swarm Optimization for Dynamic Spatiotemporal Task Allocation of IoT-Connected UAV Swarms | Loại | E3 | SCOPUS-HR:0020 |
| R0068 | 2025 | Multi-Agent Meta Reinforcement Learning for Reliable and Low-Latency Distributed Inference in Resource-Constrained UAV Swarms | Tìm toàn văn vòng đầu | E3 | SCOPUS-HR:0022 |
| R0069 | 2025 | Bridging Mobility and Federated Learning: Toward Dynamic Client Orchestration in Distributed Edge Systems | Loại | E3 | SCOPUS-HR:0023 |
| R0070 | 2023 | Joint UAV deployment, SF placement, and collaborative task scheduling in heterogeneous multi-UAV-empowered edge intelligence | Tìm toàn văn vòng đầu | E3 | SCOPUS-HR:0024 |
| R0071 | 2025 | LE-MHAPPO-Enhanced DNN Task Partitioning in Energy-Harvesting Heterogeneous UAV Swarms | Tìm toàn văn vòng đầu | E3 | SCOPUS-HR:0025 |
| R0072 | 2025 | Safelearning: Mobility-Aware Client Selection in Federated Edge Learning over UAV Networks | Loại | E3 | SCOPUS-HR:0026 |
| R0073 | 2024 | End-to-End Latency Optimization for Resilient Distributed Convolutional Neural Network Inference in Resource-Constrained Unmanned Aerial Vehicle Swarms | Tìm toàn văn vòng đầu | E3 | SCOPUS-HR:0027 |
| R0074 | 2026 | Orion: A Collaborative Edge Inference Framework for Large Language Models Processing Multi-Sensor Data in UAV Swarms | Tìm toàn văn vòng đầu | E3 | SCOPUS-HR:0028 |
| R0075 | 2026 | CIDER: Collaborative Inference with Distilled Early-Exit Routing for Multi-UAV Edge Networks | Tìm toàn văn vòng đầu | E3 | SCOPUS-HR:0030 |
| R0076 | 2025 | Communication-Aware Optimizers for FedMeta Learning in Aerial Wireless Networks | Loại | E3 | SCOPUS-HR:0034 |
| R0077 | 2026 | Distributed split computing using diffusive metrics for UAV swarms | Tìm toàn văn vòng đầu | E3 | SCOPUS-HR:0037 |
| R0078 | 2026 | An intelligent and adaptive security framework for UAV swarms: a cross-layer approach integrating highly reliable EPUF, DRL-based key management, and distributed ledger technology | Loại | E3 | SCOPUS-HR:0039 |
| R0079 | 2026 | CC-MBS: A Missing-Modality-Robust Multimodal Sample Selection Strategy for UAV Swarms | Loại | E3 | SCOPUS-HR:0041 |
| R0080 | 2025 | Edge-Cloud Collaborative Model Inference for Aerial Networks with Distributionally Diverse Data | Tìm toàn văn vòng đầu | E3 | SCOPUS-HR:0042 |
| R0081 | 2022 | IDEA: Intelligent Divine Eye on Air through Multi-UAV Collaborative Inference | Chưa rõ, tìm toàn văn bổ sung | E7 | SCOPUS-HR:0043 |
| R0082 | 2023 | LLHR: Low Latency and High Reliability CNN Distributed Inference for Resource-Constrained UAV Swarms | Tìm toàn văn vòng đầu | E3 | SCOPUS-HR:0046 |
| R0083 | 2025 | Distributed inference in IoT-based aerial network of UAVs | Tìm toàn văn vòng đầu | E3 | SCOPUS-HR:0049 |
| R0084 | 2026 | QuaRTA-6G: Unified Post-Quantum Security and Quantum Learning for UAVs in 6G IoT | Loại | E3 | SCOPUS-HR:0053 |
| R0085 | 2025 | Enhancing UAV-assisted vehicle edge computing networks through a digital twin-driven task offloading framework | Loại | E3 | SCOPUS-HR:0055 |
| R0086 | 2024 | A Time-Continuous Federated Learning Framework for Enabling Intelligent Applications Over Latency-Critical Aerial Networks | Loại | E3 | SCOPUS-HR:0058 |
| R0087 | 2025 | QoE-aware Multicast-Unicast Transmission Scheme For Multi-UAV Assisted Virtual Reality Live Streaming Systems | Loại | E3 | SCOPUS-HR:0060 |
| R0088 | 2025 | An Efficient Task Scheduling Framework for Large-Scale 3D Reconstruction in Multi-UAV Edge-Intelligence Systems † | Loại | E3 | SCOPUS-HR:0062 |
| R0089 | 2023 | A hybrid fast inference approach with distributed neural networks for edge computing enabled UAV swarm | Tìm toàn văn vòng đầu | E3 | SCOPUS-HR:0064 |
| R0090 | 2025 | Aeroagrinet: Swarm-Enabled Flying Edge Framework for Real-Time Agricultural Intelligence | Chưa rõ, tìm toàn văn bổ sung | E3 | SCOPUS-HR:0066 |
| R0091 | 2022 | Deep reinforcement learning-based joint task and energy offloading in UAV-aided 6G intelligent edge networks | Chưa rõ, tìm toàn văn bổ sung | E3 | SCOPUS-HR:0067 |
| R0092 | 2026 | A DRL-Assisted Decentralized Framework for UAV Swarm Collaborative Inference | Tìm toàn văn vòng đầu | E3 | SCOPUS-HR:0068 |
| R0093 | 2026 | RDA-CAFL: Reputation-Dynamic and Distillation-based Asynchronous Conflict-Aware Federated Learning for UAV Networks | Loại | E3 | SCOPUS-HR:0070 |
| R0094 | 2021 | GEESE: Edge computing enabled by UAVs | Loại | E3 | SCOPUS-HR:0072 |
| R0095 | 2026 | Multi-UAV cooperative inference for IoVs: Dynamic partitioning and caching optimization | Tìm toàn văn vòng đầu | E3 | SCOPUS-HR:0073 |
| R0096 | 2025 | ARIES: Autonomous Reconnaissance, Inspection and Exploration System for Hybrid Single and Multi-UAV Building Inspection Approach after Disaster | Tìm toàn văn vòng đầu | E3 | SCOPUS-COMP:0002 |
| R0097 | 2026 | AI-Empowered Multi-UAV and IRS Collaboration for Spectrum and Energy Optimization in B5G Networks | Loại | E3 | SCOPUS-COMP:0004 |
| R0098 | 2024 | Distributed multi-agent deep reinforcement learning for trajectory planning in UAVs-assisted edge offloading | Loại | E3 | SCOPUS-COMP:0005 |
| R0099 | 2025 | High-Throughput UAV Video Processing: A Multithreaded Architecture for Real-Time Deep Learning-Based Image Analysis | Chưa rõ, tìm toàn văn bổ sung | E3 | SCOPUS-COMP:0007 |
| R0100 | 2026 | GAE-LSTMs: An End-to-End Method for Topology Inference in Dynamic Communication Networks | Loại | E2 | SCOPUS-COMP:0009 |
| R0101 | 2026 | A Hybrid deep learning and Heuristic framework for optimizing 3D deployment of Multi-UAV-assisted Multi-user systems | Loại | E3 | SCOPUS-COMP:0017 |
| R0102 | 2026 | A Lightweight Resource Scheduling Method for Multi-UAVs Based on EAS-LRPO | Loại | E3 | SCOPUS-COMP:0020 |
| R0103 | 2026 | Joint Task Allocation and Charging Scheduling for UAVs: Managing Corridor Congestion and Non-Linear Hovering Penalties | Loại | E3 | SCOPUS-COMP:0021 |
| R0104 | 2026 | Adaptive Reinforcement Learning-Driven Jellyfish Search Optimizer for Cooperative Multi-UAV Path Planning Under Dynamic and Adversarial Conditions | Loại | E3 | SCOPUS-COMP:0023 |
| R0105 | 2025 | Green Multi-Agent Collaborative Networking with Integrated Sensing, Communication, and Computing: A Reinforcement Learning Approach | Chưa rõ, tìm toàn văn bổ sung | E3 | SCOPUS-COMP:0024 |
| R0106 | 2025 | Robust Group Target Awareness Inference in Multi-UAV-Enabled ISCC Networks Based on Split Deep Reinforcement Learning | Tìm toàn văn vòng đầu | E3 | SCOPUS-COMP:0026 |
| R0107 | 2026 | Joint Semantic Compression and Resource Allocation for Multi-UAV Networks: A Knowledge-Guided Reinforcement Learning Approach | Tìm toàn văn vòng đầu | E3 | SCOPUS-COMP:0032 |
| R0108 | 2023 | BLOCKCHAIN-INTEGRATED SECURE EDGE INTELLIGENCE FRAMEWORK FOR AUTONOMOUS DRONE SWARMS | Chưa rõ, tìm toàn văn bổ sung | E3 | OPENALEX-HR:0010 |
| R0109 | 2026 | LAEI: Layered Autonomous Edge Intelligence Framework for Robust UAV Swarm Operations | Loại | E7 | OPENALEX-HR:0016 |
| R0110 | 2026 | RDI-LLM: A Resilient Distributed Inference Framework for LLMs in Resource-Constrained UAV Swarms | Tìm toàn văn vòng đầu | E3 | OPENALEX-HR:0018 |
| R0111 | 2025 | Research on Ground Wide-Area Network Communication Coverage Method Based on Multi-UAV Swarm | Chưa rõ, tìm toàn văn bổ sung | E3 | OPENALEX-HR:0019 |
| R0112 | 2026 | Architectures and Methods for Cooperative Autonomy in Multi-UAV Swarms: A PRISMA-Guided Systematic Review and Research Agenda | Loại | E1 | OPENALEX-HR:0021 |
| R0113 | 2026 | A Neuromorphic Spiking Neural Network-Based Continual Learning Framework for Energy-Efficient Edge Intelligence in Autonomous UAV Swarm Navigation | Chưa rõ, tìm toàn văn bổ sung | E3 | OPENALEX-HR:0026 |
| R0114 | 2024 | AI in Autonomous Drone Swarms: Coordinating Complex Missions | Loại | E7 | OPENALEX-HR:0033 |
| R0115 | 2024 | Efficient Management of Resource-Constrained UAV Swarms in Critical Applications | Chưa rõ, tìm toàn văn bổ sung | E7 | OPENALEX-HR:0036 |
| R0116 | 2026 | D-MAKER: Distributed Evidential Reasoning for Interpretable Collaborative Inference | Chưa rõ, tìm toàn văn bổ sung | E7 | OPENALEX-HR:0037 |
| R0117 | 2026 | An Integrated IoT–AI–UAV Swarm Architecture for Intelligent Autonomous Airport Security | Chưa rõ, tìm toàn văn bổ sung | E3 | OPENALEX-HR:0038 |
| R0118 | 2026 | NetMoE: Joint Trajectory Planning and Distributed Mixture-of-Experts Inference for UAV Swarms | Tìm toàn văn vòng đầu | E3 | OPENALEX-HR:0039 |
| R0119 | 2026 | REINFORCEMENT LEARNING FOR ROUTING AND RESOURCE ALLOCATION IN FANET: A REVIEW | Loại | E1 | OPENALEX-HR:0044 |
| R0120 | 2026 | LSP-Swarm: A Learned Semantic Protocol for Resilient Multi-Hop Distributed Inference | Loại | E7 | OPENALEX-HR:0046 |
| R0121 | 2026 | A LINK-LAYER MODEL OF A UAV SWARM MESH NETWORK WITH ENCAPSULATION OF INTERMEDIATE DEEP NEURAL NETWORK ACTIVATIONS: ANALYTICAL EVALUATION OF LATENCY AND TRAFFIC VOLUME | Tìm toàn văn vòng đầu | E3 | OPENALEX-HR:0049 |
| R0122 | 2026 | Trust-Driven Multi-Criteria Aerial Networking for Mission-Critical IoT with Localization Uncertainty | Chưa rõ, tìm toàn văn bổ sung | E3 | OPENALEX-HR:0055 |
| R0123 | 2025 | Multimodal Large Models-Driven Precise Perception in Complex Low-Altitude UAV Environments: A Survey on Adaptive Edge Intelligence and Swarm Collaboration | Loại | E1 | OPENALEX-HR:0056 |
| R0124 | 2026 | Edge Intelligence for Resource-Constrained Micro and Nano UAVs: A Cross-Layer Review From Onboard TinyML to Cooperative Swarm Autonomy | Loại | E1 | OPENALEX-HR:0059 |
| R0125 | 2026 | UAV Extreme Edge Computing for Real Time AI Inference: A Distributed Processing Approach | Chưa rõ, tìm toàn văn bổ sung | E2 | OPENALEX-HR:0063 |
| R0126 | 2026 | Knowledge Aggregation in Autonomous Systems via Pre-Trained Model | Chưa rõ, tìm toàn văn bổ sung | E7 | OPENALEX-HR:0066 |
| R0127 | 2026 | Energy-Efficient Drone Design with Solar-Powered Hybrid Propulsion System for Extended Flight Duration | Loại | E7 | OPENALEX-HR:0069 |
| R0128 | 2026 | Toward Secure Visual Semantic Communication: A Semantic Segmentation Perspective | Chưa rõ, tìm toàn văn bổ sung | E2 | OPENALEX-HR:0070 |
| R0129 | 2026 | Chained Attacks on Drone-Based Federated Learning: From Network Disruption to Device Impersonation | Loại | E7 | OPENALEX-HR:0073 |
| R0130 | 2026 | Digital Twin-Assisted Offloading and Resource Allocation Optimisation for a Multi-agent Low-Altitude Economy Networks | Chưa rõ, tìm toàn văn bổ sung | E3 | OPENALEX-HR:0075 |
| R0131 | 2026 | Toward 6G-Empowered Multi-Machine Collaboration in Smart Agriculture: A Communication-Control Co-Design Survey | Loại | E1 | OPENALEX-HR:0078 |
| R0132 | 2026 | Human-Centred and Explainable AI Framework for Operational Deployment of Transformer-MARL Distributed Air-Defence Systems in Contested Electromagnetic Environments | Chưa rõ, tìm toàn văn bổ sung | E7 | OPENALEX-HR:0080 |
| R0133 | 2026 | Toward Low-Carbon Aerial Intelligence: A Comprehensive Review of Evolution, Applications, and Future Trends | Loại | E1 | OPENALEX-HR:0082 |
| R0134 | 2026 | Intelligent UAV technologies for public safety applications: a structured narrative review and future research directions | Loại | E1 | OPENALEX-HR:0083 |
| R0135 | 2026 | A Comprehensive Review on Integrated Sensing, Communication, and Computing in Internet of Vehicles through Unmanned Aerial Vehicle: Recent Advances, Key Technologies, and Future Directions | Loại | E1 | OPENALEX-HR:0085 |
| R0136 | 2026 | Joint Scheduling of Sensing Data Offloading and Edge Inference for Multi-UAV Networks | Loại | E7 | OPENALEX-COMP:0008 |
| R0137 | 2026 | MARL-based Reliability-aware Video Analytics in Multi-UAV-Assisted MEC Systems | Chưa rõ, tìm toàn văn bổ sung | E3 | OPENALEX-COMP:0014 |
| R0138 | 2023 | Toward cooperative multi-agent video streaming perception | Chưa rõ, tìm toàn văn bổ sung | E2 | OPENALEX-COMP:0028 |
| R0139 | 2026 | High-Performance Aerial Object Detection: Leveraging YOLO and PySpark in a Distributed Computing Environment | Chưa rõ, tìm toàn văn bổ sung | E2 | OPENALEX-COMP:0030 |
| R0140 | 2023 | Decentralized mission planning for multiple unmanned aerial vehicles | Loại | E1 | OPENALEX-COMP:0031 |
| R0141 | 2026 | DNN Partitioning for Cooperative Inference in Edge Intelligence : Modeling, Solutions, Toolchains | Loại | E1 | ACM-HR+COMP:0001 |
| R0142 | 2026 | Development of drone swarm intelligence applications | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0002 |
| R0143 | 2024 | Cost-Efficient Federated Learning for Edge Intelligence in Multi-Cell Networks | Loại | E3 | ACM-HR+COMP:0004 |
| R0144 | 2025 | Real-Time Edge Intelligence in UAV for Search-and-Rescue: Onboard Energy-Efficient Video Summarisation with Reduced Data Transmission | Chưa rõ, tìm toàn văn bổ sung | E2 | ACM-HR+COMP:0005 |
| R0145 | 2025 | LLM-based UAV Path Planning for Autonomous and Adaptive Industry Systems | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0006 |
| R0146 | 2025 | Edge-Enabled Scalable Routing via Graph Neural Network Pruning and Metaheuristic Optimization | Loại | E3 | ACM-HR+COMP:0007 |
| R0147 | 2026 | Training Machine Learning Models at the Edge: A Survey | Loại | E1 | ACM-HR+COMP:0008 |
| R0148 | 2026 | Two-Stage Deep Energy Optimization for UAV-Assisted Edge Computing: JointTask Offloading and Deployment | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0009 |
| R0149 | 2026 | Recent Advances in Transformer and Large Language Models for UAV Applications | Loại | E1 | ACM-HR+COMP:0010 |
| R0150 | 2026 | BDIM '26: Proceedings of the 2026 International Conference on Big Data and Intelligent Manufacturing | Loại | E7 | ACM-HR+COMP:0011 |
| R0151 | 2025 | Introduction to the Special Issue on Intelligent Applications of Web 3.0 and Metaverse for Connected Autonomous Vehicles | Loại | E1 | ACM-HR+COMP:0012 |
| R0152 | 2023 | A Survey on UAV-Enabled Edge Computing: Resource Management Perspective | Loại | E1 | ACM-HR+COMP:0013 |
| R0153 | 2025 | FLEdge-AI '25: Proceedings of the Federated Learning and Edge AI for Privacy and Mobility | Loại | E7 | ACM-HR+COMP:0014 |
| R0154 | 2023 | A Survey of Next-generation Computing Technologies in Space-air-ground Integrated Networks | Loại | E1 | ACM-HR+COMP:0015 |
| R0155 | 2026 | ICAIAgent '26: Proceedings of the 2026 International Conference on Artificial Intelligence and Agents | Loại | E7 | ACM-HR+COMP:0016 |
| R0156 | 2025 | IoTML '25: Proceedings of the 2025 5th International Conference on Internet of Things and Machine Learning | Loại | E7 | ACM-HR+COMP:0017 |
| R0157 | 2025 | E2AR: An Energy-Efficient Augmented Reality Framework for Collaborative Multi-Drone Systems | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0174 |
| R0158 | 2025 | SMBD '25: Proceedings of the 2025 International Conference on Simulation, Modeling and Big Data | Loại | E7 | ACM-HR+COMP:0019 |
| R0159 | 2026 | MobiHoc '26: Proceedings of the Twenty-seventh International Symposium on Theory, Algorithmic Foundations, and Protocol Design for Mobile Networks and Mobile Computing | Loại | E7 | ACM-HR+COMP:0020 |
| R0160 | 2026 | Energy-Efficient Resource Management in Microservices-Based Fog and Edge Computing: State-of-the-Art and Future Directions | Loại | E1 | ACM-HR+COMP:0021 |
| R0161 | 2025 | BDCTA '25: Proceedings of the 2025 International Conference on Big Data, Communication Technology and Computer Applications | Loại | E7 | ACM-HR+COMP:0022 |
| R0162 | 2024 | A Survey on Emerging Trends and Applications of 5G and 6G to Healthcare Environments | Loại | E1 | ACM-HR+COMP:0023 |
| R0163 | 2023 | ACM TURC '23: Proceedings of the ACM Turing Award Celebration Conference - China 2023 | Loại | E7 | ACM-HR+COMP:0201 |
| R0164 | 2024 | Integration of Sensing, Communication, and Computing for Metaverse: A Survey | Loại | E1 | ACM-HR+COMP:0025 |
| R0165 | 2025 | QSTMF: Quantum-Secured Trust Management Framework for VANETs in Web 3.0 and Metaverse | Loại | E2 | ACM-HR+COMP:0026 |
| R0166 | 2024 | ECPDC '24: Proceedings of the 2024 International Academic Conference on Edge Computing, Parallel and Distributed Computing | Loại | E7 | ACM-HR+COMP:0027 |
| R0167 | 2025 | ACAIB '25: Proceedings of the 2025 5th International Conference on Automation Control, Algorithm and Intelligent Bionics | Loại | E7 | ACM-HR+COMP:0028 |
| R0168 | 2025 | IOT '25: Proceedings of the 15th International Conference on the Internet of Things | Loại | E7 | ACM-HR+COMP:0029 |
| R0169 | 2026 | CAICE '26: Proceedings of the 5th International Conference on Computer, Artificial Intelligence and Control Engineering | Loại | E7 | ACM-HR+COMP:0030 |
| R0170 | 2023 | A Secure and Intelligent Data Sharing Scheme for UAV-Assisted Disaster Rescue | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0031 |
| R0171 | 2026 | ICCNS '25: Proceedings of the 2025 15th International Conference on Communication and Network Security | Loại | E7 | ACM-HR+COMP:0032 |
| R0172 | 2024 | ICDCN '24: Proceedings of the 25th International Conference on Distributed Computing and Networking | Loại | E7 | ACM-HR+COMP:0033 |
| R0173 | 2026 | CIBDA '26: Proceedings of the 2026 7th International Conference on Computer Information and Big Data Applications | Loại | E7 | ACM-HR+COMP:0182 |
| R0174 | 2025 | ADMIT '24: Proceedings of the 2024 3rd International Conference on Algorithms, Data Mining, and Information Technology | Loại | E7 | ACM-HR+COMP:0206 |
| R0175 | 2026 | BDCTA '26: Proceedings of the 2026 2nd International Conference on Big Data, Communication Technology and Computer Applications | Loại | E7 | ACM-HR+COMP:0036 |
| R0176 | 2026 | AIIIP '26: Proceedings of the 2026 5th International Conference on Artificial Intelligence and Intelligent Information Processing | Loại | E7 | ACM-HR+COMP:0198 |
| R0177 | 2026 | ICDSIC '26: Proceedings of the 2026 2nd International Conference on Digital Society and Intelligent Computing | Loại | E7 | ACM-HR+COMP:0038 |
| R0178 | 2024 | ASPLOS '24: Proceedings of the 29th ACM International Conference on Architectural Support for Programming Languages and Operating Systems, Volume 2 | Loại | E7 | ACM-HR+COMP:0039 |
| R0179 | 2024 | CAICE '24: Proceedings of the 3rd International Conference on Computer, Artificial Intelligence and Control Engineering | Loại | E7 | ACM-HR+COMP:0040 |
| R0180 | 2024 | SEC '23: Proceedings of the Eighth ACM/IEEE Symposium on Edge Computing | Loại | E7 | ACM-HR+COMP:0192 |
| R0181 | 2025 | IoTCCT '25: Proceedings of the 2025 3rd International Conference on Internet of Things and Cloud Computing Technology | Loại | E7 | ACM-HR+COMP:0042 |
| R0182 | 2026 | ICACS '25: Proceedings of the 9th International Conference on Algorithms, Computing and Systems | Loại | E7 | ACM-HR+COMP:0043 |
| R0183 | 2026 | MobiCom '26: Proceedings of the 32nd Annual International Conference on Mobile Computing and Networking | Loại | E7 | ACM-HR+COMP:0044 |
| R0184 | 2026 | ICCCM '26: Proceedings of the 14th International Conference on Computer and Communications Management | Loại | E7 | ACM-HR+COMP:0180 |
| R0185 | 2026 | ICBAR '25: Proceedings of the 2025 5th International Conference on Big Data, Artificial Intelligence and Risk Management | Loại | E7 | ACM-HR+COMP:0203 |
| R0186 | 2026 | MLNN '26: Proceedings of the 2026 International Conference on Machine Learning and Neural Networks | Loại | E7 | ACM-HR+COMP:0047 |
| R0187 | 2024 | SPML '24: Proceedings of the 2024 7th International Conference on Signal Processing and Machine Learning | Loại | E7 | ACM-HR+COMP:0048 |
| R0188 | 2026 | CAIC '26: Proceedings of the 2026 International Conference on Artificial Intelligence and Control | Loại | E7 | ACM-HR+COMP:0188 |
| R0189 | 2026 | MIDA 2026: Proceedings of the 3rd International Conference on Machine Intelligence and Digital Applications | Loại | E7 | ACM-HR+COMP:0050 |
| R0190 | 2024 | MM '24: Proceedings of the 32nd ACM International Conference on Multimedia | Loại | E7 | ACM-HR+COMP:0051 |
| R0191 | 2026 | MLIC '26: Proceedings of the 2026 3rd International Conference on Machine Learning and Intelligent Computing | Loại | E7 | ACM-HR+COMP:0185 |
| R0192 | 2026 | BDAIE 2026: Proceedings of the 2026 2nd International Conference on Big Data, Artificial Intelligence and Digital Economy | Loại | E7 | ACM-HR+COMP:0053 |
| R0193 | 2024 | AISNS '23: Proceedings of the 2023 International Conference on Artificial Intelligence, Systems and Network Security | Loại | E7 | ACM-HR+COMP:0054 |
| R0194 | 2024 | ICCIP '23: Proceedings of the 2023 9th International Conference on Communication and Information Processing | Loại | E7 | ACM-HR+COMP:0055 |
| R0195 | 2024 | AAMAS '24: Proceedings of the 23rd International Conference on Autonomous Agents and Multiagent Systems | Loại | E7 | ACM-HR+COMP:0056 |
| R0196 | 2023 | Internetware '23: Proceedings of the 14th Asia-Pacific Symposium on Internetware | Loại | E7 | ACM-HR+COMP:0057 |
| R0197 | 2025 | AICSS '25: Proceedings of the 2025 International Symposium on Artificial Intelligence and Computational Social Sciences | Loại | E7 | ACM-HR+COMP:0058 |
| R0198 | 2023 | SenSys '22: Proceedings of the 20th ACM Conference on Embedded Networked Sensor Systems | Loại | E7 | ACM-HR+COMP:0059 |
| R0199 | 2023 | ICCPS '23: Proceedings of the ACM/IEEE 14th International Conference on Cyber-Physical Systems (with CPS-IoT Week 2023) | Loại | E7 | ACM-HR+COMP:0060 |
| R0200 | 2026 | AIPD '26: Proceedings of the 2nd International Conference on Artificial Intelligence and Product Design | Loại | E7 | ACM-HR+COMP:0062 |
| R0201 | 2025 | ICCIP '24: Proceedings of the 2024 10th International Conference on Communication and Information Processing | Loại | E7 | ACM-HR+COMP:0063 |
| R0202 | 2025 | ICCMT '25: Proceedings of the 2025 2nd International Conference on Computer and Multimedia Technology | Loại | E7 | ACM-HR+COMP:0064 |
| R0203 | 2023 | SPML '23: Proceedings of the 2023 6th International Conference on Signal Processing and Machine Learning | Loại | E7 | ACM-HR+COMP:0065 |
| R0204 | 2026 | ICCSMT '25: Proceedings of the 2025 6th International Conference on Computer Science and Management Technology | Loại | E7 | ACM-HR+COMP:0184 |
| R0205 | 2025 | MSCE '25: Proceedings of the 2025 International Conference on Management Science and Computer Engineering | Loại | E7 | ACM-HR+COMP:0067 |
| R0206 | 2025 | ICAISM '25: Proceedings of the 2025 International Conference on Artificial Intelligence and Smart Manufacturing | Loại | E7 | ACM-HR+COMP:0068 |
| R0207 | 2023 | CNSM '22: Proceedings of the 18th International Conference on Network and Service Management | Loại | E7 | ACM-HR+COMP:0069 |
| R0208 | 2024 | CNSCT '24: Proceedings of the 2024 3rd International Conference on Cryptography, Network Security and Communication Technology | Loại | E7 | ACM-HR+COMP:0070 |
| R0209 | 2023 | ACM MobiCom '23: Proceedings of the 29th Annual International Conference on Mobile Computing and Networking | Loại | E7 | ACM-HR+COMP:0071 |
| R0210 | 2024 | ICIMMI '23: Proceedings of the 5th International Conference on Information Management & Machine Intelligence | Loại | E7 | ACM-HR+COMP:0072 |
| R0211 | 2026 | EDCS '26: Proceedings of the 3rd International Conference on Educational Digitalization and Computer Science in the Guangdong-Hong Kong-Macao Greater Bay Area | Loại | E7 | ACM-HR+COMP:0216 |
| R0212 | 2025 | DEAI '25: Proceedings of the 2nd Guangdong-Hong Kong-Macao Greater Bay Area International Conference on Digital Economy and Artificial Intelligence | Loại | E7 | ACM-HR+COMP:0213 |
| R0213 | 2024 | ICBAR '23: Proceedings of the 2023 3rd International Conference on Big Data, Artificial Intelligence and Risk Management | Loại | E7 | ACM-HR+COMP:0075 |
| R0214 | 2025 | SC '25: Proceedings of the International Conference for High Performance Computing, Networking, Storage and Analysis | Loại | E7 | ACM-HR+COMP:0076 |
| R0215 | 2025 | CISAI '25: Proceedings of the 2025 8th International Conference on Computer Information Science and Artificial Intelligence | Loại | E7 | ACM-HR+COMP:0077 |
| R0216 | 2024 | CCS '24: Proceedings of the 2024 on ACM SIGSAC Conference on Computer and Communications Security | Loại | E7 | ACM-HR+COMP:0078 |
| R0217 | 2026 | ASE '26: Proceedings of the 41st IEEE/ACM International Conference on Automated Software Engineering | Loại | E7 | ACM-HR+COMP:0079 |
| R0218 | 2026 | Large-Scale UAV Swarm Coordination for Sensing and Communication: A Spatiotemporal Perspective | Chưa rõ, tìm toàn văn bổ sung | E1 | ACM-HR+COMP:0080 |
| R0219 | 2024 | A Survey on Security of UAV Swarm Networks: Attacks and Countermeasures | Loại | E1 | ACM-HR+COMP:0081 |
| R0220 | 2025 | Screening Method of Distributed Cooperative Navigation Factors for Uav Swarm | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0082 |
| R0221 | 2026 | MACE: A Physics-Informed Multi-modal Large Language Model for Strategic UAV Swarm Confrontation | Tìm toàn văn vòng đầu | E3 | ACM-HR+COMP:0083 |
| R0222 | 2026 | Research Review on the Application of Deep Reinforcement Learning in Fixed-Wing UAV Swarm Control | Loại | E1 | ACM-HR+COMP:0084 |
| R0223 | 2025 | Outdoor Multi-UAV Collaborative Task Planning System Based on Multi-Agent and Improved PPO Algorithm | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0085 |
| R0224 | 2024 | Deep Learning Aided Intelligent Reflective Surfaces for 6G: A Survey | Loại | E1 | ACM-HR+COMP:0087 |
| R0225 | 2026 | SwarmUpdate: Hierarchical Software Updates and Deep Learning Model Patching for Heterogeneous UAV Swarms | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0088 |
| R0226 | 2026 | HNNDL '26: Proceedings of the 2026 International Conference on Human-Computer Interaction, Neural Networks and Deep Learning | Loại | E7 | ACM-HR+COMP:0090 |
| R0227 | 2024 | CVDL '24: Proceedings of the International Conference on Computer Vision and Deep Learning | Loại | E7 | ACM-HR+COMP:0091 |
| R0228 | 2025 | GazeboNS3: A Digital Twin System for UAV Swarms | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0093 |
| R0229 | 2026 | Federated Learning-Based Trajectory Optimization for UAV Swarms with Wind Impact Analysis | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0095 |
| R0230 | 2025 | Federated Learning-enabled Network Incident Anomaly Detection Optimization for Drone Swarms | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0096 |
| R0231 | 2026 | c2mec: Cooperative Multi-split and Multi-hop Edge Computing Based on Deep Reinforcement Learning | Chưa rõ, tìm toàn văn bổ sung | E2 | ACM-HR+COMP:0097 |
| R0232 | 2023 | Object Recognition Offloading in Augmented Reality Assisted UAV-UGV Systems | Chưa rõ, tìm toàn văn bổ sung | E2 | ACM-HR+COMP:0098 |
| R0233 | 2026 | Neuro-C: Neural Inference Shaped by Hardware Limits | Chưa rõ, tìm toàn văn bổ sung | E2 | ACM-HR+COMP:0099 |
| R0234 | 2026 | Task Offloading with Temporal Awareness in Heterogeneous Cloud-Edge-Ground Systems | Chưa rõ, tìm toàn văn bổ sung | E2 | ACM-HR+COMP:0101 |
| R0235 | 2023 | Five Facets of 6G: Research Challenges and Opportunities | Chưa rõ, tìm toàn văn bổ sung | E1 | ACM-HR+COMP:0102 |
| R0236 | 2023 | Mobile Edge Computing and Machine Learning in the Internet of Unmanned Aerial Vehicles: A Survey | Loại | E1 | ACM-HR+COMP:0103 |
| R0237 | 2023 | Machine Learning Applications in Internet-of-Drones: Systematic Review, Recent Deployments, and Open Issues | Loại | E1 | ACM-HR+COMP:0104 |
| R0238 | 2026 | A Method for Dynamic Knowledge Graph and Two-Stage Subgraph Matching for Pattern Recognition and Risk Assessment in Situation Awareness | Chưa rõ, tìm toàn văn bổ sung | E2 | ACM-HR+COMP:0105 |
| R0239 | 2024 | MulBERRY: Enabling Bit-Error Robustness for Energy-Efficient Multi-Agent Autonomous Systems | Chưa rõ, tìm toàn văn bổ sung | E2 | ACM-HR+COMP:0106 |
| R0240 | 2026 | Poster: CMA-FL: Cognitive Multi-Agent Federated Learning for Resource-Aware Drone Communication Attack Detection | Chưa rõ, tìm toàn văn bổ sung | E7 | ACM-HR+COMP:0107 |
| R0241 | 2025 | Future UAV/Drone Systems for Intelligent Active Surveillance and Monitoring | Chưa rõ, tìm toàn văn bổ sung | E1 | ACM-HR+COMP:0108 |
| R0242 | 2026 | Real-Time Drone-Car Collaboration for Future Mobility: Vision and Challenge | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0110 |
| R0243 | 2024 | UAVM '24: Proceedings of the 2nd Workshop on UAVs in Multimedia: Capturing the World from a New Perspective | Loại | E7 | ACM-HR+COMP:0112 |
| R0244 | 2026 | Attention-Guided UAV Intrusion Detection with BSO-Based Feature Selection | Chưa rõ, tìm toàn văn bổ sung | E2 | ACM-HR+COMP:0113 |
| R0245 | 2024 | Multi-height Visual Drone Positioning Based on LSTM and Convolutional Neural Networks | Chưa rõ, tìm toàn văn bổ sung | E2 | ACM-HR+COMP:0114 |
| R0246 | 2024 | SkySCALE: A Radio Tomographic Approach Towards Scaling UAV Network Deployments | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0115 |
| R0247 | 2023 | A Comparative Study of YOLOv5 models on American Sign Language Dataset | Loại | E2 | ACM-HR+COMP:0116 |
| R0248 | 2023 | Ensuring Threshold AoI for UAV-Assisted Mobile Crowdsensing by Multi-Agent Deep Reinforcement Learning With Transformer | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0117 |
| R0249 | 2024 | Physics-informed Neural ODE for Post-disaster Mobility Recovery | Chưa rõ, tìm toàn văn bổ sung | E2 | ACM-HR+COMP:0118 |
| R0250 | 2026 | Digital Twins Paradigm: A Systematic Review from the Reinforcement Learning Perspective | Loại | E1 | ACM-HR+COMP:0119 |
| R0251 | 2026 | Research on accurate operation system of UAV in complex Scene Based on multi-source intelligent Fusion and dynamic Management | Chưa rõ, tìm toàn văn bổ sung | E2 | ACM-HR+COMP:0120 |
| R0252 | 2022 | The Elements of End-to-end Deep Face Recognition: A Survey of Recent Advances | Loại | E1 | ACM-HR+COMP:0121 |
| R0253 | 2025 | Hierarchical Human-UAV Cooperative Task Allocation for Spatiotemporal Crowdsensing in Disaster Response | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0122 |
| R0254 | 2026 | A Review of Open-RAN Intelligence: Opportunities, Challenges, Real-Life Applications and Impacts | Loại | E1 | ACM-HR+COMP:0123 |
| R0255 | 2026 | EdgeCurator: Efficient Cross-Modal Grounding for Real-Time Language-Guided UAV Navigation | Chưa rõ, tìm toàn văn bổ sung | E2 | ACM-HR+COMP:0124 |
| R0256 | 2024 | CTCNet '24: Proceedings of the 2024 Asia Pacific Conference on Computing Technologies, Communications and Networking | Loại | E7 | ACM-HR+COMP:0126 |
| R0257 | 2025 | GSFL: A Privacy-Preserving Grouping-Split Federated Learning Approach in Resource-Constrained Edge Computing Scenarios | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0127 |
| R0258 | 2026 | Research Progress and Review of UAV Trajectory Planning Algorithms | Loại | E1 | ACM-HR+COMP:0128 |
| R0259 | 2026 | SemanticBlock: Blockchain-Assisted Secure and Energy-Aware UAV-BS Deployment Leveraging Semantic Learning | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0129 |
| R0260 | 2025 | Does Accurate Real-Time AI Need Edge Offload? | Chưa rõ, tìm toàn văn bổ sung | E2 | ACM-HR+COMP:0130 |
| R0261 | 2026 | Application of cognitive radio in anti jamming of satellite and aircraft communication | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0131 |
| R0262 | 2025 | Cyber-Physical AI: Systematic Research Domain for Integrating AI and Cyber-Physical Systems | Chưa rõ, tìm toàn văn bổ sung | E2 | ACM-HR+COMP:0132 |
| R0263 | 2023 | 2BiVQA: Double Bi-LSTM-based Video Quality Assessment of UGC Videos | Loại | E2 | ACM-HR+COMP:0134 |
| R0264 | 2026 | CETA '26: Proceedings of the 5th International Conference on Computer Engineering, Technologies and Applications | Loại | E7 | ACM-HR+COMP:0135 |
| R0265 | 2025 | IAR '24: Proceedings of the 2024 International Conference on Industrial Automation and Robotics | Loại | E7 | ACM-HR+COMP:0137 |
| R0266 | 2026 | Mind the Attack: How security threats are shaping software deployed on Unmanned Aerial Vehicles | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0138 |
| R0267 | 2024 | AI Simulation by Digital Twins: Systematic Survey of the State of the Art and a Reference Framework | Loại | E1 | ACM-HR+COMP:0139 |
| R0268 | 2026 | ACAIB '26: Proceedings of the 2026 6th International Conference on Automation Control, Algorithm and Intelligent Bionics | Loại | E7 | ACM-HR+COMP:0140 |
| R0269 | 2022 | Reliable Digital Forensics in the Air: Exploring an RF-based Drone Identification System | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0141 |
| R0270 | 2026 | MedXplore: Towards Reliable and Unbiased Generalized Category Discovery in Medical Imaging | Loại | E2 | ACM-HR+COMP:0142 |
| R0271 | 2025 | Detection and Tracking of Drone Swarms using LiDAR | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0144 |
| R0272 | 2026 | DRL-Based Charging Strategy Optimization for IRS-Assisted UAV in Wireless Rechargeable Sensor Networks | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0145 |
| R0273 | 2025 | ICCMS '25: Proceedings of the 2025 17th International Conference on Computer Modeling and Simulation | Loại | E7 | ACM-HR+COMP:0146 |
| R0274 | 2024 | ICSLT '24: Proceedings of the 2024 10th International Conference on e-Society, e-Learning and e-Technologies (ICSLT) | Loại | E7 | ACM-HR+COMP:0148 |
| R0275 | 2023 | MetaSys '23: Proceedings of the First Workshop on Metaverse Systems and Applications | Loại | E7 | ACM-HR+COMP:0150 |
| R0276 | 2025 | AIIIP '24: Proceedings of the 2024 3rd International Conference on Artificial Intelligence and Intelligent Information Processing | Loại | E7 | ACM-HR+COMP:0152 |
| R0277 | 2023 | DroNet '23: Proceedings of the Ninth Workshop on Micro Aerial Vehicle Networks, Systems, and Applications | Loại | E7 | ACM-HR+COMP:0153 |
| R0278 | 2025 | CSAIDE '25: Proceedings of the 2025 4th International Conference on Cyber Security, Artificial Intelligence and the Digital Economy | Loại | E7 | ACM-HR+COMP:0154 |
| R0279 | 2024 | ICCNS '23: Proceedings of the 2023 13th International Conference on Communication and Network Security | Loại | E7 | ACM-HR+COMP:0156 |
| R0280 | 2026 | BDICN '26: Proceedings of the 2026 5th International Conference on Big Data, Information and Computer Network | Loại | E7 | ACM-HR+COMP:0157 |
| R0281 | 2026 | The 4th Workshop on UAVs in Multimedia: Capturing the World from a New Perspective | Chưa rõ, tìm toàn văn bổ sung | E7 | ACM-HR+COMP:0158 |
| R0282 | 2025 | CNSSE '25: Proceedings of the 2025 5th International Conference on Computer Network Security and Software Engineering | Loại | E7 | ACM-HR+COMP:0160 |
| R0283 | 2026 | IoTML '26: Proceedings of the 2026 6th International Conference on Internet of Things and Machine Learning | Loại | E7 | ACM-HR+COMP:0162 |
| R0284 | 2023 | AI2A '23: Proceedings of the 2023 3rd International Conference on Artificial Intelligence, Automation and Algorithms | Loại | E7 | ACM-HR+COMP:0163 |
| R0285 | 2022 | ICRSA '22: Proceedings of the 2022 5th International Conference on Robot Systems and Applications | Loại | E7 | ACM-HR+COMP:0164 |
| R0286 | 2026 | ICCIP '25: Proceedings of the 2025 11th International Conference on Communication and Information Processing | Loại | E7 | ACM-HR+COMP:0165 |
| R0287 | 2024 | GAIIS '24: Proceedings of the 2024 International Conference on Generative Artificial Intelligence and Information Security | Loại | E7 | ACM-HR+COMP:0166 |
| R0288 | 2025 | PREUS: Proactive and Robust Edge-UAV Systems for Autonomous Monitoring in Dynamic Environments | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0167 |
| R0289 | 2026 | RobCE '26: Proceedings of the 6th International Conference on Robotics and Control Engineering | Loại | E7 | ACM-HR+COMP:0169 |
| R0290 | 2026 | CSAI '25: Proceedings of the 2025 9th International Conference on Computer Science and Artificial Intelligence | Loại | E7 | ACM-HR+COMP:0171 |
| R0291 | 2024 | CCEAI '24: Proceedings of the 2024 8th International Conference on Control Engineering and Artificial Intelligence | Loại | E7 | ACM-HR+COMP:0172 |
| R0292 | 2025 | Continuous Marine Monitoring via Autonomous UAV Handoff | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0173 |
| R0293 | 2024 | Internetware '24: Proceedings of the 15th Asia-Pacific Symposium on Internetware | Loại | E7 | ACM-HR+COMP:0176 |
| R0294 | 2021 | Towards Adaptive, Self-Configuring Networked Unmanned Aerial Vehicles | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0177 |
| R0295 | 2026 | ADIST '26: Proceedings of the 2026 3rd International Conference on Autonomous Driving and Intelligent Sensing Technology | Loại | E7 | ACM-HR+COMP:0178 |
| R0296 | 2026 | AICI '26: Proceedings of the 2026 2nd International Conference on Artificial Intelligence and Computational Intelligence | Loại | E7 | ACM-HR+COMP:0179 |
| R0297 | 2024 | ICRSA '23: Proceedings of the 2023 6th International Conference on Robot Systems and Applications | Loại | E7 | ACM-HR+COMP:0181 |
| R0298 | 2024 | Multi-Task-Oriented UAV Crowd Sensing with Charging Budget Constraint | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0183 |
| R0299 | 2025 | Low-Altitude Economy Meets Safety Management: Leveraging a Multi-Attention High-Resolution Network for Enhanced UAV Detection | Chưa rõ, tìm toàn văn bổ sung | E2 | ACM-HR+COMP:0186 |
| R0300 | 2025 | ISCCN '25: Proceedings of the 2025 4th International Conference on Intelligent Systems, Communications and Computer Networks | Loại | E7 | ACM-HR+COMP:0187 |
| R0301 | 2026 | CNCIT '26: Proceedings of the 2026 5th International Conference on Networks, Communications and Information Technology | Loại | E7 | ACM-HR+COMP:0189 |
| R0302 | 2025 | An Efficient Ground-aerial Transportation System for Pest Control Enabled by AI-based Autonomous Nano-UAVs | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0190 |
| R0303 | 2024 | DroNet '24: Proceedings of the 10th Workshop on Micro Aerial Vehicle Networks, Systems, and Applications | Loại | E7 | ACM-HR+COMP:0191 |
| R0304 | 2026 | CAMMIC '26: Proceedings of the 2026 6th International Conference on Applied Mathematics, Modelling and Intelligent Computing | Loại | E7 | ACM-HR+COMP:0193 |
| R0305 | 2024 | IoTCCT '24: Proceedings of the 2024 2nd International Conference on Internet of Things and Cloud Computing Technology | Loại | E7 | ACM-HR+COMP:0194 |
| R0306 | 2022 | Middleware Demos and Posters '22: Proceedings of the 23rd International Middleware Conference Demos and Posters | Loại | E7 | ACM-HR+COMP:0195 |
| R0307 | 2024 | CNML '23: Proceedings of the 2023 International Conference on Communication Network and Machine Learning | Loại | E7 | ACM-HR+COMP:0196 |
| R0308 | 2026 | Needle in a Haystack: Tracking UAVs from Massive Noise in Real-World 5G-A Base Station Data | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0197 |
| R0309 | 2025 | Improved YOLOv8n Algorithm for Small Target Detection in UAV Perspective | Chưa rõ, tìm toàn văn bổ sung | E2 | ACM-HR+COMP:0199 |
| R0310 | 2025 | CIBDA '25: Proceedings of the 2025 6th International Conference on Computer Information and Big Data Applications | Loại | E7 | ACM-HR+COMP:0202 |
| R0311 | 2025 | AIPR '24: Proceedings of the 2024 7th International Conference on Artificial Intelligence and Pattern Recognition | Loại | E7 | ACM-HR+COMP:0204 |
| R0312 | 2025 | CMNM '25: Proceedings of the 2025 2nd International Conference on Modeling, Natural Language Processing and Machine Learning | Loại | E7 | ACM-HR+COMP:0205 |
| R0313 | 2026 | SECA '26: Proceedings of the 2nd International Conference on Software Engineering and Computer Applications | Loại | E7 | ACM-HR+COMP:0208 |
| R0314 | 2025 | ICDCN '25: Proceedings of the 26th International Conference on Distributed Computing and Networking | Loại | E7 | ACM-HR+COMP:0209 |
| R0315 | 2024 | ICAICE '23: Proceedings of the 4th International Conference on Artificial Intelligence and Computer Engineering | Loại | E7 | ACM-HR+COMP:0210 |
| R0316 | 2026 | AICCC '25: Proceedings of the 2025 8th Artificial Intelligence and Cloud Computing Conference | Loại | E7 | ACM-HR+COMP:0211 |
| R0317 | 2024 | De-RPOTA: Decentralized Learning With Resource Adaptation and Privacy Preservation Through Over-the-Air Computation | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0212 |
| R0318 | 2025 | Trust-Based Assured Sensor Fusion in Distributed Aerial Autonomy | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0214 |
| R0319 | 2026 | SAAI '26: Proceedings of the 2026 2nd International Conference on Smart Agriculture and Artificial Intelligence | Loại | E7 | ACM-HR+COMP:0215 |
| R0320 | 2024 | MIDA '24: Proceedings of the 2024 International Conference on Machine Intelligence and Digital Applications | Loại | E7 | ACM-HR+COMP:0217 |
| R0321 | 2024 | Malicious Participants and Fake Task Detection Incorporating Gaussian Bias | Chưa rõ, tìm toàn văn bổ sung | E2 | ACM-HR+COMP:0218 |
| R0322 | 2023 | MLMI '22: Proceedings of the 2022 5th International Conference on Machine Learning and Machine Intelligence | Loại | E7 | ACM-HR+COMP:0219 |
| R0323 | 2023 | Testing, Validation, and Verification of Robotic and Autonomous Systems: A Systematic Review | Loại | E1 | ACM-HR+COMP:0222 |
| R0324 | 2025 | Generating SysML Behavior Models via Large Language Models: an Empirical Study | Chưa rõ, tìm toàn văn bổ sung | E2 | ACM-HR+COMP:0224 |
| R0325 | 2026 | IPMLP '26: Proceedings of the 3rd International Conference on Image Processing, Machine Learning, and Pattern Recognition | Loại | E7 | ACM-HR+COMP:0226 |
| R0326 | 2026 | ICAISL '26: Proceedings of the 2026 International Conference on Artificial Intelligence and Smart Life | Loại | E7 | ACM-HR+COMP:0228 |
| R0327 | 2026 | ICAISM 2026: Proceedings of the 2026 2nd International Conference on Artificial Intelligence and Smart Manufacturing | Loại | E7 | ACM-HR+COMP:0229 |
| R0328 | 2025 | CMSDA '24: Proceedings of the 2024 4th International Conference on Computational Modeling, Simulation and Data Analysis | Loại | E7 | ACM-HR+COMP:0230 |
| R0329 | 2023 | MobiHoc '23: Proceedings of the Twenty-fourth International Symposium on Theory, Algorithmic Foundations, and Protocol Design for Mobile Networks and Mobile Computing | Loại | E7 | ACM-HR+COMP:0232 |
| R0330 | 2023 | A Survey on Soft Computing Techniques for Federated Learning- Applications, Challenges and Future Directions | Loại | E1 | ACM-HR+COMP:0233 |
| R0331 | 2025 | SPCT '24: Proceedings of the 2024 4th International Conference on Signal Processing and Communication Technology | Loại | E7 | ACM-HR+COMP:0234 |
| R0332 | 2022 | SBCARS '22: Proceedings of the 16th Brazilian Symposium on Software Components, Architectures, and Reuse | Loại | E7 | ACM-HR+COMP:0235 |
| R0333 | 2025 | CAICE '25: Proceedings of the 4th International Conference on Computer, Artificial Intelligence and Control Engineering | Loại | E7 | ACM-HR+COMP:0238 |
| R0334 | 2025 | ICFNDS '24: Proceedings of the 8th International Conference on Future Networks & Distributed Systems | Loại | E7 | ACM-HR+COMP:0239 |
| R0335 | 2026 | SEAMS '26: Proceedings of the 21st International Conference on Software Engineering for Adaptive and Self-Managing Systems | Loại | E7 | ACM-HR+COMP:0242 |
| R0336 | 2025 | DSAI '25: Proceedings of the 2025 2nd International Conference on Digital Society and Artificial Intelligence | Loại | E7 | ACM-HR+COMP:0243 |
| R0337 | 2025 | ICBDDM '25: Proceedings of the 2025 2nd International Conference on Big Data and Digital Management | Loại | E7 | ACM-HR+COMP:0244 |
| R0338 | 2025 | ICCA '24: Proceedings of the 3rd International Conference on Computing Advancements | Loại | E7 | ACM-HR+COMP:0246 |
| R0339 | 2025 | CFIMA '24: Proceedings of the 2024 2nd International Conference on Frontiers of Intelligent Manufacturing and Automation | Loại | E7 | ACM-HR+COMP:0247 |
| R0340 | 2026 | CMSDA '25: Proceedings of the 2025 5th International Conference on Computational Modeling, Simulation and Data Analysis | Loại | E7 | ACM-HR+COMP:0248 |
| R0341 | 2025 | CECCT '24: Proceedings of the 2024 2nd International Conference on Electronics, Computers and Communication Technology | Loại | E7 | ACM-HR+COMP:0249 |
| R0342 | 2026 | ICAIE '25: Proceedings of the 2025 4th International Conference on Artificial Intelligence and Education | Loại | E7 | ACM-HR+COMP:0250 |
| R0343 | 2022 | ICCCM '22: Proceedings of the 10th International Conference on Computer and Communications Management | Loại | E7 | ACM-HR+COMP:0251 |
| R0344 | 2023 | EITCE '22: Proceedings of the 2022 6th International Conference on Electronic Information Technology and Computer Engineering | Loại | E7 | ACM-HR+COMP:0253 |
| R0345 | 2024 | ICCSIE '24: Proceedings of the 2024 9th International Conference on Cyber Security and Information Engineering | Loại | E7 | ACM-HR+COMP:0254 |
| R0346 | 2023 | IC3-2023: Proceedings of the 2023 Fifteenth International Conference on Contemporary Computing | Loại | E7 | ACM-HR+COMP:0255 |
| R0347 | 2024 | ASENS '24: Proceedings of the International Conference on Algorithms, Software Engineering, and Network Security | Loại | E7 | ACM-HR+COMP:0256 |
| R0348 | 2025 | AAMAS '25: Proceedings of the 24th International Conference on Autonomous Agents and Multiagent Systems | Loại | E7 | ACM-HR+COMP:0257 |
| R0349 | 2025 | SIGMETRICS '25: Abstracts of the 2025 ACM SIGMETRICS International Conference on Measurement and Modeling of Computer Systems | Loại | E7 | ACM-HR+COMP:0258 |
| R0350 | 2026 | CMICA 2026: Proceedings of the 2nd International Conference on Computational Methods, Intelligent Control and Aerospace | Loại | E7 | ACM-HR+COMP:0259 |
| R0351 | 2025 | Intelligent Inspection and Deicing System for Power Transmission Lines Based on UAV Platform | Chưa rõ, tìm toàn văn bổ sung | E2 | ACM-HR+COMP:0260 |
| R0352 | 2024 | EITCE '23: Proceedings of the 2023 7th International Conference on Electronic Information Technology and Computer Engineering | Loại | E7 | ACM-HR+COMP:0263 |
| R0353 | 2026 | IEEA '26: Proceedings of the 2026 15th International Conference on Informatics, Environment, Energy and Applications | Loại | E7 | ACM-HR+COMP:0264 |
| R0354 | 2025 | ICIMMI '24: Proceedings of the 6 th International Conference on Information Management & Machine Intelligence | Loại | E7 | ACM-HR+COMP:0266 |
| R0355 | 2025 | Internetware '25: Proceedings of the 16th International Conference on Internetware | Loại | E7 | ACM-HR+COMP:0267 |
| R0356 | 2026 | ICDCN '26: Proceedings of the 27th International Conference on Distributed Computing and Networking | Loại | E7 | ACM-HR+COMP:0268 |
| R0357 | 2026 | MMSys '26: Proceedings of the ACM Multimedia Systems Conference 2026 | Loại | E7 | ACM-HR+COMP:0269 |
| R0358 | 2025 | EITCE '24: Proceedings of the 2024 8th International Conference on Electronic Information Technology and Computer Engineering | Loại | E7 | ACM-HR+COMP:0270 |
| R0359 | 2025 | SPCNC '24: Proceedings of the 3rd International Conference on Signal Processing, Computer Networks and Communications | Loại | E7 | ACM-HR+COMP:0271 |
| R0360 | 2025 | ICBAR '24: Proceedings of the 2024 4th International Conference on Big Data, Artificial Intelligence and Risk Management | Loại | E7 | ACM-HR+COMP:0272 |
| R0361 | 2023 | UbiComp/ISWC '23 Adjunct: Adjunct Proceedings of the 2023 ACM International Joint Conference on Pervasive and Ubiquitous Computing & the 2023 ACM International Symposium on Wearable Computing | Loại | E7 | ACM-HR+COMP:0273 |
| R0362 | 2022 | ICCMS '22: Proceedings of the 14th International Conference on Computer Modeling and Simulation | Loại | E7 | ACM-HR+COMP:0274 |
| R0363 | 2025 | BDICN '25: Proceedings of the 2025 4th International Conference on Big Data, Information and Computer Network | Loại | E7 | ACM-HR+COMP:0277 |
| R0364 | 2023 | AIR '23: Proceedings of the 2023 6th International Conference on Advances in Robotics | Loại | E7 | ACM-HR+COMP:0278 |
| R0365 | 2023 | ICIMMI '22: Proceedings of the 4th International Conference on Information Management & Machine Intelligence | Loại | E7 | ACM-HR+COMP:0279 |
| R0366 | 2025 | AIBDF '24: Proceedings of the 4th Asia-Pacific Artificial Intelligence and Big Data Forum | Loại | E7 | ACM-HR+COMP:0281 |
| R0367 | 2022 | Digital Twin-enabled AI Enhancement in Smart Critical Infrastructures for 5G | Chưa rõ, tìm toàn văn bổ sung | E2 | ACM-HR+COMP:0283 |
| R0368 | 2024 | CMLDS '24: Proceedings of the International Conference on Computing, Machine Learning and Data Science | Loại | E7 | ACM-HR+COMP:0284 |
| R0369 | 2026 | EReL-MIR '26: Proceedings of the 2nd International Workshop on Efficient Representation Learning for Multimodal Information Retrieval | Loại | E7 | ACM-HR+COMP:0285 |
| R0370 | 2024 | SETN '24: Proceedings of the 13th Hellenic Conference on Artificial Intelligence | Loại | E7 | ACM-HR+COMP:0286 |
| R0371 | 2024 | ICCTA '24: Proceedings of the 2024 10th International Conference on Computer Technology Applications | Loại | E7 | ACM-HR+COMP:0287 |
| R0372 | 2022 | GNNet '22: Proceedings of the 1st International Workshop on Graph Neural Networking | Loại | E7 | ACM-HR+COMP:0288 |
| R0373 | 2025 | Auto-UIT: Automating UAV Inspection Trajectory by Recognizing Pylon Structure from 3D Point Cloud | Chưa rõ, tìm toàn văn bổ sung | E2 | ACM-HR+COMP:0289 |
| R0374 | 2024 | ICCIR '24: Proceedings of the 2024 4th International Conference on Control and Intelligent Robotics | Loại | E7 | ACM-HR+COMP:0290 |
| R0375 | 2024 | FAIML '23: Proceedings of the 2023 International Conference on Frontiers of Artificial Intelligence and Machine Learning | Loại | E7 | ACM-HR+COMP:0291 |
| R0376 | 2026 | ISEC '26: Proceedings of the 19th Innovations in Software Engineering Conference | Loại | E7 | ACM-HR+COMP:0292 |
| R0377 | 2025 | Adaptive Strategies in Enhancing Physical Layer Security: A Comprehensive Survey | Loại | E1 | ACM-HR+COMP:0294 |
| R0378 | 2022 | ICCIR '22: Proceedings of the 2022 2nd International Conference on Control and Intelligent Robotics | Loại | E7 | ACM-HR+COMP:0295 |
| R0379 | 2023 | AIPR '22: Proceedings of the 2022 5th International Conference on Artificial Intelligence and Pattern Recognition | Loại | E7 | ACM-HR+COMP:0297 |
| R0380 | 2024 | ICSCA '24: Proceedings of the 2024 13th International Conference on Software and Computer Applications | Loại | E7 | ACM-HR+COMP:0298 |
| R0381 | 2025 | ImmerCom '25: Proceedings of the 3rd ACM Workshop on Mobile Immersive Computing, Networking, and Systems | Loại | E7 | ACM-HR+COMP:0299 |
| R0382 | 2024 | JCRAI '23: Proceedings of the 2023 International Joint Conference on Robotics and Artificial Intelligence | Loại | E7 | ACM-HR+COMP:0301 |
| R0383 | 2024 | CSAI '23: Proceedings of the 2023 7th International Conference on Computer Science and Artificial Intelligence | Loại | E7 | ACM-HR+COMP:0303 |
| R0384 | 2024 | SUB-PLAY: Adversarial Policies against Partially Observed Multi-Agent Reinforcement Learning Systems | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0304 |
| R0385 | 2025 | ICCPR '24: Proceedings of the 2024 13th International Conference on Computing and Pattern Recognition | Loại | E7 | ACM-HR+COMP:0305 |
| R0386 | 2024 | CACML '24: Proceedings of the 2024 3rd Asia Conference on Algorithms, Computing and Machine Learning | Loại | E7 | ACM-HR+COMP:0306 |
| R0387 | 2023 | CNIOT '23: Proceedings of the 2023 4th International Conference on Computing, Networks and Internet of Things | Loại | E7 | ACM-HR+COMP:0308 |
| R0388 | 2025 | IoT '24: Proceedings of the 14th International Conference on the Internet of Things | Loại | E7 | ACM-HR+COMP:0309 |
| R0389 | 2024 | IPPR '24: Proceedings of the 2024 International Conference on Intelligent Perception and Pattern Recognition | Loại | E7 | ACM-HR+COMP:0310 |
| R0390 | 2023 | AISec '23: Proceedings of the 16th ACM Workshop on Artificial Intelligence and Security | Loại | E7 | ACM-HR+COMP:0313 |
| R0391 | 2025 | CNML '24: Proceedings of the 2024 2nd International Conference on Communication Networks and Machine Learning | Loại | E1 | ACM-HR+COMP:0314 |
| R0392 | 2025 | ICEKIM '25: Proceedings of the 2025 6th International Conference on Education, Knowledge and Information Management | Loại | E1 | ACM-HR+COMP:0315 |
| R0393 | 2024 | CSAIDE '24: Proceedings of the 2024 3rd International Conference on Cyber Security, Artificial Intelligence and Digital Economy | Loại | E1 | ACM-HR+COMP:0317 |
| R0394 | 2023 | PAV-SOD: A New Task towards Panoramic Audiovisual Saliency Detection | Loại | E2 | ACM-HR+COMP:0319 |
| R0395 | 2025 | ETRA '25: Proceedings of the 2025 Symposium on Eye Tracking Research and Applications | Loại | E1 | ACM-HR+COMP:0321 |
| R0396 | 2024 | ICCSMT '23: Proceedings of the 2023 4th International Conference on Computer Science and Management Technology | Loại | E1 | ACM-HR+COMP:0322 |
| R0397 | 2024 | ICVGIP '24: Proceedings of the Fifteenth Indian Conference on Computer Vision Graphics and Image Processing | Loại | E1 | ACM-HR+COMP:0323 |
| R0398 | 2024 | PETRA '24: Proceedings of the 17th International Conference on PErvasive Technologies Related to Assistive Environments | Loại | E1 | ACM-HR+COMP:0324 |
| R0399 | 2023 | UbiComp/ISWC '22 Adjunct: Adjunct Proceedings of the 2022 ACM International Joint Conference on Pervasive and Ubiquitous Computing and the 2022 ACM International Symposium on Wearable Computers | Loại | E1 | ACM-HR+COMP:0325 |
| R0400 | 2023 | UbiCap: A Capability-based Run-time Model for Heterogeneous Sensors Management in Ubiquitous Operating System | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0328 |
| R0401 | 2025 | CAMMIC '25: Proceedings of the 2025 5th International Conference on Applied Mathematics, Modelling and Intelligent Computing | Loại | E1 | ACM-HR+COMP:0329 |
| R0402 | 2026 | PDT-TCN: Prefix-Drop Temporal Convolutional Networks for Early Attack Detection in UAV-GCS Communications | Tìm toàn văn vòng đầu | E3 | ACM-HR+COMP:0330 |
| R0403 | 2024 | PEAI '24: Proceedings of the 2024 International Conference on Power Electronics and Artificial Intelligence | Loại | E1 | ACM-HR+COMP:0331 |
| R0404 | 2023 | ICCAI '23: Proceedings of the 2023 9th International Conference on Computing and Artificial Intelligence | Loại | E1 | ACM-HR+COMP:0332 |
| R0405 | 2025 | CIIS '24: Proceedings of the 2024 7th International Conference on Computational Intelligence and Intelligent Systems | Loại | E1 | ACM-HR+COMP:0333 |
| R0406 | 2023 | CACML '23: Proceedings of the 2023 2nd Asia Conference on Algorithms, Computing and Machine Learning | Loại | E1 | ACM-HR+COMP:0334 |
| R0407 | 2026 | MobileHCI '26: Proceedings of the 28th International Conference on Mobile Human-Computer Interaction | Loại | E1 | ACM-HR+COMP:0335 |
| R0408 | 2024 | TAS '24: Proceedings of the Second International Symposium on Trustworthy Autonomous Systems | Loại | E1 | ACM-HR+COMP:0336 |
| R0409 | 2021 | Developing Action Policies with Q-Learning and Shallow Neural Networks on Reconfigurable Embedded Devices | Chưa rõ, tìm toàn văn bổ sung | E2 | ACM-HR+COMP:0337 |
| R0410 | 2023 | ICTCE '22: Proceedings of the 2022 5th International Conference on Telecommunications and Communication Engineering | Loại | E1 | ACM-HR+COMP:0339 |
| R0411 | 2023 | ICONS '23: Proceedings of the 2023 International Conference on Neuromorphic Systems | Loại | E1 | ACM-HR+COMP:0341 |
| R0412 | 2026 | CPSS '26: Proceedings of the 12th ACM Cyber-Physical System Security Workshop | Loại | E1 | ACM-HR+COMP:0343 |
| R0413 | 2023 | RICAI '22: Proceedings of the 2022 4th International Conference on Robotics, Intelligent Control and Artificial Intelligence | Loại | E1 | ACM-HR+COMP:0345 |
| R0414 | 2024 | ICSE '24: Proceedings of the IEEE/ACM 46th International Conference on Software Engineering | Loại | E1 | ACM-HR+COMP:0346 |
| R0415 | 2025 | ICCPS '25: Proceedings of the ACM/IEEE 16th International Conference on Cyber-Physical Systems (with CPS-IoT Week 2025) | Loại | E1 | ACM-HR+COMP:0348 |
| R0416 | 2024 | Surveying Emerging Network Approaches for Military Command and Control Systems | Loại | E1 | ACM-HR+COMP:0349 |
| R0417 | 2022 | ICNSER '22: Proceedings of the 3rd International Conference on Industrial Control Network and System Engineering Research | Loại | E1 | ACM-HR+COMP:0350 |
| R0418 | 2024 | ICIAI '24: Proceedings of the 2024 International Conference on Innovation in Artificial Intelligence | Loại | E1 | ACM-HR+COMP:0351 |
| R0419 | 2026 | CAIN '26: Proceedings of the IEEE/ACM 5th International Conference on AI Engineering - Software Engineering for AI | Loại | E1 | ACM-HR+COMP:0354 |
| R0420 | 2025 | ICMI '25: Proceedings of the 27th International Conference on Multimodal Interaction | Loại | E1 | ACM-HR+COMP:0355 |
| R0421 | 2025 | DAI '25: Proceedings of the 2025 7th International Conference on Distributed Artificial Intelligence | Loại | E1 | ACM-HR+COMP:0356 |
| R0422 | 2023 | Explainability in Deep Reinforcement Learning: A Review into Current Methods and Applications | Loại | E1 | ACM-HR+COMP:0357 |
| R0423 | 2024 | ICMLCA '23: Proceedings of the 2023 4th International Conference on Machine Learning and Computer Application | Loại | E1 | ACM-HR+COMP:0358 |
| R0424 | 2024 | BIC '24: Proceedings of the 2024 4th International Conference on Bioinformatics and Intelligent Computing | Loại | E1 | ACM-HR+COMP:0359 |
| R0425 | 2024 | ASIA CCS '24: Proceedings of the 19th ACM Asia Conference on Computer and Communications Security | Loại | E1 | ACM-HR+COMP:0360 |
| R0426 | 2024 | GECCO '24: Proceedings of the Genetic and Evolutionary Computation Conference | Loại | E1 | ACM-HR+COMP:0361 |
| R0427 | 2024 | MMAsia '24: Proceedings of the 6th ACM International Conference on Multimedia in Asia | Loại | E1 | ACM-HR+COMP:0362 |
| R0428 | 2024 | AIPR '23: Proceedings of the 2023 6th International Conference on Artificial Intelligence and Pattern Recognition | Loại | E1 | ACM-HR+COMP:0363 |
| R0429 | 2025 | Quantitative Data Valuation Methods: A Systematic Review and Taxonomy | Loại | E1 | ACM-HR+COMP:0364 |
| R0430 | 2023 | ECCE '23: Proceedings of the European Conference on Cognitive Ergonomics 2023 | Loại | E1 | ACM-HR+COMP:0366 |
| R0431 | 2024 | LADC '24: Proceedings of the 13th Latin-American Symposium on Dependable and Secure Computing | Loại | E1 | ACM-HR+COMP:0367 |
| R0432 | 2023 | VPRNet: Voxel-based Efficient and Partial-to-Partial Point Cloud Registration on Mobile Devices | Chưa rõ, tìm toàn văn bổ sung | E2 | ACM-HR+COMP:0368 |
| R0433 | 2026 | HRI Companion '26: Companion Proceedings of the 21st ACM/IEEE International Conference on Human-Robot Interaction | Loại | E1 | ACM-HR+COMP:0370 |
| R0434 | 2024 | HAI '24: Proceedings of the 12th International Conference on Human-Agent Interaction | Loại | E1 | ACM-HR+COMP:0371 |
| R0435 | 2023 | SAC '23: Proceedings of the 38th ACM/SIGAPP Symposium on Applied Computing | Loại | E1 | ACM-HR+COMP:0372 |
| R0436 | 2022 | SETN '22: Proceedings of the 12th Hellenic Conference on Artificial Intelligence | Loại | E1 | ACM-HR+COMP:0373 |
| R0437 | 2026 | HSCC '26: Proceedings of the 29th ACM International Conference on Hybrid Systems: Computation and Control | Loại | E1 | ACM-HR+COMP:0375 |
| R0438 | 2024 | Self-Adaptation of Loosely Coupled Systems across a System of Small Uncrewed Aerial Systems | Chưa rõ, tìm toàn văn bổ sung | E3 | ACM-HR+COMP:0376 |
| R0439 | 2025 | SA Posters '25: Proceedings of the SIGGRAPH Asia 2025 Posters | Loại | E1 | ACM-HR+COMP:0377 |
| R0440 | 2024 | Hierarchical Feature Integrated BoT-UNet with contextual feature enhancement for retinal vessel segmentation | Loại | E2 | ACM-HR+COMP:0378 |
| R0441 | 2025 | VINCI '25: Proceedings of the 18th International Symposium on Visual Information Communication and Interaction | Loại | E1 | ACM-HR+COMP:0379 |
| R0442 | 2022 | CCRIS '22: Proceedings of the 2022 3rd International Conference on Control, Robotics and Intelligent System | Loại | E1 | ACM-HR+COMP:0380 |
| R0443 | 2024 | SPCNC '23: Proceedings of the 2nd International Conference on Signal Processing, Computer Networks and Communications | Loại | E1 | ACM-HR+COMP:0381 |
| R0444 | 2022 | CSAE '22: Proceedings of the 6th International Conference on Computer Science and Application Engineering | Loại | E1 | ACM-HR+COMP:0382 |
| R0445 | 2021 | Optimizing in the Dark: Learning Optimal Network Resource Reservation Through a Simple Request Interface | Chưa rõ, tìm toàn văn bổ sung | E2 | ACM-HR+COMP:0383 |
| R0446 | 2024 | HRI Companion '24 : Companion Proceedings of the 2024 ACM/IEEE International Conference on Human-Robot Interaction | Loại | E1 | ACM-HR+COMP:0384 |
| R0447 | 2026 | NordiCHI '26: Proceedings of the 14th Nordic Conference on Human-Computer Interaction | Loại | E1 | ACM-HR+COMP:0385 |
| R0448 | 2023 | SIGSIM-PADS '23: Proceedings of the 2023 ACM SIGSIM Conference on Principles of Advanced Discrete Simulation | Loại | E1 | ACM-HR+COMP:0386 |
| R0449 | 2022 | Problems and solutions in applying continuous integration and delivery to 20 open-source cyber-physical systems | Loại | E3 | ACM-HR+COMP:0387 |
| R0450 | 2024 | HRI '24: Proceedings of the 2024 ACM/IEEE International Conference on Human-Robot Interaction | Loại | E1 | ACM-HR+COMP:0388 |
| R0451 | 2024 | BDEIM '23: Proceedings of the 2023 4th International Conference on Big Data Economy and Information Management | Loại | E1 | ACM-HR+COMP:0389 |
| R0452 | 2024 | Instance-Level Panoramic Audio-Visual Saliency Detection and Ranking | Loại | E2 | ACM-HR+COMP:0390 |
| R0453 | 2024 | MCFNet: Multi-Attentional Class Feature Augmentation Network for Real-Time Scene Parsing | Chưa rõ, tìm toàn văn bổ sung | E2 | ACM-HR+COMP:0391 |
| R0454 | 2025 | OzCHI '25: Proceedings of the 37th Australian Conference on Human-Computer Interaction | Loại | E1 | ACM-HR+COMP:0392 |
| R0455 | 2025 | IHM '25: Proceedings of the 36th Conference on l'Interaction Humain-Machine | Loại | E1 | ACM-HR+COMP:0393 |
| R0456 | 2023 | GECCO '23: Proceedings of the Genetic and Evolutionary Computation Conference | Loại | E1 | ACM-HR+COMP:0394 |
| R0457 | 2023 | CHI EA '23: Extended Abstracts of the 2023 CHI Conference on Human Factors in Computing Systems | Loại | E1 | ACM-HR+COMP:0395 |
| R0458 | 2023 | SIET '22: Proceedings of the 7th International Conference on Sustainable Information Engineering and Technology | Loại | E1 | ACM-HR+COMP:0396 |
| R0459 | 2024 | StyleWe: Towards Style Fusion in Generative Fashion Design with Efficient Federated AI | Loại | E2 | ACM-HR+COMP:0397 |
| R0460 | 2021 | FTAFace : Context-enhanced Face Detector with Fine-grained Task Attention | Loại | E2 | ACM-HR+COMP:0398 |
| R0461 | 2021 | ASFD: Automatic and Scalable Face Detector | Loại | E2 | ACM-HR+COMP:0399 |
| R0462 | 2022 | ICISS '22: Proceedings of the 5th International Conference on Information Science and Systems | Loại | E1 | ACM-HR+COMP:0400 |
| R0463 | 2024 | CHI '24: Proceedings of the 2024 CHI Conference on Human Factors in Computing Systems | Loại | E1 | ACM-HR+COMP:0402 |
| R0464 | 2025 | HSCC '25: Proceedings of the 28th ACM International Conference on Hybrid Systems: Computation and Control | Loại | E1 | ACM-HR+COMP:0403 |
| R0465 | 2021 | Adaptive Mitigation of Tactical Denial of Sustainability | Chưa rõ, tìm toàn văn bổ sung | E2 | ACM-HR+COMP:0404 |

Nguồn [title_abstract_screening.csv](<../../title_abstract_screening.csv>), [fulltext_screening.csv](<../../fulltext_screening/fulltext_screening.csv>), [screening_decisions.csv](<../../supplemental_screening/screening_decisions.csv>).

### 9.5 Sổ kiểm chứng bổ sung trước quy tắc RQ5 thống nhất · 67 dòng

Tra theo mã báo cáo và khóa quantity. Sổ này có điểm đo bổ sung và nhiều giá trị trùng với sổ RQ5. Khi một kết quả xuất hiện ở cả hai, dùng trạng thái và số đã giữ ở mục 7 để tính 97 dòng. Các số dưới đây giữ nguyên cách ghi của sổ, gồm cả chuỗi thử, điều kiện và giá trị đối chứng kèm theo.

| Báo cáo | Khóa | Chỉ số | Giá trị | Đơn vị | Đối chứng | Mẫu số | Tải | Điều kiện | Trang | Vị trí |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R0003 | quantity:1 | average_latency_vgg16_alexnet | 22.67 | s | GA-uniform (26.09 s), GA-random (28.73 s), Large-only (60.66 s), Small-only (7.25 s) | 7 inference requests | 7 inference requests (VGG16 + AlexNet) | 5 heterogeneous UAVs, Mid-Air trajectories | 6 | Table 1(a) |
| R0003 | quantity:2 | average_accuracy_vgg16_alexnet | 87.73 | % | Small-only (84.60%), Large-only (91.90%) | Table I average accuracy; §V.A says top-5, but §III labels the AlexNet 84.60% example top-1 | 7 inference requests (VGG16 + AlexNet) | 5 heterogeneous UAVs | 6 | Table 1(a) |
| R0003 | quantity:3 | average_latency_vgg16_squeezenet | 23.24 | s | GA-uniform (26.86 s), GA-random (29.38 s), Large-only (60.66 s), Small-only (6.98 s) | 7 inference requests | 7 inference requests (VGG16 + SqueezeNet) | 5 heterogeneous UAVs | 6 | Table 1(b) |
| R0003 | quantity:4 | average_accuracy_vgg16_squeezenet | 85.32 | % | Small-only (80.40%), Large-only (91.90%) | Table I average accuracy; §V.A says top-5, but §III labels the AlexNet 84.60% example top-1 | 7 inference requests (VGG16 + SqueezeNet) | 5 heterogeneous UAVs | 6 | Table 1(b) |
| R0003 | quantity:5 | latency_reduction_vs_large_only | 62.16 | % | Large-only | Large-only average latency | 7 inference requests | 5 UAVs, averaged across AlexNet and SqueezeNet configs | 7 | V.B Results Analysis |
| R0006 | quantity:1 | inference_latency_two_stage | 527 | ms | Greedy+SCA (1292 ms), DP+RW (1643 ms), Joint-PSO (1239 ms) | 32 iterations | DNN depth is not specified for Fig. 5. | Fig. 5 compares methods through 32 iterations with coverage threshold 0.7; trial count and UAV count are not specified for this comparison. | 7 | V.C Performance Comparison |
| R0006 | quantity:2 | latency_reduction_range | 57.5-67.9 | % | Greedy+SCA, DP+RW, Joint-PSO | Baseline latency | DNN depth is not specified for Fig. 5. | Fig. 5 compares methods through 32 iterations with coverage threshold 0.7; trial count and UAV count are not specified for this comparison. | 7 | V.C Performance Comparison |
| R0006 | quantity:3 | area_coverage_optimized | 87.0 | % | Initial deployment (47.0%) | 100 critical zones | 5 UAVs, 10-layer model | eta=0.8, 100m x 100m area, converged at iteration 11 | 6 | V.B Effectiveness |
| R0009 | quantity:1 | total_energy_consumption | 1536.9 | J | DTS (-22.6%), RAT (-35.5%), EE-PPO (-17.6%), DPRT (-54.2%) | 50 episodes | M=50 GUs, Poisson [0,5], ResNet-34/VGG-16/AlexNet | Simulation with four UAVs; Fig. 5 coverage-radius sweep, evaluated at d_max = 50 m, averaged over 50 episodes. The 10 MHz setting is explicitly stated for the preceding Fig. 4, not for this sweep. | 9 | V.B Performance Evaluation |
| R0009 | quantity:2 | average_processing_delay | 253.7 | ms | DTS (-24.8%), RAT (-36.8%), EE-PPO (-19.26%), DPRT (-49.1%) | 50 episodes | M=50 GUs, ResNet-34/VGG-16/AlexNet | Simulation with four UAVs; Fig. 5 coverage-radius sweep, evaluated at d_max = 50 m, averaged over 50 episodes. The 10 MHz setting is explicitly stated for the preceding Fig. 4, not for this sweep. | 9 | V.B Performance Evaluation |
| R0009 | quantity:3 | total_energy_70_gus | 2209.0 | J | absolute value for DPDTS; no comparative reduction claimed here | total system energy consumption | DNN inference tasks from ground users | 70 ground users, the user-count sweep in Fig. 6(a) | 9 | V-B, discussion of Fig. 6(a), continuation across columns on page 9 |
| R0009 | quantity:4 | average_delay_80_gus | 389 | ms | DTS (-20.0%), RAT (-41.2%), EE-PPO (-24.2%), DPRT (-68.5%) | Average processing delay per ground user in Fig. 6(b); aggregation episode count not separately specified for Fig. 6 | M=80 GUs | 80 ground users in Fig. 6(b); four UAVs in the general simulation setup | 9 | V.B Performance Evaluation |
| R0010 | quantity:3 | avg_latency_reduction_vgg16 | 17.56 | % | 5 benchmarks | Benchmark latency | VGG-16 task flow | High computational power devices, 5 UAVs, 30 tasks | 5 | V.B Results Analysis |
| R0010 | quantity:4 | latency_reduction_vs_codnn_high | 2.78 | % | CoDNN | CoDNN latency | 30 VGG-16 tasks | 5 UAVs, high computational power | 5 | V.B Results Analysis |
| R0010 | quantity:5 | latency_reduction_vs_codnn_low | 7.61 | % | CoDNN | CoDNN latency | 30 VGG-16 tasks | 5 UAVs, low computational power | 5 | V.B Results Analysis |
| R0014 | quantity:1 | average inference latency as defined for a task sequence | 1.32 | s | ASAP on 4 nodes: 2.32 s | 100 tasks, elapsed from first start to last completion divided by 100 | ResNet152, high-resolution 720 × 1280 video | ASAP on 20 Jetson Nano airborne computers; same model and resolution as 4-node ASAP | 12 | Table III, ResNet152, ASAP 20-node and 4-node columns; see p. 11 §VIII.B |
| R0015 | quantity:1 | latency_reduction_alexnet_72mbps | 4.55 | % | DistInference | DistInference inference latency for AlexNet at that configuration | AlexNet collaborative image-classification inference | Fig. 3, 3 participating UAVs, 72.2 Mbps | 6 | IV-B, Fig. 3 results narrative crossing two columns of page 6 |
| R0015 | quantity:2 | latency_reduction_resnet152_72mbps | 7.57 | % | DistInference | DistInference inference latency for ResNet152 at that configuration | ResNet152 collaborative image-classification inference | Fig. 3, 5 participating UAVs, 72.2 Mbps | 6 | IV-B, Fig. 3 results narrative crossing two columns of page 6 |
| R0015 | quantity:3 | latency_reduction_vgg16_72mbps | 7.97 | % | DistInference | DistInference inference latency for VGG-16 at that configuration | VGG-16 collaborative image-classification inference | Fig. 3, 5 participating UAVs, 72.2 Mbps | 6 | IV-B, Fig. 3 results narrative crossing two columns of page 6 |
| R0015 | quantity:4 | eecia_runtime_vgg16_i5 | 0.0090 | s | absolute EECIA runtime | table-reported algorithm runtime | VGG-16 | Table II, I=5; the row does not label its communication rate | 6 | Table II, VGG-16 / I=5 column, EECIA row, physical page 6 |
| R0019 | quantity:1 | constraint_accuracy_lenet | 96.45 | % | AlexNet (91.23%), VGG16 (82.50%) | Evaluated steps after convergence | 5-layer LeNet | Three CNN classifications compared in §IV; metric is constraint satisfaction. Fig. 8 shows the 16-cell scenario with multiple UAV counts; the paragraph does not assign the exact percentages to a single count. | 12 | IV. SIMULATION RESULTS |
| R0019 | quantity:2 | constraint_accuracy_ppo_vs_ac | 94 | % | Actor-Critic (88%) | Evaluated steps | 5-layer LeNet | PPO vs. actor–critic policy comparison in Fig. 17 and adjacent §IV discussion; the text reporting the percentages does not give a separate hardware or workload assignment. | 15 | IV. SIMULATION RESULTS |
| R0019 | quantity:3 | avg_total_latency_20_req_m560 | 5.22 | s | m=256 (10.68 s) | 20 requests (0.26 s/request) | 20 requests, 5-layer LeNet | Fig. 11, five-layer LeNet, 20 requests, capacity profile 560 as labeled in the figure. | 13 | IV. SIMULATION RESULTS |
| R0019 | quantity:4 | avg_total_latency_20_req_m256 | 10.68 | s | m=560 (5.22 s) | 20 requests (0.53 s/request) | 20 requests, 5-layer LeNet | Fig. 11, five-layer LeNet, 20 requests, capacity profile 256 as labeled in the figure. | 13 | IV. SIMULATION RESULTS |
| R0029 | quantity:1 | energy_reduction_alexnet_700ms_vs_ra | 45.5 | % | RA | RA energy consumption | AlexNet, 700 ms deadline | 11 UAVs (N=10), B=0.5 MHz, failure rates U[0,0.005] | 5 | IV.B Experiments Analysis |
| R0029 | quantity:2 | energy_reduction_alexnet_700ms_vs_pso | 36.8 | % | PSO | PSO energy consumption | AlexNet, 700 ms deadline | 11 UAVs (N=10), B=0.5 MHz, failure rates U[0,0.005] | 5 | IV.B Experiments Analysis |
| R0029 | quantity:3 | energy_reduction_alexnet_700ms_vs_ga | 36.0 | % | GA | GA energy consumption | AlexNet, 700 ms deadline | 11 UAVs (N=10), B=0.5 MHz, failure rates U[0,0.005] | 5 | IV.B Experiments Analysis |
| R0029 | quantity:4 | energy_reduction_alexnet_poor_env | 50.2 / 14.3 / 37.3 | % | RA (50.2%), GA (14.3%), PSO (37.3%) | Baseline energy consumption | AlexNet | Poor environment (failure rates U[0.1, 0.5]) | 6 | IV.B Experiments Analysis |
| R0048 | quantity:1 | inference_latency_60_uavs_eff07 | 0.511 | s | absolute table value; comparison rows are not combined | average inference latency as defined in the study | collaborative video analytics | Table III, energy efficiency 0.7, 60 UAVs | 12 | Table III, energy efficiency 0.7 row; the accompanying paragraph identifies 60 UAVs |
| R0048 | quantity:2 | energy_consumption_60_uavs_eff07 | 670.8 | J | absolute table value; comparison rows are not combined | energy consumption averaged over UAVs, as described below Table III | collaborative video analytics | Table III, energy efficiency 0.7, 60 UAVs | 12 | Table III, energy efficiency 0.7 row; the accompanying paragraph identifies 60 UAVs |
| R0048 | quantity:3 | throughput_60_uavs_eff07 | 117.4 | IPS | absolute table value; comparison rows are not combined | inferences per second, table-reported system throughput | collaborative video analytics | Table III, energy efficiency 0.7, 60 UAVs | 12 | Table III, energy efficiency 0.7 row; the accompanying paragraph identifies 60 UAVs |
| R0054 | quantity:1 | normalized holdout cost | 2.720 ± 0.226 | dimensionless (normalized cost) | No-GAT (2.874 ± 0.354), Fixed-H (3.046 ± 0.297), CSI-Only (2.882 ± 0.241), Fixed-RIS (2.402 ± 0.151), No-RIS (2.843 ± 0.288) | n = 5 independent training seeds (df = 4) | 3,000 training episodes per seed; normal task arrival rate lambda_task = 0.01; held-out scenarios | Matched holdout evaluation, alpha_RF = 5, Student-t 95% CI half-width (n = 5, df = 4); Fixed-RIS attains lower cost (2.402 ± 0.151) | 5 | Table I, row 'GAT-HSMAO', column 'Norm. cost' |
| R0054 | quantity:2 | active admission | 85.2 ± 3.6 | % | No-GAT (83.1 ± 8.2 %), Fixed-H (85.0 ± 5.0 %), CSI-Only (81.0 ± 14.4 %), Fixed-RIS (79.8 ± 2.6 %), No-RIS (84.0 ± 10.5 %) | active-queue service opportunities (pre-service queue nonempty); n = 5 independent training seeds (df = 4) | 3,000 training episodes per seed; normal task arrival rate lambda_task = 0.01; held-out scenarios | Matched holdout evaluation, alpha_RF = 5, Student-t 95% CI half-width (n = 5, df = 4) | 5 | Table I, row 'GAT-HSMAO', column 'Active adm. (%)' |
| R0054 | quantity:3 | data rate | 3.58 ± 0.36 | Mbit/s | No-GAT (3.72 ± 0.48 Mbit/s), Fixed-H (3.71 ± 0.31 Mbit/s), CSI-Only (3.45 ± 0.45 Mbit/s), Fixed-RIS (3.31 ± 0.37 Mbit/s), No-RIS (3.72 ± 0.45 Mbit/s) | n = 5 independent training seeds (df = 4) | 3,000 training episodes per seed; normal task arrival rate lambda_task = 0.01; held-out scenarios | Matched holdout evaluation, alpha_RF = 5, Student-t 95% CI half-width (n = 5, df = 4) | 5 | Table I, row 'GAT-HSMAO', column 'Rate (Mbit/s)' |
| R0054 | quantity:4 | Online decision runtime (P50 / P95) | 30.92/50.56 | ms | Six-scheme comparison (GAT-HSMAO, No-GAT, Fixed-Heading, CSI-Only, Fixed-RIS, No-RIS) | per decision over 10,000 decisions/scheme (60,000 total) | GAT-HSMAO online decision inference under frozen policies | Online timing under frozen policies; measurement hardware not reported. GPUs listed for training only. | 5 | Section IV, Generalization and runtime, para. 1 |
| R0058 | quantity:1 | inference latency | 19 | ms | MWBS: 29 ms | Study-reported point comparison; no variance at this setting | Simulated ResNet-18 using CIFAR-10 test images | Edge CPU at 1500 MHz; no unconfirmed default node counts attached | 20 | §6.2 and Fig. 2(b), 1500 MHz, DADAO and MWBS |
| R0059 | quantity:1 | Model switching latency reduction vs Big-only / Random / GA | 38.3 / 28.9 / 8.3 | % | Big-only, Random-selection, GA (all using Algorithm 2 partitioning) | Average across 10-80 tasks | Multi-CNN streams (VGG16, AlexNet), 10-80 tasks | Simulated UAV swarm, Mid-Air traces | 8 | Section 5.2.1, p. 8 |
| R0059 | quantity:2 | Model partitioning latency reduction vs MCIA / DistInference / Average / Random | 16.5 / 19.9 / 53.8 / 58.5 | % | MCIA, DistInference, Average-partition, Random-partition | Average across 3 scenarios (3 task UAVs link 1/2, 4 task UAVs) | 10-80 tasks, 3-4 task UAVs + 6 relay UAVs | Simulated UAV swarm | 10 | Section 5.2.2, p. 10 |
| R0059 | quantity:3 | AMSM horizon H=4..7 latency CV | 2.65 | % | NOT_APPLICABLE (internal horizon sensitivity across H = 4, 5, 6, 7 for AMSM) | 4 horizon settings (H = 4, 5, 6, 7) averaged across 4 task counts (20, 40, 60, 80 tasks; per-count CVs: 5.61%, 2.32%, 1.85%, 0.83%) | 20, 40, 60, and 80 multi-CNN inference tasks (VGG16 complex / AlexNet lightweight) | Predetermined UAV trajectory, Raspberry Pi Zero task UAVs and heterogeneous relay UAVs | 9 | Section 5.2.1 and Table 4 |
| R0062 | quantity:1 | collaborative inference frame rate | ~3 | FPS | NOT_APPLICABLE | per second (video stream frames per second) | Video stream collaborative inference across four UAVs (Stage 1) | Stage 1: four UAVs (UAV#1 to UAV#4) selected and available for collaborative inference | 6 | Physical page 6 (journal p. 67), Effect of UAV Unavailability, paragraph 1 |
| R0062 | quantity:2 | Degraded frame rate on single-UAV loss (Stage 2) | ~2 | FPS | Stage 1 four-UAV collaborative inference (~3 FPS); conventional CoEl terminates when a UAV is unavailable | per second (video stream frames per second) | Video stream collaborative inference with remaining unfinished parts redistributed among available UAVs (Stage 2) | Stage 2: one UAV (UAV#3 communication program disabled) unavailable; partition strategy updated for remaining UAVs | 6 | Physical page 6 (journal p. 67), Effect of UAV Unavailability, paragraph 1 |
| R0063 | quantity:1 | sequence latency (speedup reported separately) | 520 | ms | 70B base: 1,450 ms (reference for 2.78×); 7B draft: 185 ms, as shown in Table 7 | Single sequence inference | DeepSeek-R1 70B + 7B strategic reasoning | Inference-mode timing in §5.3.1 with the workstation/edge deployment described at §5.1.1. | 15 | Table 7, p. 15 |
| R0063 | quantity:2 | compressed network traffic | 11.4 | KB/s | Uncompressed traffic 45.2 KB/s (reported reduction 74.8%) | 6v6 swarm scale | Scenario C 6v6 swarm | Table 8 Scenario C scale 6v6. The source does not identify this traffic row as a separate jamming-sweep result. | 16 | Table 8, p. 16 |
| R0063 | quantity:3 | Scenario C (6v6) Win Rate and Exchange Ratio | 0.790 +/- 0.04 / 3.450 +/- 0.21 | ratio | HAPPO (0.480/1.120), MAT (0.520/1.340), Zheng et al. (0.650/1.880) | 500 independent trials | Scenario C 6v6 heterogeneous swarm | Table 4 Scenario C simulated 6v6 conditions described in §5.1.2 with Gaussian link delay; the WR and exchange ratio are means ± SD, based on the trials described in §5.2.1. | 13 | Table 4, p. 13 |
| R0063 | quantity:4 | Flapping link (2s out / 5s in) Win Rate | 0.65 | ratio | Raw CoT baseline (0.18) | Scenario C trials | Scenario C 6v6 | Markov flapping link 2 s outage / 5 s in | 17 | Table 9, p. 17 |
| R0064 | quantity:1 | relative reduction in average inference delay | 9.28 | % | MAPPO-DA | MAPPO-DA delay; 50 test episodes reported in §5.2.2 | Modeled multi-frame video inference workload | 2 MHz simulated uplink; modeled accuracy and comparison under §5.1–5.2.2 | 9 | §5.2.2, first percentage in the named baseline list at 2 MHz; Fig. 7 on p. 10 |
| R0071 | quantity:1 | Weighted sum reduction (delay + energy) vs MHAPPO | >=13.8 | % | MHAPPO (without LSTM) | Across V in {0.1..0.9} and Delta T in {1,2,3} s | Poisson arrivals 5 tasks/s, ResNet-18, I=5 RUAVs, J=2 SUAVs | N=3,000 test slots, 5 trajectories | 6 | Section IV, p. 6 |
| R0074 | quantity:1 | Llama-2 7B prefill latency | 8864 | ms | Cloud-Edge-Opt (46,522 ms); Edge-Solo (8,047 ms); Jupiter (11,260 ms); EdgeShard (24,629 ms) | Single 64-token request | Llama-2 7B FP16, 64-token sensor log | 1000 Mb/s inter-UAV, 200 Mb/s A2G, 4 UAV edge nodes | 16 | §4.2, Fig. 4 and results (p. 16) |
| R0074 | quantity:2 | Llama-2 13B prefill latency | 11824 | ms | Cloud-Edge-Opt (53,166 ms); Jupiter (16,870 ms); EdgeShard (29,045 ms); Edge-Solo (OOM) | Single 64-token request | Llama-2 13B FP16, 64-token sensor log | 1000 Mb/s inter-UAV, 200 Mb/s A2G, 4 UAV edge nodes | 16 | §4.2, Fig. 4 and results (p. 16) |
| R0074 | quantity:3 | Llama-2 70B prefill latency | 18,665 | ms | Jupiter (27,264 ms); EdgeShard (43,058 ms); Edge-Solo & Cloud-Edge (OOM) | Single 64-token request | Llama-2 70B FP16, 64-token sensor log | 1000 Mb/s inter-UAV, 200 Mb/s A2G, 4 UAV edge nodes | 17 | Section 4.2 and Fig. 4, pp. 16-17 |
| R0074 | quantity:4 | Predictive decoding break-even accuracy threshold | 8.94 | % | Orion-no-pre; baseline latency at the intersection is withheld because Fig. 9 labels its y-axis ms but the point annotation says s. | 100% first-token prediction accuracy scale | Llama-2 13B with 64-token sensor input sequence | 1000 Mb/s inter-UAV bandwidth with ±20% fluctuation, 300 Monte Carlo simulations per configuration | 20 | Section 4.7 and Fig. 9 |
| R0075 | quantity:1 | routing-controlled combined computation and communication latency | 26.85 | ms | Full Final Exit: 38.81 ms | Per-task routing boundary in the validation-learned and test-frozen protocol | CIFAR-10; Table I Wide Residual Network teacher and student setting | Jetson TX2 profiles with simulated Rician links; boundary excludes other sensing-to-output elements (§IV.E) | 10 | Table III, CIFAR-10 CIDER and Full Final Exit rows, Comp.+Comm. column |
| R0080 | quantity:1 | top-1 accuracy | 90.4 ± 0.5 | % | GSUP: 89.5 ± 0.5% | mean with 95% Student-t confidence intervals across three independent seeds for each setting | synthesized non-identical CIFAR-10 test inputs, ResNet-18 edge and ResNet-101 cloud | simulated edge–cloud setup; 100 Mbps Table I comparison; descriptive estimates without statistical separation claim | 5 | Table I, ResNet-18/ResNet-101 block, Ours and GSUP, Acc. (%) |
| R0080 | quantity:2 | simulated end-to-end inference time per sample | 120 ± 3 | ms | GSUP: 117 ± 3 ms | mean with 95% Student-t confidence intervals across three independent seeds for each setting | synthesized non-identical CIFAR-10 test inputs, ResNet-18 edge and ResNet-101 cloud | same configuration as paired top-1 result, with edge, transfer and cloud time included; no latency improvement claimed against GSUP | 5 | Table I, ResNet-18/ResNet-101 block, Ours and GSUP, L (ms) |
| R0083 | quantity:1 | E2E latency reduction vs NN / HRE / LO | up to 88 / 88 / 77 | % | NN, HRE, LO | 1-10 simultaneous requests | AlexNet and VGG19 mixed requests | 10 UAVs, 100 m^2 deployment area | 7 | Section 4.2, p. 7 |
| R0083 | quantity:2 | Energy reduction (max battery) vs NN / HRE / LO | up to 90 / up to 85 / 81 | % | NN, HRE, LO | 1-10 requests | AlexNet and VGG19 | Homogeneous maximum battery, Fig. 4(a); equal distribution of simulated AlexNet and VGG19 workloads; the narrative reports the three comparisons. | 7 | Section 4.2, p. 7 |
| R0083 | quantity:3 | System longevity (consecutive runs) | 19 | runs | NN, LO, HRE; the authors report earlier depletion for the baselines. Exact comparator run counts withheld. | 10 simultaneous requests per run | AlexNet and VGG19 | 10 UAVs, both homogeneous and half-battery settings | 8 | Section 4.2 and Fig. 5, p. 8 |
| R0083 | quantity:4 | Algorithm 1 Python runtime (N=5, 10, 15, 20) | 5.96, 26.01, 59.41, 118.17 | s | N/A (quadratic scaling characterization) | R=10 requests | Algorithm 1 partition placement | Fixed R=10, varying N | 6 | Section 3.6, p. 6 |
| R0092 | quantity:1 | deadline satisfaction | 71.6 ± 3.4 | % | Comm-Min: 64.4 ± 4.3% | strict all-arrived-tasks; mean ± SD over 30 common-seed episodes | VGG-16 in the custom Gymnasium simulator | shared two-UAV mini-batch substrate, different decision policies; result applies to this workload and comparator | 13 | Table V, VGG-16, DDCI (Ours) and Comm-Min rows, Deadline Sat. (%) |
| R0095 | quantity:1 | Cumulative inference latency and completion rate (alpha=1, beta=1) | 19.539 s / 100% | s / % | Absolute PPO-DMCP sensitivity result at alpha=1 and beta=1; other Table 2 rows vary those weights | 20 tasks/episode, 1.5 s timeout | 10-macro-block DNN, 0.1 s arrival gap | 5 UAVs (1 core + 4 compute), 200 MB cache, 1.0 MHz | 9 | Table 2 (p. 9) and §5.1 configuration (p. 8) |
| R0095 | quantity:2 | average decision time | 31.9287 | ms | Prop (1.78 us), Layer-PPO (117.1472 ms) | Mean single-decision runtime; the number of observations in Fig. 9(c) is not specified. | 20 inference tasks per episode, 10 DNN macro-blocks, 5 UAVs (1 core UAV + 4 computing UAVs) | Fig. 9(c) partitioner comparison in the simulation described in §5.1; subsequent experiments use alpha = beta = eta = 1. The 1.5 s timeout is stated for the separate panel (b) comparison. | 10 | Fig. 9(c), label on PPO-DMCP bar; render physical p. 10 |
| R0121 | quantity:1 | Single-hop transmission time (FP32, L2 vs L7) | 4911 vs 5332 | ms | L2-L7 stack (5332 ms) | 1 hop, 256x80x80 FP32 tensor (6553.6 kB) | 2875 L2 frames vs 4526 L7 frames | R = 12 Mbit/s, T_oh = 150 us | 7 | Table 3 |
| R0121 | quantity:2 | Single-hop transmission time (ADT 0.8-bit, L2 vs L7) | 122.8 vs 133.5 | ms | L2-L7 stack (133.5 ms) and FP32 L2 (4911 ms) | 1 hop, 256x80x80 ADT 0.8-bit tensor (163.8 kB) | 72 L2 frames vs 114 L7 frames | R = 12 Mbit/s, T_oh = 150 us | 7 | Table 3 |
| R0121 | quantity:3 | Intact tensor delivery probability (INT8, L2 vs L7) | 0.70 vs 0.57 | probability | L2-L7 stack (0.57, 1132 frames) | 1 complete INT8 tensor (719 L2 frames vs 1132 L7 frames) | 256x80x80 INT8 tensor (1638.4 kB) | Per-frame success probability p_f = 0.9995, independent frame deliveries | 7 | Section 6 |
| R0121 | quantity:4 | Aggregation quorum probability (q=3 vs q=4, n=6) | 0.93 vs 0.74 | probability | q = 4 (0.74) | n = 6 neighbors | INT8 tensor delivery with p_d = 0.70 | Independent deliveries, binomial model Eq. (7) | 7 | p. 7, paragraph below Fig. 2, Eq. (7) and Fig. 3 callout; formula visually checked |
| R0125 | quantity:1 | measured inference throughput | 22.4 | frames/s | single four-thread worker: 6.9 frames/s | throughput units; independent repeat count not stated | video frame object detection with YOLO11m on the workload in §III.D | four worker processes, four threads each, versus one four-thread process on the same workstation; aggregate processing resources increase | 3 | Table I, Threads=4; §IV.B paragraph reporting 22.4 FPS and Fig. 1 caption |
| R0292 | quantity:1 | target coverage in handoff template matching | 82.98 | % | 30-pixel template padding: 68.37% | author-reported Target Cover percentage; underlying independent run count is not specified in Table 3 | same report’s handoff matching evaluation on marine imagery | 70-pixel versus 30-pixel template padding; matching coverage rather than end-to-end flight handoff success | 5 | §5.2, Table 3, 70 and 30 padding rows, Target Cover column |

Nguồn [contrast_evidence.csv](<contrast_evidence.csv>), [claim_source_matrix.csv](<claim_source_matrix.csv>), [rq5_claim_sources.csv](<rq5_claim_sources.csv>).

### 9.6 Sổ nguồn có các trường đầy đủ

| Sổ | Kích thước | Tệp nguồn |
| --- | --- | --- |
| Bản ghi tìm kiếm trước trùng | 693 | [records_normalized.csv](<../../records_normalized.csv>) |
| Ánh xạ loại trùng | 693 dòng sang 465 mã | [dedup_map.csv](<../../dedup_map.csv>) |
| Tình trạng đủ điều kiện toàn văn | 136 | [supplement_s2_eligibility.csv](<../../../manuscript/sn_computer_science/supplement_s2_eligibility.csv>) |
| Hồ sơ bảng kỹ thuật và vị trí gốc | 46 | [s4_study_row_sources.csv](<../../../manuscript/sn_computer_science/s4_study_row_sources.csv>) |
| Vị trí bảo vệ các nhận định | 56 | [claim_source_matrix.csv](<claim_source_matrix.csv>) |
| Bao phủ chi tiết và vị trí từng báo cáo | 46 | [report_coverage.csv](<report_coverage.csv>) |
| Sổ kết quả có trích đoạn/phiên chép gốc và phương pháp kiểm | 105 | [outcomes.csv](<outcomes.csv>) |
| Lý do chi tiết và vị trí đánh giá theo nhiều đoạn nguồn | 1040 dòng nguồn cho 460 đánh giá cuối | [appraisal_rationale.csv](<appraisal_rationale.csv>) |
| R1 kiểm chứng nguồn S2, từng khóa giá trị/đơn vị | 887 | [source_verification.csv](<human_review_packet/R1/source_verification.csv>) |
| R2 kiểm chứng nguồn S2, từng khóa giá trị/đơn vị | 887 | [source_verification.csv](<human_review_packet/R2/source_verification.csv>) |
| Khung bằng chứng IEEE và vị trí trang | S4 | [supplement_s4.md](<../../../manuscript/ieee_journal/supplement_s4.md>) |

### 9.7 Dữ liệu kỹ thuật từng báo cáo · 46 dòng

Cấu hình và mô tả tại đây cung cấp ngữ cảnh cho các số đo. Những trị số nằm trong tên mô hình, thông số thực nghiệm hoặc điều kiện đầu vào giữ nguyên vai trò gốc.

| Báo cáo | Tải và mô hình | Chia/điều phối | Biến quyết định và mục tiêu | Thuật toán | Bệ thử/mô phỏng | Kênh và di chuyển | Gián đoạn và xử lý |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R0001 | Generic layered DNN proxy | Two cuts across three tiers | Cuts, edge selection, compute and radio / Latency and resources | PPO plus convex allocation | Delivery and base-station data; simulation | Distance-dependent air-ground links | NR / NR |
| R0002 | ResNet-18 classification | Two dependent modules | Cross-swarm and service migration / Weighted migration time and energy | Predictive migration heuristic | PC simulation with embedded parameters | Cross-swarm movement; battery return | Random node unavailability in simulation / Predictive and recovery migration |
| R0003 | VGG-16, AlexNet, SqueezeNet | Model choice with layer placement | Model and layer assignment / Accuracy-latency utility | Genetic search | Mid-Air-driven simulation | Trace-derived rate variation | NR / NR |
| R0006 | Synthetic layered detection DNN | Layer assignment | Hover positions and layer placement / Pipeline completion time | Alternating DP and continuous placement | Synthetic layer profiles; numerical simulation | Planar hover; distance-based rate | NR / NR |
| R0009 | ResNet-34, VGG-16, AlexNet | Ground-to-UAV layer cut | Cut, matching, motion, radio and compute / Latency and energy | Partition search, matching and DRL | Profile-driven simulation | Moving aerial MEC; LoS path loss | NR / NR |
| R0010 | AlexNet, GoogLeNet, VGG-16 | Per-request pipeline cuts | Layer counts on successive stages / Inference latency | Hierarchical DQN | Mid-Air-driven simulation | Trace-derived inter-UAV rates | NR / NR |
| R0014 | Six CNNs; video | Spatial shards within layer pipelines | Cluster and worker assignment / Latency and load balance | ASAP scheduling and profiling | Indoor embedded test plus five-UAV outdoor run | Indoor Wi-Fi; outdoor ad hoc radios | Deliberate head disconnection; outdoor status unestablished / Reschedule surviving devices |
| R0015 | AlexNet, VGG-16, ResNet-152 | Intra-layer subtasks | UAV assignments per layer / Capture-to-result latency | EECIA heuristic | Simulated embedded devices | Fixed per-request rate; full reachability | NR / NR |
| R0019 | LeNet, AlexNet, VGG-16 | CNN layers | Grid position and layer allocation / Image decision delay | PPO | Grid and arrival simulation | Grid motion; no Doppler evaluation | Simulated active count changes (3 to 4 to 2) / Learning reward re-converges; handoff and resumed output unreported |
| R0022 | Branchy AlexNet recognition | Early exit plus layer cuts | Exit choice and model allocation / Accuracy, delay and energy utility | Option-Critic hierarchical RL | Serverless swarm simulation | Distance loss and complex-normal coefficient | NR / NR |
| R0029 | AlexNet, VGG-19, GoogLeNet, ResNet-101 | DAG layer replicas | Layer-to-UAV replica mapping / Energy at deadline and reliability limits | DQN with penalties | Numerical simulation with layer profiles | Poisson transient node/link fault model | Probabilistic transient failure / Active replication |
| R0036 | YOLOv5 pedestrian video | Configured stream or chunk | Stream, resolution and frame rate / Weighted coverage at accuracy and capacity limits | Profile plus greedy local search | Ground-view ETH video; simulation | Shared bandwidth; synthetic surveillance positions | NR / NR |
| R0038 | TensorFlow CNN classification | Containerized CNN stages | Container placement constraints / Pipeline continuity | Docker Swarm placement | Two computers and two Raspberry Pi 5 devices | Bench network; UAV motion absent | Deliberate device disconnection / Redeploy and resume from Redis |
| R0043 | NiN, VGG-16, AlexNet, ResNet-18 | Overlapping spatial sub-blocks | Fusion depth and UAV coalition / Total inference time | Fine partition plus genetic matching | SeaShip simulation | Fixed system bandwidth | NR / NR |
| R0044 | AlexNet and TinyYOLOv2 among tested models | Row-wise activation tiles | Partition, power and offloading / Reliable latency/energy trade-off | Subgradient and KKT updates | Numerical MEC simulation | Unreliable links; circular UAV motion | Failed return data modeled / Reprocess whole task at ground BS |
| R0045 | AlexNet, VGG-16, VGG-13 | Binary layer split, with migration | Matching, split, motion, compute / Delay and energy under service constraints | SAC plus convex allocation | Python, PyTorch and CVX | 3D motion; link and compute model | Energy or load threshold / Migrate inference service |
| R0048 | YOLOv3-tiny video analytics | Classifier-level DAG | Position and graph scheduling / Inference latency | GA/DP or MAPPO/DAG scheduling | Server simulation with measured embedded profiles | Fixed hover; LoS attenuation | NR / NR |
| R0054 | Profiled semantic inference | Tier cuts and feature quantization | Heading, resource and feature bit width / Composite sensing, inference and resource cost | Graph-assisted policy and deterministic allocation | Multi-UAV ISCC simulation | Heading-sensitive STAR-RIS model | NR / NR |
| R0058 | ResNet-18; CIFAR-10 requests | Indivisible requests | Bids, server matching, local execution / Aggregate auction utility | Distributed auction | Dynamic-edge simulation | Speed alters contact time | Short contacts; fallback described / Retry, buffer or simplified local inference |
| R0059 | AlexNet and VGG-16 streams | Model switching and layer cuts | Models and layer assignments / Aggregate delay at accuracy target | Horizon switching plus MADDPG | Mid-Air traces and embedded specs | Predetermined swarm trajectory | NR / NR |
| R0062 | Faster R-CNN video detection | Pipelined submodels | Partition and remaining-node assignment / Inference rate and continuity | Adaptive OODA scheduler | Four heterogeneous Jetson-equipped units | Airborne modules; flight fault test unestablished | Radio software disabled on one UAV / Reallocate unfinished stages |
| R0063 | Distributed language-model inference | Tiered draft and verification | Model roles and execution policy / Inference and coordination performance | Role-decoupled multi-agent RL | Component profile plus software evaluation | Modeled intermittent links and delay | Simulated connectivity degradation / Tier fallback described |
| R0064 | Frame-oriented sensing and inference | Frame sampling and binary offload | 3D motion, sampling, offload / Delay at sensing and accuracy constraints | Hybrid-action MAPPO | Air-ground numerical simulation | 3D trajectory; congestion loss omitted | NR / NR |
| R0068 | LeNet and AlexNet classification | Layer-wise split | Layer placement and power / Latency and transmit power | Offline allocation plus multi-agent meta-RL | Python and TensorFlow simulation | Changing membership and return on depletion | Energy depletion and joins/leaves / Delegate work to another UAV |
| R0071 | ResNet-18 recognition | Single cut at macro-block | Split, radio, CPU and offload / Weighted delay and energy | LSTM-enhanced multi-agent policy | Custom simulation | Generated mobility and energy harvesting | Depletion represented in model / Recovery NR |
| R0073 | AlexNet, VGG-16, YOLO | CNN layers | Layer allocation and UAV operability / End-to-end latency | ILP formulation; PPO policy | Numerical simulation | Operability state; cell-based placement | Up to two modeled inoperable UAVs / Reassign layers |
| R0074 | Llama-2 multisensor logs | Layer and sequence partitions | Stage mapping and token splits / Bottleneck prefill latency | State-compressed and min-max DP | Python LLM simulator with profiles | Modeled bandwidth jitter and compute variation | Rate and compute perturbations / Sensitivity, not fault recovery |
| R0075 | Early-exit CNN classification | Feature exchange and branch assignment | Confidence- and cost-aware exit routing / Accuracy and inference cost | Frozen LinUCB exit router | Jetson TX2 profiles; modeled links | Rate sweeps and waiting | NR / NR |
| R0077 | Modeled layered inference graph | Distributed graph with early exits | Offload threshold and exit / Congestion and completion | Capacity diffusion and threshold rules | Layered-graph simulator | Circular paths and modeled LoS neighbors | Physical node failure NR / NR |
| R0080 | ResNet-18 and ResNet-101; CIFAR-10 | Feature-first and optional quantized raw input | Thresholds and input quantization / Accuracy under shared bandwidth | Alternating optimization | Synthesized data splits; modeled uplink | Spectral efficiency; trajectories NR | NR / NR |
| R0082 | LeNet and AlexNet classification | One UAV per CNN layer; intermediate transfer | Transmit power, UAV positions, layer assignment / Latency and transmit power; rate constraint | Three mathematical subproblems; solver setup NR | Simulation with Raspberry Pi-class resource parameters | Same-altitude grid; distance-dependent data rate | No isolated outage test reported / Capacity-based delegation described |
| R0083 | AlexNet and VGG-19 | Containerized partitions | Container placement and resources / Normalized delay and energy | MILP with constructive approximation | Python network and energy simulation | 802.11s loss model; group mobility | Battery heterogeneity / Fault recovery NR |
| R0089 | Branchy ResNet; CIFAR-10 | Early exit and feature offload | Upload priority and queue balancing / Delay and load | Priority queues and load balancing | PyTorch and software simulation | Modeled network; motion NR | NR / NR |
| R0090 | Agricultural CNN inference | Local inference task assignment | Coverage and energy-aware allocation / Coverage and task continuity | Redundancy and consensus design | Software stack and author-reported hardware prototype | Modeled loss; LoRaWAN ground sensing | Reported dropout; test modality unclear per outcome / Redundant reassignment described |
| R0092 | VGG and other vision models | Two-UAV mini-batch pipeline | Peer and cut selection / Deadline and energy trade-offs | Pareto shortlist and DQN | Profile-grounded Gymnasium simulation | Modeled Wi-Fi and changing links | Peer leaves communication range / Reassign or recompute locally |
| R0095 | ResNet-50, MobileNetV3 and BERT | Macro-block pipeline and cache | Cuts, displacement and cache policy / Delay and completion | PPO plus cache heuristic | RTX 4060 workstation simulation | Planar motion with minimum separation | Backup proposed; test NR / Backup controller described |
| R0106 | Layered target-awareness model | Sequential inference portions | Partition and multi-agent coordination / Continuity and inference quality | Split DRL with decentralized execution | Python/PyTorch simulation | Modeled network; variable participation | Simulated loss of participating nodes / Continue on available nodes |
| R0107 | Semantic fusion for visual question answering | Distributed representations and semantic granularity | Fusion weights and granularity / Task quality under communication limit | Two-stage reinforcement learner | RTX workstation; modeled edge nodes | Variable channel; route NR | NR / NR |
| R0110 | Llama-2 transformer inference | Redundant feed-forward shards | Replica deployment and selective activation / Latency and continuity under resource limits | Offline placement and online scheduling | Discrete-event simulator | 3GPP-informed channel; mobility stress | Modeled worker and leader disruptions / Replica activation and leader recovery |
| R0118 | CIFAR-100 image classification (Sect. VI.B configuration) | Expert dispatch | Expert placement, selection and motion / Latency and communication constraints | Learned orchestration and control | Software swarm simulation | Modeled mobility and connectivity stress | Connectivity stress sensitivity / Expert-routing response; recovery phases NR |
| R0121 | Reference detector-like activation tensor | Activation transport and fragmentation | Encoding and protocol representation / Analytical latency and traffic | Link-layer analytical model | Analytical calculations only | Modeled 802.11 and frame loss | Analytical results, no simulation or empirical validation / Probability-input attribution unresolved |
| R0125 | YOLO11m ONNX video detection | Overlapping frame tiles | Frame regions and worker threads / Throughput and latency | Worker allocation and tile adaptation | AMD workstation with emulated workers | HTTP/JPEG; no measured airborne channel | Thread-budget changes; link failure test NR / Stateless replacement described |
| R0137 | Traffic video detection CNNs | Local or edge inference per task | Placement, input and model settings / Accuracy and modeled reliability | Multi-agent policy | Physical profiling/deployment plus modeled links | Probabilistic path loss and disturbance model | Modeled compute/link unreliability / Reliability-aware configuration |
| R0145 | Language-model industrial planning requests | Small-edge and large-cloud requests | Model roles and selective replay / Completion, runtime and cost | System rules and model selection | Lab server; generated scenarios | Modeled motion and communication | Inference errors; outage NR / Replay revises earlier decisions |
| R0223 | LLM coordination and multimodal feedback | Task-graph assignment | Task ordering and collaborative policy / Response and completion | Task-graph rules plus PPO variant | AirSim and MATLAB software | Simulated obstacles and coordination | Airborne outage NR / NR |
| R0292 | OSTrack marine video tracking | Tracking-state handoff | Tracker and matching configuration / Persistent monitoring through handoff | Protocol and component tuning | Recorded marine video and hardware-in-loop | Wi-Fi transfer; logged footage | Planned operational handoff / Transfer tracking state |

### 9.8 Dữ liệu thiết lập, bằng chứng và vị trí của từng báo cáo · 46 dòng

| Báo cáo | Tải và vị trí | Cơ chế và vị trí | Bộ giải và vị trí | Thử nghiệm và vị trí | Chuyển động và vị trí | Kết quả mô tả đã lưu và vị trí |
| --- | --- | --- | --- | --- | --- | --- |
| R0001 | Generic L-layer DNN (convolutional and FC layers); evaluated with public drone delivery dataset [3] and real base station location dataset [4]; specific DNN architecture name not stated. [PDF p. 3, III.A Simulation Setup, inference_model_task_and_dataset:1, OBSERVED] | Two partition points pk and qk split L-layer DNN across UAV, selected edge server mk, and optional cloud server ck (5 execution modes). [PDF p. 2, II.A Inference Partitioning, partition_and_assignment:1, OBSERVED] | The method uses PPO for online orchestration and solves remaining continuous allocation variables through convex subproblems. [PDF p. 2, II-E PPO-Based Online Orchestration] | Simulation using drone delivery dataset [3] and Australian base station locations [4]; simulator software and host hardware not reported. [PDF p. 3, III.A Simulation Setup, evaluation_platform_simulator_hardware_and_traces:1, OBSERVED] | UAV mobility alters UAV-ES distances dn,m and wireless channel gains; failure and recovery mechanisms are not modeled. [PDF p. 1, I. INTRODUCTION, mobility_channel_intermittency_failure_and_recovery:1, OBSERVED] | CAPRI achieves higher reward than all 7 baselines across convergence (Fig. 2) and varying alpha (Fig. 3); no exact numeric outcomes printed in text/tables. [PDF p. 3, III.A Simulation Setup, OBSERVED] |
| R0002 | ResNet-18 trained on CIFAR-10 for urban monitoring image classification. [PDF p. 7, VII.A Experimental Settings, inference_model_task_and_dataset:1, OBSERVED] | Each task partitioned equally into 2 sequentially dependent modules assigned to UAVs within a swarm via Greedy allocation, then migrated via PDBH. [PDF p. 7, VII.A Experimental Settings, partition_and_assignment:1, OBSERVED] | MINLP minimizing weighted migration delay and energy (C_uav-mig + C_ser-mig) over cross-swarm UAV migration y and intra-swarm service migration x, decoupled into P1 and P2 (NP-hard) and solved via LST-GNN prediction + Prediction-Driven Blocked Hungarian (PDBH). [PDF p. 5, V.A Problem Formulation] | Simulation on Intel Core i5-12600KF 3.70 GHz CPU, 32 GB RAM; parameters grounded in S500/Orin Nano UAV platform. [PDF p. 7, VII.A Experimental Settings, evaluation_platform_simulator_hardware_and_traces:1, OBSERVED] | Models cross-swarm flight, battery replacement return to GCS when B <= B_min, predictive pre-migration, and recovery migration under random UAV failure probability 0.0001 per time-slot. [PDF p. 7, VII.A Experimental Settings, mobility_channel_intermittency_failure_and_recovery:1, OBSERVED] | Promise makes more frequent migrations in the reported comparison and incurs additional migration cost; the paper reports increased task success in that tradeoff. [PDF p. 8, VII-B, Evaluation of Promise, OBSERVED] |
| R0003 | DMS evaluates the VGG16–AlexNet and VGG16–SqueezeNet pairings. Section V.A states that evaluation uses top-5 model accuracy, but Section III calls the AlexNet example of 84.60% top-1. Table I labels the column average accuracy without a top-k label. [PDF p. 5, V.A Simulation Settings, inference_model_task_and_dataset:1, OBSERVED] | Small model runs entirely on U1; large model is partitioned layer-wise via binary variable alpha_r,n,j (each layer executed once on one UAV). [PDF p. 3, III.B Latency Model, partition_and_assignment:1, OBSERVED] | Maximizes average normalized accuracy-latency utility (lambda1A - lambda2L) over model selection beta_r and layer assignment alpha_r,n,j under memory and compute constraints using Genetic Algorithm (DMS). [PDF p. 4, IV. ALGORITHM DESIGN] | Trace-driven simulation using Mid-Air drone flight dataset [21] and ImageNet model accuracies. [PDF p. 5, V.A Simulation Settings, evaluation_platform_simulator_hardware_and_traces:1, OBSERVED] | Time-varying UAV-to-UAV distances and channel rates driven by real-world UAV trajectory traces [21]; failure/recovery not modeled. [PDF p. 5, V.A Simulation Settings, mobility_channel_intermittency_failure_and_recovery:1, OBSERVED] | Utility falls as requests increase in both tested model pairings; DMS gives the best utility in those comparisons. [PDF p. 6, V-B, Fig. 2, OBSERVED] |
| R0006 | 10-24 layer DNN detection model (ResNet/VGG/YOLO referenced conceptually; simulated with synthetic per-layer memory 1-2 GB, compute 0.5-5.0 GFLOPS, intermediate data 5-50 MB). [PDF p. 6, V.A Experimental Setup, inference_model_task_and_dataset:1, OBSERVED] | Each layer l in 1..L assigned to exactly one UAV n via binary x_l,n using Dynamic Programming. [PDF p. 4, IV.A Model Partitioning via DP, partition_and_assignment:1, OBSERVED] | MINLP minimizing pipeline completion time T_I,N over UAV 2D positions G and layer assignment X subject to memory, energy, and area coverage >= eta; solved via alternating DP (partition) + SCA with CVX/MOSEK (deployment). [PDF p. 4, III.B & IV] | The setup reports averaging over 100 trials at coverage threshold 0.8 with a common initial configuration. The separate performance comparison specifies a threshold of 0.7. [PDF p. 6, V-A, paragraph before baseline list, evaluation_platform_simulator_hardware_and_traces:1, OBSERVED] | The model optimizes fixed-altitude planar hovering positions and uses a distance-based rate model. The evaluation does not model failures or recovery. [PDF p. 3, III.A Latency & Energy Model, mobility_channel_intermittency_failure_and_recovery:1, OBSERVED] | In the Fig. 5 comparison, Two-Stage attained 527 ms versus 1,292 ms (Greedy+SCA), 1,643 ms (DP+RW), and 1,239 ms (Joint-PSO). The corresponding relative reductions calculated from the listed latencies span 57.5–67.9% (rounded). The separate coverage experiment starts at 47.0% and reaches 87.0%. [PDF p. 7, V.C Performance Comparison, OBSERVED] |
| R0009 | 3 pre-trained DNN task types: ResNet-34, VGG-16, and AlexNet; layer CPU cycles and output sizes derived from local device profiling. [PDF p. 8, V.A Simulation Settings, inference_model_task_and_dataset:1, OBSERVED] | The ground user executes the first part, and the matched UAV executes the remainder. The partition decision also allows all local execution or full offloading. [PDF p. 3, III, partition point and boundary cases, partition_and_assignment:1, OBSERVED] | Minimizes weighted sum of energy and latency over partition point L*, UAV trajectory U, compute allocation b, GU tx power P, and offloading alpha; solved via OPPS + fairness matching + TD3 DRL. [PDF p. 6, IV.C Trajectory & Power] | The coverage-radius comparison averages results over 50 episodes. Table I gives 1,500 slots of 0.6 s for the simulation horizon (900 s by multiplication). The evaluation setup does not identify the simulator or host. [PDF p. 8, Table I & V.B, evaluation_platform_simulator_hardware_and_traces:1, OBSERVED] | UAVs move continuously at speed <= 2 m/s over 400m x 400m area with LoS free-space path loss; failures and recovery not modeled. [PDF p. 8, V.A Simulation Settings, mobility_channel_intermittency_failure_and_recovery:1, OBSERVED] | At a UAV coverage radius of 50 m, DPDTS used 1,536.9 J, reductions of 22.6%, 35.5%, 17.6%, and 54.2% versus DTS, RAT, EE-PPO, and DPRT, respectively. Average processing delay was 253.7 ms. In the separate user-count sweep, average user processing delay was 389 ms at 80 ground users. [PDF p. 9, V.B Performance Evaluation, OBSERVED] |
| R0010 | The evaluation uses AlexNet, GoogleNet and VGG-16 and reuses existing UAV trajectories to calculate varying inter-UAV transmission rates. [PDF p. 5, V-A, simulation workload, inference_model_task_and_dataset:1, OBSERVED] | L-layer DNN split at N-1 split points p_i,n' across N UAVs in sequence, adjusted dynamically per task in task flow. [PDF p. 2, III.A System Model, partition_and_assignment:1, OBSERVED] | The hierarchical DQN action pairs one UAV increasing its layer count with another UAV decreasing its layer count. [PDF p. 4, IV-B, actions adaptation] | Trace-driven simulation using Mid-Air UAV trajectory dataset [22]; simulator software/host hardware not reported. [PDF p. 5, V.A Simulation Settings, evaluation_platform_simulator_hardware_and_traces:1, OBSERVED] | Dynamic UAV-to-UAV data rates computed from real-world Mid-Air UAV trajectory dataset [22]; failures and recovery not modeled. [PDF p. 5, V.A Simulation Settings, mobility_channel_intermittency_failure_and_recovery:1, OBSERVED] | For the three tested CNNs in the task-count sweep, the proposed method reports the lowest total inference latency and the smallest increase as task count rises. [PDF p. 5, V-B, Fig. 5, OBSERVED] |
| R0014 | Evaluation uses source video at three resolutions and six CNNs grouped by size. A separate intermediate-data compression test uses a VGG16 trained on CIFAR-10. [p. 11, §VIII.A; p. 14, §VIII.E, OBSERVED] | Sequential model segments are allocated across clusters, and spatial input ranges are divided within each cluster. Mapping of receptive fields and padding preserve dependencies. A separate compressor reduces intermediate traffic. [pp. 5–7, §§III–IV; p. 9, §VI, OBSERVED] | Internal and external scheduling consider device capabilities and estimated execution latency. The scheduler adapts assignments when cluster membership changes. The paper presents load balancing and latency prediction algorithms. [pp. 5–8, §§III–V] | The study distinguishes indoor airborne-computer measurements from its outdoor deployment on five UAVs. The results specify different configurations and video resolutions where appropriate. [pp. 10–12, Fig. 12, §VIII.A–B and Fig. 13, OBSERVED] | A deliberate disconnection of one cluster head leads to rescheduling across surviving nodes. The response is observed in the task sequence and latency returns toward the prior level after reconnection. The scheduling paragraph does not establish an outdoor disconnection test. [pp. 7 and 10, §§IV.C and VII.B; p. 13, §VIII.C, Fig. 16(b) and Table IV, PARTIAL] | The paper reports workload-specific latency, per-node compute and memory overhead, and scheduling measures. Table III gives exact host-testbed latency by model and node count. Fig. 13 separately reports the five-UAV setting. [pp. 11–13, §VIII.B–C, Table III, Figs. 13–16, OBSERVED] |
| R0015 | Image classification/target recognition using AlexNet, ResNet152, and VGG-16; image dataset not named. [PDF p. 6, IV.A Simulation Settings, inference_model_task_and_dataset:1, OBSERVED] | Individual CNN layers can be divided into subtasks and executed in parallel. Equation (14) uses N assigned UAVs per layer, and Eq. (15) assigns at most S layers per UAV. [PDF p. 3, III.A System Model, partition_and_assignment:1, OBSERVED] | The binary nonlinear program minimizes capture-to-inference-output latency, with UAV energy, memory, computation and per-layer and per-UAV assignment constraints. The authors propose the online EECIA heuristic with stated complexity O(I × L). [PDF p. 5, III.C Online Heuristic] | The heterogeneous simulated UAV computing platforms are Raspberry Pi 3B+, Orange Pi Zero and Odroid; the workload is image classification. [PDF p. 6, IV-A, simulation settings, evaluation_platform_simulator_hardware_and_traces:1, OBSERVED] | The simulator holds the inter-UAV rate constant during an inference request and assumes all devices are mutually reachable. [PDF p. 6, IV-A, channel simplification, mobility_channel_intermittency_failure_and_recovery:1, OBSERVED] | The authors report EECIA running times similar to Random, Nearest and DistInference; OPT has the longest running time in the reported comparison. [PDF p. 6, IV-B, Fig. 3 discussion and Table II, OBSERVED] |
| R0019 | The surveillance simulation tests three classification networks: LeNet, AlexNet and VGG16. [PDF p. 11, IV, simulation results and analysis, inference_model_task_and_dataset:1, OBSERVED] | Per-layer allocation without early exit: each CNN layer j assigned to one UAV i via binary delta_t,r,i,j. [PDF p. 4, III.A System Model, partition_and_assignment:1, OBSERVED] | The formulation minimizes total classification latency over grid-cell placement and layer allocation under memory, computation, collision and hot-cell constraints. The proposed online approach uses PPO with penalties for constraint violations. The implementation uses PPO2/MlpPolicy with a two-layer, 64-neuron-per-layer MLP. [PDF p. 9, III.C.5 PPO Algorithm] | Simulation with Poisson request arrivals and PPO2 MlpPolicy; simulator framework/host hardware not reported. [PDF p. 11, Table II, evaluation_platform_simulator_hardware_and_traces:1, OBSERVED] | The grid mobility model includes collision avoidance. Figure 19 changes the active swarm from three to four to two UAVs; the paper mentions charging and rejoining as possible motivations. Doppler effects and LoS/NLoS remain future work. [PDF p. 15, IV & V. CONCLUSION, mobility_channel_intermittency_failure_and_recovery:1, OBSERVED] | The paper reports 96.45%, 91.23% and 82.50% constraint-satisfaction accuracy for LeNet, AlexNet and VGG16. In a separate policy comparison PPO achieved 94% versus actor–critic at 88%. At 20 LeNet requests, mean total latency was 5.22 s at the 560 profile and 10.68 s at the 256 profile. [PDF p. 12, IV. SIMULATION RESULTS, OBSERVED] |
| R0022 | AlexNet with early-exit branches (3 exit points) for image recognition; image dataset not named. [PDF p. 5, IV. PERFORMANCE EVALUATION, inference_model_task_and_dataset:1, OBSERVED] | The selected early-exit point limits the executed layers. The preceding model segments are distributed across multiple UAVs. [PDF p. 2, II, model partition workflow, partition_and_assignment:1, OBSERVED] | Maximizes weighted utility -(w1T_total + w2E_total) + w3A(e_i) subject to max delay T_max and energy E_max via Option-Critic HRL. [PDF p. 3, II.D Problem Formulation] | Section IV describes a constructed simulation for serverless multi-UAV inference. Table I has N=8 and prints r as 100M. The paper does not identify a simulator package or host machine in the evaluation setup. [PDF p. 5, IV. PERFORMANCE EVALUATION, evaluation_platform_simulator_hardware_and_traces:1, OBSERVED] | The link equation uses a complex-normal channel coefficient CN(0,1) and a distance-based path-loss term. The evaluation does not report a UAV mobility process, link-loss events or node-failure scenarios. [PDF p. 5, IV & Table I, mobility_channel_intermittency_failure_and_recovery:1, OBSERVED] | OC-Exit-Partition converges faster and higher than DQN (Fig. 3), achieves lowest latency across 1-20 MHz (Fig. 5) and lowest energy for >=5 MHz (Fig. 4); exact numeric outcomes only in plots. [PDF p. 6, IV. PERFORMANCE EVALUATION, OBSERVED] |
| R0029 | Evaluated on 4 CNNs modeled as DAGs: AlexNet, VGG19, GoogleNet, and ResNet101 (profiled layer times/sizes from [10]); image dataset not named. [PDF p. 5, IV.A Simulation Setup, inference_model_task_and_dataset:1, OBSERVED] | DAG layers assigned to >=1 UAVs via active replication (X_i,j in {0,1}, sum >=1) to tolerate transient execution and link failures. [PDF p. 3, II.A Reliability Model, partition_and_assignment:1, OBSERVED] | Minimizes total energy E_total subject to latency T_total <= T_0 and reliability R >= R_0 using DQN with quadratic penalty reward. [PDF p. 4, II.C & III] | Numerical simulation using DNN layer profiles from [10]; simulator software and host hardware not reported. [PDF p. 5, IV.A Simulation Setup, evaluation_platform_simulator_hardware_and_traces:1, OBSERVED] | The paper models transient node and link failures by Poisson processes and mitigates them by active layer replication. The rate distributions used in the evaluation include U[0,0.005] (Best) and U[0.1,0.5] (Poor). [PDF p. 3, II.A Reliability Model, mobility_channel_intermittency_failure_and_recovery:1, OBSERVED] | For AlexNet at 700 ms deadline, DQN reduces energy by 45.5%, 36.8%, 36.0% vs RA, PSO, GA; in poor environment, reduces AlexNet energy by 50.2%, 14.3%, 37.3% vs RA, GA, PSO. [PDF p. 5, IV.B Experiments Analysis, OBSERVED] |
| R0036 | The study runs YOLOv5 object detection on video frames from the ground-view ETH pedestrian dataset. The source video is divided into ten-second chunks, with candidate spatial and temporal sampling settings. [p. 10, §VI and Fig. 4, OBSERVED] | The assigned unit is a configured video stream or chunk. UAVs sample and resize frames before upload. The edge performs detection on offloaded frames. [p. 4, §III; p. 10, §VI, OBSERVED] | Joint stream selection, resolution and frame-rate choices maximize effective weighted surveillance coverage subject to accuracy, delay, bandwidth and edge compute constraints. The method combines a learned accuracy profiler and greedy local search. [pp. 5–6, §§III–IV; pp. 9–10, §V.C and Theorem 2] | Simulations use car-mounted stereo footage as a controlled input and synthesize UAV positions and coverage. They distinguish a single-UAV runtime scenario from multi-UAV coverage tests. [pp. 10–12, §VI and Figs. 4–8, OBSERVED] | Videos capture target/camera motion, while the multi-UAV scenarios assign surveillance positions and vary system conditions. The inspected experiments establish no evaluated UAV trajectory, handover or failure-recovery mechanism. [pp. 10–12, §VI and Figs. 5–8, NOT_REPORTED] | The report compares effective coverage and discusses how changing target dynamics affects detection accuracy and resource conditions. Coverage patterns depend on link bandwidth and compute capacity. It presents a bounded comparison to Random-to-upload for a particular bandwidth setting. [pp. 11–13, §VI and Figs. 6–8, OBSERVED] |
| R0038 | The evaluation describes a TensorFlow CNN classifying aircraft images and a set of 100 images at 255 × 255 pixels. The test images are described as bundled in the input container. [pp. 3–4, §§III.B and IV.C; p. 5, §V.A and §V.B.1, OBSERVED] | The CNN is split into an input stage, two convolutional stages and an output stage. The stages run in separate containers and publish outputs to Redis. Docker Swarm orchestrates placement. [pp. 3–4, §§III.B and IV.A, IV.C, OBSERVED] | The implementation specifies container-placement constraints and recovery behavior. The inspected system model and implementation do not present a mathematical objective or an optimization solver for the evaluated system. [pp. 3–4, §§III.B and IV] | Physical Docker Swarm testbed with two computer base-station stand-ins and two Raspberry Pi 5 UAV-node stand-ins. The setup and the test described in §V use physical electronics, with no live-flight condition established. Use body evidence in place of the inconsistent abstract device count. [pp. 4–5, §§IV.C and V.A; p. 5, Table II, OBSERVED] | After deliberate disconnection of a device running a convolutional stage, the dependent stage waited and the input stage kept ingesting. Docker Swarm redeployed the container and it resumed from the last Redis checkpoint. No UAV motion was evaluated in this experiment. [pp. 5–6, §V.B.2, PARTIAL] | The authors report per-stage time, classification accuracy and recovery after interruption. Fig. 3 labels four distinct stage timings. Their sum differs from the reported approximate end-to-end number. The paper does not establish how concurrent stage execution relates the two measures. Withhold the end-to-end number as a verified aggregate. [p. 5, Fig. 3 and §V.B.1–2, PARTIAL] |
| R0043 | The simulated workload uses SeaShip images and four benchmark models, NiN, VGG16, AlexNet and ResNet18. Task arrivals are Poisson. The source establishes a visual workload with six ship types. Avoid an unqualified claim that an evaluated detector reports detection accuracy. [p. 5, §IV.A and Table I, OBSERVED] | The approach divides fused convolutional blocks into sub-blocks with overlapping spatial inputs. The scheme assigns the subtasks to matched server UAVs. [pp. 3–4, Fig. 2 and §III.A–B, OBSERVED] | The formulation seeks to minimize total inference time. It bounds the number of servers per task and imposes a minimum transmission rate. Fine-grained partition and genetic-algorithm coalition matching are separate subproblems. Avoid substituting the coalition-fitness expression for the overall objective. [p. 3, §II.C Eq. (6); pp. 4–5, §III.A–B, Algorithm 1 and Eq. (11)] | The paper reports simulations with common node power assumptions and a task-count sweep for the four benchmark models. Fig. 3 plots through 3,000 tasks. No physical flight experiment is described in the evaluation. [p. 5, §IV.A–B and Table I; p. 6, Fig. 3, OBSERVED] | Bandwidth is held fixed in the network model. The inspected model and simulation do not establish movement trajectories, outages, migration or recovery tests. [p. 2, §II.A; pp. 5–6, §IV and Fig. 3, NOT_REPORTED] | DIA shows the lowest simulated total inference time on all four plotted model panels for the reported task-count sweep. Preserve the matched qualitative comparison. The abstract's range does not identify the exact model, task-count and comparator denominator needed for a verified numerical comparison. [pp. 5–6, §IV.B and Fig. 3, OBSERVED] |
| R0044 | The simulation uses AlexNet by default, and also compares TinyYOLOv2, NiN and VGG16. Feature-extraction subregions are offloaded to UAVs. The setup does not name an image dataset. [PDF p. 7, IV.B Numerical Results, inference_model_task_and_dataset:1, OBSERVED] | Input/feature maps partitioned row-wise along height using Arbitrary Input Range (AIR) backtracking across conv/pool layers into N_m independent subtasks offloaded to UAVs. [PDF p. 3, II.C DNN Partitioning and Offloading, partition_and_assignment:1, OBSERVED] | LaCPOO combines subgradient projection and CPOO; transmission powers are updated using KKT conditions. [PDF p. 6, III-C, joint optimization] | The simulation distributes mobile devices across a square area and employs four clockwise-moving UAV edge servers at a fixed altitude with the base station at the centre. [PDF p. 6, IV-A, simulation setup, evaluation_platform_simulator_hardware_and_traces:1, OBSERVED] | For failed return data under unreliable connections, the mobile device sends the whole task to the base station for reprocessing using maximum device transmission power. [PDF p. 3, II-C.2, Offload to BS, mobility_channel_intermittency_failure_and_recovery:1, OBSERVED] | LaCPOO achieved the lowest average delay for most tested DNNs and reduced transmission power relative to CPOO in the model comparison. It had the lowest average delay in the plotted bandwidth sweep and lower average transmission power than the comparators in the reported offloading-reliability sweep. [PDF p. 7, IV.B Numerical Results, OBSERVED] |
| R0045 | Pretrained AlexNet, VGG16, and VGG13 models (VGG13 profiled in Fig. 1); dataset not named. [PDF p. 9, IV.A Simulation Settings, inference_model_task_and_dataset:1, OBSERVED] | An integer partition variable sets local and UAV segments and allows either full offloading or all-local execution. [PDF p. 4, II-C, DNN Partitioning Model, partition_and_assignment:1, OBSERVED] | A SAC policy with prioritized experience replay makes high-level decisions; a separate convex module solves UAV computing-resource allocation each slot. [PDF p. 6, III, proposed approach] | Python 3.7 and PyTorch 1.11.0 simulation with CVX solver; tested across 3 random seeds (2023, 2024, 2025). [PDF p. 9, IV.A Simulation Settings, evaluation_platform_simulator_hardware_and_traces:1, OBSERVED] | The method adjusts UAV trajectories through horizontal movement and altitude control. Task migration is triggered by remaining-energy or computational-load thresholds. [PDF p. 11, IV-B.3 and IV-C, trajectory and migration trigger, mobility_channel_intermittency_failure_and_recovery:1, OBSERVED] | SAC+CVX is reported to converge faster and attain higher reward in the Fig. 4(a) comparison. It attains the lowest plotted average weighted energy in the user-count, UAV-count and resource-cap sweeps. Fig. 6 separately compares the four partitioning methods and shows that the proposed splitting strategy reduces weighted energy for the plotted algorithms. [PDF p. 10, IV.B.2 Performance Comparison, OBSERVED] |
| R0048 | Real-time video analytics (vehicle/person attribute recognition) using background subtractor ROI extraction (every 10 frames) + YOLOv3-tiny classifiers arranged as a branching DAG. [PDF p. 9, VII.A.1 Video Analytics Pipeline, inference_model_task_and_dataset:1, OBSERVED] | Classifier-level DAG partitioning (enumerated partition points C) with offloading U_v,i^v' to neighboring UAVs. [PDF p. 7, V.B Algorithm, partition_and_assignment:1, OBSERVED] | Centralized JDTSO uses genetic-algorithm positioning and dynamic programming with DAG partitioning for scheduling. Distributed MAPDP combines MAPPO and DAG partitioning. [PDF p. 2, I, contributions for JDTSO and MAPDP] | Implemented in Python 3.8.19, PyTorch 2.3.0, OpenCV 3.2.0, CVXPY on Intel Core i7-13700KF CPU + 2x RTX 4090 24 GB GPUs using measured RPi 3B++NCS1/NCS2 latency/power. [PDF p. 9, VII. NUMERICAL RESULTS, evaluation_platform_simulator_hardware_and_traces:1, OBSERVED] | Table II assumes 200 m hovering altitude, 10 m minimum separation and 5 dB additional LoS attenuation. The conclusion defers trajectory planning, turning/climb constraints and interference. The simulation does not report node failure/recovery runs. [PDF p. 12, VIII. CONCLUSION, mobility_channel_intermittency_failure_and_recovery:1, OBSERVED] | The paper reports JDTSO performs well for deployments through 20 UAVs and does not find a suitable solution within a realistic calculation time at larger evaluated sizes. MAPDP performs well on latency, energy and throughput at larger sizes in the illustrated comparisons. For the separate 60-UAV efficiency sweep, Table III reports 0.511–0.515 s, 596.1–778.7 J and 116.6–117.4 IPS across efficiencies 0.6, 0.7 and 0.8. [PDF p. 12, Table III & VII.B, OBSERVED] |
| R0054 | Three-tier DNN inference split across UAV, MEC, and cloud with feature bitwidth b_m^feat in {4, 8, 12, 16} and offline accuracy profile F_prof. [PDF p. 3, Section II-B, p. 3, inference_model_task_and_dataset:1, OBSERVED] &#124; Specific DNN architecture name and empirical dataset name are not reported. [PDF p. 4, Section IV, p. 4, inference_model_task_and_dataset:2, NOT_REPORTED] | Three-tier DNN partitioning across UAV, MEC, and cloud at split points (l1, l2) with feature bitwidth b_m^feat in {4, 8, 12, 16}. [PDF p. 3, Section II-B Three-tier DNN inference, Eq. (13) and (17e), partition_and_assignment:1, OBSERVED] | Minimizes expected per-slot cost (semantic distortion, inference latency, system energy, queue, collision, overflow, RIS, sensing CRB-inspired penalty, rejection) subject to no-sideslip mobility, minimum separation d_min, passive STAR-RIS constraints, RF power/time budgets, CPU/backhaul capacities, SINR/accuracy/deadline bounds, and remaining energy. [PDF p. 3, Section II-B, Eq. (17), p. 3] | Simulated multi-UAV ISCC environment; 30 policies run as 15 processes/GPU on two RTX6000PRO GPUs in 2.703 h (2.686 +/- 0.017 h/seed). Simulator framework name is not stated. [PDF p. 5, Section IV, p. 5, evaluation_platform_simulator_hardware_and_traces:1, OBSERVED] | No UAV node/link failure or recovery model or evaluation is reported; only deterministic constraint-feasibility shielding and optional-service rejection are described. [PDF p. 5, Page 5, Section IV. NUMERICAL RESULTS (Mechanism and feasibility) and Section V. CONCLUSION, mobility_channel_intermittency_failure_and_recovery:1, NOT_REPORTED] | On 5-seed holdout evaluation, GAT-HSMAO achieves normalized cost 2.720 +/- 0.226, 85.2 +/- 3.6% active-queue admission, 98.8 +/- 0.4% completion-to-serviceable ratio, and 72.0 +/- 2.8% target admission. [PDF p. 4, Section IV Main results and Table I (Page 5), OBSERVED] |
| R0058 | Simulated ResNet-18 image classification tasks use random draws from CIFAR-10 test images, with task input, output and computation sizes specified in the simulator configuration. [p. 19, §6.1, OBSERVED] | The task-to-server decision is binary with at most one server per task. Local or deferred operation is described as a fallback. No split by model layer appears in the evaluated assignment variable. [pp. 5–6, §3.1; pp. 9–10, §4.1; p. 11, §4.2, OBSERVED] | The formulation considers latency and accuracy with connection and compute constraints. Buyers and sellers separately evaluate bids and service costs, and the auction objective maximizes aggregate utility subject to feasibility. [pp. 8–9, §3; pp. 11–12, §4.2; pp. 14–16, §§4.4–5] | Discrete-time simulator with modeled ground servers, moving UAVs and an image-classification workload. The paper reports no hardware or live-flight trial in §6. [pp. 19–22, §6.1–6.4, OBSERVED] | The design estimates remaining connection time and describes retry, buffering or simplified local operation. A system-level task-success test varies simulated UAV speed and does not isolate retry or fallback. [pp. 9–10, §4.1; pp. 21–22, §6.3 and Fig. 4, PARTIAL] | Reports latency, accuracy and task success under separate sweeps over server frequency, system scale and UAV speed. In the matched 1,500 MHz scenario, the text supplies direct latency and accuracy comparisons with MWBS. Keep results within those simulation conditions. [pp. 20–22, §§6.2–6.3 and Figs. 2–4, OBSERVED] |
| R0059 | Complex model VGG16 and lightweight model AlexNet evaluated with top-5 accuracy for target tracking/recognition across multiple concurrent CNN streams. [PDF p. 8, Section 5.1, p. 8, inference_model_task_and_dataset:1, OBSERVED] &#124; The flight trajectories cite Mid-Air. The simulation setup specifies top-5 accuracy but gives no named image dataset for this metric. [PDF p. 2, Section 1 and Section 3, pp. 2-3, inference_model_task_and_dataset:2, OBSERVED] | Each stream switches between onboard lightweight model inference and partitioned complex model inference across relay UAVs. [PDF p. 3, Section 3 System model, partition_and_assignment:1, OBSERVED] | Minimizes total latency across tasks under UAV memory and stream accuracy constraints via a two-step solver: Algorithm 1 (horizon switching) and Algorithm 2 (MADDPG partitioning). [PDF p. 6, Section 4 Algorithm design] | Trace-driven simulation using Mid-Air UAV trajectory traces and embedded hardware specs (Table 1); specific simulator software name is NOT_REPORTED. [PDF p. 8, Section 5.1, p. 8, evaluation_platform_simulator_hardware_and_traces:1, OBSERVED] | UAV swarm follows a predetermined flight trajectory with minor-scale mobility and stable relative positions. [PDF p. 3, Section 3 System model, mobility_channel_intermittency_failure_and_recovery:1, OBSERVED] | The authors estimate about 28 bytes per step for Task UAV 1 coordination, approximately 0.68% of the 4096-byte output of the smallest VGG16 layer. [PDF p. 7, Algorithm 3 discussion, Task UAV 1 example, OBSERVED] &#124; AMSM reports average latency improvements of 16.5%, 19.9%, 53.8% and 58.5% relative to MCIA, DistInference, average-partition and random-partition respectively. [PDF p. 10, Model partitioning, Fig. 5 discussion, OBSERVED] &#124; AMSM reports lower mean latency in the model-switching comparison by 38.3% vs Big-only, 28.9% vs Random-selection and 8.3% vs GA. [PDF p. 8, Model switching, Fig. 3, Algorithm 1 comparison, OBSERVED] |
| R0062 | Faster R-CNN object detection on a video stream (full DNN stored in advance on each UAV); specific video dataset name is NOT_REPORTED. [PDF p. 5, Experiment Setup, p. 5, inference_model_task_and_dataset:1, OBSERVED] | The architecture allocates portions of a pre-stored DNN to selected UAVs. It replans the unfinished portion when a selected UAV becomes unavailable. [PDF p. 4, Architecture Overview, p. 4, partition_and_assignment:1, OBSERVED] | Uses a heuristic Observation-Orientation-Decision-Action (OODA) loop to sense swarm resources/topology, estimate latency, and adaptively update task partitioning. [PDF p. 4, Section ARCHITECTURE OVERVIEW] | 4-UAV hardware prototype testbed with one NVIDIA Jetson Nano on UAV#1, one NVIDIA Jetson TX2, and two Jetson Nanos on UAV#2-UAV#4 with airborne communication modules. [PDF p. 5, Section EXPERIMENT SETUP, evaluation_platform_simulator_hardware_and_traces:1, OBSERVED] | Handles UAV unavailability by updating the partition strategy for remaining unfinished parts across available UAVs and recovers speed when the failed node reconnects. [PDF p. 6, Section EFFECT OF UAV UNAVAILABILITY, mobility_channel_intermittency_failure_and_recovery:1, OBSERVED] | The prototype continued collaborative inference at approximately 2 FPS after one UAV became unavailable. [PDF p. 6, Effect of UAV Unavailability, stage 2 paragraph, OBSERVED] &#124; In Stage 3, after the unavailable UAV's communication program was recovered, collaborative inference speed reverted to the previous Stage 1 level. [PDF p. 6, EFFECT OF UAV UNAVAILABILITY, OBSERVED] |
| R0063 | The strategic inference experiment uses a workstation-based DeepSeek-R1-Distill-Llama-70B verifier (AWQ 4-bit) and Jetson-based DeepSeek-R1-Distill-Qwen-7B draft model (INT4). The tactical controller uses a 3×256 actor and two-layer, four-head GAT critic. The modeled strategic and controller frequencies are 5 Hz and 50 Hz. [PDF p. 11, Section 5.1.1 and Table 3, pp. 11, 13, inference_model_task_and_dataset:1, OBSERVED] | Decouples a 5 Hz strategic reasoning layer (70B target model at base station and 7B distilled draft model on edge via speculative decoding) from a 50 Hz execution layer via a Zero-Order Hold buffer. [PDF p. 5, Section 4.1 Cognitive synergetic hierarchical architecture, partition_and_assignment:1, OBSERVED] | Formulates the multi-agent problem as a POMG and solves execution via Role-Decoupled MAPPO with GAT centralized critic, KL-divergence role regularization, and sequential intention propagation. [PDF p. 8, Section 4.6 Tactical execution layer] | The simulation uses JSBSim nonlinear six-DOF dynamics and the reported Python C-API wrapper, PyTorch 2.1/CUDA 12.1 and Ubuntu 22.04. The hardware described in §5.1.1 includes two RTX 3090 GPUs and a Jetson AGX Orin. [PDF p. 11, Section 5.1.1 and Table 3, pp. 11, 13, evaluation_platform_simulator_hardware_and_traces:1, OBSERVED] | Evaluated under high delay/jitter (200 +/- 50 ms), Markov flapping links (2 s outage / 5 s in), AWGN (BER 10^-3), and up to 30% packet loss; includes ZOH buffer and Cognitive Fallback to Autonomous-Edge 7B/MAPPO mode on cloud disconnect. [PDF p. 16, Section 5.3.3 and Table 9, pp. 16-17, mobility_channel_intermittency_failure_and_recovery:1, OBSERVED] | Table 4 reports mean win rates of 0.880 ± 0.02 in 2v2 and 0.790 ± 0.04 in 6v6 (SD), and Table 6 shows 0.74 for 8v8. Table 7 reports 520 ms sequence latency (2.78× relative to 1,450 ms for the 70B base model) and 91.1% success as defined in §5.3.1. Table 8 gives 45.2 to 11.4 KB/s in the 6v6 scenario (74.8% reported compression and 99.5% parsing success). [PDF p. 13, Tables 4, 6, 7, 8, pp. 13-16, OBSERVED] |
| R0064 | The analytic workload models temporally correlated multi-frame recognition, with an accuracy function of sampled frame count and a compressed-model penalty. The setup uses 1080 × 1080 frames and allowed frame counts from 5 to 20 with gaps above 13. It reports no real-video experiment. [pp. 5–6, §§3.3–3.4; p. 8, §5.1; p. 12, §6, OBSERVED] | Each UAV executes the whole sampled task locally or sends it to one ground edge server. The formulation preserves temporal correlation across sampled frames. [p. 5, §3.3 and Eq. (19); p. 12, §6, OBSERVED] | MAPPO-HA trains a cooperative policy for 3D motion, frame sampling and binary offloading to minimize delay subject to sensing, accuracy and energy constraints. Its actor separates continuous and discrete action dimensions. [pp. 6–8, §§3.5, 4.1–4.2] | The analytical workload and channel run as simulations on an Ubuntu server. Baseline runs use a scenario with three UAVs, two fixed servers and fifty points of interest. Separate tests vary swarm size. [pp. 8–9, §5.1; p. 11, §5.2.5, OBSERVED] | The model varies 3D trajectories and uses a minimum UAV separation. The discussion explicitly omits congestion-related loss and changing locations of mobile points of interest. The evaluated framework does not verify service recovery after node dropout. [p. 4, §3.1.1; pp. 9–11, Table 2 and §5.2; p. 12, §6, PARTIAL] | The study compares modeled inference delay and accuracy and reports reward, sensing counts and fairness in particular experiments. The proposed approach shows lower simulated delay in the compared bandwidth sweep. This result uses the modeled accuracy function. [pp. 9–11, §§5.2.1–5.2.7, OBSERVED] |
| R0068 | Evaluates image classification using two CNN architectures: 5-layer LeNet and 8-layer AlexNet on 32x32x3 RGB images. [PDF p. 10, Section VI-A SIMULATIONS SETUP, inference_model_task_and_dataset:1, OBSERVED] | Each UAV stores a replica of the trained CNN and executes assigned consecutive layers, forwarding intermediate outputs to the next UAV. [PDF p. 4, Section III-A UAV SWARM ARCHITECTURE AND OPERATION, partition_and_assignment:1, OBSERVED] | Jointly minimizes end-to-end latency and transmit power via iterative LDTP (Lagrange multipliers + CVX/Gurobi) and an online A3C-based multi-agent meta-RL solver. [PDF p. 8, Section V-B DEEP REINFORCEMENT LEARNING-BASED META-RL SOLUTION] | Custom simulation in Python 3.7.16 with TensorFlow 1.13.1 on Windows (Intel Core i7 / Xeon CPU 2.2 GHz, 4 cores, 16 GB RAM). [PDF p. 10, Section VI, p. 10, evaluation_platform_simulator_hardware_and_traces:1, OBSERVED] | Models dynamic UAV joining/leaving during learning (Fig. 7) and delegates tasks to another UAV while energy-depleted UAVs return to the central station. [PDF p. 6, Section IV Problem Formulation (Constraint C9), mobility_channel_intermittency_failure_and_recovery:1, OBSERVED] | The authors report that MARL-meta outperforms MARL-AC, MARL-DQN and MARL-SAC in convergence toward the maximum expected reward in the LeNet and AlexNet comparisons. Accuracy here refers to the percentage of cases satisfying the optimization constraints. [PDF p. 10, VI-B.1, Fig. 4(a)-(b), OBSERVED] &#124; Across varying channel bandwidths, MARL-meta closely matches the theoretical sub-optimal LDTP benchmark in latency and transmit power while MARL-AC, MARL-DQN, and MARL-SAC exhibit higher latency and power usage. [PDF p. 11, VI-B.2, Fig. 5(a)-(b), OBSERVED] &#124; MARL-meta achieves superior convergence and higher sustained volume of reliably shared data among UAVs compared to MARL-AC, MARL-DQN, and MARL-SAC. [PDF p. 11, VI-B.3, Fig. 6(a), OBSERVED] &#124; Across Raspberry Pi 3B+ memory capacities (256 MB, 512 MB, 560 MB), MARL-meta delivers average total latency closest to LDTP and outperforms MARL-AC, MARL-DQN, and MARL-SAC. [PDF p. 12, VI-B.4, Fig. 6(b), OBSERVED] &#124; Under dynamic UAV count changes (5 to 8 to 6 UAVs), MARL-meta adapts more efficiently with higher rewards and lower latency than MARL-AC, MARL-DQN, and MARL-SAC. [PDF p. 12, VI-B.5, Fig. 7(a)-(b), OBSERVED] &#124; Under dynamic UAV memory changes (560 MB to 256 MB to 512 MB with 5 UAVs), MARL-meta adapts faster and achieves lower latency than traditional DRL approaches. [PDF p. 12, VI-B.5, Fig. 7(c), OBSERVED] &#124; As the number of UAVs increases (5, 7, 9 UAVs), MARL-meta stays closer to LDTP and outperforms MARL-AC, MARL-DQN, and MARL-SAC in average total latency and minimum transmit power. [PDF p. 13, VI-B.6, Fig. 8(a)-(b), OBSERVED] &#124; As the covered area size increases (36, 49, 64 cells), MARL-meta stays closer to LDTP and outperforms MARL-AC, MARL-DQN, and MARL-SAC in average total latency and minimum transmit power. [PDF p. 13, VI-B.7, Fig. 9(a)-(b), OBSERVED] |
| R0071 | ResNet-18 for image recognition partitioned into P_i=5 blocks (Table I gives local/server cycles and intermediate bits); specific image dataset is NOT_REPORTED. [PDF p. 5, Section IV and Table I, p. 5, inference_model_task_and_dataset:1, OBSERVED] | Single split point c_i(T_n) in {0..P_i} partitions the DNN into a local front part on RUAV_i and an offloaded tail part on SUAV_{o_i(T_n)}. [PDF p. 2, Section II-A Task Reception and DNN Partition Inference Model, partition_and_assignment:1, OBSERVED] | Formulates joint bandwidth, partition, offloading, CPU frequency, and transmit power optimization as a P-MDP and solves it with an LSTM-enhanced CTDE MARL algorithm (LE-MHAPPO). [PDF p. 1, Section I Introduction] | Custom simulation over N=3000 test time slots averaged across 5 randomly generated flight/task-arrival trajectories (10 seeds for convergence); simulator software is NOT_REPORTED. [PDF p. 5, Section IV, p. 5, evaluation_platform_simulator_hardware_and_traces:1, OBSERVED] | The motion model has velocity and acceleration constraints and repulsive collision avoidance. The long-timescale energy model represents separate local-computation and offloading pauses when the relevant energy counter reaches zero. [PDF p. 2, Section II-B Energy Harvesting Model, mobility_channel_intermittency_failure_and_recovery:1, OBSERVED] | LE-MHAPPO reduces the weighted sum of task delay and system energy consumption by at least 13.8% compared to MHAPPO across V and Delta T settings. [PDF p. 6, Section IV SIMULATION RESULTS AND DISCUSSION, OBSERVED] |
| R0073 | Evaluates three CNNs: 8-layer AlexNet and 16-layer VGG16 (trained on ILSVRC 2014) and 20-layer YOLO (trained on PASCAL VOC 2007). [PDF p. 9, Section 5.1 Simulation Settings and Table 1, inference_model_task_and_dataset:1, OBSERVED] | Each UAV holds a copy of the trained CNN and executes layers dynamically assigned by DRL-RLD based on memory, compute, position, and operability. [PDF p. 4, Section 2 System Model, partition_and_assignment:1, OBSERVED] | Formulates end-to-end latency minimization as an ILP with binary layer-assignment, cell-occupancy, and operability variables, solved offline/online via PPO. [PDF p. 5, Section 3 Problem Formulation] | Evaluation uses simulation; Fig. 3 plots training reward through episode 1000. The inspected methods and experimental setup do not identify simulation software or host hardware. [PDF p. 9, Section 5.1, p. 9, evaluation_platform_simulator_hardware_and_traces:1, OBSERVED] | Tracks an inoperable state parameter per UAV (0 to 2 inoperable UAVs per episode) and dynamically reallocates layers across remaining operational UAVs. [PDF p. 4, Section 2 System Model, mobility_channel_intermittency_failure_and_recovery:1, OBSERVED] | DRL-RLD achieves lower end-to-end latency than Layer-Avg, Comp-Avg, and Heuristic across AlexNet, YOLO, and VGG16 (Figs. 4-5) and maintains lower latency with minimal increase when 1 or 2 UAVs become inoperable (Fig. 6). Exact numeric values are plotted only (not tabulated in text). [PDF p. 11, Section 5.2, Figs. 4-6, pp. 11-12, OBSERVED] |
| R0074 | Llama-2 (7B, 13B, 70B in FP16) with causal KV cache processing simulated textual multi-modal UAV sensor logs (16, 32, 64, 128 tokens) for swarm coordination. [PDF p. 15, Section 4.1 and Table 1, pp. 15-16, inference_model_task_and_dataset:1, OBSERVED] | Combines state-compressed DP layer-to-device partitioning (Algorithm 1) with Min-Max DP adaptive non-uniform sequence chunking (Algorithm 2) and first-token predictive decoding. [PDF p. 6, Section 3 Proposed Solution: The Orion Framework, partition_and_assignment:1, OBSERVED] | State-compressed DP (O(N^2 * 3^&#124;D&#124;)) minimizes maximum pipeline stage latency under per-device memory constraints C_s; Min-Max DP minimizes prefill + flush latency over sequence chunk sizes. [PDF p. 8, Section 3.1.2 and 3.2.2, pp. 8-11] | Custom simulation framework implemented in Python 3.13.5 modeling hardware profiles, network bandwidth/jitter, and LLM prefill/decode execution. [PDF p. 14, Section 4.1, p. 14, evaluation_platform_simulator_hardware_and_traces:1, OBSERVED] | Evaluates robustness under +/-20% inter-UAV bandwidth fluctuation and Monte Carlo multiplicative Gaussian computation (10%/30%) and communication (20%/30%) noise. [PDF p. 21, Section 4.8 Robustness Analysis Under Environmental Uncertainty, mobility_channel_intermittency_failure_and_recovery:1, OBSERVED] | At the Llama-2 70B scale (64-token input, 1000 Mb/s inter-UAV, 200 Mb/s air-to-ground), Edge-Solo and cloud-edge baselines (Cloud-Edge-Even, Cloud-Edge-Opt) failed with out-of-memory (OOM) errors. [PDF p. 16, Section 4.2, Fig. 4, OBSERVED] &#124; At the 70B scale, Orion, Jupiter, and EdgeShard were the successful distributed solutions, with Orion outperforming Jupiter and EdgeShard. [PDF p. 17, 4.2. Latency on Llama-2 Models of Varying Scales, OBSERVED] |
| R0075 | CIFAR-10 and CIFAR-100 image classification with Wide Residual Network teachers and lighter multi-exit students. The experiment uses classification benchmarks in place of aerial imagery. [pp. 8–9, §IV.A and Table I; p. 13, §IV.E, OBSERVED] | The offline alignment method assigns ranked teacher feature channels to student branches using device-capacity allocation and deterministic overlap. The master can select different exit depths for different assistants. [pp. 4–5, §III.C; pp. 6–8, §III.D and Algorithm 1, OBSERVED] | The sequential LinUCB exit router uses confidence and modeled computation, communication and synchronization costs, learns on the validation split and is frozen during testing. [pp. 6–8, §III.D and Algorithm 1; pp. 9–10, Tables II–III] | Hardware profiles feed a simulation with saved channel traces and separate validation/test roles. It is a profiled simulation of routing, with no full distributed on-device deployment reported. [pp. 8–10, §IV.A–B and Tables I–III; p. 13, §IV.E, OBSERVED] | Time-varying link rates, bandwidth sweeps and assistant waiting are represented. The reported setup does not establish live mobility, a node-failure test or restart performance. [pp. 8–9, §IV.A; p. 11, §IV.C; p. 13, §IV.E, PARTIAL] | Under Table III conditions CIDER reduces routing-controlled computation and communication latency relative to Full Final Exit and reports lower accuracy than that comparator. The trade-off varies by comparator and dataset. The measured boundary excludes multiple sensing-to-output stages and overheads. [p. 10, Table III and §IV.B; p. 13, §IV.E, OBSERVED] |
| R0077 | The simulator processes a modeled layered inference graph with two intermediate exits. The evaluation identifies an application example, with no named input dataset or specified neural-network implementation. [pp. 4 and 8, §3 and Table 2, PARTIAL] | A node can forward raw inputs or already computed intermediate state to a neighbor, choosing a layer exit depth with respect to load. The method bounds redundant reconsideration. [pp. 2 and 5–8, Fig. 2 and §4, OBSERVED] | The algorithm combines a diffused compute-capacity indicator, a threshold on offloading, and a congestion-aware early exit. Sensitivity to the threshold is evaluated separately. [pp. 5–8, §4 and Fig. 3] | The evaluation is software simulation with stochastic arrivals, mobility and heterogeneous nodes. It describes repeated independent runs, with no physical UAV test in the evaluation. [p. 8, §5 and Table 2, OBSERVED] | Circular UAV trajectories and mostly line-of-sight connections drive modeled neighbor changes. Constraint and queue behavior mitigates redistribution loops. Physical node failure and recovery are not evaluated in the inspected simulation. [pp. 6 and 8, §§4 and 5, PARTIAL] | The evaluation reports latency, outstanding work, transfer time, energy per task and fairness under scenario sweeps. Interpret early-exit results in the context of the model’s assumed exit accuracies. [pp. 8–12, §5, Table 2, performance figures and §6, OBSERVED] |
| R0080 | CIFAR-10 test images are augmented to synthesize non-identical data across UAVs. ResNet-18/34 act as edge backbones and ResNet-101/152 act as cloud backbones. [p. 5, §IV.A, OBSERVED] | Cloud processing of uploaded features estimates confidence, then a per-UAV threshold selects cases requiring an additional quantized raw upload. [pp. 2–3, §II.A and Fig. 1, OBSERVED] | The study uses per-UAV thresholds and raw-data quantization for accuracy maximization within a shared bandwidth limit, with alternating optimization. [pp. 2–5, §§II.B–III and Algorithm 1] | The edge–cloud experiment is simulated using synthesized data distributions. The cloud processing hardware is identified; there is no demonstrated flight test in this experiment. [p. 5, §IV.A, OBSERVED] | No UAV trajectory, outage or recovery evaluation is reported in the configuration or results. Spectral efficiency differences do not establish mobility validation. [pp. 2 and 5–6, §§II.A and IV, NOT_REPORTED] | The proposed policy reports higher top-1 accuracy across Table I model pairs and lower simulated end-to-end latency than Raw-Only. Its point-estimate latency is higher than GSUP and Feat-Only. [pp. 5–6, Table I and §IV.B, OBSERVED] |
| R0082 | LeNet and AlexNet (§IV, arXiv physical p. 5) | Per-layer binary assignment (§III.C, arXiv physical pp. 4–5) | Mathematical optimization for power, position and assignment (§III, arXiv physical pp. 3–5) | Simulation (§IV, arXiv physical pp. 5–6) | LoS channel and grid-linked positions (§II.B, §III.B, arXiv physical pp. 3–4) | Latency and minimum radio transmit power figures without exact retained values (§IV, arXiv physical pp. 5–6, Figs. 2–5). |
| R0083 | The simulated search-and-rescue scenario includes concurrent AlexNet and VGG19 requests for object/person detection. The evaluation uses modeled inference profiles; the data availability statement says no data was used. [PDF p. 6, Section 4.1 and Data availability, pp. 6, 9, inference_model_task_and_dataset:1, OBSERVED] | Virtualizes worker UAV compute and deploys DNN partitions as containers managed by a per-UAV Container Manager using a heuristic placement algorithm. [PDF p. 3, Section 3.1.2 Deployment process, partition_and_assignment:1, OBSERVED] | A MILP jointly accounts for normalized end-to-end delay and per-device energy consumption relative to available energy, under compute, memory, bandwidth, battery and placement constraints. Algorithm 1 greedily sorts candidate assignments. Reported complexity is O(&#124;R&#124;&#124;N&#124;²) when the maximum number of partitions is fixed. Simulation weights are 0.9 and 0.1. [PDF p. 6, Section 3.5 and 3.6, pp. 5-6] | Python implementation of Algorithm 1 and network/energy simulation; specific simulator package or host hardware is NOT_REPORTED. [PDF p. 6, Section 3.6, p. 6, evaluation_platform_simulator_hardware_and_traces:1, OBSERVED] | Reference Point Group (RPG) 2-D mobility at fixed altitude z with 802.11s contention packet drop rate (PDR) and heterogeneous battery levels (halving battery on half of UAVs); node failure/recovery is NOT_REPORTED. [PDF p. 4, Section 3.3 and 4.2, pp. 4, 7, mobility_channel_intermittency_failure_and_recovery:1, OBSERVED] | In the 100 m² scenario, the authors report end-to-end latency advantages of up to 88% versus NN and HRE and 77% versus LO. Compared with NN, the authors report up to 90% less energy per device for homogeneous full-capacity batteries and up to 91% less when half the devices had half capacity. In the longevity simulation, the proposed method lasted 19 consecutive runs with 10 simultaneous requests per run on 10 UAVs. [PDF p. 7, Section 4.2 Simulation results, OBSERVED] |
| R0089 | Branchy ResNet image classification model (32 total layers) trained and tested on CIFAR-10 (50,000 train, 10,000 test 32x32 RGB images). [PDF p. 5, Section 3.3 Model training, inference_model_task_and_dataset:1, OBSERVED] | Deploys a 10-layer head network with bottleneck early-exit on drones and full 32-layer model on aerial servers, supporting local exit, split upload, or direct offload. [PDF p. 5, Section 3.3 Model training, partition_and_assignment:1, OBSERVED] | Proposes two heuristic priority-queue upload policies (PLUTU and PLPTU) and an inverse-queue-length edge server load-balancing policy. [PDF p. 7, Section 4.1 Local processing policy] | DNN built and trained in PyTorch; simulation averaged over 5,000 cycles per experiment; host hardware is NOT_REPORTED. [PDF p. 8, Section 5, p. 8, evaluation_platform_simulator_hardware_and_traces:1, OBSERVED] | UAV mobility, dynamic topology changes, and node/link failure recovery are not modeled in the simulation (explicitly noted as future work in Section 6). [PDF p. 11, Section 6, p. 11, mobility_channel_intermittency_failure_and_recovery:1, NOT_REPORTED] | PLPTU has the highest plotted system accuracy under limited wireless resources and in the shown task-generation sweep. The plotted system accuracy decreases for PLPTU and PLUTU as local compute declines, and their results converge at the lower tested capacity settings. No exact plot values are extracted here. [PDF p. 9, Section 5.1-5.3, Figs. 4-6, pp. 9-10, OBSERVED] |
| R0090 | The paper describes crop-pest detection, vegetation and soil monitoring, and yield prediction. It reports lightweight CNN edge benchmarking, but does not identify specific input datasets for those benchmarks. [pp. 4–5, §§IV and V.J, PARTIAL] | Onboard inference tasks are assigned or reassigned across drones. The cited design is task-level allocation with local inference; no layer-level split is described in the relevant sections. [pp. 2–3, §§II.B and III.B, OBSERVED] | Coverage coordination and energy-aware task allocation support the design, alongside a redundancy and consensus policy. A reproducible mathematical allocation objective is not given in the inspected architecture sections. [pp. 2–3, §§II–III] | The authors describe simulation with NS-3, ROS, Gazebo and MATLAB UAV Toolbox and a separate author-reported DJI/Raspberry Pi/Coral field prototype. [p. 4, §V.E, OBSERVED] | The design describes self-healing connectivity and redundant reassignment. Dropout and packet-loss results are reported, with no explicit link assigning the individual dropout comparison to the hardware field prototype. [pp. 3 and 5–6, §§II.D, III.B, V.F and V.K, PARTIAL] | Figure 5 labels 91% task completion at 20 UAVs. Prose throughput above 90% and figure-specific evaluation modality remain unresolved. [p. 5, Fig. 5, Performance Parameters and §V.H] |
| R0092 | The workload uses image minibatches and profiled model configurations, including four networks in Table V and an additional transfer-analysis model. Named source image data are not reported in the setup. [pp. 5, 10, 13 and 14–15, §III.D, §V.A and Table V, PARTIAL] | Each task can pair its source with a selected neighbor and split a DNN at a candidate layer. The mini-batch pipeline overlaps communication and processing, with a local option. [pp. 5–8, §§III.D–E and IV, OBSERVED] | The model uses a Pareto shortlist and DQN to jointly select the partner and partition under variable neighborhood availability and deadline/energy trade-offs. [pp. 6–9, §§III.G and IV] | A custom Gymnasium simulator and a PyTorch/Stable-Baselines3 learner evaluate a set of common-seed episodes. Named hardware characteristics inform simulated compute profiles. [pp. 10–11, §V.A–C and Table IV, OBSERVED] | The simulator models changing neighbors and link interruptions. The design includes assignment or local fallback handling. This is software evaluation rather than field-validated recovery. [pp. 3–4 and 11–12, §III.A, §III.C and §V.E–G, OBSERVED] | Under VGG-16 and VGG-19, the proposed method reports higher deadline satisfaction than the strongest same-substrate comparator. Local remains competitive on lighter workloads. Latency in Table V is end-to-end P50. [pp. 11–13, §V.D, §V.G and Table V, OBSERVED] |
| R0095 | Models DNNs as 10-macro-block sequences and evaluates generalization across ResNet50, MobileNetV3, and BERT; focuses on latency rather than accuracy. [PDF p. 8, Section 5.1 Experimental environment and parameter settings, inference_model_task_and_dataset:1, OBSERVED] | Selects N-1 ordered split points across L macro-blocks for pipeline parallelism, paired with a priority-aware cache replacement policy (weighting access frequency and loading latency) for 200 MB per-UAV caches. [PDF p. 4, Section 3.3 and 3.4, pp. 4-5, partition_and_assignment:1, OBSERVED] | Jointly optimizes discrete macro-block split points and continuous UAV displacement via PPO-DMCP, coupled with a frequency- and loading-latency-aware cache replacement policy. [PDF p. 6, Section 4.1 Problem decomposition] | Simulated on a Windows 11 (64-bit) server with 12th Gen Intel Core i5-12600KF, 32 GB RAM, and NVIDIA GeForce RTX 4060 GPU; 20,000 PPO episodes (20 steps/episode). [PDF p. 8, Section 5.1, p. 8, evaluation_platform_simulator_hardware_and_traces:1, OBSERVED] | The model controls planar displacement with a 5 m minimum separation. A backup controller is described as a possible failover for the core UAV. The reported experiments do not include a failover evaluation. [PDF p. 8, Section 3.1 and 4.5, pp. 4, 8, mobility_channel_intermittency_failure_and_recovery:1, OBSERVED] | At a maximum task completion time of 1.5 s, PPO-DMCP reached 100% completion and the lowest cumulative inference latency in the compared partitioning schemes. Figure 9(c) separately reports an average single-decision time of 31.9287 ms. [PDF p. 10, Section 5.4.2 and Fig. 9(b)-(c), OBSERVED] |
| R0106 | The evaluation uses a layered neural network and software workload profiles. No underlying input dataset is identified in the inspected setup. [p. 10, §V and Table II, PARTIAL] | The architecture allocates sequential portions of a split neural workload across participating UAVs. [p. 4, §III.A and Fig. 2, OBSERVED] | The study evaluates a learning-based coordination method with centralized training and decentralized execution. [pp. 7–9, §IV] | The authors report Python/PyTorch numerical simulation with a GPU for the study configuration. The evaluation is not a live or hardware testbed study. [p. 10, §V and Table II, OBSERVED] | The software evaluation varies node participation and inspects the ability to continue inference after node losses. Hardware recovery is not demonstrated. [pp. 10–13, §V, OBSERVED] | The simulation reports task completion and inference-quality measures under alternative conditions. The findings are limited to the described software experiments. [pp. 11–13, §§V.B–D, OBSERVED] |
| R0107 | The study tests COCO-based visual question answering, identifies multiple edge expert backbones, and uses a task-specific semantic representation and codec. [pp. 6–7 and 9–10, §IV and §VI.A, OBSERVED] | Inference uses distributed per-UAV representation extraction and task-guided collaborative fusion, with selectable semantic symbol granularity. [pp. 4 and 6–7, §III.B and §IV, OBSERVED] | A two-stage learner jointly adjusts the UAV contribution weights and representation granularity toward task quality under a communication constraint. [pp. 7–9, §V] | Simulation on an RTX workstation evaluates collaborative VQA under modeled communication settings. Table II characterizes candidate experts relative to onboard resources. [pp. 9–10, §VI.A and Table II, OBSERVED] | The channel varies in the simulation. No explicit UAV trajectory, loss-based reassignment or recovery evaluation is reported in the inspected methods and results. [pp. 5 and 9–12, §III.C and §VI, NOT_REPORTED] | The study reports learning, task quality, granularity control and per-task accuracy. Comparisons against a single expert and controller ablations answer different questions. [pp. 10–12, §§VI.B–F and Figs. 5–9, OBSERVED] |
| R0110 | The simulator supports two FP16 Llama-2 sizes. Main displayed results use the 70B workload. The setup does not identify an empirical task or prompt dataset. [p. 9, §V.A, PARTIAL] | The method deploys redundant feed-forward shards offline and activates worker replicas selectively online. Leader-side state and worker-side aggregation have different roles. [pp. 4 and 7–9, §III.A and §IV, OBSERVED] | The optimization uses an offline placement phase and an online solver coordinating selective execution and communication under resource and reliability constraints. [pp. 6–9, §§III.E and IV] | A discrete-event simulator tests fixed and stress conditions, with independent seeds and a shared timeout. The article explicitly leaves the physical prototype and on-device solver timing for future work. [pp. 9–10 and 14–15, §§IV.E, V.A and VI, OBSERVED] | Worker redundancy, leader re-election and checkpoint recovery are described. Stress tests vary simulated network and mobility conditions. The paper leaves real-hardware recovery latency unmeasured. [pp. 9 and 13–14, §IV.E, §V.F and §VI, PARTIAL] | The reported outcomes include completion, energy and latency. In the default 70B simulated comparison, latency is conditioned on success; reliability and latency therefore require separate interpretation. [pp. 9 and 11–13, §V.A, §V.C–D and Figs. 7 and 9, OBSERVED] |
| R0118 | CIFAR-100 image classification is the representative instantiation in §VI.B, with MobileNetV3-Small expert models and a ResNet-50 comparator. The label is restricted to this configuration. [physical p. 9, §VI.B] | Different UAV nodes host different expert components, and inference is assigned to suitable experts. An evaluation contrasts the expert assignment unit with layer-wise inference. [pp. 4, 6–8 and 12, §§III.C, V.B–D and Table V, OBSERVED] | The method combines control and expert assignment under latency and communication constraints. A learned decision component is compared with alternative decision rules. [pp. 5–9, §§IV–V] | The study uses a software evaluation with multiple seeds and episodes. Physical validation is deferred by the authors. [pp. 9–10 and 17, §VI.A–B and §VII, OBSERVED] | Software evaluations vary network and mobility conditions, including disrupted connectivity. Some alternative conditions are sensitivity tests under the trained design rather than airborne recovery tests. [pp. 9 and 13–17, §§VI and VII, OBSERVED] | Completion, latency and resource use are reported in simulation. Interpret results by comparison table and operating condition; the review does not extend them to real flight. [pp. 9–16, §VI and Tables III–XII, OBSERVED] |
| R0121 | Analytical model evaluated for a reference intermediate activation tensor of dimensions 256×80×80 (1,638,400 elements), typical for intermediate layers of YOLO-family object detectors with a 640×640 input image; no empirical dataset is used or evaluated (evaluation on specific DNN models and public datasets is explicitly deferred to future work in Section 7 and Conclusions). [PDF p. 6, Page 6 (printed p. 149), Section 6 (Numerical Results and Their Discussion); dataset absence confirmed on Page 8 (printed p. 151), Section 7, inference_model_task_and_dataset:1, OBSERVED] | p. 4 system model and Table 1 give local and aggregate ranges and signaling fields. [PDF p. 4, Section 3 System model and Table 1, partition_and_assignment:1, OBSERVED] |  [PDF p. 6, Section 5 An Analytical Model of Delay and Traffic Volume] | pp. 8–9 Table 4 and §7 explicitly classify evidence and defer simulation and channel emulation. [PDF p. 8, Section 7 Limitations of the research and Table 4, evaluation_platform_simulator_hardware_and_traces:1, OBSERVED] | Analytical model and preliminary specification. No simulation or empirical validation is reported. [physical pp. 7–8, Fig. 3 and Table 4] Probability-input attribution remains unresolved. | The retained numerical outcomes are analytical calculations. Probability values are treated as modeled, with no corroborating simulation or empirical validation. The attribution of the Fig. 3 probability input remains unresolved. [physical pp. 6–8, §6, Figs. 1–3, Tables 3–4] |
| R0125 | YOLO11m exported to ONNX evaluates urban surveillance video. The video content and resolution are described; the original video source is not identified in the inspected setup. [p. 3, §§III.B and III.D, PARTIAL] | The system divides input frames spatially with controlled overlap, performs worker-local inference and merges globally mapped detections. [p. 2, §§II.B–D, OBSERVED] | The implementation assigns worker threads and frame regions and evaluates adaptive thread reallocation and heterogeneous allocation. The system is evaluated as a parallel implementation on a workstation. [pp. 2–4, §§II, III.D and IV.D–E] | Inference measurements use workstation processes with varying computational allocations to emulate UAV workers. The platform and video workload are stated in §III.D. [p. 3, §III.D, OBSERVED] | The paper describes replacement of stateless workers and tests changing thread allocations on a workstation. It does not demonstrate interference, flight motion or real link-disconnection recovery. [pp. 3–5, §§III.C, IV.E and IV.G, PARTIAL] | Measured workstation outcomes include frame latency, throughput, detection quality and communication overhead; the evidence is specific to the emulated resource setup. [pp. 3–5, §§IV.B–G, OBSERVED] |
| R0137 | Evaluation uses urban traffic video and object-detection CNN configurations at multiple resolutions. Request patterns are derived separately from an external usage distribution. [p. 10, §VI.A and Tables II–IV, OBSERVED] | Per-task decisions select local or remote execution and model/input configurations. This is task-level allocation, with no consecutive-layer split. [pp. 5–7, §§III.C–D and IV, OBSERVED] | A multi-agent learner jointly addresses inference configuration and offloading and incorporates computation or transmission failures in the reliability model. [pp. 5–9, §§III.B, IV and V] | The authors describe actual inference profile measurements and physical multi-UAV policy deployment, as well as offline training and modeled evaluation conditions. Modality depends on the reported result. [pp. 10–11, §VI.A and Tables II–IV, OBSERVED] | Evaluation accounts for compute and link reliability using modeled disturbances. The source distinguishes profiling and physical policy deployment from a simulated link; it does not establish an airborne outage experiment. [pp. 5 and 10–12, §III.B and §VI, OBSERVED] | The paper reports analytics accuracy and reliability-related outcomes. Measured model profiles in Tables II–IV are distinct from modeled system-level comparisons. [pp. 10–12, Tables II–IV and §§VI.B–C, OBSERVED] |
| R0145 | Fine-tuned language models process generated multi-UAV decision tasks. The evaluation uses separate training and test samples. [pp. 14–16, §§6.1–6.2, OBSERVED] | Work is distributed between edge and cloud models at task level. Replay can revise prior inferences. [pp. 4–6 and 11–14, system model and §5, OBSERVED] | The study describes generated fine-tuning samples, model selection and a scene memory/replay component for simulated edge–cloud coordination and model evaluation. [pp. 6–14, §§4–6.1] | Experiments use a lab server and generated gridded simulation settings. Local and cloud labels are experimental roles. [pp. 14–15, §6.1, OBSERVED] | Motion and decisions are simulated. Replay addresses inference errors; no actual network outage recovery validation is identified. [pp. 11–19, §§5 and 6, PARTIAL] | The software results report task completion, processing time and system cost. Each comparison applies to its own workload and baseline group. [pp. 15–20, §§6.2–6.4 and §7, OBSERVED] |
| R0223 | The evaluation includes multi-agent planning and perception-plus-planning scenarios in Microsoft AirSim. [pp. 3–5, method and §4, OBSERVED] | A controller decomposes and updates shared tasks, using feedback from the agents. This is task-level sequencing and assignment rather than layer partition. [pp. 2–4, method and Fig. 3, OBSERVED] | The paper presents a multi-agent policy variant and task-graph rules. It compares the planning component separately from scenario demonstrations. [pp. 2–5, method and §4] | The authors identify workstation software experiments using Microsoft AirSim and comparisons implemented in MATLAB. Scene descriptions do not establish field flight. [pp. 4–5, §4 Experience and Fig. 4, OBSERVED] | Simulated scenes vary obstacles and coordination. The inspected results do not describe a measured airborne outage or recovery test. [pp. 4–5, §4 and Fig. 4, PARTIAL] | The evaluation reports path length, planning-step time and success, plus separate plan-response time, task completion time and success for coordination experiments. [pp. 4–5 and 7, §4 and Tables 1–2, OBSERVED] |
| R0292 | The tracker comparison uses a custom set of aerial marine footage, with changing views, partial occlusion and background noise. [pp. 3–4, dataset description and §5.1, OBSERVED] | Handoff exchanges tracking state at task level. Matching and onboard tracking are separate from neural-layer partition. [pp. 4–5, §4.1 and §5, OBSERVED] | The study describes tracker selection, feature matching, template padding and onboard implementation optimization. It tests configuration alternatives rather than an offloading optimizer. [pp. 3–6, method, §5 and Table 3] | The study compares trackers on recorded footage and reports hardware-in-the-loop operation including tracking, matching, coordination and navigation logic. [pp. 4–6, §5.1, Fig. 5 and §6, OBSERVED] | The design addresses planned handoff of monitoring. Validation tests tracking and feature matching, and explicitly identifies the onboard system test as hardware-in-the-loop. [pp. 4–6, §4.1, §5 and §6, OBSERVED] | Results cover tracking accuracy, matching coverage and persistence, and onboard rate, power and compute behavior. Footage and HIL results support different claims. [pp. 4–6, §5 and Tables 2–3, OBSERVED] |

Nguồn [technical_coding.psv](<../../../manuscript/sn_computer_science/technical_coding.psv>), [mechanisms.csv](<mechanisms.csv>), [s4_study_row_sources.csv](<../../../manuscript/sn_computer_science/s4_study_row_sources.csv>).
