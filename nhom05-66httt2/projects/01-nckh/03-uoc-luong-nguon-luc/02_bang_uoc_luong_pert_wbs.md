# 2. BẢNG ƯỚC LƯỢNG NGUỒN LỰC PERT THEO WBS CẤP 3 VÀ DỰ TOÁN

## 2.1. Thông tin chung

- **Tên dự án:** Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên.
- **Nhóm thực hiện:** Nhóm 05 – 66HTTT2 (`nhom05-66httt2`).
- **Học phần:** Quản Lý Dự Án Công Nghệ Thông Tin.
- **Nhóm trưởng:** Nguyễn Thanh Huyền.
- **Người phụ trách tài liệu:** Bùi Đình Quang Khải.
- **Giảng viên hướng dẫn:** Đỗ Oanh Cường.
- **Thời gian thực hiện:** 30/11/2026 – 02/01/2027.
- **Thời lượng lập kế hoạch:** 34 ngày theo lịch.
- **Số lượng thành viên:** 04.
- **Thời gian khả dụng mỗi thành viên:** Khoảng 27,45 giờ/tuần.
- **Focus Factor:** 0,75.
- **Quỹ giờ khả dụng mỗi thành viên:** Khoảng 100 giờ.
- **Tổng quỹ giờ khả dụng toàn nhóm:** Khoảng 400 giờ.

### Cơ sở xác định quỹ giờ khả dụng

```text
Available Hours mỗi thành viên
= 27,45 × (34 / 7) × 0,75
≈ 100 giờ

Group Capacity
= 100 × 4
≈ 400 giờ
```

Focus Factor 0,75 phản ánh tỷ lệ thời gian thực tế có thể tập trung cho công việc dự án sau khi tính đến hoạt động học tập, trao đổi và các gián đoạn khác.

Mức 27,45 giờ/tuần/người là phương án thời gian đã được cả 04 thành viên thống nhất để hướng tới tổng quỹ giờ khả dụng khoảng 400 giờ trong 34 ngày.

### Tài liệu đối chiếu

- `03_wbs_phan_ra_cong_viec.md`: Cấu trúc phân rã công việc WBS.
- `04_raci_va_kiem_soat_pham_vi.md`: Ma trận trách nhiệm RACI.
- `02_tuyen_bo_pham_vi.md`: Tuyên bố phạm vi dự án.
- `02-github-projects/02_bang_anh_xa_wbs_issues.md`: Bảng ánh xạ WBS với GitHub Issues #2–#35.
- `01_co_cau_va_nang_luc_nguon_luc.md`: Cơ cấu và năng lực nguồn lực.
- `03_danh_gia_va_can_bang_nguon_luc.md`: Đánh giá và cân bằng nguồn lực.
- `04_checklist_kiem_tra_uoc_luong.md`: Checklist kiểm tra ước lượng.

---

## 2.2. Phương pháp và quy ước ước lượng PERT

### 2.2.1. Phương pháp áp dụng

Nhóm sử dụng phương pháp Bottom-Up kết hợp PERT 3 điểm để ước lượng nỗ lực cho từng gói công việc.

Đơn vị tính: giờ công lao động (person-hours).

- **O (Optimistic):** Thời gian thực hiện trong điều kiện thuận lợi.
- **M (Most Likely):** Thời gian có khả năng xảy ra cao nhất.
- **P (Pessimistic):** Thời gian khi xuất hiện khó khăn hoặc phải điều chỉnh.

### 2.2.2. Công thức tính toán

Giờ công kỳ vọng:

```text
E_i = (O_i + 4 × M_i + P_i) / 6
```

Độ lệch chuẩn:

```text
sigma_i = (P_i - O_i) / 6
```

Phương sai từng gói công việc:

```text
V_i = sigma_i²
    = ((P_i - O_i) / 6)²
```

Tổng giờ công kỳ vọng:

```text
E_total = SUM(E_i)
```

Tổng phương sai:

```text
V_total = SUM(V_i)
```

Độ lệch chuẩn tổng hợp:

```text
sigma_total = SQRT(SUM(V_i))
```

Nhóm giả định rủi ro giữa các gói công việc độc lập để tính độ lệch chuẩn tổng hợp. Vì vậy, không cộng tuyến tính độ lệch chuẩn của từng gói.

### 2.2.3. Quy tắc kiểm tra và làm tròn

Mỗi gói công việc phải thỏa mãn:

```text
0 < O <= M <= P
```

- E, sigma và V được trình bày tối thiểu 2 chữ số thập phân.
- Tính tổng bằng giá trị chưa làm tròn để hạn chế sai số tích lũy.
- Trường Estimate trên GitHub Projects được đối chiếu với E và làm tròn theo giờ khi công cụ chỉ hỗ trợ số nguyên.
- Không tự ý thay đổi O, M, P, E hoặc người phụ trách đã thống nhất nếu chưa có phê duyệt của nhóm trưởng.

