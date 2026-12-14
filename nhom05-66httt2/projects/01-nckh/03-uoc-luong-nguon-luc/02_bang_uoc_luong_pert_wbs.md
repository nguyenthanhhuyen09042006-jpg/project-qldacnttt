# 2. BẢNG ƯỚC LƯỢNG NGUỒN LỰC PERT THEO WBS CẤP 3 VÀ DỰ TOÁN

## 2.1. Thông tin chung

- **Tên dự án:** Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên.
- **Nhóm thực hiện:** Nhóm 05 – 66HTTT2 (`nhom05-66httt2`).
- **Học phần:** Quản Lý Dự Án Công Nghệ Thông Tin (QLDACNTT).
- **Nhóm trưởng:** Nguyễn Thanh Huyền.
- **Người phụ trách tài liệu:** Bùi Đình Quang Khải.
- **Giảng viên hướng dẫn:** Đỗ Oanh Cường.
- **Thời gian thực hiện dự án:** 30/11/2026 – 02/01/2027.
- **Thời lượng lập kế hoạch:** 34 ngày theo lịch.
- **Số lượng thành viên:** 04.
- **Thời gian khả dụng của mỗi thành viên:** 19 giờ/tuần.
- **Focus Factor:** 0.75.
- **Quỹ giờ khả dụng mỗi thành viên:** Khoảng 69.21 giờ.
- **Tổng quỹ giờ khả dụng toàn nhóm:** Khoảng 276.86 giờ.

### Cơ sở xác định quỹ giờ khả dụng

Mỗi thành viên đã xác nhận có thể dành khoảng 19 giờ mỗi tuần cho dự án. Quỹ giờ khả dụng được tính theo công thức:

```text
Quỹ giờ khả dụng mỗi thành viên
= 19 × (34 / 7) × 0.75
≈ 69.21 giờ

Tổng quỹ giờ khả dụng toàn nhóm
= 69.21 × 4
≈ 276.86 giờ
```

Trong đó, Focus Factor 0.75 được sử dụng để phản ánh tỷ lệ thời gian thực tế có thể tập trung cho công việc dự án sau khi đã tính đến các hoạt động học tập, trao đổi, sinh hoạt và những gián đoạn khác.

### Tài liệu đối chiếu

- `03_wbs_phan_ra_cong_viec.md`: Cấu trúc phân rã công việc WBS.
- `04_raci_va_kiem_soat_pham_vi.md`: Ma trận trách nhiệm RACI.
- `02_tuyen_bo_pham_vi.md`: Tuyên bố phạm vi dự án.
- `02-github-projects/02_bang_anh_xa_wbs_issues.md`: Bảng ánh xạ WBS với GitHub Issues (`#2`–`#35`).
- `01_co_cau_va_nang_luc_nguon_luc.md`: Cơ cấu và năng lực nguồn lực.
- `03_danh_gia_va_can_bang_nguon_luc.md`: Đánh giá và cân bằng nguồn lực.
- `04_checklist_kiem_tra_uoc_luong.md`: Checklist kiểm tra ước lượng.

---

## 2.2. Phương pháp và quy ước ước lượng PERT

### 2.2.1. Phương pháp áp dụng

Nhóm sử dụng phương pháp ước lượng Bottom-Up kết hợp PERT 3 điểm để xác định nỗ lực cần thiết cho từng gói công việc WBS cấp 3.

Mỗi gói công việc được ước lượng theo ba mức:

- **O (Optimistic):** Ước lượng trong điều kiện thuận lợi.
- **M (Most Likely):** Ước lượng có khả năng xảy ra cao nhất.
- **P (Pessimistic):** Ước lượng trong điều kiện phát sinh khó khăn.

Đơn vị tính là giờ công lao động (person-hours).

### 2.2.2. Công thức tính toán

Giờ công kỳ vọng:

```text
E = (O + 4 × M + P) / 6
```

Độ lệch chuẩn:

```text
sigma = (P - O) / 6
```

Phương sai của toàn dự án:

```text
Var = Tổng(sigma_i²)
```

