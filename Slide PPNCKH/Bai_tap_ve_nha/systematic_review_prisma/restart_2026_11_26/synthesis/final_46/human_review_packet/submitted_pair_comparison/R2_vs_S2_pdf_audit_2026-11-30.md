# HK261 · Đối chiếu phiếu R2 chuẩn với S2 theo PDF gốc

Ngày 30/11/2026 · Mốc dữ liệu `7798cef`

## Phạm vi và cách kiểm tra

- Nguồn đối chiếu gồm [phiếu R2 chuẩn sau đối chiếu](../R2/submitted/HK261_R2_sau_doi_chieu_2026-11-30.xlsx), [S2](../../../../../manuscript/sn_computer_science/supplement_s2_eligibility.csv) và [bảng khóa HKF–R](../coordinator/key.csv). Ghép đủ 136 mã HKF duy nhất. Phát hiện 6 hồ sơ khác quyết định (mỗi chiều 3) và 9 hồ sơ cùng loại nhưng khác mã chính.
- 15/15 PDF khớp SHA-256 với khóa và S2. Trang dưới đây là **trang vật lý PDF, đếm từ 1**. Trích xuất từng trang bằng pypdf 6.21.4; kiểm tra ảnh trang gốc các đoạn có vấn đề bố cục hoặc bản chữ trích xuất (R0007 tr. 1–2, R0036 tr. 4, R0063 tr. 15, R0113 tr. 8, R0157 tr. 6, R0223 tr. 7, R0373 tr. 12).
- Áp dụng [giao thức HK261 P03 và P06](../../../../protocol_restart.md). E2 kiểm tra hệ đa UAV trong thiết lập đánh giá. E3 áp dụng cả cho phân công hoặc điều phối rõ ràng các yêu cầu/tài nguyên suy luận. E4 kiểm tra kết quả đánh giá của phương pháp. E7 xét đúng loại và phiên bản báo cáo. Khi có nhiều tiêu chí thực sự không đạt, ghi một mã chính theo E5 → E6 → E1 → E7 → E2 → E3 → E4. Mã E ở dòng S2/R2 nghĩa là loại. Các dòng “Nhận xét đối chiếu PDF” bảo toàn nhận xét kỹ thuật của lượt rà trước khi tác giả chốt.
- Đây là đối chiếu hỗ trợ tác giả phân xử theo PRISMA 2020 mục 5, 8 và 16b. Hai cột S2/R2 ghi giá trị gốc khi đối chiếu tệp; tác giả đã chốt cả 15 hồ sơ theo R1 trong hai lượt chat ngày 30/11/2026. S2, R2, bản thảo và PRISMA vẫn giữ 46 đưa vào, 90 loại, 0 chờ.

## Khác quyết định (6)

### R0036 · HKF-121

Wider Eyes in the Sky: Scene-Adaptive Video Analytics in Low-Altitude Surveillance Networks

- S2 **INCLUDE** · R2 **E3** (dòng Excel 14). Vị trí ghi trong R2: 4–5,10–12 III System Description; A System Model; VI Performance Evaluation.
- [PDF đã đối chiếu](../../../../fulltext_retrieval/pdf/R0036.pdf) · trang 4–5, 10–12.
- **Tác giả chốt đưa vào theo R1.** Nhiều luồng video UAV dùng chung dịch vụ phát hiện tại mặt đất. Hệ thống điều phối tài nguyên tính toán suy luận dùng chung và có đánh giá mô phỏng. PDF trang 4 theo phiếu R1. [Phiếu R1, dòng 139](../R1/submitted/HK261_phieu_sang_loc_doc_lap_R1_136_filled.xlsx).
- Nhận xét đối chiếu PDF trước khi chốt. §III, Hình 1 và §VI nối lựa chọn đoạn video theo từng UAV, phân bổ tài nguyên chung và suy luận YOLOv5 tại biên. Thử nghiệm bao phủ/dung lượng dùng dữ liệu camera và thiết lập mô phỏng vùng phủ. Lượt rà xem điều phối chung luồng yêu cầu suy luận là bằng chứng E3.