### 2.2.4. Phạm vi ước lượng

Bảng ước lượng bao gồm:

- 34 gói công việc WBS chi tiết, ánh xạ một-một với GitHub Issues #2–#35.
- 06 nhóm công việc ẩn cần thiết để hoàn thành dự án.

Tổng cộng: **40 dòng ước lượng**.

Sáu nhóm công việc ẩn được tách riêng để thể hiện đầy đủ hoạt động hỗ trợ dự án. Những phần việc đã nằm trong nội dung và tiêu chí nghiệm thu của 34 Issues không được cộng giờ lần thứ hai.

### 2.2.5. Ngưỡng cảnh báo rủi ro

| Độ lệch chuẩn sigma | Mức cảnh báo | Hướng xử lý |
|---|---|---|
| sigma ≤ 0.33 | Thấp | Theo dõi theo kế hoạch |
| 0.33 < sigma ≤ 0.67 | Trung bình | Kiểm tra tiến độ định kỳ |
| 0.67 < sigma ≤ 1.00 | Trung bình – Cao | Theo dõi sát, kiểm tra kết quả trung gian |
| sigma > 1.00 | Cao | Có phương án dự phòng và giám sát thường xuyên |

Ngoài ngưỡng sigma, nhóm xem xét thêm khoảng biến động P − O. Các gói có P − O ≥ 12 giờ được đưa vào diện xem xét rủi ro cao.

### 2.2.6. Nguyên tắc phân công

- Mỗi gói công việc có một người phụ trách chính.
- Thành viên hỗ trợ được ghi chú riêng, không cộng trùng toàn bộ E của gói vào tải của người hỗ trợ.
- Phân công sau cân bằng được đối chiếu với bảng ánh xạ WBS – GitHub Issues.
- Tổng giờ công cơ bản theo thành viên giữ nguyên: Huyền 48 giờ, Thủy 43 giờ, Hưng 48 giờ, Khải 41 giờ.
- Công việc ẩn được phân bổ trong tổng 10 giờ và không làm thay đổi Baseline 180 giờ.
- Quỹ giờ khả dụng của từng thành viên được xác định độc lập với khối lượng công việc được giao. Việc tăng năng lực khả dụng lên khoảng 100 giờ/người không đồng nghĩa với việc tự động tăng số giờ công PERT.

---

## 2.3. Bảng ước lượng PERT 3 điểm chi tiết

### 2.3.1. Bảng ước lượng 34 gói công việc WBS

