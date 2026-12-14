# WBS 1.4 – QUẢN LÝ RỦI RO VÀ TỔNG HỢP BÁO CÁO DỰ ÁN

## 1. THÔNG TIN CHUNG

- **Tên dự án:** Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên.
- **Mã WBS:** 1.4
- **Giai đoạn:** GĐ1 – Khởi tạo và Quản lý dự án.
- **Người phụ trách:** Nguyễn Thanh Huyền – Project Manager (A/R).
- **Thời gian thực hiện dự án:** 30/11/2026 – 02/01/2027.
- **Ngày lập tài liệu:** 14/12/2026.

### 1.1. Phân công trách nhiệm

| Thành viên | Vai trò | Trách nhiệm |
|---|---|---|
| Nguyễn Thanh Huyền | PM – A/R | Trực tiếp quản lý rủi ro, theo dõi và tổng hợp báo cáo dự án. |
| Vũ Thu Thủy | BA – C | Tham vấn về nghiệp vụ và yêu cầu dự án. |
| Trần Viết Hưng | Technical Developer – C | Tham vấn về rủi ro kỹ thuật. |
| Bùi Đình Quang Khải | Data & Testing – C | Tham vấn về dữ liệu và kiểm thử. |

## 2. MỤC ĐÍCH VÀ PHẠM VI QUẢN LÝ RỦI RO

### 2.1. Mục đích

Quản lý rủi ro nhằm nhận diện sớm những yếu tố có thể ảnh hưởng đến tiến độ, chất lượng và kết quả thực hiện dự án. Qua đó, nhóm xây dựng các biện pháp phòng ngừa, phương án xử lý và cơ chế theo dõi để hạn chế tác động tiêu cực.

### 2.2. Phạm vi

Tập trung vào các nhóm rủi ro chính:

- Rủi ro kỹ thuật: NLP, embedding, tìm kiếm ngữ nghĩa và tích hợp hệ thống.
- Rủi ro dữ liệu: thiếu tài liệu, dữ liệu sai định dạng hoặc chất lượng không đồng đều.
- Rủi ro tiến độ: chậm hoàn thành công việc, phát sinh nhiệm vụ và khó khăn trong phối hợp.
- Rủi ro kiểm thử: chức năng chưa đáp ứng yêu cầu hoặc phát sinh lỗi.
- Rủi ro quản lý: tài liệu thiếu thống nhất, cập nhật chậm hoặc thiếu minh chứng.

## 3. PHƯƠNG PHÁP ĐÁNH GIÁ RỦI RO

### 3.1. Thang điểm đánh giá

Mỗi rủi ro được đánh giá theo hai tiêu chí:

**Khả năng xảy ra (P):**

| Điểm | Mức đánh giá | Mô tả |
|---|---|---|
| 1 | Rất thấp | Khó có khả năng xảy ra |
| 2 | Thấp | Ít có khả năng xảy ra |
| 3 | Trung bình | Có thể xảy ra |
| 4 | Cao | Khả năng xảy ra tương đối lớn |
| 5 | Rất cao | Khả năng xảy ra rất lớn |

**Mức độ ảnh hưởng (I):**

| Điểm | Mức đánh giá | Mô tả |
|---|---|---|
| 1 | Không đáng kể | Ảnh hưởng rất nhỏ |
| 2 | Nhẹ | Có thể khắc phục nhanh |
| 3 | Trung bình | Ảnh hưởng đến một phần công việc |
| 4 | Nghiêm trọng | Ảnh hưởng đáng kể đến tiến độ hoặc chất lượng |
| 5 | Rất nghiêm trọng | Có thể ảnh hưởng đến mục tiêu hoặc kết quả dự án |

### 3.2. Công thức tính điểm

**Điểm rủi ro = Khả năng xảy ra (P) × Mức độ ảnh hưởng (I)**

| Điểm rủi ro | Phân loại | Hướng xử lý |
|---|---|---|
| 1–4 | Thấp | Theo dõi định kỳ |
| 5–9 | Trung bình | Có biện pháp kiểm soát |
| 10–16 | Cao | Ưu tiên phòng ngừa và xử lý |
| 17–25 | Rất cao | Cần theo dõi sát và ưu tiên xử lý |