### R0157 · HKF-117

E2AR: An Energy-Efficient Augmented Reality Framework for Collaborative Multi-Drone Systems

- S2 **E3** · R2 **INCLUDE** (dòng Excel 27). Vị trí ghi trong R2: 1,4–6 Trang ACM; §3.2, Fig. 4; §4.1–4.2, Figs. 6–8.
- [PDF đã đối chiếu](../../../../fulltext_retrieval/pdf/R0157.pdf) · trang 4–6.
- **Tác giả chốt loại E3 theo R1.** Tác giả xác nhận trong chat ngày 30/11/2026 (“chốt theo ý tôi”) sau khi xem ý kiến hai bên. R1 ghi ở dòng 98 rằng đường dữ liệu dùng cho hiển thị AR chưa xác lập việc chia sẻ tác vụ suy luận hoặc đặc trưng trung gian. R2 đọc trang 4–6 theo hướng phân vai suy luận. Quyết định giữ E3 áp dụng cho hồ sơ này. [Phiếu R1, dòng 98](../R1/submitted/HK261_phieu_sang_loc_doc_lap_R1_136_filled.xlsx).

### R0063 · HKF-130

A cognitive synergetic hierarchical framework for UAV swarm combat via speculative inference and role-decoupled reinforcement learning

- S2 **INCLUDE** · R2 **E3** (dòng Excel 28). Vị trí ghi trong R2: 5–9,11–18 §4 Methodology; §5.1 và các thí nghiệm/ablation.
- [PDF đã đối chiếu](../../../../fulltext_retrieval/pdf/R0063.pdf) · trang 11, 15, 17.
- **Tác giả chốt đưa vào theo R1.** R1 xác định bài mô tả phân chia suy luận qua các tầng tính toán và đánh giá trong mô phỏng đa UAV. PDF trang 8 theo phiếu R1. [Phiếu R1, dòng 38](../R1/submitted/HK261_phieu_sang_loc_doc_lap_R1_136_filled.xlsx).
- Nhận xét đối chiếu PDF trước khi chốt. §5.1.1 mô tả việc triển khai suy luận trên nhiều tầng tính toán. §5.3.1, Bảng 7 và §5.4.2 trình bày đánh giá chế độ phối hợp và các đối chứng. Lượt rà xem bố trí qua các tầng tính toán là bằng chứng E3.

### R0232 · HKF-133

Object Recognition Offloading in Augmented Reality Assisted UAV-UGV Systems

- S2 **E2** · R2 **INCLUDE** (dòng Excel 63). Vị trí ghi trong R2: 1,3–5 ACM Reference Format; §3.1–3.2; §4–4.1.
- [PDF đã đối chiếu](../../../../fulltext_retrieval/pdf/R0232.pdf) · trang 2–5.
- **Tác giả chốt loại E2 theo R1.** Bài chuyển một phần xử lý nhận dạng, nhưng thiết lập được đánh giá có một UAV và một phương tiện mặt đất. PDF trang 3 theo phiếu R1. [Phiếu R1, dòng 119](../R1/submitted/HK261_phieu_sang_loc_doc_lap_R1_136_filled.xlsx).
- Nhận xét đối chiếu PDF trước khi chốt. Hình 1 vẽ bối cảnh nhiều UAV–UGV. §§3–4 và Bảng 1–3 thử đường xử lý một luồng nhận dạng tới máy biên và so các nền tảng phần cứng; chưa thấy thử nghiệm hoặc phân tích kiến trúc đa UAV như một hệ thống.

### R0113 · HKF-050

A Neuromorphic Spiking Neural Network-Based Continual Learning Framework for Energy-Efficient Edge Intelligence in Autonomous UAV Swarm Navigation

