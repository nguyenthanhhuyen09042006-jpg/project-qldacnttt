# 3. ĐÁNH GIÁ VÀ CÂN BẰNG NGUỒN LỰC DỰ ÁN

## 3.1. Thông tin chung

- **Dự án:** Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên.
- **Nhóm:** Nhóm 05 – 66HTTT2.
- **Thời gian:** 30/11/2026 – 02/01/2027 (34 ngày, khoảng 4,86 tuần).
- **Năng lực khả dụng:** 400 person-hours.
- **Nỗ lực cơ bản theo PERT:** 180 person-hours.
- **Dự phòng:** 27 person-hours (15%).
- **Tổng kế hoạch gồm dự phòng:** 207 person-hours.

> 400 giờ là Capacity (năng lực khả dụng), 180 giờ là Base Demand (nỗ lực công việc cơ bản), 27 giờ là dự phòng. Không được coi 400 giờ là khối lượng cần làm.

## 3.2. Đánh giá mức độ phù hợp giữa năng lực và nhu cầu

### 3.2.1. So sánh Capacity và Demand

| Chỉ tiêu | Giá trị | Cách xác định |
|---|---:|---|
| Số thành viên | 4 | Huyền, Thủy, Hưng, Khải |
| Thời gian dự án | 34 ngày | 30/11/2026–02/01/2027 |
| Gross Hours/người | 133,33 giờ | Khoảng 27,45 giờ/tuần × 4,86 tuần |
| Focus Factor | 0,75 | Trừ hao do học tập, họp, gián đoạn và chuyển đổi công việc |
| Available Hours/người | 100 giờ | 133,33 × 0,75 |
| Available Hours toàn nhóm | **400 giờ** | 4 × 100 |
| Base Demand | **180 giờ** | Tổng E của 36 dòng PERT tại File 02 |
| Contingency | **27 giờ** | 15% × 180 |
| Total Planned Demand | **207 giờ** | 180 + 27 |
| Capacity còn lại | **193 giờ** | 400 − 207 |

**Nhận xét:** Tổng kế hoạch 207 giờ nhỏ hơn năng lực khả dụng 400 giờ. Nhóm có đủ năng lực thời gian ở mức tổng thể. Tuy nhiên, kết quả này không tự động chứng minh mọi thành viên đều có đủ kỹ năng; cần đánh giá đồng thời Skill Matrix, Skill Gap và SPOF.

### 3.2.2. Mức sử dụng năng lực

| Chỉ tiêu | Công thức | Kết quả |
|---|---|---:|
| Utilization theo Base Demand | 180 / 400 × 100% | 45% |
| Utilization theo Total Planned Demand | 207 / 400 × 100% | 51,75% |
| Capacity còn lại sau kế hoạch | 400 − 207 | 193 giờ |

Mức sử dụng năng lực được tính trên tổng nhóm. Khi theo dõi thực tế, nhóm cần kiểm soát cả tải từng cá nhân, không chỉ nhìn tổng giờ.

## 3.3. Phân bổ nguồn lực trước và sau cân bằng

### 3.3.1. Phân bổ trước cân bằng

| Thành viên | Vai trò | Nỗ lực trước cân bằng | Năng lực khả dụng | Utilization |
|---|---|---:|---:|---:|
| Nguyễn Thanh Huyền | PM / Admin Dev | 42 giờ | 100 giờ | 42% |
| Vũ Thu Thủy | BA / UI Wireframe | 43 giờ | 100 giờ | 43% |
| Trần Viết Hưng | Technical Dev | 48 giờ | 100 giờ | 48% |
| Bùi Đình Quang Khải | Data & QA | 47 giờ | 100 giờ | 47% |
| **Tổng** | | **180 giờ** | **400 giờ** | **45%** |

- Mức tải cao nhất: Hưng, 48%.
- Mức tải thấp nhất: Huyền, 42%.
- Chênh lệch tải: 6 điểm phần trăm.

### 3.3.2. Điều chỉnh phân bổ

Nhóm áp dụng **Resource Reallocation (điều chuyển nguồn lực)** để đưa một phần công việc phù hợp năng lực từ thành viên đang đảm nhận sang thành viên có khả năng tiếp nhận, đồng thời duy trì người có chuyên môn hỗ trợ kỹ thuật.

| Nội dung điều chỉnh | Trước | Sau | Lý do |
|---|---|---|---|
| WBS 6.1 – Đóng gói và triển khai MVP | Khải được phân bổ 6 giờ | Huyền phụ trách 6 giờ; Hưng hỗ trợ kỹ thuật | Phù hợp vai trò PM/điều phối triển khai; Hưng hỗ trợ cấu hình kỹ thuật |
| Tổng giờ của Huyền | 42 giờ | 48 giờ | Nhận thêm 6 giờ WBS 6.1 |
| Tổng giờ của Khải | 47 giờ | 41 giờ | Chuyển 6 giờ WBS 6.1 |
| Tổng giờ của Hưng | 48 giờ | 48 giờ | Giữ phần việc kỹ thuật và hỗ trợ triển khai |
| Tổng giờ của Thủy | 43 giờ | 43 giờ | Không thay đổi |

