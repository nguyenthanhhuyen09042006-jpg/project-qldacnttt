# 01. QUAN HỆ PHỤ THUỘC VÀ THỜI LƯỢNG

## 1. Thông tin chung

- **Dự án:** Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên.
- **Nhóm:** Nhóm 05 – 66HTTT2.
- **Thời gian kế hoạch:** 30/11/2026–02/01/2027 (34 ngày lịch).
- **Cơ sở:** File 02 TH3 – Bảng ước lượng PERT theo WBS cấp 3.
- **Quy ước CPM:** 4 giờ làm việc hiệu quả/người/ngày; lịch 7 ngày/tuần; quan hệ Finish-to-Start (FS) là mặc định.
- **Đơn vị:** E tính bằng person-hours; Duration tính bằng ngày lịch theo quy ước CPM.

## 2. Phân biệt nỗ lực và thời lượng

TH3 có 34 gói WBS cấp 3 và 02 công việc ẩn, tổng E = 180 person-hours. Quỹ dự phòng là 27 giờ (15%), tổng kế hoạch gồm dự phòng là 207 giờ.

- **Person-hours** là tổng nỗ lực lao động của các thành viên.
- **Duration** là khoảng thời gian lịch để hoàn thành một hoạt động.
- Không được cộng Duration của mọi hoạt động để suy ra thời gian dự án vì nhiều hoạt động có thể chạy song song.

Để lập mô hình CPM thống nhất, bài thực hành dùng quy ước quy đổi cơ sở:

$$
Duration_i = \frac{E_i}{4}
$$

Công thức trên giả định mỗi hoạt động được lập lịch theo một đơn vị năng lực tương đương 1 người làm 4 giờ hiệu quả/ngày. Với công việc có nhiều thành viên cùng tham gia, đây là quy đổi kế hoạch ban đầu, không tự động chia thời lượng cho số người. Nếu nhóm tổ chức làm song song thực tế, cần cập nhật Duration theo lịch phân công và kiểm tra lại CPM.

## 3. Bảng hoạt động và quan hệ phụ thuộc

Quan hệ FS: công việc tiền nhiệm phải hoàn thành trước khi công việc kế tiếp bắt đầu. Các tiền nhiệm dưới đây là mô hình logic đề xuất để lập CPM, cần được nhóm xác nhận theo cách triển khai thực tế.