- S2 **E3** · R2 **INCLUDE** (dòng Excel 89). Vị trí ghi trong R2: 1,6–10 Methodology, công thức quyết định và sơ đồ; Implementation and Results; Table 1.
- [PDF đã đối chiếu](../../../../fulltext_retrieval/pdf/R0113.pdf) · trang 7–9, 12–13.
- **Tác giả chốt loại E3 theo R1.** Tác giả xác nhận trong cùng lượt chat ngày 30/11/2026. R1 ghi ở dòng 112 rằng bài mô tả trao đổi embedding, nhưng phần triển khai hoặc ablation chưa xác định thao tác suy luận ở phía nhận thực sự dùng embedding truyền sang. [Phiếu R1, dòng 112](../R1/submitted/HK261_phieu_sang_loc_doc_lap_R1_136_filled.xlsx).

### R0223 · HKF-029

Outdoor Multi-UAV Collaborative Task Planning System Based on Multi-Agent and Improved PPO Algorithm

- S2 **INCLUDE** · R2 **E3** (dòng Excel 119). Vị trí ghi trong R2: 2–5 Methods; Experiments; Fig. 4.
- [PDF đã đối chiếu](../../../../fulltext_retrieval/pdf/R0223.pdf) · trang 3–5, 7.
- **Tác giả chốt đưa vào theo R1.** Thí nghiệm đa UAV so sánh các kiến trúc xử lý, gồm nhận thức và suy luận chỉ dẫn. §3 mô tả DNN nhận thức trên UAV. PDF trang 7 theo phiếu R1. [Phiếu R1, dòng 101](../R1/submitted/HK261_phieu_sang_loc_doc_lap_R1_136_filled.xlsx).
- Nhận xét đối chiếu PDF trước khi chốt. §3.2, Hình 3 mô tả điều phối mô-đun nhận thức và phản hồi. §4.2, Hình 7 và Bảng 2 so sánh các cách tổ chức thực thi trong mô phỏng.

## Cùng loại, khác mã lý do chính (9)

### R0384 · HKF-119

SUB-PLAY: Adversarial Policies against Partially Observed Multi-Agent Reinforcement Learning Systems