**Lưu ý:** Đây là điều chuyển trách nhiệm chính của WBS 6.1. Hưng vẫn tham gia hỗ trợ kỹ thuật; phần hỗ trợ phải được ghi nhận trong phạm vi 6 giờ của gói, tránh tính trùng giờ.

### 3.3.3. Phân bổ sau cân bằng

| Thành viên | Vai trò | Nỗ lực sau cân bằng | Năng lực khả dụng | Utilization |
|---|---|---:|---:|---:|
| Nguyễn Thanh Huyền | PM / Admin Dev | 48 giờ | 100 giờ | 48% |
| Vũ Thu Thủy | BA / UI Wireframe | 43 giờ | 100 giờ | 43% |
| Trần Viết Hưng | Technical Dev | 48 giờ | 100 giờ | 48% |
| Bùi Đình Quang Khải | Data & QA | 41 giờ | 100 giờ | 41% |
| **Tổng** | | **180 giờ** | **400 giờ** | **45%** |

- Mức tải cao nhất: 48%.
- Mức tải thấp nhất: 41%.
- Chênh lệch tải sau cân bằng: **7 điểm phần trăm**.
- Tất cả thành viên đều không vượt quá 100 giờ khả dụng.

> Việc điều chuyển này nhằm phù hợp vai trò và trách nhiệm, không phải khẳng định tải giờ đã giảm chênh lệch so với trước. Chênh lệch trước là 6 điểm phần trăm, sau là 7 điểm phần trăm; nhóm chấp nhận mức chênh lệch nhỏ này để phân công đúng vai trò và duy trì hỗ trợ kỹ thuật.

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
| Tiến độ WBS | Cập nhật trạng thái To do / In progress / Done, liên kết Issue và PR | Ít nhất 2 lần/tuần | Huyền |
| Skill Gap | Kiểm tra tác vụ thực hành và cập nhật mức kỹ năng | Sau mỗi buổi đào tạo hoặc khi đổi nhiệm vụ | Người hướng dẫn và người học |
| SPOF/Backup | Kiểm tra người dự phòng có thể chạy lại quy trình | Sau mỗi lần chuyển giao | Hưng, Khải và Huyền |
| Thiết bị | Hoàn tất kiểm kê cấu hình 3 máy còn lại | Trước khi triển khai/tích hợp | Chủ sở hữu thiết bị |
| Rủi ro và dự phòng | Theo dõi mức sử dụng 27 giờ dự phòng; ghi rõ lý do sử dụng | Hàng tuần | Huyền |

### Ngưỡng cần xem xét lại kế hoạch

- Một WBS có giờ thực tế vượt ước lượng M hoặc có nguy cơ vượt P: đánh giá nguyên nhân và cập nhật dự báo.
- Một thành viên có nguy cơ vượt 100 giờ khả dụng: điều chuyển công việc hoặc điều chỉnh phạm vi.
- Người chính của Backend/NLP không thể tiếp tục: kích hoạt phương án Backup và ưu tiên MVP tối thiểu.
- Phát sinh chi phí tiền mặt: cập nhật dự toán, xin ý kiến nhóm trước khi sử dụng.
- Nếu tổng nỗ lực dự báo vượt 180 giờ cơ bản hoặc dự phòng 27 giờ có nguy cơ không đủ: cập nhật File 02, File 03 và File 04 đồng thời.

## 3.7. Kết luận

Với năng lực khả dụng 400 giờ và tổng kế hoạch 207 giờ, nhóm có đủ năng lực thời gian ở mức tổng thể. Nỗ lực cơ bản được phân bổ sau cân bằng là Huyền 48 giờ, Thủy 43 giờ, Hưng 48 giờ và Khải 41 giờ. Nhóm điều chuyển trách nhiệm WBS 6.1 sang Huyền, Hưng hỗ trợ kỹ thuật.

Rủi ro quan trọng không nằm ở tổng số giờ mà ở sự phụ thuộc chuyên môn vào Hưng tại Backend API và NLP/Embedding. Vì vậy, nhóm cần triển khai Pair Work, Upskilling, tài liệu hóa và kiểm tra năng lực Backup. Các hoạt động học và chuyển giao được tính trong ước lượng PERT của WBS liên quan; nếu phát sinh vượt baseline, phải cập nhật lại ước lượng và kế hoạch thay vì tự ý bỏ qua.