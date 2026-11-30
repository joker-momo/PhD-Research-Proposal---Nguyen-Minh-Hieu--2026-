# HK261 · Đối chiếu phiếu R2 chuẩn với S2 theo PDF gốc

Ngày 30/11/2026 · Mốc dữ liệu `7798cef`

## Phạm vi và cách kiểm tra

- Nguồn đối chiếu gồm [phiếu R2 chuẩn sau đối chiếu](../R2/submitted/HK261_R2_sau_doi_chieu_2026-11-30.xlsx), [S2](../../../../../manuscript/sn_computer_science/supplement_s2_eligibility.csv) và [bảng khóa HKF–R](../coordinator/key.csv). Ghép đủ 136 mã HKF duy nhất. Phát hiện 6 hồ sơ khác quyết định (mỗi chiều 3) và 9 hồ sơ cùng loại nhưng khác mã chính.
- 15/15 PDF khớp SHA-256 với khóa và S2. Trang dưới đây là **trang vật lý PDF, đếm từ 1**. Trích xuất từng trang bằng pypdf 6.21.4; kiểm tra ảnh trang gốc các đoạn có vấn đề bố cục hoặc bản chữ trích xuất (R0007 tr. 1–2, R0036 tr. 4, R0063 tr. 15, R0113 tr. 8, R0157 tr. 6, R0223 tr. 7, R0373 tr. 12).
- Áp dụng [giao thức HK261 P03 và P06](../../../../protocol_restart.md). E2 kiểm tra hệ đa UAV trong thiết lập đánh giá. E3 áp dụng cả cho phân công hoặc điều phối rõ ràng các yêu cầu/tài nguyên suy luận. E4 kiểm tra kết quả đánh giá của phương pháp. E7 xét đúng loại và phiên bản báo cáo. Khi có nhiều tiêu chí thực sự không đạt, ghi một mã chính theo E5 → E6 → E1 → E7 → E2 → E3 → E4. Mã E trong cột quyết định nghĩa là loại.
- Đây là đối chiếu hỗ trợ tác giả phân xử theo PRISMA 2020 mục 5, 8 và 16b. Hai cột S2/R2 ghi giá trị gốc khi đối chiếu tệp; khuyến nghị đang chờ tác giả. S2, R2, bản thảo và PRISMA vẫn giữ 46 đưa vào, 90 loại, 0 chờ.

## Khác quyết định (6)

### R0036 · HKF-121

Wider Eyes in the Sky: Scene-Adaptive Video Analytics in Low-Altitude Surveillance Networks

- S2 **INCLUDE** · R2 **E3** (dòng Excel 14). Vị trí ghi trong R2: 4–5,10–12 III System Description; A System Model; VI Performance Evaluation.
- [PDF đã đối chiếu](../../../../fulltext_retrieval/pdf/R0036.pdf) · trang 4–5, 10–12.
- **Giữ đưa vào.** §III, Hình 1 và §VI nối lựa chọn đoạn video theo từng UAV, phân bổ tài nguyên chung và suy luận YOLOv5 tại biên. Thử nghiệm bao phủ/dung lượng dùng dữ liệu camera và thiết lập mô phỏng vùng phủ. Chốt rằng điều phối chung luồng yêu cầu suy luận đủ E3 dù suy luận chạy tập trung.

### R0157 · HKF-117

E2AR: An Energy-Efficient Augmented Reality Framework for Collaborative Multi-Drone Systems

- S2 **E3** · R2 **INCLUDE** (dòng Excel 27). Vị trí ghi trong R2: 1,4–6 Trang ACM; §3.2, Fig. 4; §4.1–4.2, Figs. 6–8.
- [PDF đã đối chiếu](../../../../fulltext_retrieval/pdf/R0157.pdf) · trang 4–6.
- **Đề xuất đưa vào nếu chấp nhận phân công suy luận theo vai trò cố định.** §§3.2, 4.1–4.2, Hình 4 và 7–8 cho thấy kịch bản hai UAV, một luồng phát hiện tại máy chủ, luồng kia xử lý/phát hiện tại UAV, kết quả đi vào cùng ứng dụng AR. Chốt liệu cách phân công này đủ E3. Hội tụ tại giao diện AR tự nó chưa xác lập việc hợp nhất kết quả suy luận hoặc cùng xử lý một yêu cầu.

