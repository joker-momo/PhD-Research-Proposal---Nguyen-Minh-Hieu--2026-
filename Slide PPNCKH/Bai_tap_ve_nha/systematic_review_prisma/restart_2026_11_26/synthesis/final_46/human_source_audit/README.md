# HK261 — Đối chiếu PDF gốc và tính lại số tổng hợp

Bản được rà là IEEE Anh–Việt tại `48414c2`. Đây là lượt đối soát của Codex trên PDF cục bộ bằng PyMuPDF 1.26.7. Các ô xác nhận của người đọc trong hai phiếu gốc vẫn để nguyên. Bản thảo hiện ghi 12 mục ưu tiên đã được người duyệt đối chiếu trực tiếp. Lượt này không tạo thêm xác nhận của người đọc, cũng không gửi PDF qua dịch vụ ngoài.

## Phiếu kiểm tra 460 phán định D01–D10

[Excel đã ghi người và ngày kiểm tra](HK261_Phieu_kiem_tra_D01-D10_460.xlsx) được xuất ngày 01/12/2026 từ sổ phán định của bản HK261 tại `f900957`. Mỗi dòng ứng với một cặp mã bài và miền thẩm định. Nhãn lấy từ [bảng phán định](../appraisal_table.csv). Trang vật lý, vị trí và PDF lấy từ [sổ lý do thẩm định](../appraisal_rationale.csv). Phiếu có 460 dòng của 46 nghiên cứu, 10 miền mỗi nghiên cứu.

Điền hai cột xanh bằng tên hoặc mã người thực sự kiểm tra và ngày thực tế. Giữ Excel trong thư mục này khi sao chép repo để liên kết tương đối mở được PDF. Các link R0082 trỏ tới arXiv v1 đã lưu trong repo. [Hồ sơ đối chiếu bản kỷ yếu IEEE](../r0082_publisher_crosscheck.json) ghi các vị trí trùng giữa hai phiên bản. Bản do tác giả hoàn trả ghi người kiểm tra và ngày 30/11/2026 ở đủ 460 dòng. Các mã, phán định, vị trí và đích liên kết khớp bản xuất trong commit 752dc5d.

## 1. RQ5 và Bảng VI

- Đã mở đủ **46 PDF gốc**, khớp SHA-256 với sổ nguồn. Có **97/97 mã RQ5** và trang vật lý hợp lệ. Trong 97 dòng, 88 có trích đoạn lưu sẵn khớp với lớp chữ PDF, một dòng tìm thấy chữ số đã ghi và tám dòng cần đọc bản hiển thị. [Sổ đối chiếu 97 mục](rq5_97_source_checks.csv)
- Lượt đọc đích kiểm tra tám dòng trên cùng hai mục cần làm rõ về nguồn chữ hoặc đối chứng. R0048 và R0054 in các giá trị trong bảng. R0090 in 91% hoàn thành tác vụ tại 20 UAV ở Hình 5. R0095 in ms cho hai thuật toán PPO và μs cho Prop dù trục hình ghi s. R0092 xác nhận đơn vị Wh và hai dòng của cặp đối chứng trên cùng nền mô phỏng. R0107 có cả hai giá trị xấp xỉ trong phần diễn giải kết quả huấn luyện. Hai mục thời gian token của R0145 cũng được đối chiếu với Hình 4, nhưng thuộc nhóm tham chiếu ngoài 97 mục giữ lại. [Các mục đọc đích](targeted_pdf_readings.csv)
- **9/9 đối sánh** ở Bảng VI, trang 14 của cả hai bản IEEE, đã được truy về PDF nguồn và ghi cùng đơn vị, điều kiện, phương pháp và đối chứng. Các cặp dùng phạm vi đo riêng. R0014 dùng thời gian cả chuỗi 100 tác vụ chia 100. R0062 dùng giá trị xấp xỉ từ mô tả nguyên mẫu. R0125 đo các tiến trình xử lý trên máy trạm. [Bảng đối chiếu 9 dòng](table_vi_9_contrasts.csv)

Việc tìm thấy trích đoạn hoặc chữ số giúp định vị nguồn. Việc xác nhận ngữ nghĩa của mọi cặp giá trị, đơn vị, điều kiện và mẫu số vẫn cần hồ sơ đọc nguồn của người duyệt. Những số trích từ Hình 4 của R0145 được giữ ở mức tham chiếu. Hình 5 của R0090 dùng tỷ lệ hoàn thành tác vụ. Nhận định riêng về thông lượng vẫn nằm ngoài 97 mục giữ lại theo quyết định hiện có.

## 2. Phân loại của 46 nghiên cứu

