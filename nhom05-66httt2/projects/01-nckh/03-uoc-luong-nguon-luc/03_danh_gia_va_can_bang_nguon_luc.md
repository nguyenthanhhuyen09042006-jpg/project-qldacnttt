# 3. ĐÁNH GIÁ VÀ CÂN BẰNG NGUỒN LỰC

> **Rà soát BTL #36 (28/12/2026):** Baseline MVP 30/11/2026–02/01/2027 (34 ngày lịch); BTL 28/12/2026–14/01/2027; thi 15/01/2027. Kế hoạch hiệu chỉnh chờ PM xác nhận, không phải kết quả thực tế.

## 3.1. Capacity và Demand

- 19 giờ/tuần/người, 34 ngày, Focus Factor 0,75. Gross 92,29h/người; effective 69,21h/người; nhóm 276,86h.
- Base Demand 180h; dự phòng 27h; tổng 207h; còn 69,86h. Utilization cơ bản 65,02%; kể dự phòng 74,77%.

## 3.2. Cân bằng

Thay 400h và phương án cũ 48–43–48–41. Theo assignee trước điều chuyển 48–31–44–57h; đổi đầu mối E #30 từ Khải sang Thủy (8h), #34 từ Huyền sang Thủy (4h); assignees thực tế giữ nguyên. PM cần xác nhận.

| Thành viên | Issues đầu mối | E WBS | HID | E tổng | Utilization | E + 15% | Utilization gồm dự phòng |
|---|---|---:|---:|---:|---:|---:|---:|
| Huyền | #2, #4, #5, #15, #16, #20, #26, #27, #28, #33, #35 | 41 | 3 | 44 | 63,57% | 50,60 | 73,11% |
| Thủy | #6, #8, #9, #12, #23, #24, #30, #34 | 41 | 2 | 43 | 62,13% | 49,45 | 71,44% |
| Hưng | #7, #10, #13, #14, #19, #22 | 41 | 3 | 44 | 63,57% | 50,60 | 73,11% |
| Khải | #3, #11, #17, #18, #21, #25, #29, #31, #32 | 47 | 2 | 49 | 70,79% | 56,35 | 81,41% |
| **Nhóm** | 34 | 170 | 10 | 180 | 65,02% | 207 | 74,77% |

Tất cả dưới Capacity kể cả dự phòng. File Task04 mô phỏng tải 4h/ngày, 14,25h/tuần/người, tuần cuối theo 6 ngày; không phải bảng chấm công.

## 3.4. Đánh giá Skill Gap và kế hoạch khắc phục

Điểm Skill Matrix ở File 01 là đánh giá dự kiến, cần thành viên xác nhận. Mức yêu cầu tối thiểu trong bảng là 3/5.

| Kỹ năng | Thành viên có khoảng cách kỹ năng | Rủi ro đối với dự án | Biện pháp |
|---|---|---|---|
| ReactJS/UI | Huyền, Khải | Khó hỗ trợ chỉnh sửa giao diện | Pair Work với Thủy/Hưng; giao tác vụ giao diện nhỏ |
| Backend API/FastAPI | Huyền, Thủy, Khải | Phụ thuộc Hưng khi tích hợp và xử lý API | Hưng hướng dẫn chạy API, đọc Swagger, request/response; Khải thực hành |
| CSDL/vector | Huyền, Thủy | Khó hỗ trợ truy vấn và xử lý lỗi dữ liệu | Hưng/Khải hướng dẫn schema, metadata và truy vấn |
| NLP/Embedding | Huyền, Thủy, Khải | Khó thay thế Hưng ở xử lý ngữ nghĩa | Hưng hướng dẫn quy trình; Khải thực hành chunking và đánh giá kết quả |
| Thuật toán gợi ý | Huyền, Thủy | Khó điều chỉnh logic gợi ý | Khải hướng dẫn quy tắc và cách đánh giá |
| Kiểm thử | Hưng | Thiếu người hỗ trợ kiểm thử độc lập | Khải hướng dẫn Test Case, Postman và quy trình ghi nhận lỗi |

### Cách kiểm tra hiệu quả đào tạo

1. Người hướng dẫn trình bày quy trình và làm mẫu một tác vụ.
2. Người học tự thực hiện lại trên môi trường dự án.
3. Nhóm kiểm tra kết quả bằng checklist hoặc một tình huống thử.
4. Ghi nhận ngày thực hiện, người hướng dẫn, người học và kết quả.
5. Chỉ đánh dấu đã có người dự phòng khi người đó tự thực hiện được các bước cơ bản.

## 3.5. Phân tích SPOF và kế hoạch dự phòng