Độ lệch chuẩn của toàn dự án:

```text
sigma_dự_án = sqrt(Var)
```

Các giá trị E và sigma được tính trực tiếp từ O, M, P. Kết quả được trình bày với tối thiểu hai chữ số thập phân khi cần thiết.

### 2.2.3. Phạm vi ước lượng

Phạm vi ước lượng bao gồm:

- 34 gói công việc WBS cấp 3, từ mã 1.1 đến 6.3.
- 02 hạng mục công việc ẩn gồm HID-01 và HID-02.

Tổng cộng có 36 hạng mục được đưa vào bảng ước lượng.

Các gói công việc phải giữ đúng mã WBS, tên và nội dung theo tài liệu WBS gốc. Việc phân công được đối chiếu với bảng ánh xạ WBS – GitHub Issues trong TH2.

Không đưa các công việc nằm ngoài phạm vi dự án vào bảng ước lượng.

### 2.2.4. Quy ước đánh giá mức độ bất định

| Độ lệch chuẩn sigma | Mức cảnh báo | Ý nghĩa |
| :--- | :--- | :--- |
| sigma <= 0.33 | Thấp | Công việc tương đối rõ ràng, ít biến động |
| 0.34 <= sigma <= 0.67 | Trung bình | Có thể phát sinh một số điều chỉnh |
| 0.68 <= sigma <= 1.00 | Trung bình – Cao | Cần theo dõi tiến độ và chất lượng |
| sigma > 1.00 | Cao | Cần theo dõi sát và có phương án dự phòng |

### 2.2.5. Nguyên tắc phân bổ nguồn lực

- Phân công căn cứ vào vai trò, năng lực và bảng ánh xạ WBS – GitHub Issues trong TH2.
- Mỗi gói công việc có một người phụ trách chính; thành viên hỗ trợ được ghi chú riêng.
- Khi điều chỉnh phân công để cân bằng tải, phải cập nhật thống nhất ở bảng PERT, bảng đánh giá nguồn lực và GitHub Projects.
- Tổng giờ công phân bổ cho mỗi thành viên không được vượt quỹ giờ khả dụng.
- Công việc ẩn được ước lượng và phân bổ riêng, không bỏ sót trong tổng nỗ lực dự án.

---

## 2.3. Bảng ước lượng PERT 3 điểm cho các gói công việc WBS cấp 3

### 2.3.1. Bảng ước lượng chi tiết