Đã nối đủ 46 mã với Bảng III, Bảng IV, sổ mã hóa và PDF. Sổ đối soát có **276 nhóm trường**, gồm bốn nhóm kiến trúc và hai nhóm đánh giá/duy trì cho mỗi nghiên cứu. Trong đó **135** nhóm có ít nhất một trích đoạn khớp ngay trên trang gốc. **141** nhóm có định vị trang nhưng cần đọc ngữ cảnh để xác nhận mã. Hai nhóm trạng thái này mô tả dấu vết nguồn. [Sổ 46 nghiên cứu](classification_46_source_checks.csv)

| Nhãn ưu tiên | PDF gốc, theo trang vật lý | Kết quả đối chiếu của Codex |
| --- | --- | --- |
| R0019, bằng chứng duy trì | Trang 15, Hình 19 | Phần thưởng hội tụ lại sau thay đổi cấu hình trong mô phỏng. Nguồn chưa định lượng chuyển giao tác vụ đang chạy hoặc thời gian đến đầu ra đúng đầu tiên. Nhãn stress/độ tin cậy mô hình hóa phù hợp với bằng chứng được nêu. |
| R0014, đánh giá ngoài trời và đối sánh 4–20 thiết bị | Trang 10–12, §VIII và Bảng III | Nguồn có chạy ngoài trời với năm UAV. Dòng 1.32/2.32 s/tác vụ dùng thiết bị trong nhà. Hai kết quả cần giữ phạm vi riêng. |
| R0082, ngang hàng và theo lớp | Bản IEEE WCNC gốc, trang 2 và 4, §II và §III-C | Mạng ad hoc giữa UAV và phân bổ lớp CNN theo ràng buộc. Dùng đúng phiên bản IEEE đã khóa theo DOI. |
| R0038 và R0062, kiểm tra duy trì trên nguyên mẫu | R0038 trang 5–6, phần thí nghiệm lỗi nút. R0062 trang 5–6, Hình 6 | R0038 triển khai lại container và tiếp tục từ trạng thái Redis. R0062 tắt chương trình liên lạc của một thiết bị và phân lại phần chưa xong. Giữ phạm vi thử nghiệm tương ứng của từng nghiên cứu. |
| R0223, mô phỏng điều phối | Trang 4–5, Hình 3 và §4.2. Trang 7, Bảng 2 | Hai mục RQ5 đo thời gian phản hồi và tỷ lệ thành công của hệ lập kế hoạch. Bảng 2 ghi các cấu hình theo cùng kịch bản. Nguồn chưa tách độ trễ riêng của mô hình hoặc cung cấp kết quả bay ngoài trời ở các dòng này. |
| R0145, phân công tác vụ biên–đám mây | Trang 15–16, §6.2 và Hình 4–6 | Đánh giá vai trò điều phối trong các kịch bản sinh. Hình 4 cho thời gian token cấp mô hình ở dạng tham chiếu. Số đo đó không được cộng vào RQ5. |
| R0125, đánh giá trên máy trạm | Trang 3, §IV.A–B, Bảng I và Hình 1 | Thay đổi tiến trình xử lý và tổng số luồng trên máy trạm. Bản Việt nên gọi các thực thể này là “tiến trình xử lý” để giữ đúng nghĩa nguồn. |

## 3. Tính lại số tổng hợp và đối chiếu bản phát hành

| Thước đếm | Kết quả tính lại |
| --- | --- |
| PRISMA | 693 bản ghi gốc − 228 trùng = 465. Loại 328 ở tiêu đề/tóm tắt. Tìm 137 toàn văn, thiếu 1, đánh giá 136. Đưa vào 46, loại 90, chờ 0. |
| Số lượng theo nguồn | IEEE Xplore 63, Scopus 110, ACM Digital Library 404, OpenAlex 116 bản ghi thô. Số bản ghi sàng lọc khác nhau theo từng nguồn là 56, 98, 327, 106 và có chồng lặp. |
| Venue | 28 tạp chí, 18 hội nghị. |
| Kết quả RQ5 | 97 mục giữ lại ở 35/46 nghiên cứu. 51 mục đối sánh trong 23 nghiên cứu, 46 mục mô tả. 11 nghiên cứu xếp nhóm chỉ có đồ thị theo quy tắc của sổ. Có thêm 3 mục treo, 3 mục dẫn chiếu và 2 mục tham chiếu ngoài 97. |
| Topology | 15 ngang hàng, 14 đầu đàn–nút thực thi, 17 phân tầng. |
| Đơn vị phân chia/điều phối | 17 tuần tự, 8 không gian/truyền tensor, 6 đồ thị/thoát sớm, 6 thích ứng, 9 điều phối chuyên gia/yêu cầu/trạng thái. |
| Dạng đánh giá chính | 1 phân tích, 27 mô phỏng, 10 dựa trên vết/hồ sơ đo, 7 thử nghiệm bàn, 1 ngoài trời. |
| Nhóm bằng chứng duy trì | 5 mô hình hóa, 3 phân công trước, 5 gián đoạn liên kết, 3 ngắt có kiểm soát, 5 nút mất khả dụng, 25 chưa có bằng chứng đủ điều kiện. |