- S2 **E2** · R2 **E3** (dòng Excel 24). Vị trí ghi trong R2: 4–10 Problem Formulation; Methodology; Evaluation.
- [PDF đã đối chiếu](../../../../fulltext_retrieval/pdf/R0384.pdf) · trang 1, 7.
- **Tác giả chốt loại E7 theo R1.** Tệp được đánh giá là bản tiền ấn phẩm. Thực nghiệm dùng các môi trường đa tác tử tổng quát. PDF trang 1 theo phiếu R1. [Phiếu R1, dòng 31](../R1/submitted/HK261_phieu_sang_loc_doc_lap_R1_136_filled.xlsx).
- Nhận xét đối chiếu PDF trước khi chốt. Trang 1 có dấu arXiv v4 năm 2026 và dẫn DOI bản ACM năm 2024. §5.1 trang 7 của tệp đang lưu đánh giá môi trường mô phỏng đa tác tử tổng quát, không thiết lập hệ đa UAV. DOI xác nhận bản ACM xuất bản; chưa đối chiếu §5.1 của chính bản ACM. [Metadata Crossref](https://api.crossref.org/works/10.1145/3658644.3670293).

### R0271 · HKF-015

Detection and Tracking of Drone Swarms using LiDAR

- S2 **E3** · R2 **E2** (dòng Excel 36). Vị trí ghi trong R2: 7–10 Fig. 10; thí nghiệm LiSWARM.
- [PDF đã đối chiếu](../../../../fulltext_retrieval/pdf/R0271.pdf) · trang 4, 7–10.
- **Tác giả chốt loại E3 theo R1.** UAV là đối tượng được LiDAR theo dõi. R1 chưa thấy đánh giá thực thi suy luận giữa UAV và cũng dẫn §5, trang 7 trong ô lý do. PDF trang 4 theo phiếu R1. [Phiếu R1, dòng 136](../R1/submitted/HK261_phieu_sang_loc_doc_lap_R1_136_filled.xlsx).
- Nhận xét đối chiếu PDF trước khi chốt. §3.2/Hình 4 và thiết lập thực địa ở Hình 10 cho thấy đàn UAV là đối tượng LiDAR theo dõi và bộ phân loại chạy phía máy chủ. Lượt rà đề xuất E2 vì UAV là đối tượng quan sát.

### R0170 · HKF-120

A Secure and Intelligent Data Sharing Scheme for UAV-Assisted Disaster Rescue

- S2 **E3** · R2 **E7** (dòng Excel 48). Vị trí ghi trong R2: 1,3–5,10–12 Dấu arXiv v1; III Network Model; phần ước lượng Q; VI.A.
- [PDF đã đối chiếu](../../../../fulltext_retrieval/pdf/R0170.pdf) · trang 1, 10–11.
- **Tác giả chốt loại E3 theo R1.** CNN xấp xỉ chính sách định giá tài nguyên; phần chia sẻ dữ liệu và chuyển tải chưa mô tả suy luận nơ-ron phân tán. PDF trang 10 theo phiếu R1. [Phiếu R1, dòng 78](../R1/submitted/HK261_phieu_sang_loc_doc_lap_R1_136_filled.xlsx).
- Nhận xét đối chiếu PDF trước khi chốt. Trang 1 nhận diện arXiv v1. §V.C/Bảng II cho thấy CNN phục vụ quyết định chuyển tải; E3 là ứng viên cho loại kỹ thuật nếu đúng bản IEEE xác nhận thiết lập đó và E2 được thỏa. Lượt rà nêu E7 cho PDF arXiv đang lưu. [Hồ sơ xuất bản IEEE](https://doi.org/10.1109/TNET.2022.3226458).

### R0238 · HKF-124

A Method for Dynamic Knowledge Graph and Two-Stage Subgraph Matching for Pattern Recognition and Risk Assessment in Situation Awareness

- S2 **E2** · R2 **E3** (dòng Excel 77). Vị trí ghi trong R2: 3–6 Phương pháp khớp đồ thị; Experimental Analysis.
- [PDF đã đối chiếu](../../../../fulltext_retrieval/pdf/R0238.pdf) · trang 4–5.
- **Tác giả chốt loại E2 theo R1.** UAV là thực thể trong kịch bản. Đồ thị tri thức dùng quy tắc định sẵn để nhận dạng kịch bản. PDF trang 4 theo phiếu R1. [Phiếu R1, dòng 113](../R1/submitted/HK261_phieu_sang_loc_doc_lap_R1_136_filled.xlsx).
- Nhận xét đối chiếu PDF trước khi chốt. §§5–6.2 dùng các tình huống tiếp cận của nhiều UAV làm mẫu cho bài toán ghép đồ thị/phân loại tập trung. Mẫu dữ liệu đa UAV chưa xác lập việc đánh giá một hệ suy luận đa UAV. E3 là lý do phụ của lượt rà.

### R0246 · HKF-084

SkySCALE: A Radio Tomographic Approach Towards Scaling UAV Network Deployments

- S2 **E2** · R2 **E3** (dòng Excel 85). Vị trí ghi trong R2: 2–4,7–9 Thiết kế SkyScale; Performance Evaluation.
- [PDF đã đối chiếu](../../../../fulltext_retrieval/pdf/R0246.pdf) · trang 6–8.
- **Tác giả chốt loại E2 theo R1.** Một UAV làm nền tảng thu vết đo cho chụp cắt lớp vô tuyến và mô hình đường bay. PDF trang 6 theo phiếu R1. [Phiếu R1, dòng 21](../R1/submitted/HK261_phieu_sang_loc_doc_lap_R1_136_filled.xlsx).
- Nhận xét đối chiếu PDF trước khi chốt. §4.1 mô tả một UAV thí nghiệm; §§4.2–5 dùng vết đo để đánh giá lập bản đồ môi trường vô tuyến và vị trí.

### R0308 · HKF-075

Needle in a Haystack: Tracking UAVs from Massive Noise in Real-World 5G-A Base Station Data

- S2 **E7** · R2 **E2** (dòng Excel 100). Vị trí ghi trong R2: 4–11 Quy trình lọc và theo dõi điểm; Evaluation.
- [PDF đã đối chiếu](../../../../fulltext_retrieval/pdf/R0308.pdf) · trang 1, 8–11.
- **Tác giả chốt loại E3 theo R1.** UAV được hạ tầng cảm biến theo dõi. R1 ghi nhận tệp được giao là bản arXiv và tình trạng xuất bản phản biện chưa được xác minh tại thời điểm rà. PDF trang 7 theo phiếu R1. [Phiếu R1, dòng 73](../R1/submitted/HK261_phieu_sang_loc_doc_lap_R1_136_filled.xlsx).
- Nhận xét đối chiếu PDF trước khi chốt. Tệp lưu có dấu arXiv; các thử nghiệm theo dõi UAV từ trạm mặt đất. Đã xác lập bản ACM MobiSys 2026 và bản có imprint ACM công khai. Lượt rà nêu E7 cho tệp arXiv và E2 là ứng viên nếu đánh giá bản hội nghị. [Metadata Crossref](https://api.crossref.org/works/10.1145/3745756.3809186) · [Bản tác giả lưu có imprint ACM](https://hechenming.github.io/assets/pdf/BSense.pdf).

### R0007 · HKF-009

CIOFL: Collaborative Inference-Based Online Federated Learning for UAV Object Detection

- S2 **E4** · R2 **E7** (dòng Excel 112). Vị trí ghi trong R2: 1–2 Trang đầu và Abstract; §III, Figs. 3–4.
- [PDF đã đối chiếu](../../../../fulltext_retrieval/pdf/R0007.pdf) · trang 1–2 (in 258–259).
- **Tác giả chốt loại E4 theo R1.** Suy luận phối hợp tạo nhãn cho dữ liệu học; các phép so sánh đánh giá huấn luyện. R1 ghi cần bằng chứng về loại ấn phẩm. PDF trang 2 theo phiếu R1. [Phiếu R1, dòng 130](../R1/submitted/HK261_phieu_sang_loc_doc_lap_R1_136_filled.xlsx).
- Nhận xét đối chiếu PDF trước khi chốt. PDF hai trang có kiến trúc và kết quả liên quan đến quá trình học. Chương trình hội nghị xếp đúng báo cáo ở phiên Poster & Demo; CFP xác nhận dạng công bố extended abstract. Lượt rà đề xuất E7 theo loại tài liệu và ghi E4 là lý do phụ. [Chương trình IEEE MASS 2022](https://sites.google.com/view/ieee-mass-2022/program/technical-sessions) · [CFP chính thức](https://sites.google.com/view/ieee-mass-2022/authors/call-for-posters-and-demos).

### R0317 · HKF-098

De-RPOTA: Decentralized Learning With Resource Adaptation and Privacy Preservation Through Over-the-Air Computation

- S2 **E2** · R2 **E3** (dòng Excel 126). Vị trí ghi trong R2: 3–5,10–12 Mô hình học phi tập trung; V.A–B Experiments.
- [PDF đã đối chiếu](../../../../fulltext_retrieval/pdf/R0317.pdf) · trang 3, 10–11.
- **Tác giả chốt loại E2 theo R1.** Phương pháp phân tán huấn luyện bằng tổng hợp qua sóng. R1 chưa thấy thiết lập đánh giá suy luận phối hợp của UAV. PDF trang 3 theo phiếu R1. [Phiếu R1, dòng 54](../R1/submitted/HK261_phieu_sang_loc_doc_lap_R1_136_filled.xlsx).
- Nhận xét đối chiếu PDF trước khi chốt. Mô hình hệ thống dùng client mạng tổng quát; phần đánh giá dùng các bài toán học trên MNIST/CIFAR. E3 là lý do phụ của lượt rà vì phương pháp đánh giá huấn luyện phân tán.

### R0373 · HKF-107

Auto-UIT: Automating UAV Inspection Trajectory by Recognizing Pylon Structure from 3D Point Cloud

- S2 **E3** · R2 **E2** (dòng Excel 138). Vị trí ghi trong R2: 4–6,9–12 Problem Formulation; Performance Evaluation; Case Study.
- [PDF đã đối chiếu](../../../../fulltext_retrieval/pdf/R0373.pdf) · trang 11–12.
- **Tác giả chốt loại E2 theo R1.** Bài xử lý đám mây điểm khảo sát để sinh quỹ đạo kiểm tra. R1 chưa thấy đánh giá đội UAV phối hợp thực hiện các khâu hay yêu cầu suy luận. PDF trang 4 theo phiếu R1. [Phiếu R1, dòng 59](../R1/submitted/HK261_phieu_sang_loc_doc_lap_R1_136_filled.xlsx).
- Nhận xét đối chiếu PDF trước khi chốt. §§8.1–8.2, Hình 17 mô tả triển khai dịch vụ kiểm tra với bốn trạm UAV, nhưng lập quỹ đạo và suy luận ảnh xử lý tập trung theo nhiệm vụ. Lượt rà nêu hai cách xác định đơn vị đánh giá. Ở cấp dịch vụ triển khai có thể dùng E3. Ở cấp nhiệm vụ đơn UAV có thể dùng E2.

## Kết quả tác giả chốt

Ngày 30/11/2026, sau khi xem hai phiếu, tác giả yêu cầu ghi 13 quyết định còn lại theo R1. Cùng với R0157 và R0113 đã chốt trước đó, cả 15 hồ sơ đã có xác nhận của tác giả trong chat. Việc ghi nhận này giữ nguyên phiên bản PDF đã đối chiếu và giữ nguyên hồ sơ chính thức.

Trong 13 quyết định mới, có 3 đưa vào và 10 loại. Cả 13 trạng thái đưa vào/loại trùng S2. Ba mã lý do chính ghi theo R1 khác S2 đang khóa.

| Hồ sơ | Mã tác giả chốt theo R1 | Mã trong S2 đang khóa |
|---|---|---|
| R0384 · HKF-119 | E7 | E2 |
| R0308 · HKF-075 | E3 | E7 |
| R0373 · HKF-107 | E2 | E3 |

Ba khác biệt này liên quan đến khả năng truy vết lý do loại theo PRISMA 2020 mục 16b. Chúng được lưu trong báo cáo đối chiếu. Việc cập nhật lý do loại trong S2 hoặc bản thảo cần tác giả cho phép riêng. R2, S2 và luồng PRISMA 46 đưa vào, 90 loại, 0 chờ giữ nguyên.

## Cập nhật S2 sau xác nhận của tác giả

Ngày 30/11/2026, tác giả xác nhận áp dụng ba mã lý do trong cột R1 ở trên. S2 hiện ghi R0384 là E7, R0308 là E3 và R0373 là E2. [Nhật ký cập nhật lý do](../../../../../manuscript/sn_computer_science/s2_author_reason_updates.csv) ghi mã trước và sau, dòng phiếu R1 và vị trí nguồn. Với R0308, E3 là lý do chính tác giả chốt theo phạm vi kỹ thuật của bản PDF arXiv đã đọc. Hồ sơ ACM 2026 được ghi riêng và chưa dùng để thay bản PDF đó. Trạng thái của cả 136 toàn văn và luồng PRISMA 46 đưa vào, 90 loại, 0 chờ giữ nguyên.