| Mã WBS | Issue | Gói công việc | Người phụ trách | O | M | P | E (giờ) | sigma | Cảnh báo | Cơ sở ước lượng (Basis of Estimates) |
| :---: | :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| 1.1 | #2 | Xây dựng tổng quan và mục tiêu dự án | Huyền | 3 | 4 | 5 | 4.00 | 0.33 | Thấp | Xây dựng bối cảnh, mục tiêu SMART, đối tượng sử dụng và 5 nhóm chức năng MVP. |
| 1.2 | #3 | Xác định tuyên bố phạm vi, WBS và ma trận RACI | Huyền (phối hợp 4 TV) | 4 | 6 | 8 | 6.00 | 0.67 | Trung bình | Hoàn thiện tài liệu phạm vi, 34 gói WBS, ma trận RACI và quy trình kiểm soát thay đổi. |
| 1.3 | #4 | Lập kế hoạch tiến độ, theo dõi và điều phối nhóm | Huyền | 2 | 3 | 4 | 3.00 | 0.33 | Thấp | Thiết lập GitHub Projects, 34 Issues, bảng theo dõi và các mốc tiến độ. |
| 1.4 | #5 | Quản lý rủi ro và tổng hợp báo cáo dự án | Huyền | 2 | 3 | 4 | 3.00 | 0.33 | Thấp | Nhận diện rủi ro kỹ thuật, dữ liệu, tiến độ và tổng hợp hồ sơ dự án. |
| 2.1 | #6 | Khảo sát nhu cầu quản lý và tìm kiếm tài liệu của sinh viên | Thủy | 4 | 6 | 8 | 6.00 | 0.67 | Trung bình | Khảo sát nhu cầu sinh viên CNTT/HTTT và tổng hợp khó khăn trong quản lý, tìm kiếm tài liệu. |
| 2.2 | #7 | Nghiên cứu kỹ thuật NLP, Embedding và Semantic Search | Thủy (Hưng hỗ trợ) | 8 | 12 | 16 | 12.00 | 1.33 | Cao | Nghiên cứu mô hình Embedding tiếng Việt/đa ngôn ngữ và cơ chế tìm kiếm tương đồng ngữ nghĩa. |
| 2.3 | #8 | Nghiên cứu phương pháp gợi ý tài liệu học tập thông minh | Thủy (Khải hỗ trợ) | 6 | 8 | 10 | 8.00 | 0.67 | Trung bình | Nghiên cứu gợi ý theo môn học, chủ đề quan tâm và lịch sử tìm kiếm. |
| 2.4 | #9 | Phân tích, đặc tả yêu cầu chức năng và phi chức năng (MVP) | Thủy | 4 | 6 | 8 | 6.00 | 0.67 | Trung bình | Đặc tả 5 nhóm chức năng, phân quyền Sinh viên/Quản trị viên và yêu cầu phi chức năng. |
| 3.1 | #10 | Thiết kế kiến trúc tổng thể hệ thống | Hưng | 3 | 4 | 5 | 4.00 | 0.33 | Thấp | Thiết kế sơ đồ kiến trúc ReactJS – FastAPI – CSDL – thành phần xử lý ngữ nghĩa. |
| 3.2 | #11 | Thiết kế cơ sở dữ liệu và cấu trúc lưu trữ ngữ nghĩa | Hưng (Khải hỗ trợ) | 3 | 5 | 7 | 5.00 | 0.67 | Trung bình | Thiết kế ERD, bảng dữ liệu và cấu trúc lưu trữ vector Embedding. |
| 3.3 | #12 | Thiết kế giao diện người dùng (UI/UX Wireframe) | Thủy | 2 | 3 | 4 | 3.00 | 0.33 | Thấp | Thiết kế wireframe các màn hình đăng nhập, tài liệu, tìm kiếm, gợi ý và quản trị. |
| 3.4 | #13 | Thiết kế API và luồng xử lý tìm kiếm, gợi ý | Hưng | 3 | 5 | 7 | 5.00 | 0.67 | Trung bình | Đặc tả RESTful API và luồng trích xuất nội dung, tạo Embedding, truy vấn và gợi ý. |
| 4.1.1 | #14 | Đăng ký và đăng nhập | Thủy (Hưng hỗ trợ) | 3 | 4 | 5 | 4.00 | 0.33 | Thấp | Xây dựng luồng đăng ký, đăng nhập, xác thực phiên và phân quyền cơ bản. |
| 4.1.2 | #15 | Quản lý thông tin cá nhân | Thủy | 1 | 2 | 3 | 2.00 | 0.33 | Thấp | Xây dựng chức năng xem và cập nhật họ tên, lớp, ngành học, chủ đề quan tâm. |
| 4.1.3 | #16 | Quản lý tài khoản sinh viên | Huyền | 3 | 4 | 5 | 4.00 | 0.33 | Thấp | Quản lý hồ sơ sinh viên, trạng thái tài khoản và chức năng đổi mật khẩu. |
| 4.2.1 | #17 | Tải lên tài liệu | Hưng | 3 | 5 | 7 | 5.00 | 0.67 | Trung bình | Xây dựng chức năng tải PDF/DOCX/PPTX, kiểm tra định dạng và lưu trữ tài liệu. |
| 4.2.2 | #18 | Phân loại theo môn học, chủ đề | Khải | 2 | 3 | 4 | 3.00 | 0.33 | Thấp | Gắn nhãn, phân loại tài liệu theo môn học, chủ đề và định dạng. |
| 4.2.3 | #19 | Xem, tải xuống, cập nhật và xóa tài liệu | Hưng | 4 | 6 | 8 | 6.00 | 0.67 | Trung bình | Xây dựng chức năng xem chi tiết, tải xuống, chỉnh sửa và xóa tài liệu theo quyền sở hữu. |
| 4.3.1 | #20 | Tìm kiếm bằng từ khóa | Hưng | 3 | 4 | 5 | 4.00 | 0.33 | Thấp | Tìm kiếm theo tiêu đề, mô tả, môn học và từ khóa trong tài liệu. |
| 4.3.2 | #21 | Tìm kiếm bằng câu hỏi tự nhiên | Hưng | 4 | 6 | 8 | 6.00 | 0.67 | Trung bình | Xử lý câu hỏi tiếng Việt và chuyển truy vấn thành vector Embedding. |
| 4.3.3 | #22 | Tìm tài liệu theo mức độ liên quan về ngữ nghĩa | Hưng | 6 | 10 | 14 | 10.00 | 1.33 | Cao | Tính độ tương đồng cosine, xếp hạng kết quả và tinh chỉnh mức độ liên quan. |
| 4.4.1 | #23 | Gợi ý theo môn học | Khải | 2 | 3 | 4 | 3.00 | 0.33 | Thấp | Lọc và đề xuất tài liệu thuộc môn học người dùng đang theo dõi hoặc xem. |
| 4.4.2 | #24 | Gợi ý theo chủ đề quan tâm | Khải | 2 | 3 | 4 | 3.00 | 0.33 | Thấp | Đối chiếu chủ đề quan tâm của người dùng với nhãn chủ đề tài liệu. |
| 4.4.3 | #25 | Gợi ý dựa trên lịch sử tìm kiếm | Khải | 4 | 6 | 8 | 6.00 | 0.67 | Trung bình | Phân tích lịch sử truy vấn và đề xuất tài liệu có nội dung liên quan. |
| 4.5.1 | #26 | Quản lý tài khoản | Huyền | 2 | 3 | 4 | 3.00 | 0.33 | Thấp | Xây dựng chức năng quản trị xem danh sách, khóa/mở và phân quyền tài khoản. |
| 4.5.2 | #27 | Kiểm duyệt tài liệu | Huyền | 2 | 3 | 4 | 3.00 | 0.33 | Thấp | Xây dựng luồng xem xét, phê duyệt hoặc từ chối tài liệu do sinh viên tải lên. |
| 4.5.3 | #28 | Quản lý danh mục tài liệu | Huyền | 3 | 4 | 5 | 4.00 | 0.33 | Thấp | Xây dựng chức năng thêm, sửa, xóa và chuẩn hóa danh mục môn học, chủ đề. |
| 5.1 | #29 | Thu thập, chuẩn hóa và phân loại bộ tài liệu mẫu | Khải | 4 | 6 | 8 | 6.00 | 0.67 | Trung bình | Thu thập khoảng 40–60 tài liệu mẫu và chuẩn hóa nội dung, thông tin mô tả. |
| 5.2 | #30 | Kiểm thử chức năng cho 5 nhóm chức năng hệ thống | Khải | 6 | 8 | 10 | 8.00 | 0.67 | Trung bình | Xây dựng khoảng 30–40 Test Case và kiểm tra các luồng Sinh viên/Quản trị viên. |
| 5.3 | #31 | Đánh giá hiệu quả tìm kiếm ngữ nghĩa và gợi ý tài liệu | Khải | 3 | 6 | 9 | 6.00 | 1.00 | Trung bình – Cao | So sánh tìm kiếm từ khóa và tìm kiếm ngữ nghĩa, đánh giá độ phù hợp của kết quả gợi ý. |
| 5.4 | #32 | Khắc phục lỗi và lập báo cáo kiểm thử | Khải (Hưng hỗ trợ sửa lỗi) | 2 | 4 | 6 | 4.00 | 0.67 | Trung bình | Ghi nhận lỗi, phối hợp sửa lỗi và hoàn thiện báo cáo kiểm thử. |
| 6.1 | #33 | Đóng gói và triển khai phiên bản MVP | Huyền (Hưng hỗ trợ) | 4 | 6 | 8 | 6.00 | 0.67 | Trung bình | Cấu hình môi trường Frontend, Backend, cơ sở dữ liệu và kiểm tra khả năng khởi chạy MVP. |
| 6.2 | #34 | Hoàn thiện tài liệu kỹ thuật và hướng dẫn sử dụng | Huyền (Hưng hỗ trợ) | 3 | 4 | 5 | 4.00 | 0.33 | Thấp | Viết hướng dẫn cài đặt, khởi chạy mã nguồn và sử dụng hệ thống. |
| 6.3 | #35 | Chuẩn bị báo cáo tổng kết, slide và demo nghiệm thu | Huyền (cả 4 TV phối hợp) | 3 | 5 | 7 | 5.00 | 0.67 | Trung bình | Tổng hợp báo cáo, thiết kế slide và chuẩn bị kịch bản demo 5 nhóm chức năng. |
| HID-01 | — | Công việc ẩn: Họp nhóm định kỳ và đồng bộ GitHub Projects | Cả 4 thành viên | 3 | 5 | 7 | 5.00 | 0.67 | Trung bình | Dự kiến 4 buổi rà soát tiến độ, trao đổi và cập nhật trạng thái công việc. |
| HID-02 | — | Công việc ẩn: Tích hợp hệ thống và sửa lỗi phát sinh | Cả 4 thành viên | 3 | 5 | 7 | 5.00 | 0.67 | Trung bình | Dự phòng thời gian kết nối các module và xử lý lỗi phát sinh khi tích hợp. |
| **TỔNG** | **#2–#35** | **34 gói WBS cấp 3 + 02 công việc ẩn** | **04 thành viên** | **119** | **180** | **241** | **180.00** | **3.73 (dự án)** | — | **Tổng nỗ lực cơ bản: 180 giờ.** |