| WBS | Issue | Gói công việc | Người phụ trách chính | O | M | P | E (giờ) | Sigma | V (giờ²) | Cảnh báo | Basis of Estimates |
|---|---:|---|---|---:|---:|---:|---:|---:|---:|---|---|
| 1.1 | #2 | Xây dựng tổng quan và mục tiêu dự án | Huyền | 3 | 4 | 5 | 4.00 | 0.33 | 0.11 | Thấp | 5 nhóm chức năng MVP, 2 vai trò người dùng, 3 lớp kiến trúc chính. |
| 1.2 | #3 | Xác định tuyên bố phạm vi, WBS và ma trận RACI | Huyền (phối hợp 4 TV) | 4 | 6 | 8 | 6.00 | 0.67 | 0.44 | Trung bình | 34 gói WBS, 34 dòng RACI, 6 bước kiểm soát thay đổi. |
| 1.3 | #4 | Lập kế hoạch tiến độ, theo dõi và điều phối nhóm | Huyền | 2 | 3 | 4 | 3.00 | 0.33 | 0.11 | Thấp | 34 Issues, các trường quản lý tiến độ, Estimate, người phụ trách và các chế độ xem Board/Table/Roadmap. |
| 1.4 | #5 | Quản lý rủi ro và tổng hợp báo cáo dự án | Huyền | 2 | 3 | 4 | 3.00 | 0.33 | 0.11 | Thấp | 3 nhóm rủi ro chính: kỹ thuật, dữ liệu và tiến độ; 24 tiêu chí checklist. |
| 2.1 | #6 | Khảo sát nhu cầu quản lý và tìm kiếm tài liệu của sinh viên | Thủy | 4 | 6 | 8 | 6.00 | 0.67 | 0.44 | Trung bình | 6 nhóm câu hỏi khảo sát nhu cầu và khó khăn trong quản lý, tìm kiếm tài liệu. |
| 2.2 | #7 | Nghiên cứu kỹ thuật NLP, Embedding và Semantic Search | Thủy (Hưng hỗ trợ) | 8 | 12 | 16 | 12.00 | 1.33 | 1.78 | Cao | 2 mô hình Embedding, 2 phương án lưu trữ vector, tham số chunk 80–100 token và overlap 10–20 token. |
| 2.3 | #8 | Nghiên cứu phương pháp gợi ý tài liệu học tập thông minh | Thủy (Khải hỗ trợ) | 6 | 8 | 10 | 8.00 | 0.67 | 0.44 | Trung bình | 3 luồng gợi ý: môn học, chủ đề và lịch sử tìm kiếm; 3 thành phần điểm đánh giá. |
| 2.4 | #9 | Phân tích, đặc tả yêu cầu chức năng và phi chức năng (MVP) | Thủy | 4 | 6 | 8 | 6.00 | 0.67 | 0.44 | Trung bình | 5 nhóm chức năng, 2 vai trò người dùng, 15 gói chức năng được đặc tả. |
| 3.1 | #10 | Thiết kế kiến trúc tổng thể hệ thống | Hưng | 3 | 4 | 5 | 4.00 | 0.33 | 0.11 | Thấp | 3 tầng kiến trúc, 6 module chính, 3 luồng xử lý tuần tự. |
| 3.2 | #11 | Thiết kế cơ sở dữ liệu và cấu trúc lưu trữ ngữ nghĩa | Hưng (Khải hỗ trợ) | 3 | 5 | 7 | 5.00 | 0.67 | 0.44 | Trung bình | 8 bảng dữ liệu chính, 2 thành phần lưu trữ PostgreSQL và FAISS. |
| 3.3 | #12 | Thiết kế giao diện người dùng (UI/UX Wireframe) | Thủy | 2 | 3 | 4 | 3.00 | 0.33 | 0.11 | Thấp | 5 wireframe sinh viên và 1 wireframe quản trị viên. |
| 3.4 | #13 | Thiết kế API và luồng xử lý tìm kiếm, gợi ý | Hưng | 3 | 5 | 7 | 5.00 | 0.67 | 0.44 | Trung bình | 6 nhóm API: auth, users, documents, search, recommendations và admin. |
| 4.1.1 | #14 | Đăng ký và đăng nhập | Thủy (Hưng hỗ trợ) | 3 | 4 | 5 | 4.00 | 0.33 | 0.11 | Thấp | 2 vai trò, cơ chế JWT và bcrypt. |
| 4.1.2 | #15 | Quản lý thông tin cá nhân | Thủy | 1 | 2 | 3 | 2.00 | 0.33 | 0.11 | Thấp | Các trường hồ sơ cá nhân và 2 nhóm thông tin quan tâm. |
| 4.1.3 | #16 | Quản lý tài khoản sinh viên | Huyền | 3 | 4 | 5 | 4.00 | 0.33 | 0.11 | Thấp | 2 trạng thái tài khoản chính: hoạt động và khóa. |
| 4.2.1 | #17 | Tải lên tài liệu | Hưng | 3 | 5 | 7 | 5.00 | 0.67 | 0.44 | Trung bình | 3 định dạng PDF, DOCX, PPTX và quy trình trích xuất nội dung. |
| 4.2.2 | #18 | Phân loại theo môn học, chủ đề | Khải | 2 | 3 | 4 | 3.00 | 0.33 | 0.11 | Thấp | 3 trường lọc chính: course_id, topic_id và file_type. |
| 4.2.3 | #19 | Xem, tải xuống, cập nhật và xóa tài liệu | Hưng | 4 | 6 | 8 | 6.00 | 0.67 | 0.44 | Trung bình | 4 thao tác chính: xem, tải xuống, cập nhật và xóa. |
| 4.3.1 | #20 | Tìm kiếm bằng từ khóa | Hưng | 3 | 4 | 5 | 4.00 | 0.33 | 0.11 | Thấp | 2 phương thức truy vấn PostgreSQL FTS được xác định trong thiết kế. |
| 4.3.2 | #21 | Tìm kiếm bằng câu hỏi tự nhiên | Hưng | 4 | 6 | 8 | 6.00 | 0.67 | 0.44 | Trung bình | Vector Embedding 384 chiều và chức năng lưu lịch sử tìm kiếm. |
| 4.3.3 | #22 | Tìm tài liệu theo mức độ liên quan về ngữ nghĩa | Hưng | 6 | 10 | 14 | 10.00 | 1.33 | 1.78 | Cao | Top-K kết quả, ngưỡng tương đồng 0.25 và kết hợp điểm 0.7/0.3. |
| 4.4.1 | #23 | Gợi ý theo môn học | Khải | 2 | 3 | 4 | 3.00 | 0.33 | 0.11 | Thấp | 1 tiêu chí chính: mức phù hợp giữa môn học và tài liệu. |
| 4.4.2 | #24 | Gợi ý theo chủ đề quan tâm | Khải | 2 | 3 | 4 | 3.00 | 0.33 | 0.11 | Thấp | Đối chiếu chủ đề quan tâm với nhãn chủ đề của tài liệu. |
| 4.4.3 | #25 | Gợi ý dựa trên lịch sử tìm kiếm | Khải | 4 | 6 | 8 | 6.00 | 0.67 | 0.44 | Trung bình | Lịch sử truy vấn trong 14 ngày và danh sách kết quả gợi ý Top-K. |
| 4.5.1 | #26 | Quản lý tài khoản | Huyền | 2 | 3 | 4 | 3.00 | 0.33 | 0.11 | Thấp | Các thao tác quản trị tài khoản và 2 trạng thái hoạt động. |
| 4.5.2 | #27 | Kiểm duyệt tài liệu | Huyền | 2 | 3 | 4 | 3.00 | 0.33 | 0.11 | Thấp | 2 kết quả kiểm duyệt: phê duyệt hoặc từ chối. |
| 4.5.3 | #28 | Quản lý danh mục tài liệu | Huyền | 3 | 4 | 5 | 4.00 | 0.33 | 0.11 | Thấp | 2 nhóm danh mục chính: môn học và chủ đề. |
| 5.1 | #29 | Thu thập, chuẩn hóa và phân loại bộ tài liệu mẫu | Khải | 4 | 6 | 8 | 6.00 | 0.67 | 0.44 | Trung bình | 40–60 tài liệu, 4–5 môn học, dung lượng dưới 1 GB. |
| 5.2 | #30 | Kiểm thử chức năng cho 5 nhóm chức năng hệ thống | Khải | 6 | 8 | 10 | 8.00 | 0.67 | 0.44 | Trung bình | 30–40 Test Case, 2 vai trò người dùng và 5 nhóm chức năng. |
| 5.3 | #31 | Đánh giá hiệu quả tìm kiếm ngữ nghĩa và gợi ý tài liệu | Khải | 3 | 6 | 9 | 6.00 | 1.00 | 1.00 | Trung bình – Cao | 3 cấu hình tìm kiếm, 15–20 truy vấn, 2 mô hình Embedding và 4 chỉ số đánh giá. |
| 5.4 | #32 | Khắc phục lỗi và lập báo cáo kiểm thử | Khải (Hưng hỗ trợ sửa lỗi) | 2 | 4 | 6 | 4.00 | 0.67 | 0.44 | Trung bình | 3 mức độ lỗi: Critical, Major, Minor và 5 trạng thái xử lý lỗi. |
| 6.1 | #33 | Đóng gói và triển khai phiên bản MVP | Huyền (Hưng hỗ trợ) | 4 | 6 | 8 | 6.00 | 0.67 | 0.44 | Trung bình | 3 thành phần triển khai: Frontend, Backend và cơ sở dữ liệu. |
| 6.2 | #34 | Hoàn thiện tài liệu kỹ thuật và hướng dẫn sử dụng | Huyền (Hưng hỗ trợ) | 3 | 4 | 5 | 4.00 | 0.33 | 0.11 | Thấp | 2 nhóm tài liệu: hướng dẫn kỹ thuật và hướng dẫn người dùng cho 2 vai trò. |
| 6.3 | #35 | Chuẩn bị báo cáo tổng kết, slide và demo nghiệm thu | Huyền (cả 4 TV phối hợp) | 3 | 5 | 7 | 5.00 | 0.67 | 0.44 | Trung bình | 1 báo cáo tổng kết, 1 bộ slide và 1 kịch bản demo MVP. |

