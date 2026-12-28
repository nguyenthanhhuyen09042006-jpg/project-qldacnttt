# 1. QUAN HỆ PHỤ THUỘC VÀ THỜI LƯỢNG

> **Rà soát BTL #36 (28/12/2026):** Baseline MVP 30/11/2026–02/01/2027 (34 ngày lịch); BTL 28/12/2026–14/01/2027; thi 15/01/2027. Kế hoạch hiệu chỉnh chờ PM xác nhận, không phải kết quả thực tế.

34 gói lá WBS + HID-02 = 35 hoạt động mạng; HID-01 (5h) lặp lại theo dõi riêng. E cơ bản 180h, mạng 175h. D=E/4 ngày mô hình; 27h dự phòng không cộng vào D. FS, lag 0. Bổ sung duyệt tài liệu trước tìm kiếm, xác thực trước upload, hồ sơ cá nhân trước gợi ý, tìm kiếm ngữ nghĩa trước gợi ý lịch sử. Tích hợp chờ cả 15 gói GĐ4 và dữ liệu mẫu; QA chờ tích hợp. Finish chờ 6.3 (phụ thuộc 1.3,1.4).

| WBS | Hoạt động | Đầu mối | E (h) | D (ngày) | Tiền nhiệm FS |
|---|---|---|---:|---:|---|
| 1.1 | Xây dựng tổng quan và mục tiêu dự án | Huyền | 4 | 1,00 | — |
| 1.2 | Xác định tuyên bố phạm vi, WBS và ma trận RACI | Khải | 6 | 1,50 | 1.1 |
| 1.3 | Lập kế hoạch tiến độ, theo dõi và điều phối nhóm | Huyền | 3 | 0,75 | 1.2 |
| 1.4 | Quản lý rủi ro và tổng hợp báo cáo dự án | Huyền | 3 | 0,75 | 1.2 |
| 2.1 | Khảo sát nhu cầu quản lý và tìm kiếm tài liệu | Thủy | 6 | 1,50 | 1.1, 1.2 |
| 2.2 | Nghiên cứu NLP, Embedding và Semantic Search | Hưng | 12 | 3,00 | 2.1 |
| 2.3 | Nghiên cứu phương pháp gợi ý tài liệu học tập | Thủy | 8 | 2,00 | 2.1 |
| 2.4 | Phân tích, đặc tả yêu cầu chức năng và phi chức năng | Thủy | 6 | 1,50 | 2.1, 2.2, 2.3 |
| 3.1 | Thiết kế kiến trúc tổng thể hệ thống | Hưng | 4 | 1,00 | 2.4 |
| 3.2 | Thiết kế CSDL và cấu trúc lưu trữ ngữ nghĩa | Khải | 5 | 1,25 | 3.1 |
| 3.3 | Thiết kế giao diện người dùng (UI/UX Wireframe) | Thủy | 3 | 0,75 | 2.4 |
| 3.4 | Thiết kế API và luồng xử lý tìm kiếm, gợi ý | Hưng | 5 | 1,25 | 3.1, 3.2 |
| 4.1.1 | Đăng ký và đăng nhập | Hưng | 4 | 1,00 | 3.2, 3.3, 3.4 |
| 4.1.2 | Quản lý thông tin cá nhân | Huyền | 2 | 0,50 | 4.1.1 |
| 4.1.3 | Quản lý tài khoản sinh viên | Huyền | 4 | 1,00 | 4.1.1 |
| 4.2.1 | Tải lên tài liệu | Khải | 5 | 1,25 | 3.2, 3.4, 4.1.1 |
| 4.2.2 | Phân loại theo môn học, chủ đề | Khải | 3 | 0,75 | 4.2.1, 5.1 |
| 4.2.3 | Xem, tải xuống, cập nhật và xóa tài liệu | Hưng | 6 | 1,50 | 4.2.1, 4.1.1 |
| 4.3.1 | Tìm kiếm bằng từ khóa | Huyền | 4 | 1,00 | 4.2.1, 3.4, 4.5.2 |
| 4.3.2 | Tìm kiếm bằng câu hỏi tự nhiên | Khải | 6 | 1,50 | 2.2, 3.4, 4.3.1 |
| 4.3.3 | Tìm tài liệu theo mức độ liên quan ngữ nghĩa | Hưng | 10 | 2,50 | 4.3.2, 3.2 |
| 4.4.1 | Gợi ý theo môn học | Thủy | 3 | 0,75 | 4.2.2, 4.1.2 |
| 4.4.2 | Gợi ý theo chủ đề quan tâm | Thủy | 3 | 0,75 | 4.2.2, 4.1.2 |
| 4.4.3 | Gợi ý dựa trên lịch sử tìm kiếm | Khải | 6 | 1,50 | 4.3.2, 4.1.2, 4.3.3 |
| 4.5.1 | Quản lý tài khoản (Quản trị hệ thống) | Huyền | 3 | 0,75 | 4.1.1 |
| 4.5.2 | Kiểm duyệt tài liệu | Huyền | 3 | 0,75 | 4.2.1, 4.5.1 |
| 4.5.3 | Quản lý danh mục tài liệu | Huyền | 4 | 1,00 | 4.2.2, 4.5.1 |
| 5.1 | Thu thập, chuẩn hóa và phân loại bộ tài liệu mẫu | Khải | 6 | 1,50 | 2.4 |
| 5.2 | Kiểm thử chức năng cho 5 nhóm chức năng | Thủy | 8 | 2,00 | HID-02, 5.1 |
| 5.3 | Đánh giá hiệu quả tìm kiếm ngữ nghĩa và gợi ý | Khải | 6 | 1,50 | HID-02, 5.1 |
| 5.4 | Khắc phục lỗi và lập báo cáo kiểm thử | Khải | 4 | 1,00 | 5.2, 5.3 |
| 6.1 | Đóng gói và triển khai phiên bản MVP | Huyền | 6 | 1,50 | 5.4 |
| 6.2 | Hoàn thiện tài liệu kỹ thuật và hướng dẫn sử dụng | Thủy | 4 | 1,00 | 6.1 |
| 6.3 | Chuẩn bị báo cáo tổng kết, slide và demo nghiệm thu | Huyền | 5 | 1,25 | 6.2, 1.3, 1.4 |
| HID-02 | Tích hợp hệ thống và sửa lỗi phát sinh | Cả 4 TV | 5 | 1,25 | 4.1.2, 4.1.3, 4.2.3, 4.3.3, 4.4.3, 4.5.3, 4.1.1, 4.2.1, 4.2.2, 4.3.1, 4.3.2, 4.4.1, 4.4.2, 4.5.1, 4.5.2, 5.1 |

170h WBS + 5h HID-02 + 5h HID-01 = 180h. Khung 34 ngày, lịch có ràng buộc tải xem File 03.