### 2.3.2. Phân bổ công việc ẩn

Hai công việc ẩn được đưa vào để phản ánh các hoạt động cần thiết nhưng không được thể hiện thành gói WBS cấp 3 riêng.

| Mã | Công việc ẩn | Thành viên | Giờ công phân bổ |
| :---: | :--- | :--- | :---: |
| HID-01 | Họp nhóm và đồng bộ GitHub Projects | Nguyễn Thanh Huyền | 2 |
| HID-01 | Họp nhóm và đồng bộ GitHub Projects | Vũ Thu Thủy | 1 |
| HID-01 | Họp nhóm và đồng bộ GitHub Projects | Trần Viết Hưng | 1 |
| HID-01 | Họp nhóm và đồng bộ GitHub Projects | Bùi Đình Quang Khải | 1 |
| HID-02 | Tích hợp hệ thống và sửa lỗi phát sinh | Nguyễn Thanh Huyền | 1 |
| HID-02 | Tích hợp hệ thống và sửa lỗi phát sinh | Vũ Thu Thủy | 1 |
| HID-02 | Tích hợp hệ thống và sửa lỗi phát sinh | Trần Viết Hưng | 2 |
| HID-02 | Tích hợp hệ thống và sửa lỗi phát sinh | Bùi Đình Quang Khải | 1 |
| **Tổng** | | | **10 giờ** |