## 4. DANH MỤC VÀ ĐÁNH GIÁ RỦI RO

Các điểm số dưới đây là đánh giá ban đầu phục vụ lập kế hoạch, cần được cập nhật khi có thông tin thực tế.

| Mã | Nội dung rủi ro | P | I | Điểm | Mức độ |
|---|---|---:|---:|---:|---|
| R01 | Phương pháp NLP hoặc tìm kiếm ngữ nghĩa cho kết quả chưa chính xác. | 4 | 5 | 20 | Rất cao |
| R02 | Dữ liệu tài liệu đầu vào thiếu, không đồng nhất hoặc sai định dạng. | 4 | 4 | 16 | Cao |
| R03 | Khó khăn trong quá trình tiền xử lý văn bản tiếng Việt. | 3 | 4 | 12 | Cao |
| R04 | Công việc phát sinh làm ảnh hưởng đến tiến độ dự án. | 4 | 4 | 16 | Cao |
| R05 | Tích hợp các thành phần hệ thống gặp lỗi hoặc không tương thích. | 3 | 4 | 12 | Cao |
| R06 | Kết quả kiểm thử chưa đáp ứng yêu cầu chất lượng. | 3 | 4 | 12 | Cao |
| R07 | Thành viên chậm hoàn thành nhiệm vụ hoặc phối hợp chưa hiệu quả. | 3 | 4 | 12 | Cao |
| R08 | Tài liệu dự án thiếu cập nhật hoặc lưu trữ chưa thống nhất. | 3 | 3 | 9 | Trung bình |

## 5. KẾ HOẠCH PHÒNG NGỪA VÀ ỨNG PHÓ RỦI RO

| Mã | Biện pháp phòng ngừa | Phương án xử lý |
|---|---|---|
| R01 | Nghiên cứu, thử nghiệm phương pháp NLP phù hợp; xác định tiêu chí đánh giá kết quả tìm kiếm. | Điều chỉnh phương pháp xử lý, tối ưu thuật toán hoặc sử dụng phương án tìm kiếm đơn giản hơn để bảo đảm MVP. |
| R02 | Xây dựng tiêu chuẩn dữ liệu; kiểm tra định dạng, nội dung và tính đầy đủ của tài liệu. | Làm sạch, chuẩn hóa dữ liệu; loại bỏ tài liệu không hợp lệ và bổ sung dữ liệu thay thế. |
| R03 | Thử nghiệm trước với dữ liệu tiếng Việt; lựa chọn công cụ và thư viện hỗ trợ phù hợp. | Điều chỉnh quy trình tiền xử lý, bổ sung bước chuẩn hóa văn bản và kiểm tra lại kết quả. |
| R04 | Theo dõi tiến độ trên GitHub Projects; chia nhỏ nhiệm vụ và kiểm tra các mốc hoàn thành. | Sắp xếp lại thứ tự ưu tiên, điều phối nguồn lực và tập trung hoàn thành các chức năng MVP. |
| R05 | Thống nhất giao diện kết nối giữa các thành phần; kiểm thử từng chức năng trước khi tích hợp. | Xác định thành phần gây lỗi, phối hợp xử lý và kiểm thử tích hợp lại. |
| R06 | Xây dựng bộ tiêu chí kiểm thử; thực hiện kiểm thử thường xuyên trong quá trình phát triển. | Ghi nhận lỗi, phân loại mức độ ưu tiên và yêu cầu sửa lỗi trước khi nghiệm thu. |
| R07 | Phân công rõ người phụ trách, thời hạn và kết quả đầu ra; trao đổi tiến độ định kỳ. | Trao đổi với thành viên, điều chỉnh phân công và hỗ trợ xử lý nhiệm vụ bị chậm. |
| R08 | Thống nhất cấu trúc thư mục, quy tắc đặt tên file và thông điệp commit. | Rà soát lịch sử Git, bổ sung tài liệu còn thiếu và cập nhật lại repository. |

## 6. THEO DÕI VÀ CẬP NHẬT RỦI RO

### 6.1. Nguyên tắc theo dõi

