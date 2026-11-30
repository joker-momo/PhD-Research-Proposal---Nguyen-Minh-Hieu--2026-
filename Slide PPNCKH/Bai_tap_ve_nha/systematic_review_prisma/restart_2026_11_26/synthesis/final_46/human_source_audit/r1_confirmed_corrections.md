# Hai đề nghị sửa từ phiếu đối chiếu R1 được tác giả xác nhận

Tác giả xác nhận hai mục trong cuộc trao đổi ngày 30/11/2026. Hồ sơ ghi lúc `2026-11-30T18:11:42+07:00`. Phiếu R1 ghi ngày kiểm tra 30/11/2026. Bản nộp được lưu nguyên byte với SHA-256 `200876470c74b05db7f6ba828c7009cc859ab5c50d8e3143bda76ebfb7b758f6`.

[Phiếu R1 đã nộp](submitted/HK261_Phieu_doi_chieu_ket_qua%28R1%29.xlsx)

| Mục trong phiếu | Điều chỉnh được xác nhận | Bằng chứng PDF gốc |
| --- | --- | --- |
| Bảng III, dòng 18, R0019/S008 | Đổi từ `cluster` sang `peer`. Ngang hàng 15/46, đầu đàn hoặc cụm 14/46, phân tầng 17/46. Trong hàng các lớp/giai đoạn tuần tự, ba nhóm lần lượt là 8, 4 và 5. | [R0019](../../../fulltext_retrieval/pdf/R0019.pdf), trang vật lý 4 (trang in 8188), §III.A và Hình 1. Các UAV truyền đầu ra trung gian cho UAV khác và hoàn thành suy luận trong đàn. §III.C, trang vật lý 7, mô tả chính sách học và cấp phát. |
| RQ5, dòng 82, R0118-Q05 | Sửa vị trí từ §VI.G/Bảng XII sang §VI.H/Bảng XIV. Giữ 0,57 và 12,17 ms mỗi bước điều khiển lần lượt ở 6 và 50 UAV. | [R0118](../../../fulltext_retrieval/pdf/R0118.pdf), §VI.H bắt đầu ở trang vật lý 15, Bảng XIV ở trang vật lý 16. Đọc cột Total của planner và hop matrix. |

19 mục `CORRECTION` còn lại trong phiếu chưa được chốt ở lượt này. Phiếu ghi `R1` cho việc đối chiếu số liệu và phân loại. Hồ sơ này thuộc giai đoạn tổng hợp, tách với các phiếu sàng lọc toàn văn R1/R2. S2 và PRISMA giữ 46 đưa vào, 90 loại, 0 chờ.

## Nhãn tối ưu được tác giả chốt tiếp ngày 30/11/2026

| Mục trong phiếu | Nhãn được chốt | Bằng chứng PDF gốc |
| --- | --- | --- |
| Bảng III, dòng 11, R0068/S018 | `hybrid` → `rl`. Phương pháp chính trực tuyến là meta-RL đa tác tử dùng A3C. LDTP được đối sánh riêng. | [R0068](../../../fulltext_retrieval/pdf/R0068.pdf), trang vật lý 7–10, §V và Thuật toán 1. |
| Bảng III, dòng 33, R0044/S011 | `math` → `hybrid`. Phương pháp phối hợp tìm kiếm Bat và phân bổ tài nguyên vô tuyến bằng subgradient/KKT. | [R0044](../../../fulltext_retrieval/pdf/R0044.pdf), trang vật lý 4–6, §III.B–C và Thuật toán 1. |
| Bảng III, dòng 30, R0118/S041 | Giữ `rl` theo bộ định tuyến chuyên gia dùng PPO. Bộ lập quỹ đạo dùng heuristic. | [R0118](../../../fulltext_retrieval/pdf/R0118.pdf), trang vật lý 7–8, §V.C–D và Thuật toán 1–2. |

Phân bố nhãn tối ưu trên 46 nghiên cứu là `math` 4, `heuristic` 11, `rl` 16, `hybrid` 10 và `rule` 5. Lượt này áp dụng ba quyết định về nhãn và cập nhật mô tả bộ giải tương ứng. Các đề nghị khác trong phiếu được theo dõi riêng.