Như vậy, tổng giờ công của hai công việc ẩn là 10 giờ, được phân bổ cho cả 4 thành viên và đã được tính trong tổng nỗ lực cơ bản của dự án.

---

## 2.4. Tổng hợp ước lượng Bottom-Up theo giai đoạn WBS cấp 2

| Giai đoạn | Số gói công việc | Giờ công kỳ vọng E | Tổng sigma (`SQRT(SUM(sigma^2))`) | Tỷ trọng (%) | Nhận xét rủi ro |
| :--- | :---: | :---: | :---: | :---: | :--- |
| 1.0 Khởi tạo và Quản lý dự án | 4 | 16.00 | 0.88 | 8.89% | Rủi ro thấp; đã hoàn tất bộ hồ sơ phạm vi. |
| 2.0 Nghiên cứu và Phân tích yêu cầu | 4 | 32.00 | 1.76 | 17.78% | Bất định tập trung ở `WBS 2.2` (`sigma = 1.33` – nghiên cứu NLP/Embedding). |
| 3.0 Thiết kế hệ thống và Dữ liệu | 4 | 17.00 | 1.05 | 9.44% | Rủi ro vừa; cần chốt sớm thiết kế lưu trữ vector (`WBS 3.2`). |
| 4.0 Phát triển hệ thống | 15 | 66.00 | 2.16 | 36.67% | Bất định cao nhất ở `WBS 4.3.3` (`sigma = 1.33` – xếp hạng ngữ nghĩa). |
| 5.0 Dữ liệu thử nghiệm, Kiểm thử và Đánh giá | 4 | 24.00 | 1.53 | 13.33% | Lưu ý `WBS 5.3` (`sigma = 1.00`) khi đánh giá chất lượng tìm kiếm & gợi ý. |
| 6.0 Triển khai MVP và Bàn giao | 3 | 15.00 | 1.00 | 8.33% | Rủi ro vừa; phụ thuộc tiến độ tích hợp từ Giai đoạn 4 và 5. |
| Công việc ẩn HID-01 và HID-02 | 2 | 10.00 | 0.94 | 5.56% | Dự phòng họp điều phối tuần và xử lý lỗi tích hợp liên module. |
| **TỔNG NỖ LỰC CƠ BẢN (Base Demand)** | **36** | **180.00** | **3.73** | **100%** | **Tính theo giả định độc lập rủi ro giữa các gói công việc.** |

