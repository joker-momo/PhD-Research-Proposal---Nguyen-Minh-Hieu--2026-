# HK261 §VI-B pilot mô phỏng

Pilot kiểm tra cách đo benchmark đề xuất trong [§VI-B](../../manuscript/ieee_journal/sections/en/discussion.tex) bằng mô hình hàng đợi và đồ thị có hướng. Mỗi điều kiện có 12 cặp lượt chạy. Hai chính sách trong một cặp nhận cùng trace, nhu cầu xử lý và lịch sự cố. Đầu vào là dữ liệu giả lập, độc lập với tập nghiên cứu HK261.

## Kết quả

Chỉ số chính là chênh lệch tỷ lệ yêu cầu nhận đầu ra hợp lệ đúng hạn giữa hai chính sách, tính từng cặp rồi lấy trung bình. Mẫu số gồm yêu cầu đang chờ tại mốc sự kiện và yêu cầu đến từ mốc đó, kể cả yêu cầu không có đầu ra. Đơn vị là điểm phần trăm.

| Điều kiện | Cặp | Thích ứng − cố định | Độ lệch chuẩn mẫu |
| --- | ---: | ---: | ---: |
| Không lỗi | 12 | 0,00 | 0,00 |
| Nút rời có kế hoạch | 12 | +35,06 | 38,81 |
| Mất liên kết 700 ms | 12 | +55,31 | 38,42 |
| Mất nút đột ngột | 12 | +47,18 | 41,09 |

Khi mất liên kết tạm thời, cả hai chính sách có đầu ra hợp lệ trong 12/12 lượt cho mỗi nhóm. Trung vị thời gian phục hồi là 796 ms với chính sách cố định và 96 ms với chính sách thích ứng ở nhóm đang chờ. Với nhóm đến sau, hai giá trị là 979,5 và 279,5 ms. Trong hai kịch bản gián đoạn kéo dài đến hết lượt, chính sách cố định không phục hồi ở 12/12 lượt cho từng nhóm, còn thích ứng phục hồi ở 12/12 lượt cho từng nhóm.

Mô hình giả định nút dự phòng luôn khả dụng, hai đường hoạt động độc lập, thay đổi đồ thị được nhận biết ngay và trạng thái đầu vào còn sẵn để thử lại. Yêu cầu trễ vẫn có thể tạo đầu ra hợp lệ cho chỉ số phục hồi và vẫn bị tính trượt hạn. Mô hình chưa đo suy luận thật, năng lượng, giao thoa vô tuyến, độ trễ phát hiện lỗi hoặc di chuyển trạng thái trước khi nút rời. Mỗi điều kiện dùng nhóm seed riêng, do đó bảng mô tả chênh lệch trong từng điều kiện.

## Tái lập và tra cứu

[Thiết kế và kế hoạch phân tích](design.md) ghi mốc thời gian, mẫu số, điều kiện và cách ghép cặp. Từ thư mục này, chạy trong một môi trường CPython 3.13.13 sạch.

```sh
python -m pip install -r requirements.txt
PYTHONDONTWRITEBYTECODE=1 python -m unittest -v
python pilot.py --output /tmp/hk261-vi-b-replay
diff -ru results /tmp/hk261-vi-b-replay
```

| Tệp | Nội dung và đơn vị |
| --- | --- |
| [requests.csv](results/requests.csv) | 5.090 dòng yêu cầu theo kịch bản, cặp và chính sách. Thời điểm tính bằng ms từ đầu lượt. Ô đầu ra trống nghĩa là chưa có đầu ra hợp lệ ở sink đến hết mốc quan sát. |
| [runs.csv](results/runs.csv) | 96 lượt với số yêu cầu, số đúng hạn và thời gian phục hồi theo nhóm, tính bằng ms từ mốc sự kiện. Ô thời gian để trống nếu nhóm không phục hồi hoặc không có yêu cầu đủ điều kiện. |
| [pairs.csv](results/pairs.csv) | 48 cặp với seed theo luồng ngẫu nhiên, thứ tự chạy, mẫu số và chênh lệch đúng hạn theo điểm phần trăm. Nhập seed dưới dạng văn bản trong Excel để giữ nguyên chữ số. |
| [deadline_summary.csv](results/deadline_summary.csv) | Trung bình, độ lệch chuẩn mẫu, min và max của chênh lệch ghép cặp theo điều kiện. |
| [recovery_summary.csv](results/recovery_summary.csv) | Số lượt đủ điều kiện, phục hồi, không phục hồi và trung vị thời gian của các lượt phục hồi. |

Pilot áp dụng Hypothesis Generation, Experimental Design, SimPy, NetworkX và Statistical Analysis từ [K-Dense Scientific Agent Skills](https://arxiv.org/abs/2609.00065). Bản thảo, S2, các phụ lục phát hành và quyết định PRISMA giữ nguyên.