### 2.3.2. Sáu nhóm công việc ẩn

Các công việc ẩn được tách để nhận diện đầy đủ hoạt động cần thiết nhưng không tạo thêm Issue độc lập ngoài 34 Issues đã thống nhất.

| Mã | Nhóm công việc ẩn | Người phối hợp | O | M | P | E (giờ) | Sigma | V (giờ²) | Cơ sở ước lượng |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| HID-01 | Họp nhóm định kỳ và quản lý rủi ro | Cả 4 thành viên | 1 | 2 | 3 | 2.00 | 0.33 | 0.11 | 4 buổi rà soát tiến độ và ghi nhận rủi ro. |
| HID-02 | Thu thập, làm sạch và gán nhãn dữ liệu hỗ trợ | Khải, Thủy | 1 | 2 | 3 | 2.00 | 0.33 | 0.11 | Hỗ trợ kiểm tra metadata và nhãn của tập tài liệu mẫu; không tính trùng khối lượng thu thập chính trong Issue #29. |
| HID-03 | Tích hợp các thành phần hệ thống | Hưng, Huyền | 1 | 2 | 2 | 1.83 | 0.17 | 0.03 | Phối hợp kết nối các module Frontend, Backend và CSDL; không tính trùng phần triển khai trong Issue #33. |
| HID-04 | Kiểm tra tích hợp, sửa lỗi và hiệu chỉnh tài liệu | Khải, Hưng, Thủy | 1 | 2 | 2 | 1.83 | 0.17 | 0.03 | Rà soát lỗi tích hợp và hiệu chỉnh tài liệu phát sinh; không tính trùng bộ Test Case và báo cáo trong Issues #30–#32. |
| HID-05 | Rà soát và hoàn thiện báo cáo nghiên cứu | Huyền, Thủy | 1 | 1 | 2 | 1.17 | 0.17 | 0.03 | Rà soát tính nhất quán giữa kết quả nghiên cứu và hồ sơ dự án; không tính trùng phần báo cáo tổng kết trong Issue #35. |
| HID-06 | Chuẩn bị slide và kịch bản bảo vệ | Cả 4 thành viên | 1 | 1 | 2 | 1.17 | 0.17 | 0.03 | Rà soát nội dung trình bày, phân vai và kịch bản trả lời; không tính trùng bộ slide và demo trong Issue #35. |
| **TỔNG CÔNG VIỆC ẨN** | **6 nhóm** | **Cả 4 thành viên** | **6** | **10** | **14** | **10.00** | **0.58** | **0.33** | **Đã nằm trong Baseline 180 giờ.** |