*Ghi chú công thức tổng hợp:* Giá trị `Tổng sigma` cho từng giai đoạn và toàn dự án áp dụng thống nhất công thức `SQRT(SUM(sigma_i^2))` dựa trên giả định các rủi ro kỹ thuật/tiến độ giữa các gói công việc là độc lập với nhau.

### 2.4.1. Quỹ dự phòng rủi ro

Nhóm trích lập quỹ dự phòng rủi ro bằng 15% tổng nỗ lực cơ bản để xử lý các tình huống phát sinh trong quá trình nghiên cứu, phát triển và kiểm thử.

```text
Contingency Reserve = Base Demand × 15%

                       = 180 × 15%

                       = 27 giờ
```

Tổng nỗ lực dự kiến:

```text
Total Demand = Base Demand + Contingency Reserve

             = 180 + 27

             = 207 giờ
```

| Hạng mục | Giờ công |
| :--- | :---: |
| Tổng nỗ lực cơ bản (Base Demand) | 180 |
| Quỹ dự phòng rủi ro (15%) | 27 |
| **Tổng nỗ lực dự kiến (Total Demand)** | **207** |

Quỹ dự phòng được quản lý riêng, không phân bổ trước vào giờ công cơ bản của từng thành viên. Việc sử dụng quỹ cần được nhóm trưởng theo dõi và ghi nhận khi có rủi ro thực tế.

### 2.4.2. Đối chiếu nỗ lực ước lượng với quỹ giờ khả dụng

Căn cứ vào thời gian khả dụng đã được các thành viên xác nhận, nhóm tiến hành đối chiếu tổng nỗ lực công việc với năng lực thực hiện trong thời gian dự án.

Quỹ giờ khả dụng được xác định như sau:

```text
Quỹ giờ khả dụng mỗi thành viên
= 19 × (34 / 7) × 0.75
≈ 69.21 giờ

Tổng quỹ giờ khả dụng toàn nhóm
= 69.21 × 4
≈ 276.86 giờ
```

Bảng phân bổ nỗ lực cơ bản theo thành viên:

| Thành viên | Vai trò | Nỗ lực cơ bản (giờ) | Quỹ giờ khả dụng (giờ) | Mức sử dụng năng lực |
| :--- | :--- | :---: | :---: | :---: |
| Nguyễn Thanh Huyền | PM / Admin Dev | 48 | 69.21 | 69.35% |
| Vũ Thu Thủy | BA / UI Wireframe | 43 | 69.21 | 62.13% |
| Trần Viết Hưng | Technical Developer | 48 | 69.21 | 69.35% |
| Bùi Đình Quang Khải | Data & Testing | 41 | 69.21 | 59.24% |
| **Tổng** | **04 thành viên** | **180** | **276.86** | **65.02%** |