| Mã | Tên hoạt động | Phụ trách theo TH3 | E (giờ) | Duration (ngày) | Tiền nhiệm FS |
|---|---|---|---:|---:|---|
| 1.1 | Xây dựng tổng quan và mục tiêu dự án | Huyền | 4 | 1,00 | – |
| 1.2 | Xác định tuyên bố phạm vi, WBS và ma trận RACI | Huyền (phối hợp 4 TV) | 6 | 1,50 | 1.1 |
| 1.3 | Lập kế hoạch tiến độ, theo dõi và điều phối nhóm | Huyền | 3 | 0,75 | 1.2 |
| 1.4 | Quản lý rủi ro và tổng hợp báo cáo dự án | Huyền | 3 | 0,75 | 1.2 |
| 2.1 | Khảo sát nhu cầu quản lý và tìm kiếm tài liệu | Thủy | 6 | 1,50 | 1.1 |
| 2.2 | Nghiên cứu NLP, Embedding và Semantic Search | Thủy (Hưng hỗ trợ) | 12 | 3,00 | 2.1 |
| 2.3 | Nghiên cứu phương pháp gợi ý tài liệu học tập | Thủy (Khải hỗ trợ) | 8 | 2,00 | 2.1 |
| 2.4 | Phân tích, đặc tả yêu cầu chức năng và phi chức năng | Thủy | 6 | 1,50 | 2.1, 2.2, 2.3 |
| 3.1 | Thiết kế kiến trúc tổng thể hệ thống | Hưng | 4 | 1,00 | 2.4 |
| 3.2 | Thiết kế CSDL và cấu trúc lưu trữ ngữ nghĩa | Hưng (Khải hỗ trợ) | 5 | 1,25 | 3.1 |
| 3.3 | Thiết kế giao diện người dùng (UI/UX Wireframe) | Thủy | 3 | 0,75 | 2.4 |
| 3.4 | Thiết kế API và luồng xử lý tìm kiếm, gợi ý | Hưng | 5 | 1,25 | 3.1, 3.2 |
| 4.1.1 | Đăng ký và đăng nhập | Thủy | 4 | 1,00 | 3.2, 3.3, 3.4 |
| 4.1.2 | Quản lý thông tin cá nhân | Thủy | 2 | 0,50 | 4.1.1 |
| 4.1.3 | Quản lý tài khoản sinh viên | Huyền | 4 | 1,00 | 4.1.1 |
| 4.2.1 | Tải lên tài liệu | Hưng | 5 | 1,25 | 3.2, 3.4 |
| 4.2.2 | Phân loại theo môn học, chủ đề | Khải | 3 | 0,75 | 4.2.1, 5.1 |
| 4.2.3 | Xem, tải xuống, cập nhật và xóa tài liệu | Hưng | 6 | 1,50 | 4.2.1, 4.1.1 |
| 4.3.1 | Tìm kiếm bằng từ khóa | Hưng | 4 | 1,00 | 4.2.1, 3.4 |
| 4.3.2 | Tìm kiếm bằng câu hỏi tự nhiên | Hưng | 6 | 1,50 | 2.2, 3.4, 4.3.1 |
| 4.3.3 | Tìm tài liệu theo mức độ liên quan ngữ nghĩa | Hưng | 10 | 2,50 | 4.3.2, 3.2 |
| 4.4.1 | Gợi ý theo môn học | Khải | 3 | 0,75 | 4.2.2 |
| 4.4.2 | Gợi ý theo chủ đề quan tâm | Khải | 3 | 0,75 | 4.2.2, 4.1.2 |
| 4.4.3 | Gợi ý dựa trên lịch sử tìm kiếm | Khải | 6 | 1,50 | 4.3.2, 4.1.2 |
| 4.5.1 | Quản lý tài khoản (Quản trị hệ thống) | Huyền | 3 | 0,75 | 4.1.1 |
| 4.5.2 | Kiểm duyệt tài liệu | Huyền | 3 | 0,75 | 4.2.1, 4.5.1 |
| 4.5.3 | Quản lý danh mục tài liệu | Huyền | 4 | 1,00 | 4.2.2, 4.5.1 |
| 5.1 | Thu thập, chuẩn hóa và phân loại bộ tài liệu mẫu | Khải | 6 | 1,50 | 2.4 |
| 5.2 | Kiểm thử chức năng cho 5 nhóm chức năng | Khải | 8 | 2,00 | 4.1.2, 4.1.3, 4.2.3, 4.3.1, 4.3.2, 4.3.3, 4.4.1, 4.4.2, 4.4.3, 4.5.1, 4.5.2, 4.5.3, HID-02 |
| 5.3 | Đánh giá hiệu quả tìm kiếm ngữ nghĩa và gợi ý | Khải | 6 | 1,50 | 5.1, 4.3.3, 4.4.1, 4.4.2, 4.4.3, HID-02 |
| 5.4 | Khắc phục lỗi và lập báo cáo kiểm thử | Khải (Hưng sửa lỗi kỹ thuật) | 4 | 1,00 | 5.2, 5.3 |
| 6.1 | Đóng gói và triển khai phiên bản MVP | Huyền (Hưng hỗ trợ kỹ thuật) | 6 | 1,50 | 5.4 |
| 6.2 | Hoàn thiện tài liệu kỹ thuật và hướng dẫn sử dụng | Huyền | 4 | 1,00 | 6.1 |
| 6.3 | Chuẩn bị báo cáo tổng kết, slide và demo nghiệm thu | Huyền (cả 4 TV) | 5 | 1,25 | 6.2 |
| HID-02 | Tích hợp hệ thống và sửa lỗi phát sinh | Cả 4 TV | 5 | 1,25 | 4.1.2, 4.1.3, 4.2.3, 4.3.3, 4.4.3, 4.5.3 |

### Công việc ẩn HID-01

HID-01 – Họp nhóm định kỳ và đồng bộ GitHub Projects có E = 5 person-hours, gồm 4 buổi rà soát tiến độ và cập nhật Board/Table. Đây là công việc lặp lại xuyên suốt dự án (recurring/hammock activity), không phải một hoạt động tuần tự chỉ diễn ra một lần. Vì vậy, HID-01 được theo dõi riêng trên Gantt và không đưa vào chuỗi CPM tuần tự để tránh làm sai đường găng.

## 4. Kiểm tra tổng E theo PERT

| Nhóm công việc | Tổng E (giờ) |
|---|---:|
| 1.0 Khởi tạo và quản lý dự án | 16 |
| 2.0 Nghiên cứu và phân tích yêu cầu | 32 |
| 3.0 Thiết kế hệ thống và dữ liệu | 17 |
| 4.0 Phát triển hệ thống | 66 |
| 5.0 Dữ liệu, kiểm thử và đánh giá | 24 |
| 6.0 Triển khai và bàn giao | 15 |
| HID-01 và HID-02 | 10 |
| **Tổng nỗ lực cơ bản** | **180** |
| Dự phòng 15% | 27 |
| **Tổng kế hoạch gồm dự phòng** | **207** |

## 5. Nhận xét

Bảng hoạt động giữ nguyên 34 WBS cấp 3 và 2 công việc ẩn của TH3. Tổng E vẫn là 180 person-hours, không cộng 27 giờ dự phòng vào Duration cơ sở của từng hoạt động. Dự phòng được quản lý riêng ở cấp dự án. Thời lượng CPM được quy đổi từ E theo quy ước 4 giờ/ngày; các quan hệ tiền nhiệm là cơ sở lập mạng và cần được nhóm xác nhận trước khi nộp.