- Nguyễn Thanh Huyền chịu trách nhiệm quản lý và cập nhật danh mục rủi ro.
- Các thành viên chủ động thông báo khi phát hiện rủi ro thuộc phạm vi chuyên môn.
- Rủi ro mức cao và rất cao cần được ưu tiên xem xét.
- Điểm đánh giá được điều chỉnh khi có thay đổi về khả năng xảy ra hoặc mức độ ảnh hưởng.
- Tình trạng xử lý phải được ghi nhận để phục vụ báo cáo.

### 6.2. Nhật ký theo dõi rủi ro

| Ngày cập nhật | Mã rủi ro | Tình trạng | Nội dung cập nhật | Người cập nhật |
|---|---|---|---|---|
| 14/12/2026 | R01–R08 | Đã nhận diện, chờ theo dõi thực tế | Lập danh mục và đánh giá rủi ro ban đầu. | Nguyễn Thanh Huyền |

*Các lần cập nhật tiếp theo cần ghi nhận theo tình hình thực tế. Không đánh dấu rủi ro đã xử lý nếu chưa có minh chứng.*

### 6.3. Mẫu cập nhật khi phát sinh rủi ro

| Nội dung | Thông tin |
|---|---|
| Mã rủi ro | |
| Ngày phát hiện | |
| Mô tả tình huống | |
| Nguyên nhân | |
| Mức độ ảnh hưởng thực tế | |
| Biện pháp xử lý | |
| Người phụ trách | |
| Kết quả xử lý | |
| Trạng thái | |

## 7. TỔNG HỢP VÀ BÁO CÁO QUẢN LÝ DỰ ÁN

### 7.1. Nội dung tổng hợp

Báo cáo quản lý rủi ro cần tổng hợp các nội dung:

- Danh mục các rủi ro đã nhận diện.
- Kết quả đánh giá khả năng xảy ra và mức độ ảnh hưởng.
- Các biện pháp phòng ngừa và phương án xử lý.
- Tình trạng theo dõi, cập nhật và kết quả xử lý.
- Những vấn đề còn tồn tại và kiến nghị đối với nhóm.

### 7.2. Tình hình tại thời điểm lập tài liệu

Tại ngày 14/12/2026, nhóm đã xây dựng danh mục rủi ro ban đầu, đánh giá mức độ và đề xuất biện pháp phòng ngừa, xử lý.

Các rủi ro trong danh mục hiện là rủi ro dự kiến, chưa được xác nhận là sự cố đã xảy ra. Việc theo dõi và cập nhật tiếp tục được thực hiện trong thời gian còn lại của dự án.

### 7.3. Báo cáo bàn giao dự án

Khi kết thúc dự án, PM tổng hợp:

1. Danh mục rủi ro ban đầu và các rủi ro phát sinh.
2. Lịch sử thay đổi mức độ đánh giá.
3. Các biện pháp đã triển khai và kết quả xử lý.
4. Những rủi ro còn tồn tại tại thời điểm bàn giao.
5. Các khuyến nghị nhằm hạn chế rủi ro trong quá trình phát triển tiếp theo.

## 8. KIỂM SOÁT VÀ LƯU TRỮ HỒ SƠ

- Tài liệu được lưu trong repository của Nhóm 05.
- Các thay đổi phải được cập nhật thông qua Git.
- Tài liệu cần được rà soát khi có thay đổi về phạm vi, tiến độ hoặc kỹ thuật.
- PM chịu trách nhiệm kiểm tra tính đầy đủ và thống nhất của hồ sơ.

**Đường dẫn lưu trữ:**

`nhom05-66httt2/projects/01-nckh/docs/wbs_1.4_quan_ly_rui_ro_va_tong_hop_bao_cao_du_an.md`

## 9. KẾT LUẬN

Việc quản lý rủi ro giúp nhóm chủ động nhận diện các yếu tố có thể ảnh hưởng đến quá trình thực hiện dự án, đặc biệt là các vấn đề liên quan đến kỹ thuật NLP, dữ liệu tài liệu và tiến độ.

Nguyễn Thanh Huyền chịu trách nhiệm chính trong việc quản lý, theo dõi và tổng hợp báo cáo. Các thành viên còn lại tham gia tư vấn theo chuyên môn được phân công.

Tài liệu được cập nhật trong suốt vòng đời dự án và sử dụng làm cơ sở phục vụ công tác quản lý, kiểm soát và bàn giao dự án.