Công thức xác định mức sử dụng năng lực:

```text
Mức sử dụng năng lực
= Nỗ lực cơ bản / Quỹ giờ khả dụng × 100%
```

Đối với toàn dự án:

```text
Mức sử dụng theo nỗ lực cơ bản
= 180 / 276.86 × 100%
≈ 65.02%

Mức sử dụng khi tính cả dự phòng
= 207 / 276.86 × 100%
≈ 74.77%
```

**Đánh giá:**

- Tổng nỗ lực cơ bản 180 giờ thấp hơn tổng quỹ giờ khả dụng khoảng 276.86 giờ.
- Khi tính cả 27 giờ dự phòng, tổng nhu cầu là 207 giờ, vẫn nằm trong năng lực khả dụng của nhóm.
- Không thành viên nào có khối lượng công việc cơ bản vượt quá quỹ giờ khả dụng đã xác nhận.
- Huyền và Hưng có khối lượng công việc cơ bản cao nhất, cùng 48 giờ; cần theo dõi tiến độ để tránh tập trung quá nhiều công việc vào hai thành viên này.
- Khải có 41 giờ công cơ bản, trong đó cần cân đối thời gian cho các công việc dữ liệu, kiểm thử và hỗ trợ tích hợp.
- Phần năng lực chưa sử dụng không được xem là giờ công đã cam kết. Nhóm có thể sử dụng khi cần điều chỉnh tiến độ hoặc xử lý rủi ro phát sinh.

Như vậy, xét trên tổng quỹ giờ và mức phân bổ hiện tại, kế hoạch có tính khả thi về nguồn lực nhân sự.

---

## 2.5. Ước lượng tài nguyên phi nhân sự và dự toán ngân sách

### 2.5.1. Ước lượng tài nguyên phi nhân sự

| Nhóm RBS | Hạng mục tài nguyên | Định mức ước lượng | Đơn vị | Chi phí thực tế | Nguồn cung cấp / Dự phòng |
| :--- | :--- | :--- | :--- | :---: | :--- |
| Hạ tầng, thiết bị | Máy tính cá nhân | 04 máy, RAM 8–16 GB | Máy | 0 VNĐ | Thiết bị sẵn có của thành viên |
| Hạ tầng, thiết bị | GPU Cloud xử lý Embedding | Dự kiến 0–8 giờ khi cần | Giờ GPU | 0 VNĐ | Google Colab hoặc Kaggle Free Tier |
| Phần mềm, công cụ | Công cụ quản lý và thiết kế | GitHub, GitHub Projects, VS Code, Draw.io | Tài khoản | 0 VNĐ | Phiên bản miễn phí |
| Phần mềm, công cụ | Framework và thư viện | ReactJS, FastAPI, PostgreSQL/MySQL, Sentence-Transformers | Bộ công cụ | 0 VNĐ | Công nghệ mã nguồn mở |
| Dữ liệu | Bộ tài liệu học tập mẫu | Khoảng 40–60 tệp PDF/DOCX/PPTX, dưới 1 GB | Tệp/GB | 0 VNĐ | Tài liệu học tập được phép sử dụng và dữ liệu mẫu do nhóm chuẩn bị |

**Đánh giá tính khả thi:**

- Các thành viên đã có máy tính cá nhân phục vụ phát triển và kiểm thử.
- Nhóm ưu tiên công nghệ mã nguồn mở để hạn chế chi phí bản quyền.
- Có thể sử dụng tài nguyên GPU miễn phí khi cần thử nghiệm Embedding.
- Dữ liệu mẫu được giới hạn ở quy mô MVP, tránh phát sinh chi phí lưu trữ lớn.
- Nếu dịch vụ miễn phí hết hạn mức, nhóm ưu tiên xử lý trên máy cá nhân hoặc giảm quy mô thử nghiệm thay vì sử dụng dịch vụ trả phí ngoài kế hoạch.