SPOF (Single Point of Failure) là điểm phụ thuộc vào một cá nhân hoặc một nguồn lực mà khi không sẵn sàng có thể làm gián đoạn gói công việc.

| Khu vực | Người chính | Người dự phòng | Mức rủi ro | Phương án giảm thiểu |
|---|---|---|---|---|
| Backend API/FastAPI | Hưng | Khải sau đào tạo; Huyền hỗ trợ tài liệu và vận hành | Cao | Pair Work, tài liệu API, hướng dẫn chạy và kiểm thử endpoint |
| NLP/Embedding/Semantic Search | Hưng | Khải hỗ trợ dữ liệu và đánh giá | Cao | Chia sẻ pipeline, lưu cấu hình/mô hình, hướng dẫn chạy lại bộ truy vấn |
| Phân tích nghiệp vụ | Thủy | Huyền | Thấp | Lưu yêu cầu, sơ đồ và lịch sử quyết định |
| UI/Wireframe | Thủy, Hưng | Người còn lại trong hai thành viên | Thấp | Thống nhất component, lưu file thiết kế và hướng dẫn |
| CSDL/vector | Hưng, Khải | Khải/Hưng phối hợp | Thấp | Rà soát schema, script tạo bảng và quy trình sao lưu |
| Kiểm thử | Khải | Huyền, Thủy ở mức kiểm thử cơ bản | Thấp | Chuẩn hóa Test Case, mẫu báo lỗi và checklist |

**Ưu tiên xử lý:** Backend API/FastAPI và NLP/Embedding là hai khu vực có SPOF cao nhất. Người dự phòng là phương án giảm rủi ro, không đồng nghĩa có thể thay thế hoàn toàn chuyên môn của người chính.

## 3.6. Kế hoạch theo dõi và kiểm soát nguồn lực

| Nội dung theo dõi | Cách thực hiện | Tần suất | Người chịu trách nhiệm |
|---|---|---|---|
| Giờ kế hoạch và giờ thực tế | Cập nhật Estimate/Actual hoặc ghi nhận thời gian trong GitHub Projects/Issue | Sau mỗi phiên làm việc | Từng thành viên; Huyền tổng hợp |
| Tiến độ WBS | Cập nhật Todo → In Progress → In Review → Done, liên kết Issue và commit/PR; chỉ Done sau review và nghiệm thu. Theo dõi lịch CPM/Gantt mô hình riêng với mốc Project thực tế; cập nhật mốc dự báo sau Change Request, giữ lịch sử gốc | Ít nhất 2 lần/tuần | Huyền |
| Skill Gap | Kiểm tra tác vụ thực hành và cập nhật mức kỹ năng | Sau mỗi buổi đào tạo hoặc khi đổi nhiệm vụ | Người hướng dẫn và người học |
| SPOF/Backup | Kiểm tra người dự phòng có thể chạy lại quy trình | Sau mỗi lần chuyển giao | Hưng, Khải và Huyền |
| Thiết bị | Hoàn tất kiểm kê cấu hình 3 máy còn lại | Trước khi triển khai/tích hợp | Chủ sở hữu thiết bị |
| Rủi ro và dự phòng | Theo dõi mức sử dụng 27 giờ dự phòng; ghi rõ lý do sử dụng | Hàng tuần | Huyền |

### Ngưỡng cần xem xét lại kế hoạch

- Một WBS có giờ thực tế vượt ước lượng M hoặc có nguy cơ vượt P: đánh giá nguyên nhân và cập nhật dự báo.
- Một thành viên có dự báo (E + phần dự phòng được phân bổ) vượt **69,2142857h** khả dụng trong 34 ngày, hoặc vượt 14,25h/tuần hiệu dụng (tuần cuối 6 ngày: tối đa 12h theo mô hình Gantt): cảnh báo PM, điều chuyển công việc hoặc điều chỉnh phạm vi qua Change Request; cập nhật đồng thời PERT, Gantt, Estimate và BAC. Không dùng ngưỡng 100h/người của phương án capacity 400h cũ.
- Người chính của Backend/NLP không thể tiếp tục: kích hoạt phương án Backup và ưu tiên MVP tối thiểu.
- Phát sinh chi phí tiền mặt: cập nhật dự toán, xin ý kiến nhóm trước khi sử dụng.
- Nếu tổng nỗ lực dự báo vượt 180 giờ cơ bản hoặc dự phòng 27 giờ có nguy cơ không đủ: cập nhật File 02, File 03 và File 04 đồng thời.


## 3.7. Kết luận

Capacity 276,86h; tổng 207h; dư 69,86h. Không khẳng định Skill Gap đã xử lý nếu thiếu minh chứng thực tế.
