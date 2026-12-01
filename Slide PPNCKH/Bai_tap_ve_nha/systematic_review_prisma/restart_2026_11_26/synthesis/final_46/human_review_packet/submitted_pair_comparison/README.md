# Đối chiếu phiếu R1 và R2 đã nhận

## Kết luận rà soát chung ngày 01/12/2026

R1 xác nhận qua cuộc trao đổi của dự án ngày 01/12/2026 rằng R1 và R2 đã thảo luận và thống nhất các kết luận trong [biên bản 47 hồ sơ](Phan_quyet_doc_lap_HK261_R1_R2_2026-12-01.md). Bản nhận được được lưu nguyên văn, SHA-256 `08ca7c18efd8c734587b0a8bf848b52fd9ea62b940680eaf6fd5e0ec6a216013`. Đây là kết quả sau thảo luận giữa hai người. Các nhãn R1/R2 trong biên bản cho biết ý kiến được viện dẫn ở từng mục.

Trong 47 hồ sơ, biên bản ghi 19 đưa vào, 26 loại và 2 chờ. Khi so trạng thái và mã loại chính với S2 hiện hành, có 38 hồ sơ khớp và 9 hồ sơ đề nghị cập nhật.

| Hồ sơ | S2 hiện hành | Kết luận ghi trong biên bản |
| --- | --- | --- |
| R0157, R0113 | Loại | Đưa vào |
| R0028, R0081 | Loại | Chờ xác minh |
| R0271, R0023 | Loại E3 | Loại E2 |
| R0170 | Loại E3 | Loại E7 cho bản arXiv được cung cấp |
| R0308 | Loại E3 | Loại E2 cho bản MobiSys, hoặc E7 nếu ghi riêng bản arXiv được cung cấp |
| R0007 | Loại E4 | Loại E7 |

Trong [giao thức](../../../../protocol_restart.md#p06--selection-and-retrieval-steps0709), P03 quy định tiêu chí hợp lệ, P06 quy định sàng lọc và xử lý khác biệt, còn P07 quy định liên kết báo cáo và phiên bản. Xem thêm [nhật ký tìm kiếm](../../../../search_log.md). Trước khi đưa R0308 vào S2 cần xác định phiên bản ứng với mã báo cáo. Hai mục chờ trong biên bản thuộc đợt đối chiếu này. S2 chính thức và PRISMA vẫn là 46 đưa vào, 90 loại, 0 chờ. Tệp này là hồ sơ đồng thuận sau thảo luận, nên không dùng để tính đồng thuận độc lập trước thảo luận.

## Hồ sơ đối chiếu lịch sử của hai phiếu nhận lần đầu

Ghép 136 mã HKF giữa hai phiếu gốc. Anh xác nhận đã duyệt R1 ngày 26/11/2026. Phiếu R2 được gửi trong chat ngày 28/11/2026. Cả 136 dòng của phiếu R2 ghi mã người chấm R2 và ngày 27/11/2026. Danh tính người điền, mức độ độc lập và quy trình đọc nguồn của R2 còn chờ xác nhận.

| R1 \ R2 | Đưa vào | Loại | Chờ | Tổng R1 |
| --- | ---: | ---: | ---: | ---: |
| Đưa vào | 5 | 2 | 26 | 33 |
| Loại | 0 | 29 | 58 | 87 |
| Chờ | 3 | 2 | 11 | 16 |
| Tổng R2 | 8 | 33 | 95 | 136 |

Hai phiếu trùng trạng thái ở 45/136 dòng (33,1%) và khác ở 91/136 dòng. Trong 29 dòng cả hai phiếu ghi Loại, 6 dòng chọn mã E chính khác nhau. Tỷ lệ này mô tả các trạng thái ghi trong hai tệp.

R2 có 95 dòng ghi Chờ. Trong đó, 90 dòng thiếu cả trang PDF lẫn mục/bảng/hình, đều ghi E7 và nêu giới hạn đọc văn bản trích xuất. Có thêm 2 dòng nhắc đến việc cắt văn bản và có điền cả hai trường định vị. Các ô có định vị cần được kiểm chứng với PDF gốc trước khi dùng làm căn cứ phân xử.

[Bảng đối chiếu theo mã HKF](r1_r2_comparison.csv) ghi số dòng ở mỗi phiếu, trạng thái, mã E và định vị đã nhập. Hai cột cờ dùng 1 cho có và 0 cho không. Tra lý do nguyên văn tại dòng tương ứng trong các phiếu gốc.

- [Phiếu R1 gốc](../R1/submitted/HK261_phieu_sang_loc_doc_lap_R1_136_filled.xlsx) · SHA-256 `621927bba73ecef6a539269cfb3b796fee43cf2a734c406d5d641d8e11be501a`
- [Phiếu R2 gốc](../R2/submitted/HK261_phieu_sang_loc_doc_lap_R2_136_filled.xlsx) · SHA-256 `740f71b9f55bfc145f7324812c7f60251ce7f8a439b68260a9477a9c740a4eb4`

S2 và kết quả PRISMA chính thức vẫn giữ 46 đưa vào, 90 loại, 0 chờ. Hồ sơ này mới ghi nhận và đối chiếu hai phiếu.