### 2.5.2. Dự toán chi phí nhân công quy đổi giả định

Để phản ánh giá trị nguồn lực lao động, nhóm sử dụng đơn giá nhân công giả định theo vai trò. Đây là chi phí quy đổi phục vụ lập dự toán, không phải khoản tiền nhóm phải thanh toán thực tế.

| Thành viên | Vai trò | Giờ công cơ bản | Đơn giá giả định (VNĐ/giờ) | Thành tiền giả định (VNĐ) |
| :--- | :--- | :---: | :---: | :---: |
| Nguyễn Thanh Huyền | PM / Admin Dev | 48 | 60.000 | 2.880.000 |
| Vũ Thu Thủy | BA / UI Wireframe | 43 | 60.000 | 2.580.000 |
| Trần Viết Hưng | Technical Developer | 48 | 70.000 | 3.360.000 |
| Bùi Đình Quang Khải | Data & Testing | 41 | 60.000 | 2.460.000 |
| **Tổng chi phí nhân công cơ bản** | | **180** | | **11.280.000** |

### 2.5.3. Tổng hợp ngân sách dự kiến

| Hạng mục chi phí | Cơ sở tính toán | Thành tiền giả định (VNĐ) | Thực chi (VNĐ) |
| :--- | :--- | :---: | :---: |
| Nhân công cơ bản | 180 giờ công | 11.280.000 | 0 |
| Hạ tầng, thiết bị | Thiết bị cá nhân sẵn có | 0 | 0 |
| Phần mềm, công cụ | Công cụ và framework miễn phí | 0 | 0 |
| Dữ liệu thử nghiệm | Dữ liệu mẫu được phép sử dụng | 0 | 0 |
| Dự phòng rủi ro | 15% × 11.280.000 | 1.692.000 | 0 |
| **TỔNG DỰ TOÁN** | | **12.972.000** | **0** |

**Lưu ý:** Chi phí nhân công và dự phòng là giá trị quy đổi giả định. Ngân sách tiền mặt thực tế của dự án dự kiến bằng 0 VNĐ do sử dụng thiết bị sẵn có, công cụ miễn phí và nguồn dữ liệu phù hợp.

---

## 2.6. Kết luận

Bảng ước lượng nguồn lực PERT đã bao phủ đầy đủ 34 gói công việc WBS cấp 3 và 02 công việc ẩn, bảo đảm các hạng mục cần thiết của dự án đều được xem xét trong quá trình lập kế hoạch.

Tổng nỗ lực cơ bản của dự án là **180 giờ công**. Sau khi bổ sung quỹ dự phòng rủi ro 15%, tương đương 27 giờ, tổng nỗ lực dự kiến là **207 giờ**.

Với thời gian thực hiện từ ngày 30/11/2026 đến ngày 02/01/2027, mỗi thành viên có khoảng 19 giờ/tuần và Focus Factor 0.75, quỹ giờ khả dụng ước tính của mỗi thành viên là **69.21 giờ**, tương ứng tổng năng lực toàn nhóm khoảng **276.86 giờ**.

Mức sử dụng năng lực của nhóm đạt khoảng **65.02%** đối với nỗ lực cơ bản và **74.77%** khi tính cả quỹ dự phòng. Các thành viên đều có quỹ giờ khả dụng lớn hơn khối lượng công việc cơ bản được phân bổ.

Do đó, kế hoạch ước lượng được đánh giá là **khả thi về mặt năng lực nguồn lực nhân sự**. Tuy nhiên, nhóm vẫn cần theo dõi tiến độ thực tế, đặc biệt đối với các công việc có độ bất định cao như nghiên cứu NLP, Embedding, tìm kiếm ngữ nghĩa và tích hợp hệ thống.

Kết quả ước lượng PERT là căn cứ đầu vào cho tài liệu `03_danh_gia_va_can_bang_nguon_luc.md`, đồng thời được sử dụng để cập nhật trường Estimate, thời hạn và theo dõi tải công việc trên GitHub Projects.