#### Phân bổ giờ công việc ẩn theo thành viên

Để bảo đảm tính minh bạch trong phân bổ nguồn lực, 10 giờ công việc ẩn được phân bổ cho các thành viên theo vai trò phối hợp và tổng giờ công đã thống nhất. Mỗi thành viên chỉ ghi nhận phần thời gian thực tế dự kiến tham gia, không tính trùng toàn bộ giờ công của một công việc cho nhiều người.

| Thành viên | HID-01 | HID-02 | HID-03 | HID-04 | HID-05 | HID-06 | Tổng giờ ẩn |
|---|---:|---:|---:|---:|---:|---:|---:|
| Nguyễn Thanh Huyền | 0.50 | 0 | 0.80 | 0 | 1.00 | 0.70 | **3.00** |
| Vũ Thu Thủy | 0.50 | 0.83 | 0 | 0.20 | 0.17 | 0.30 | **2.00** |
| Trần Viết Hưng | 0.50 | 0 | 1.03 | 1.30 | 0 | 0.17 | **3.00** |
| Bùi Đình Quang Khải | 0.50 | 1.17 | 0 | 0.33 | 0 | 0 | **2.00** |
| **Tổng** | **2.00** | **2.00** | **1.83** | **1.83** | **1.17** | **1.17** | **10.00** |

Lưu ý: Đây là phương án phân bổ giờ công dự kiến phục vụ lập kế hoạch. Nhóm cần xác nhận lại với các thành viên khi triển khai thực tế.

Sau khi phân bổ công việc ẩn, tổng nỗ lực theo thành viên được xác định như sau:

| Thành viên | Giờ WBS chính | Giờ công việc ẩn | Tổng nỗ lực |
|---|---:|---:|---:|
| Nguyễn Thanh Huyền | 45 | 3 | **48** |
| Vũ Thu Thủy | 41 | 2 | **43** |
| Trần Viết Hưng | 45 | 3 | **48** |
| Bùi Đình Quang Khải | 39 | 2 | **41** |
| **Tổng** | **170** | **10** | **180** |

### 2.3.3. Tổng hợp bảng PERT

| Nhóm công việc | Số lượng | O (giờ) | M (giờ) | P (giờ) | E (giờ) | Tổng V (giờ²) |
|---|---:|---:|---:|---:|---:|---:|
| 34 gói WBS có Issue | 34 | 113 | 170 | 227 | 170.00 | 13.00 |
| 6 nhóm công việc ẩn | 6 | 6 | 10 | 14 | 10.00 | 0.33 |
| **TỔNG BASELINE** | **40** | **119** | **180** | **241** | **180.00** | **13.33** |

Độ lệch chuẩn tổng hợp của dự án:

```text
V_total = 13.3333 giờ²

sigma_total = SQRT(13.3333)
            ≈ 3.65 giờ
```

---

## 2.4. Tổng hợp ước lượng Bottom-Up theo WBS cấp 2

### 2.4.1. Tổng hợp theo giai đoạn

| Giai đoạn | Số gói | O | M | P | E (giờ) | Tổng V (giờ²) | Sigma tổng hợp (giờ) | Tỷ trọng E |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1.0 Khởi tạo và quản lý dự án | 4 | 11 | 16 | 21 | 16.00 | 0.78 | 0.88 | 8.89% |
| 2.0 Nghiên cứu và phân tích yêu cầu | 4 | 22 | 32 | 42 | 32.00 | 3.11 | 1.76 | 17.78% |
| 3.0 Thiết kế hệ thống và dữ liệu | 4 | 11 | 17 | 23 | 17.00 | 1.11 | 1.05 | 9.44% |
| 4.0 Phát triển hệ thống | 15 | 44 | 66 | 88 | 66.00 | 4.67 | 2.16 | 36.67% |
| 5.0 Dữ liệu, kiểm thử và đánh giá | 4 | 15 | 24 | 33 | 24.00 | 2.33 | 1.53 | 13.33% |
| 6.0 Triển khai MVP và bàn giao | 3 | 10 | 15 | 20 | 15.00 | 1.00 | 1.00 | 8.33% |
| Công việc ẩn | 6 | 6 | 10 | 14 | 10.00 | 0.33 | 0.58 | 5.56% |
| **TỔNG** | **40** | **119** | **180** | **241** | **180.00** | **13.33** | **3.65** | **100%** |