### R0063 · HKF-130

A cognitive synergetic hierarchical framework for UAV swarm combat via speculative inference and role-decoupled reinforcement learning

- S2 **INCLUDE** · R2 **E3** (dòng Excel 28). Vị trí ghi trong R2: 5–9,11–18 §4 Methodology; §5.1 và các thí nghiệm/ablation.
- [PDF đã đối chiếu](../../../../fulltext_retrieval/pdf/R0063.pdf) · trang 11, 15, 17.
- **Giữ đưa vào.** §5.1.1 mô tả việc triển khai suy luận trên nhiều tầng tính toán. §5.3.1, Bảng 7 và §5.4.2 trình bày đánh giá chế độ phối hợp và các đối chứng. Chốt rằng bố trí suy luận qua các tầng tính toán của hệ đa UAV đáp ứng E3.

### R0232 · HKF-133

Object Recognition Offloading in Augmented Reality Assisted UAV-UGV Systems

- S2 **E2** · R2 **INCLUDE** (dòng Excel 63). Vị trí ghi trong R2: 1,3–5 ACM Reference Format; §3.1–3.2; §4–4.1.
- [PDF đã đối chiếu](../../../../fulltext_retrieval/pdf/R0232.pdf) · trang 2–5.
- **Giữ loại E2.** Hình 1 vẽ bối cảnh nhiều UAV–UGV. §§3–4 và Bảng 1–3 thử đường xử lý một luồng nhận dạng tới máy biên và so các nền tảng phần cứng; chưa thấy thử nghiệm hoặc phân tích kiến trúc đa UAV như một hệ thống. Chốt sử dụng thiết lập được đánh giá để áp dụng E2.

### R0113 · HKF-050

A Neuromorphic Spiking Neural Network-Based Continual Learning Framework for Energy-Efficient Edge Intelligence in Autonomous UAV Swarm Navigation

- S2 **E3** · R2 **INCLUDE** (dòng Excel 89). Vị trí ghi trong R2: 1,6–10 Methodology, công thức quyết định và sơ đồ; Implementation and Results; Table 1.
- [PDF đã đối chiếu](../../../../fulltext_retrieval/pdf/R0113.pdf) · trang 7–9, 12–13.
- **Tạm đề xuất giữ loại E3, cần tác giả chốt.** Công thức và lưu đồ ở trang 7–8 cho thấy trao đổi và hợp nhất embedding. Phần triển khai/trang 9 và Hình 3, Bảng 4 trang 12–13 có mô phỏng đa UAV và ablation cấp hệ thống. Chốt liệu mô tả đã đủ xác lập E3. Nếu có thể chỉ rõ cấu hình đã thực thi gắn đường truyền embedding với phép đánh giá, cần xét lại mã; việc đánh giá phương pháp theo E4 phải được xét riêng.

### R0223 · HKF-029

Outdoor Multi-UAV Collaborative Task Planning System Based on Multi-Agent and Improved PPO Algorithm

- S2 **INCLUDE** · R2 **E3** (dòng Excel 119). Vị trí ghi trong R2: 2–5 Methods; Experiments; Fig. 4.
- [PDF đã đối chiếu](../../../../fulltext_retrieval/pdf/R0223.pdf) · trang 3–5, 7.
- **Giữ đưa vào.** §3.2, Hình 3 mô tả điều phối mô-đun nhận thức và phản hồi. §4.2, Hình 7 và Bảng 2 so sánh các cách tổ chức thực thi trong mô phỏng. Chốt dựa trên đánh giá điều phối yêu cầu ở §4.2.

## Cùng loại, khác mã lý do chính (9)

### R0384 · HKF-119

SUB-PLAY: Adversarial Policies against Partially Observed Multi-Agent Reinforcement Learning Systems

