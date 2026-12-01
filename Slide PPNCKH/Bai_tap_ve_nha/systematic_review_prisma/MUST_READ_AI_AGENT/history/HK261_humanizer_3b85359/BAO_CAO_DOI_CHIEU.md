# Đối chiếu văn phong bản IEEE tiếng Anh HK261

**Ngày 01/12/2026.** Bản đối chứng lấy từ commit `3b85359dd8cb7edfc2e4a4fc26e592ce36aa5599`. Bản thử biên dịch từ bản sao LaTeX tiếng Anh. [Phạm vi và 13 mã thay đổi](PHAM_VI.md) · [PDF thử nghiệm](humanizer_candidate.pdf) · [Patch đối chiếu](humanizer_candidate.patch).

Đợt biên tập áp dụng các hướng dẫn về câu dẫn chung, lặp từ, câu bị động và nhịp câu trong [Humanizer v4.0.0 của Blader](https://github.com/blader/humanizer/blob/a32f24407364c74c812b43c15926d638bee1e072/SKILL.md). Việc đối chiếu dùng quy trình re-review của academic-research-suite, với một subagent chỉ đọc nhận bản trước, bản thử và cùng tiêu chí, độc lập với lượt soạn.

## Vòng 1 · Đánh giá độc lập 13 chỗ

Subagent rà đủ 13 chỗ. Cả phạm vi tệp và cú pháp LaTeX đều đạt. Bản thử ban đầu chỉ đạt một phần về độ rõ và độ trung thành khoa học vì một số câu làm thay đổi cách hiểu quy tắc tổng hợp hoặc mức độ chắc chắn. Bản đầu có 18 trang, nhưng phần chỉnh văn phong đẩy RQ1 xuống cuối trang 1 và tách khỏi RQ2–RQ5. Đây là căn cứ để rút gọn bản thử.

| ID | Vị trí bản đối chứng | Kết luận độc lập | Lý do và điều đã làm |
|---|---|---|---|
| H01 | Abstract, tr. 1 | Áp dụng | Đảo trật tự để thấy ngay vì sao tổng hợp mô tả. Giữ đủ ba lý do, mười miền thẩm định và câu về risk of bias. |
| H02 | Abstract, tr. 1 | Giữ gốc | “Were assigned” nói rõ đây là nhãn mã hóa. “Fell into” kém minh bạch hơn về cách hình thành nhóm. |
| H03 | §I-A, tr. 1–2 | Cần sửa nếu dùng | Hai ví dụ đọc trực tiếp hơn, nhưng bỏ câu nêu nguyên tắc chung là tiêu chí đánh giá phụ thuộc tải công việc. Đã giữ gốc. |
| H04 | §II-D, tr. 3 | Cần sửa nếu dùng | Chủ thể “results ... they shared” làm mờ cặp nào phải dùng cùng mẫu số. Hai mẫu số được xác định riêng có thể bằng nhau về giá trị, nên “differed” có thể bị đọc sai. Đã giữ gốc. |
| H05 | §II-E, tr. 3 | Áp dụng | Nêu trực tiếp cách báo cáo số nghiên cứu kèm mẫu số và giữ cụm “structured narrative synthesis”. |
| H06 | §III-B, tr. 4 | Áp dụng | Nêu rõ giới hạn mốc tháng 11 và giữ giới hạn diễn giải xu hướng năm 2026. |
| H07 | §III-B, tr. 4 | Áp dụng | Nêu trực tiếp việc tác giả hoãn đánh giá tính đủ điều kiện của báo cáo DistInference. Trạng thái của báo cáo giữ nguyên. |
| H08 | §IV-A, tr. 4 | Áp dụng | Rút gọn câu về thành phần liên kết khi đường suy luận đi qua tầng bổ sung. |
| H09 | §V-C, tr. 11 | Cần sửa nếu dùng | Câu gốc phân biệt số đã in với dữ liệu chỉ có trên đồ thị. “Could not be established” mạnh hơn “unresolved”. Đã giữ gốc. |
| H10 | §V-D, tr. 11 | Cần sửa nếu dùng | Cần giữ liên hệ giữa đề xuất báo cáo và kết quả thẩm định kỹ thuật. Đã giữ gốc. |
| H11 | §VI-C, tr. 15 | Cần sửa nếu dùng | Câu mệnh lệnh và “determine whether” mạnh hơn cách nêu một phép thử khả dĩ. Đã giữ gốc. |
| H12 | §VI-D, tr. 15 | Cần sửa nếu dùng | Vị trí cụm “using the accepted evidence” làm mờ việc bằng chứng dùng để mã hóa. Cách viết cần giữ phân biệt giữa nhiều nhãn có thể phù hợp và quy tắc chỉ chọn một nhãn chính mỗi chiều. Đã giữ gốc. |
| H13 | §VII, tr. 16 | Áp dụng | Tách phạm vi áp dụng của chín đối sánh khỏi nhận định về hạn chế báo cáo. Giữ cả hai ý và mức độ kết luận. |

## Vòng 2 · Kiểm lại bản thử đã sàng lọc

Bản PDF và patch đính kèm chỉ chứa H01, H05, H06, H07, H08 và H13. Bảy chỗ còn lại dùng đúng văn bản gốc.

### Kiểm tra của người thực hiện

| Hạng mục | Kết quả |
|---|---|
| Hai bản PDF | Cùng 18 trang US Letter. Bản thử biên dịch bằng `latexmk` và `pdflatex`. Hai lần dựng dùng cùng 57 mục tài liệu tham khảo, tệp BibTeX đầu ra giống từng byte. |
| Bố cục | Đối chiếu ảnh render của 18 trang. Trang 1, 3, 4 và 16 đổi ngắt dòng. 14 trang còn lại giống theo ảnh render 52 dpi. RQ1–RQ5 cùng nằm trên trang 2 như bản trước. Nhật ký có cùng ba cảnh báo underfull với bản trước, không có overfull hay tham chiếu chưa xác định. |
| Số liệu và đánh dấu LaTeX | So theo từng tệp có sửa, thứ tự chuỗi số, lệnh LaTeX, trích dẫn và tham chiếu giữ nguyên. So trực tiếp văn bản trích từ cả hai PDF cho các số trong Abstract, câu về 136 quyết định của R2 và đoạn khai báo AI. |
| Tệp chính thức | Bản Anh, bản Việt, checklist, S2 và gói S1–S4 giữ nguyên ở `main`. Sơ đồ và các số PRISMA 48/88/0 giữ nguyên. Nhánh thử lưu riêng báo cáo, phạm vi, patch và PDF. |
| Bản vá | Kiểm tra áp dụng với `git apply --check --whitespace=error`. Áp dụng thử trên bản sao sạch cho đúng nguồn LaTeX đã biên dịch. |

### Kết quả kiểm độc lập

| Tiêu chí | Bản đối chứng | Bản thử đã sàng lọc |
|---|---|---|
| Độ tự nhiên và độ rõ | Giọng văn học thuật phù hợp. Một vài câu có nhiều ý hoặc nêu tác nhân gián tiếp. | Sáu chỗ chỉnh có lợi ích nhỏ, tập trung vào thứ tự trình bày lý do, cách nói trực tiếp và nhịp câu. |
| Độ trung thành với bằng chứng | Mốc đối chứng. | PASS. Giữ số liệu, mẫu số, điều kiện đo, phạm vi của kết luận, cách phân loại và nguồn dẫn. |
| Phạm vi | Mốc đối chứng. | PASS. Đủ sáu chỗ được chọn và bảy chỗ hoàn nguyên. Chỉ năm tệp nguồn Anh khác nhau. Subagent nhìn trực tiếp Hình 1, tr. 5 và kiểm tra các tệp được khóa. |
| Trình bày | 18 trang. | PASS. Subagent render độc lập ở 84 dpi. Chỉ trang 1, 3, 4 và 16 khác. Không thấy chữ chồng, cắt hoặc hình/bảng chuyển trang. |

Kiểm tra S2 trong ZIP xác nhận 136 mã báo cáo duy nhất, gồm 48 đưa vào và 88 loại. SHA-256 PDF thử nghiệm `5d0e4cba4e059f0fe1cd4a9c22c3db7cc412b5dd92d394be88fa9e1216288da3`.

**Kết luận.** Cả bản gốc và bản thử đã sàng lọc đều đạt về độ tự nhiên, độ rõ, độ trung thành khoa học và phạm vi. Mức cải thiện về văn phong nhỏ. Subagent đề xuất áp dụng sáu mã trong PDF thử nghiệm. Trạng thái hiện tại là chờ tác giả chọn trước khi chỉnh nguồn chính thức.