Công thức tổng hợp:

```text
E_giai_doan = SUM(E_i)

V_giai_doan = SUM(V_i)

Sigma_giai_doan = SQRT(V_giai_doan)
```

### 2.4.2. Quỹ dự phòng rủi ro

Nhóm lựa chọn tỷ lệ dự phòng 15% trên tổng nỗ lực cơ bản. Mức này nằm trong khoảng 10–20% theo yêu cầu lập kế hoạch, nhằm xử lý rủi ro kỹ thuật, tích hợp, chất lượng dữ liệu và điều chỉnh trong quá trình thực hiện.

```text
Contingency Reserve = 180 × 15%
                    = 27 giờ

Total Plan = 180 + 27
           = 207 giờ
```

| Hạng mục | Giờ công |
|---|---:|
| Baseline (E_total) | 180 |
| Contingency Reserve (15%) | 27 |
| **Total Plan** | **207** |

Quỹ dự phòng được quản lý riêng, không cộng trước vào E của từng Issue và không tính vào tổng giờ công cơ bản của từng thành viên.

### 2.4.3. Đối chiếu với quỹ giờ khả dụng

Căn cứ phương án thời gian mới đã được cả 04 thành viên thống nhất, quỹ giờ khả dụng được cập nhật lên khoảng 100 giờ/người và 400 giờ/toàn nhóm. Tổng nỗ lực PERT của dự án vẫn giữ nguyên 180 giờ.

| Thành viên | Vai trò | Nỗ lực cơ bản | Available Hours | Utilization |
|---|---|---:|---:|---:|
| Nguyễn Thanh Huyền | PM / Admin Dev | 48 | 100.00 | 48.00% |
| Vũ Thu Thủy | BA / UI Wireframe | 43 | 100.00 | 43.00% |
| Trần Viết Hưng | Technical Developer | 48 | 100.00 | 48.00% |
| Bùi Đình Quang Khải | Data & Testing | 41 | 100.00 | 41.00% |
| **Tổng** | **04 thành viên** | **180** | **400.00** | **45.00%** |

Công thức:

```text
Utilization = Demand / Available Hours × 100%
```

Đánh giá:

- Tổng Baseline 180 giờ thấp hơn Capacity khoảng 400 giờ.
- Khi tính cả dự phòng, Total Plan là 207 giờ.
- Năng lực còn lại sau khi tính cả dự phòng là khoảng 193 giờ.
- Không thành viên nào có nhu cầu cơ bản vượt quỹ giờ khả dụng.
- Huyền và Hưng có nhu cầu cơ bản cao nhất, cùng 48 giờ, tương ứng 48% quỹ giờ khả dụng mỗi người.
- Khải có 41 giờ, tương ứng 41% quỹ giờ khả dụng, tập trung vào dữ liệu, kiểm thử và hỗ trợ tích hợp.

**Lưu ý:** Utilization được tính từ nỗ lực công việc được giao chia cho năng lực khả dụng. Tỷ lệ sử dụng thấp không đồng nghĩa với việc thành viên không đóng góp; nhóm cần tiếp tục theo dõi công việc thực tế, phối hợp và hỗ trợ kỹ thuật trong quá trình triển khai.

---

## 2.5. Phân tích khoảng tin cậy và mức độ bất định

### 2.5.1. Khoảng tin cậy của tổng nỗ lực

Căn cứ:

```text
E_total = 180 giờ

Sigma_total = 3.65 giờ
```

Giả định tổng nỗ lực có phân phối xấp xỉ chuẩn và các rủi ro giữa các gói công việc độc lập.

| Mức tin cậy | Công thức | Khoảng ước lượng |
|---|---|---:|
| 68.26% | E ± 1σ | 176.35 – 183.65 giờ |
| 95.45% | E ± 2σ | 172.70 – 187.30 giờ |
| 99.73% | E ± 3σ | 169.05 – 190.95 giờ |

### 2.5.2. So sánh với năng lực khả dụng

| Chỉ tiêu | Giờ |
|---|---:|
| E_total | 180 |
| Khoảng trên 68.26% | 183.65 |
| Khoảng trên 95.45% | 187.30 |
| Khoảng trên 99.73% | 190.95 |
| Total Plan gồm dự phòng | 207 |
| Group Capacity | **400.00** |