Hai bản IEEE báo cùng mẫu số ở Tóm tắt và §V-C. Bảng III và IV mỗi bản dùng đúng 46 ID, mỗi mã xuất hiện một lần trong mỗi bảng. **20/20 phép so** về bảng II, III, IV, V, VII, số đầu vào Hình 2 và 4, bảng chéo S4, số theo nguồn và phân tích độ nhạy S3 đều khớp với số tự tính. Bảng VII nằm ở trang 14 bản Anh và trang 15 bản Việt. [Kết quả tính lại và từng phép so](recomputed_aggregates.json)

[Hai điều chỉnh được tác giả xác nhận ngày 30/11/2026](r1_confirmed_corrections.md) cập nhật nhãn kiến trúc R0019 và vị trí nguồn R0118-Q05.

### Cần sửa trước khi nộp

1. **Chốt bằng chứng đọc trực tiếp của con người.** Bắt đầu từ chín dòng Bảng VI, rồi đọc và ghi nhận theo từng mục RQ5 và từng nhãn cốt lõi. Ưu tiên những trường chỉ có trang, các dòng có đơn vị hỗn hợp, các so sánh khác số luồng và các trường hợp có ranh giới phép đo dễ nhầm. Khi phát hiện sai khác, ghi cả giá trị/nhãn cũ, giá trị/nhãn đề xuất, trang, mục/bảng/hình, người đọc và ngày.
2. **Làm rõ truy vết Bảng VI trong S4.** Gọi rõ `quantity:*` là khóa của sổ `contrast_evidence.csv`, thêm mã `R…-Q…` của sổ RQ5 và chỉ rõ các dòng dùng phép quy đổi, đối chứng phụ hoặc giá trị khác với mục RQ5 chính. Ví dụ, `R0092-Q01` là phép quét quy mô đàn, còn dòng hạn chót Bảng VI dùng `R0092-Q06`. `R0075-Q01` đo độ chính xác, còn dòng thời gian cộng gộp dùng `R0075-Q05`. Bản Việt nên dùng “tiến trình xử lý” ở dòng R0125.
3. **Đồng bộ hướng dẫn trong gói nộp.** 101/101 mục trong ZIP khớp mã băm nội bộ. Hai tệp được điều chỉnh cho gói phát hành là S3 (liên kết) và trình tái lập PRISMA (bản thu gọn). README phiếu sàng lọc trong ZIP còn nói hai phiếu độc lập để trống. Cần ghi rõ đó là mẫu trắng và trỏ tới mô tả các phiếu đã nộp trong S4, đồng thời giữ nguyên trạng thái chứng cứ của R2. Kiểm tra lại liên kết từ S3 đóng gói đến neo `#s2-audit-derivations`, hiện vắng trong S4 IEEE, và tên bảng theo đúng bản IEEE.

Kiểm tra S2/PRISMA và kiểm tra bảng tổng hợp đều chạy đạt. Trình kiểm tra bằng chứng Springer cũ báo snapshot SHA-256 lệch tại duy nhất `restart_2026_11_26/prisma/reconcile.py`. Lệch đã tồn tại tại `48414c2`. Kiểm tra PRISMA trực tiếp vẫn đạt.

Hai bản PDF IEEE và các tệp liên quan trong S1–S4 đã đồng bộ theo hai điều chỉnh được xác nhận. Dữ liệu trích xuất ban đầu, R2, S2 và hồ sơ PRISMA 46/90/0 giữ nguyên.

## Tái lập

Từ thư mục gốc của HK261 trong worktree, chạy lệnh sau. Đối số thư mục HK261 cần trỏ vào checkout chứa PDF gốc cục bộ.

```bash
uv run --offline --no-project --with pymupdf==1.26.7 python -B \
  restart_2026_11_26/synthesis/final_46/human_source_audit/audit_sources.py \
  "/đường/dẫn/đến/thư/mục/HK261/chứa/PDF/gốc" --check
```

`--check` mở và xác minh lại PDF, rồi so kết quả tái lập với ba tệp sinh từ mã. Hai CSV ghi phần đọc đích và đối sánh Bảng VI được lập từ lần đọc nguồn, dùng vị trí vật lý tính từ 1. Ghi nhận của Codex chỉ làm đầu vào cho phiếu xác nhận nguồn của người duyệt.