- S2 **E2** · R2 **E3** (dòng Excel 24). Vị trí ghi trong R2: 4–10 Problem Formulation; Methodology; Evaluation.
- [PDF đã đối chiếu](../../../../fulltext_retrieval/pdf/R0384.pdf) · trang 1, 7.
- **E7 cho tệp đang lưu; chỉ chốt E2 cho bản ACM sau khi mở đúng bản.** Trang 1 có dấu arXiv v4 năm 2026 và dẫn DOI bản ACM năm 2024. §5.1 trang 7 của tệp đang lưu đánh giá môi trường mô phỏng đa tác tử tổng quát, không thiết lập hệ đa UAV. DOI xác nhận bản ACM xuất bản; chưa đối chiếu §5.1 của chính bản ACM. Chốt giữ tệp nào làm báo cáo được đánh giá. [Metadata Crossref](https://api.crossref.org/works/10.1145/3658644.3670293).

### R0271 · HKF-015

Detection and Tracking of Drone Swarms using LiDAR

- S2 **E3** · R2 **E2** (dòng Excel 36). Vị trí ghi trong R2: 7–10 Fig. 10; thí nghiệm LiSWARM.
- [PDF đã đối chiếu](../../../../fulltext_retrieval/pdf/R0271.pdf) · trang 4, 7–10.
- **Đổi mã chính sang E2.** §3.2/Hình 4 và thiết lập thực địa ở Hình 10 cho thấy đàn UAV là đối tượng LiDAR theo dõi và bộ phân loại chạy phía máy chủ. Chốt rằng vai trò đối tượng bị quan sát không thỏa E2 của hệ suy luận được nghiên cứu.

### R0170 · HKF-120

A Secure and Intelligent Data Sharing Scheme for UAV-Assisted Disaster Rescue

- S2 **E3** · R2 **E7** (dòng Excel 48). Vị trí ghi trong R2: 1,3–5,10–12 Dấu arXiv v1; III Network Model; phần ước lượng Q; VI.A.
- [PDF đã đối chiếu](../../../../fulltext_retrieval/pdf/R0170.pdf) · trang 1, 10–11.
- **E7 cho tệp đang lưu; đánh giá lại lý do kỹ thuật nếu chọn bản IEEE.** Trang 1 nhận diện arXiv v1. §V.C/Bảng II cho thấy CNN phục vụ quyết định chuyển tải; E3 là ứng viên cho loại kỹ thuật nếu đúng bản IEEE xác nhận thiết lập đó và E2 được thỏa. Chốt phiên bản trước khi chốt mã. [Hồ sơ xuất bản IEEE](https://doi.org/10.1109/TNET.2022.3226458).

### R0238 · HKF-124

A Method for Dynamic Knowledge Graph and Two-Stage Subgraph Matching for Pattern Recognition and Risk Assessment in Situation Awareness

- S2 **E2** · R2 **E3** (dòng Excel 77). Vị trí ghi trong R2: 3–6 Phương pháp khớp đồ thị; Experimental Analysis.
- [PDF đã đối chiếu](../../../../fulltext_retrieval/pdf/R0238.pdf) · trang 4–5.
- **Giữ E2.** §§5–6.2 dùng các tình huống tiếp cận của nhiều UAV làm mẫu cho bài toán ghép đồ thị/phân loại tập trung. Chốt rằng mẫu dữ liệu đa UAV không xác lập việc đánh giá một hệ suy luận đa UAV; E3 là lý do phụ.

### R0246 · HKF-084

SkySCALE: A Radio Tomographic Approach Towards Scaling UAV Network Deployments

- S2 **E2** · R2 **E3** (dòng Excel 85). Vị trí ghi trong R2: 2–4,7–9 Thiết kế SkyScale; Performance Evaluation.
- [PDF đã đối chiếu](../../../../fulltext_retrieval/pdf/R0246.pdf) · trang 6–8.
- **Giữ E2.** §4.1 mô tả một UAV thí nghiệm; §§4.2–5 dùng vết đo để đánh giá lập bản đồ môi trường vô tuyến và vị trí. Chốt mã theo thiết lập thí nghiệm được báo cáo.

### R0308 · HKF-075

Needle in a Haystack: Tracking UAVs from Massive Noise in Real-World 5G-A Base Station Data

- S2 **E7** · R2 **E2** (dòng Excel 100). Vị trí ghi trong R2: 4–11 Quy trình lọc và theo dõi điểm; Evaluation.
- [PDF đã đối chiếu](../../../../fulltext_retrieval/pdf/R0308.pdf) · trang 1, 8–11.
- **E7 cho tệp arXiv đang lưu; E2 là ứng viên khi chọn bản hội nghị.** Tệp lưu có dấu arXiv; các thử nghiệm theo dõi UAV từ trạm mặt đất. Đã xác lập bản ACM MobiSys 2026 và bản có imprint ACM công khai. Chốt có liên kết/đánh giá theo bản ACM hay tiếp tục định danh theo tệp arXiv; khi dùng bản ACM, lưu trang của chính phiên bản đó. [Metadata Crossref](https://api.crossref.org/works/10.1145/3745756.3809186) · [Bản tác giả lưu có imprint ACM](https://hechenming.github.io/assets/pdf/BSense.pdf).

### R0007 · HKF-009

CIOFL: Collaborative Inference-Based Online Federated Learning for UAV Object Detection

- S2 **E4** · R2 **E7** (dòng Excel 112). Vị trí ghi trong R2: 1–2 Trang đầu và Abstract; §III, Figs. 3–4.
- [PDF đã đối chiếu](../../../../fulltext_retrieval/pdf/R0007.pdf) · trang 1–2 (in 258–259).
- **Đổi mã chính sang E7.** PDF hai trang có kiến trúc và kết quả liên quan đến quá trình học. Chương trình hội nghị xếp đúng báo cáo ở phiên Poster & Demo; CFP xác nhận dạng công bố extended abstract. Chốt E7 theo loại tài liệu; E4 là lý do phụ do kết quả hiện có chưa đánh giá trực tiếp phương pháp suy luận phối hợp. [Chương trình IEEE MASS 2022](https://sites.google.com/view/ieee-mass-2022/program/technical-sessions) · [CFP chính thức](https://sites.google.com/view/ieee-mass-2022/authors/call-for-posters-and-demos).

### R0317 · HKF-098

De-RPOTA: Decentralized Learning With Resource Adaptation and Privacy Preservation Through Over-the-Air Computation

- S2 **E2** · R2 **E3** (dòng Excel 126). Vị trí ghi trong R2: 3–5,10–12 Mô hình học phi tập trung; V.A–B Experiments.
- [PDF đã đối chiếu](../../../../fulltext_retrieval/pdf/R0317.pdf) · trang 3, 10–11.
- **Giữ E2.** Mô hình hệ thống dùng client mạng tổng quát; phần đánh giá dùng các bài toán học trên MNIST/CIFAR. Chốt E2 theo thiết lập; E3 là lý do phụ vì phương pháp đánh giá quá trình huấn luyện phân tán.

### R0373 · HKF-107

Auto-UIT: Automating UAV Inspection Trajectory by Recognizing Pylon Structure from 3D Point Cloud

- S2 **E3** · R2 **E2** (dòng Excel 138). Vị trí ghi trong R2: 4–6,9–12 Problem Formulation; Performance Evaluation; Case Study.
- [PDF đã đối chiếu](../../../../fulltext_retrieval/pdf/R0373.pdf) · trang 11–12.
- **Đề xuất giữ E3.** §§8.1–8.2, Hình 17 mô tả triển khai dịch vụ kiểm tra với bốn trạm UAV, nhưng lập quỹ đạo và suy luận ảnh xử lý tập trung theo nhiệm vụ. Chốt liệu bằng chứng triển khai đội UAV đủ E2 ở cấp dịch vụ. Nếu đánh giá trong bài chỉ được tính ở cấp từng nhiệm vụ đơn UAV, chọn E2.

## Các quyết định cần ưu tiên

1. **R0157 và R0113.** Chốt ngưỡng E3 bằng chứng về việc thực hiện suy luận phối hợp. R0157 có hai đường thực thi theo vai trò trong một kịch bản AR. R0113 mô tả chia sẻ embedding và có đánh giá cấp hệ thống, nhưng còn phải xác lập mối liên hệ giữa cơ chế đó và cấu hình suy luận được đánh giá. Chốt từng hồ sơ theo cùng cách diễn giải P03.
2. **R0384, R0170 và R0308.** Chốt phiên bản báo cáo trước mã E7/E2/E3. Nếu chuyển sang bản công bố, lưu liên kết giữa các phiên bản và tọa độ PDF đúng bản trong lượt phân xử.
3. **R0271, R0007 và R0373.** Chốt mã chính cho các ca còn lại: đối tượng quan sát (E2), loại ấn phẩm (E7) và đơn vị phân tích ở triển khai cấp đội UAV (E3/E2). Nếu tác giả xác nhận thay đổi thành viên tập chọn ở lượt sau, đối chiếu lại PRISMA mục 16a–b và các phụ lục bị ảnh hưởng trước khi cập nhật.