Ngay cả cận trên của khoảng 99.73% cũng thấp hơn tổng quỹ giờ khả dụng của nhóm. Tuy nhiên, đây là đánh giá theo mô hình ước lượng và giả định độc lập rủi ro, không phải cam kết chắc chắn về thời gian hoàn thành.

Năng lực còn lại sau khi tính cả dự phòng là:

```text
Remaining Capacity
= Group Capacity - Total Plan
= 400 - 207
= 193 giờ
```

Phần năng lực còn lại là dư địa để nhóm xử lý biến động lịch học, gián đoạn, hỗ trợ chéo và các phát sinh trong phạm vi dự án. Không tự động xem phần thời gian này là khối lượng công việc mới hoặc tự ý mở rộng phạm vi MVP.

### 2.5.3. Đánh giá rủi ro cao

| WBS | Issue | P − O | Sigma | Nguyên nhân | Biện pháp kiểm soát |
|---|---:|---:|---:|---|---|
| 2.2 | #7 | 8 giờ | 1.33 | Nghiên cứu NLP, lựa chọn mô hình Embedding và phương án lưu trữ vector có độ bất định kỹ thuật. | Chốt sớm mô hình thử nghiệm, giới hạn phạm vi so sánh và ghi nhận kết quả theo từng tiêu chí. |
| 4.3.3 | #22 | 8 giờ | 1.33 | Chất lượng xếp hạng ngữ nghĩa phụ thuộc dữ liệu, tham số và mức độ phù hợp của truy vấn. | Kiểm tra tập truy vấn mẫu, cố định tiêu chí đánh giá và thử nghiệm ngưỡng tương đồng trước khi tích hợp. |

WBS 5.3 có sigma = 1.00, được xếp mức trung bình – cao. Nhóm cần theo dõi kết quả đánh giá, nhưng chưa vượt ngưỡng sigma > 1.00 để đưa vào nhóm rủi ro cao.

---

## 2.6. Ước lượng tài nguyên phi nhân sự và dự toán ngân sách

### 2.6.1. Tài nguyên phi nhân sự

| Nhóm tài nguyên | Hạng mục | Định mức | Chi phí | Nguồn cung cấp |
|---|---|---|---:|---|
| Thiết bị | Máy tính cá nhân | 04 máy tính cá nhân; hiện xác nhận cấu hình 01 máy, 03 máy còn lại chưa kiểm kê | 0 VNĐ | Thiết bị thành viên |
| Tính toán | GPU Cloud | Dự kiến sử dụng 0–8 giờ nếu cần, phụ thuộc hạn mức miễn phí và khả năng cấp phát tài nguyên tại thời điểm triển khai | 0 VNĐ | Google Colab/Kaggle Free Tier |
| Công cụ | GitHub, GitHub Projects, VS Code, Draw.io | Theo nhu cầu nhóm | 0 VNĐ | Phiên bản miễn phí |
| Framework | ReactJS, FastAPI, PostgreSQL và thư viện mã nguồn mở | Theo phạm vi MVP | 0 VNĐ | Cộng đồng mã nguồn mở |
| Dữ liệu | Tập tài liệu mẫu | 40–60 tệp, dưới 1 GB | 0 VNĐ | Nguồn được phép sử dụng |

Nhóm ưu tiên công nghệ mã nguồn mở và tài nguyên miễn phí. Nếu hết hạn mức dịch vụ miễn phí, nhóm ưu tiên chạy thử trên máy cá nhân hoặc giảm quy mô thử nghiệm.

### 2.6.2. Chi phí nhân công quy đổi giả định

Đơn giá dưới đây chỉ phục vụ lập dự toán, không phải khoản tiền thực chi.

| Thành viên | Vai trò | Giờ công | Đơn giá giả định (VNĐ/giờ) | Thành tiền (VNĐ) |
|---|---|---:|---:|---:|
| Nguyễn Thanh Huyền | PM / Admin Dev | 48 | 60.000 | 2.880.000 |
| Vũ Thu Thủy | BA / UI Wireframe | 43 | 60.000 | 2.580.000 |
| Trần Viết Hưng | Technical Developer | 48 | 70.000 | 3.360.000 |
| Bùi Đình Quang Khải | Data & Testing | 41 | 60.000 | 2.460.000 |
| **Tổng** | | **180** | | **11.280.000** |

### 2.6.3. Tổng hợp ngân sách

| Hạng mục | Cơ sở tính | Thành tiền giả định | Thực chi |
|---|---|---:|---:|
| Nhân công cơ bản | 180 giờ | 11.280.000 VNĐ | 0 VNĐ |
| Thiết bị | Thiết bị sẵn có | 0 VNĐ | 0 VNĐ |
| Công cụ và phần mềm | Phiên bản miễn phí | 0 VNĐ | 0 VNĐ |
| Dữ liệu | Nguồn được phép sử dụng | 0 VNĐ | 0 VNĐ |
| Dự phòng nhân công | 15% × 11.280.000 | 1.692.000 VNĐ | 0 VNĐ |
| **Tổng dự toán quy đổi** | | **12.972.000 VNĐ** | **0 VNĐ** |

