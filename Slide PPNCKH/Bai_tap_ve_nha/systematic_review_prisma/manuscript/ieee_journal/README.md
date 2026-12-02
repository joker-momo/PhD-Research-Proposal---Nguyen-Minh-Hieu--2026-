# HK261 theo mẫu IEEE Journal

Bản định dạng hai cột dùng lớp IEEEtran journal V1.8b và kiểu thư mục IEEEtran 1.14 từ [gói IEEEtran](https://ctan.org/pkg/ieeetran). Nguồn nội dung là bản HK261 tại commit 8105b06. Mẫu dùng cho journal IEEE nói chung.

Hai bản giữ cùng các tài liệu được trích, mã nghiên cứu và số liệu tổng hợp. Bản Anh dùng định dạng danh mục IEEE đã chuẩn hóa.

| Ngôn ngữ | Nguồn LaTeX | PDF |
| --- | --- | --- |
| Tiếng Anh | [main.tex](main.tex) | [main.pdf](main.pdf) |
| Tiếng Việt | [main_vi.tex](main_vi.tex) | [main_vi.pdf](main_vi.pdf) |

### Cấu trúc nguồn

```text
main.tex          Điểm vào bản tiếng Anh
main_vi.tex       Điểm vào bản tiếng Việt
sections/en/      Nội dung tiếng Anh theo từng mục
sections/vi/      Nội dung tiếng Việt, tên tệp tương ứng
references_ieee.bib   Danh mục chuẩn hóa của bản Anh
references.bib        Danh mục dùng để tái tạo bản Việt lưu trữ
vi/               Nguồn bảng và hình tiếng Việt
```

Hai điểm vào giữ cấu hình, tiêu đề, thứ tự các mục và lệnh tạo danh mục.
Sửa nội dung bản chính trong `sections/en/`, chẳng hạn `methodology.tex` cho phương pháp, `discussion.tex` cho thảo luận và
`declarations.tex` cho khai báo. Nhãn LaTeX và thứ tự hình, bảng được dùng
trong cả hai bản. S4 liên kết trực tiếp đến các tệp chứa vị trí minh chứng.

### Biên dịch

Biên dịch trong thư mục này với latexmk và BibTeX. Bản Anh dùng pdfLaTeX. Bản Việt dùng XeLaTeX với Times New Roman, Arial và Courier New được cài trên máy. Các nhãn và bảng dịch trong thư mục `vi/` dùng lại mã nghiên cứu, số đếm và vị trí đã kiểm tra. Bản Việt dùng để đọc và được cập nhật theo bản Anh đã duyệt khi tác giả yêu cầu. Nội dung bản dịch theo bản Anh tại `19c52cb`, với tóm tắt dịch theo bản Anh trong cùng gói.

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
latexmk -xelatex -interaction=nonstopmode -halt-on-error main_vi.tex
```

Hai bảng đặc tính của 48 nghiên cứu dùng hai trang mỗi bảng, với số bảng và tiêu đề cột lặp trên trang tiếp theo. Danh mục tiếng Anh giữ 57 mục và các liên kết DOI. [Bảng đối chiếu metadata](reference_metadata_audit.csv) ghi nguồn và các trường chưa xác minh được. [Checklist PRISMA 2020](prisma_2020_checklist.md) trỏ đến các mục và trang của bản tiếng Anh. Bộ hồ sơ IEEE gồm [S1 — Chiến lược tìm kiếm](../sn_computer_science/supplement_search_strategies.md), [S2 — Quyết định đủ điều kiện](../sn_computer_science/supplement_s2_adjudication.md), [S3 — Trích xuất và thẩm định](../sn_computer_science/supplement_s3.md) và [S4 — Chỉ mục minh chứng IEEE](supplement_s4.md). S4 đối chiếu số trang vật lý của PDF với mã LaTeX, dữ liệu và vị trí nguồn. Khi giải nén bộ phụ lục, mở README ở thư mục gốc để tra tệp và xác minh SHA-256.

Gói phụ lục kèm nguồn để biên dịch hai bản IEEE và các bảng dữ liệu để lần theo minh chứng. PDF nhà xuất bản duy nhất trong gói là [bản R0308](../../restart_2026_11_26/synthesis/final_46/human_review_packet/submitted_pair_comparison/published_source_verification/R0308_mobisys_2026.pdf) (ACM MobiSys 2026), phát hành theo giấy phép CC BY 4.0. Hai chương trình `build_technical_survey.py` và `build_editorial_evidence.py` cần repo đầy đủ vì dùng các đích và đầu vào lịch sử của bản Springer. Chạy chúng trong repo nếu cần tái tạo các tệp phân tích thượng nguồn.

Tệp [cặp nhãn sàng lọc lưu trữ](archived_screening_agreement_pairs.csv) chứa 136 mã HKF và hai nhãn, trích từ phiếu R1 ngày 26/11/2026 và phiếu R2 chuẩn ngày 30/11/2026. [S4](supplement_s4.md#agreement-between-the-archived-screening-forms) ghi phiên bản, giới hạn và công thức tái lập κ. Phiếu gốc và bản xuất thô được lưu trong repo đầy đủ.

Thông tin tác giả và các tuyên bố đang chờ xác nhận như trong bản nguồn.
