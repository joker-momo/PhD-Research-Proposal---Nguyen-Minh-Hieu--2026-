# Phiếu đối chiếu trực tiếp với PDF gốc cho bản IEEE HK261

Hai phiếu dùng nội bộ để tác giả ghi lại kết quả kiểm tra mới. Các cột `human_*`
để trống ở thời điểm bàn giao. Trường `source_pdf` ghi đường dẫn tương đối từ thư
mục gốc HK261. Mã SHA-256 nhận diện đúng tệp. Mở PDF trên máy có quyền truy cập.

- [97 mục RQ5](HK261_doi_chieu_PDF_RQ5_97.csv) từ 35 nghiên cứu, gồm 51 mục
  đối sánh và 46 mục mô tả. Với mỗi mục, kiểm tra cả số của phương pháp chính
  và đối chứng nếu có, đơn vị, điều kiện hoặc mẫu số, giá trị xấp xỉ và độ
  phân tán. Số trang trong phiếu tính từ trang đầu tệp PDF.
- [46 dòng Bảng III](HK261_doi_chieu_PDF_Bang_III_46.csv) lấy từ
  [nguồn LaTeX](../../../manuscript/ieee_journal/technical_architecture.tex).
  Kiểm tra từng ô nội dung theo bốn nhóm vị trí gợi ý. Dòng R0082 dẫn đến
  bản kỷ yếu IEEE dùng trong bản thảo. Các vị trí gợi ý cần được xác nhận
  trực tiếp khi đọc nguồn.

Điền `MATCH`, `CORRECTION` hoặc `UNRESOLVED` vào `human_status`. Ghi giá
trị hoặc phân loại đã thấy, điều kiện đo nếu có, số trang vật lý, mục/bảng/hình,
trích đoạn ngắn, mã người kiểm tra và ngày ISO 8601. Với Bảng III, nêu rõ ô
nào cần sửa hoặc còn thiếu minh chứng. Giữ nguyên các cột trích từ sổ nguồn để
còn đối chiếu. Đối với số đếm tổng hợp của bản thảo, dùng
[dàn ý số liệu và liên kết minh chứng](HK261_Dan_y_so_lieu_8c0d001.md) để
đối chiếu công thức, mẫu số và sổ đầu vào.

Đối chiếu PRISMA 2020 các mục 8, 9, 10, 16, 17 và 19. Mục 8 và 16 dựa trên
sổ S2 cùng 10 hồ sơ tác giả ghi riêng. Các mục 9, 10, 17 và 19 dựa trên hồ
sơ kiểm nguồn hiện có và hai phiếu chuẩn bị ở trên. Chỉ cập nhật kết luận về
phạm vi người đánh giá đã kiểm chứng sau khi nhận và đối chiếu phiếu đã điền.