*Lưu ý: Mức ngân sách tiền mặt 0 VNĐ là mục tiêu lập kế hoạch dựa trên việc tận dụng thiết bị sẵn có, công cụ mã nguồn mở và các gói miễn phí. Nếu phát sinh chi phí dịch vụ Cloud hoặc API trả phí, nhóm phải cập nhật dự toán và xin thống nhất trước khi sử dụng.*

Ngân sách tiền mặt trực tiếp dự kiến bằng 0 VNĐ. Chi phí nhân công và dự phòng là giá trị quy đổi giả định để phục vụ lập kế hoạch.

---

## 2.7. Đồng bộ với GitHub Projects và kiểm soát thay đổi

### 2.7.1. Nguyên tắc đồng bộ

- 34 gói WBS phải tiếp tục ánh xạ một-một với Issues #2–#35.
- Giá trị Estimate được đối chiếu với E của từng gói.
- Người phụ trách chính được đối chiếu với bảng ánh xạ sau cân bằng.
- Ngày Start Date và Target Date giữ theo kế hoạch 30/11/2026 – 02/01/2027.
- Sáu nhóm công việc ẩn được tính trong Baseline nhưng không tự ý tạo thêm Issues hoặc làm thay đổi số lượng 34 Issues khi chưa được nhóm trưởng phê duyệt.

### 2.7.2. Checklist đồng bộ

| Nội dung | Yêu cầu kiểm tra |
|---|---|
| C13 – Estimate | Giá trị trên GitHub Projects khớp E đã thống nhất, có quy tắc làm tròn rõ ràng. |
| Người phụ trách | Khớp bảng ánh xạ WBS – Issues sau cân bằng. |
| Ngày bắt đầu | Không sớm hơn 30/11/2026. |
| Ngày kết thúc | Không muộn hơn 02/01/2027. |
| Tổng Baseline | 180 giờ. |
| Quỹ dự phòng | 27 giờ, được theo dõi riêng. |
| Tổng kế hoạch | 207 giờ. |
| Group Capacity | Khoảng 400 giờ, theo phương án thời gian mới đã thống nhất. |

### 2.7.3. Kiểm soát thay đổi

Mọi thay đổi về phạm vi, người phụ trách, O/M/P, Estimate hoặc thời hạn phải được nhóm trưởng xem xét trước khi cập nhật đồng thời vào tài liệu PERT, bảng cân bằng nguồn lực và GitHub Projects.

---

## 2.8. Kết luận

Bảng ước lượng PERT bao phủ 34 gói công việc WBS được ánh xạ với GitHub Issues #2–#35 và 06 nhóm công việc ẩn cần thiết cho quá trình thực hiện dự án.

Tổng nỗ lực cơ bản là **180 giờ**, gồm 170 giờ của 34 gói WBS và 10 giờ của các nhóm công việc ẩn. Tổng phương sai là **13.33 giờ²**, độ lệch chuẩn tổng hợp xấp xỉ **3.65 giờ**.

Nhóm lựa chọn quỹ dự phòng 15%, tương ứng 27 giờ. Tổng nỗ lực dự kiến sau dự phòng là **207 giờ**, thấp hơn tổng quỹ giờ khả dụng khoảng **400 giờ** theo phương án thời gian mới đã được các thành viên thống nhất.

Phân bổ nỗ lực cơ bản sau cân bằng:

- Nguyễn Thanh Huyền: 48 giờ.
- Vũ Thu Thủy: 43 giờ.
- Trần Viết Hưng: 48 giờ.
- Bùi Đình Quang Khải: 41 giờ.

Năng lực khả dụng của mỗi thành viên khoảng 100 giờ. Utilization theo tổng nỗ lực cơ bản của từng người lần lượt là 48%, 43%, 48% và 41%; Utilization toàn nhóm là 45%. Sau khi tính cả dự phòng 27 giờ, tổng kế hoạch là 207 giờ và năng lực còn lại khoảng 193 giờ.

Các gói công việc có độ bất định cao tập trung ở nghiên cứu NLP/Embedding (WBS 2.2) và tìm kiếm ngữ nghĩa (WBS 4.3.3). Nhóm cần theo dõi sát hai gói này, đồng thời kiểm soát chất lượng dữ liệu và quá trình tích hợp hệ thống.

Kết quả ước lượng được sử dụng làm căn cứ cho tài liệu đánh giá và cân bằng nguồn lực, đồng thời là cơ sở đối chiếu Estimate và tiến độ trên GitHub Projects. Nhóm tiếp tục theo dõi thực tế, kiểm soát phạm vi và chỉ sử dụng quỹ dự phòng khi có rủi ro phát sinh được ghi nhận.