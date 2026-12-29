# 2. BẢNG ƯỚC LƯỢNG NGUỒN LỰC PERT THEO GÓI LÁ WBS (ĐẾN CẤP 3) VÀ DỰ TOÁN

## Thông tin chung

- **Tên dự án:** Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên.
- **Nhóm:** Nhóm 05 – 66HTTT2 (`nhom05-66httt2`).
- **Học phần:** Quản Lý Dự Án Công Nghệ Thông Tin (QLDACNTT).
- **Nhóm trưởng:** Nguyễn Thanh Huyền.
- **Giảng viên:** Đỗ Oanh Cường.
- **Thời gian thực hiện:** `30/11/2026 – 02/01/2027` (`34 ngày`, khoảng `4,86 tuần`).
- **Năng lực khả dụng:** `276,86 person-hours` (69,21 giờ/người sau Focus Factor 0,75).
- **Tài liệu liên quan:** File 01 – Cơ cấu và năng lực nguồn lực; File 03 – Đánh giá và cân bằng nguồn lực; File 04 – Checklist.

> **Phân biệt Capacity và Demand:** 276,86 giờ là năng lực khả dụng, không phải khối lượng công việc. 180 giờ là nỗ lực cơ bản theo PERT; 27 giờ là quỹ dự phòng 15%; tổng kế hoạch là 207 giờ.

---

## 2.1. Phương pháp và quy ước ước lượng PERT

Áp dụng phương pháp Bottom-Up kết hợp PERT 3 điểm cho 34 gói lá WBS (19 gói cấp 2 và 15 gói cấp 3, từ `1.1` đến `6.3`) và 02 công việc ẩn (`HID-01`, `HID-02`). Tổng cộng 36 dòng ước lượng.

| Ký hiệu | Ý nghĩa |
|---|---|
| O (Optimistic) | Nỗ lực trong điều kiện thuận lợi |
| M (Most Likely) | Nỗ lực có khả năng xảy ra nhất |
| P (Pessimistic) | Nỗ lực khi có trở ngại/rủi ro |
| E | Giờ công kỳ vọng dùng để lập kế hoạch |
| σ | Độ lệch chuẩn, thể hiện mức bất định |
| V | Phương sai, bằng σ² |

```text
Điều kiện: O <= M <= P
E = (O + 4*M + P) / 6
sigma = (P - O) / 6
V = sigma^2
sigma_du_an = sqrt(Tổng V_i)
```

Mức cảnh báo bất định:

- Thấp: `σ <= 0,33`.
- Trung bình: `0,34 <= σ <= 0,67`.
- Trung bình – Cao: `0,68 <= σ <= 1,00`.
- Cao: `σ > 1,00`.

### Nguyên tắc tính thời gian xử lý Skill Gap/SPOF

Thời gian hướng dẫn, tự học có mục tiêu, Pair Work, thực hành và chuyển giao kiến thức được tính **bên trong M/P của các gói công việc có liên quan**, không ghi nhận như thời gian miễn phí ngoài kế hoạch. Các nội dung được phản ánh cụ thể trong Basis of Estimates ở những dòng 2.2, 3.2–3.4, 4.3.2–4.3.3, 5.3–5.4 và 6.1.

- Hưng hướng dẫn Khải thực hành một phần Backend API, Embedding và luồng tìm kiếm; Khải thực hiện lại tác vụ để kiểm tra khả năng tiếp nhận.
- Huyền/Thủy được hướng dẫn ở mức đọc tài liệu API, chạy thử và kiểm tra luồng tích hợp; không mặc định trở thành người thay thế chuyên sâu cho Hưng.
- Khi có hoạt động đào tạo/chuyển giao thực tế, nhóm ghi nhận giờ vào đúng WBS tương ứng và cập nhật Estimate/Actual trên GitHub Projects.
- Các giá trị PERT hiện tại được giữ theo baseline 180 giờ; thời gian học/chuyển giao được bố trí trong phạm vi ước lượng hiện có. Nếu khảo sát thực tế cho thấy phải phát sinh thêm giờ ngoài baseline, nhóm phải tính lại E, tổng Demand, phân bổ và File 03/04, không tự ý cộng giờ mà không đồng bộ.

---

## 2.2. Bảng ước lượng PERT chi tiết

Đơn vị O, M, P, E và σ: person-hours.

| Mã WBS | Gói công việc | Phụ trách sau cân bằng | O | M | P | E | σ | Cảnh báo | Cơ sở ước lượng (Basis of Estimates) |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| 1.1 | Xây dựng tổng quan và mục tiêu dự án | Huyền | 3 | 4 | 5 | 4,0 | 0,33 | Thấp | Biên soạn khoảng 250 dòng tài liệu mục tiêu SMART, bối cảnh và 5 nhóm chức năng MVP. |
| 1.2 | Xác định tuyên bố phạm vi, WBS và ma trận RACI | Khải | 4 | 6 | 8 | 6,0 | 0,67 | Trung bình | Rà soát 3 tài liệu phạm vi/WBS/RACI; đối chiếu 34 gói công việc và quy trình kiểm soát thay đổi. |
| 1.3 | Lập kế hoạch tiến độ, theo dõi và điều phối nhóm | Huyền | 2 | 3 | 4 | 3,0 | 0,33 | Thấp | Thiết lập GitHub Projects, Issues, Board/Table và theo dõi mốc dự án. |
| 1.4 | Quản lý rủi ro và tổng hợp báo cáo dự án | Huyền | 2 | 3 | 4 | 3,0 | 0,33 | Thấp | Tổng hợp rủi ro kỹ thuật NLP, tiến độ và kiểm tra tính nhất quán hồ sơ. |
| 2.1 | Khảo sát nhu cầu quản lý và tìm kiếm tài liệu | Thủy | 4 | 6 | 8 | 6,0 | 0,67 | Trung bình | Khảo sát nhu cầu sinh viên CNTT/HTTT và tổng hợp pain-points. |
| 2.2 | Nghiên cứu NLP, Embedding và Semantic Search | Hưng | 8 | 12 | 16 | 12,0 | 1,33 | Cao | So sánh mô hình Embedding tiếng Việt/đa ngôn ngữ, thử nghiệm cosine search; có thời gian đọc tài liệu và trao đổi kỹ thuật với Hưng. |
| 2.3 | Nghiên cứu phương pháp gợi ý tài liệu học tập | Thủy | 6 | 8 | 10 | 8,0 | 0,67 | Trung bình | Nghiên cứu 3 cơ chế gợi ý MVP: theo môn học, chủ đề quan tâm và lịch sử truy vấn. |
| 2.4 | Phân tích, đặc tả yêu cầu chức năng và phi chức năng | Thủy | 4 | 6 | 8 | 6,0 | 0,67 | Trung bình | Đặc tả 5 nhóm chức năng cốt lõi, phân quyền và tiêu chí phản hồi. |
| 3.1 | Thiết kế kiến trúc tổng thể hệ thống | Hưng | 3 | 4 | 5 | 4,0 | 0,33 | Thấp | Sơ đồ ReactJS – FastAPI – DB – Embedding trên Draw.io. |
| 3.2 | Thiết kế CSDL và cấu trúc lưu trữ ngữ nghĩa | Khải | 3 | 5 | 7 | 5,0 | 0,67 | Trung bình | Thiết kế ERD, metadata và cấu trúc lưu vector; có buổi walkthrough để Khải nắm schema và quy trình truy vấn. |
| 3.3 | Thiết kế giao diện người dùng (UI/UX Wireframe) | Thủy | 2 | 3 | 4 | 3,0 | 0,33 | Thấp | Wireframe 5 màn hình chính: đăng nhập, kho tài liệu, tìm kiếm, gợi ý, quản trị. |
| 3.4 | Thiết kế API và luồng xử lý tìm kiếm, gợi ý | Hưng | 3 | 5 | 7 | 5,0 | 0,67 | Trung bình | Đặc tả REST API và sequence flow; tài liệu hóa endpoint để Huyền/Khải có thể chạy thử, đọc request/response và hỗ trợ kiểm tra. |
| 4.1.1 | Đăng ký và đăng nhập | Hưng | 3 | 4 | 5 | 4,0 | 0,33 | Thấp | Luồng đăng ký, đăng nhập, xác thực token và phân quyền cơ bản. |
| 4.1.2 | Quản lý thông tin cá nhân | Huyền | 1 | 2 | 3 | 2,0 | 0,33 | Thấp | Màn hình/API xem và cập nhật thông tin hồ sơ, lớp, ngành và chủ đề quan tâm. |
| 4.1.3 | Quản lý tài khoản sinh viên | Huyền | 3 | 4 | 5 | 4,0 | 0,33 | Thấp | Lưu hồ sơ sinh viên, trạng thái tài khoản và chức năng đổi mật khẩu. |
| 4.2.1 | Tải lên tài liệu | Khải | 3 | 5 | 7 | 5,0 | 0,67 | Trung bình | Upload PDF/DOCX/PPTX, kiểm tra định dạng và trích xuất văn bản. |
| 4.2.2 | Phân loại theo môn học, chủ đề | Khải | 2 | 3 | 4 | 3,0 | 0,33 | Thấp | Gắn nhãn theo danh mục môn học, chủ đề và định dạng tài liệu. |
| 4.2.3 | Xem, tải xuống, cập nhật và xóa tài liệu | Hưng | 4 | 6 | 8 | 6,0 | 0,67 | Trung bình | Triển khai CRUD, xem chi tiết và tải tệp theo phân quyền. |
| 4.3.1 | Tìm kiếm bằng từ khóa | Huyền | 3 | 4 | 5 | 4,0 | 0,33 | Thấp | Truy vấn toàn văn theo tiêu đề, mô tả, môn học và từ khóa. |
| 4.3.2 | Tìm kiếm bằng câu hỏi tự nhiên | Khải | 4 | 6 | 8 | 6,0 | 0,67 | Trung bình | Tiền xử lý câu hỏi tiếng Việt, chuyển truy vấn thành vector; có thời gian kiểm tra tokenizer và trao đổi quy trình để Khải hỗ trợ test đầu vào. |
| 4.3.3 | Tìm tài liệu theo mức độ liên quan ngữ nghĩa | Hưng | 6 | 10 | 14 | 10,0 | 1,33 | Cao | Tính cosine similarity, xếp hạng Top-K, tinh chỉnh ngưỡng; dành thời gian thử nghiệm và hướng dẫn Khải chạy lại bộ truy vấn đánh giá. |
| 4.4.1 | Gợi ý theo môn học | Thủy | 2 | 3 | 4 | 3,0 | 0,33 | Thấp | Lọc tài liệu theo môn học sinh viên đang theo dõi/xem. |
| 4.4.2 | Gợi ý theo chủ đề quan tâm | Thủy | 2 | 3 | 4 | 3,0 | 0,33 | Thấp | Ghép chủ đề trong hồ sơ với nhãn chủ đề tài liệu đã duyệt. |
| 4.4.3 | Gợi ý dựa trên lịch sử tìm kiếm | Khải | 4 | 6 | 8 | 6,0 | 0,67 | Trung bình | Tổng hợp lịch sử truy vấn gần nhất để đề xuất tài liệu liên quan. |
| 4.5.1 | Quản lý tài khoản (Quản trị hệ thống) | Huyền | 2 | 3 | 4 | 3,0 | 0,33 | Thấp | Giao diện/API xem danh sách, khóa/mở và phân quyền tài khoản. |
| 4.5.2 | Kiểm duyệt tài liệu | Huyền | 2 | 3 | 4 | 3,0 | 0,33 | Thấp | Luồng duyệt/từ chối tài liệu tải lên, kiểm tra trùng lặp và chất lượng. |
| 4.5.3 | Quản lý danh mục tài liệu | Huyền | 3 | 4 | 5 | 4,0 | 0,33 | Thấp | CRUD danh mục môn học và chủ đề chuẩn hóa. |
| 5.1 | Thu thập, chuẩn hóa và phân loại bộ tài liệu mẫu | Khải | 4 | 6 | 8 | 6,0 | 0,67 | Trung bình | Thu thập 40–60 tệp có quyền sử dụng, chuẩn hóa metadata và phân loại. |
| 5.2 | Kiểm thử chức năng cho 5 nhóm chức năng | Thủy | 6 | 8 | 10 | 8,0 | 0,67 | Trung bình | Thiết kế khoảng 30–40 Test Case cho vai trò Sinh viên và Quản trị viên. |
| 5.3 | Đánh giá hiệu quả tìm kiếm ngữ nghĩa và gợi ý | Khải | 3 | 6 | 9 | 6,0 | 1,00 | Trung bình – Cao | So sánh tìm kiếm từ khóa và ngữ nghĩa trên bộ câu hỏi mẫu; có thời gian được Hưng hướng dẫn cách chạy và đọc kết quả đánh giá. |
| 5.4 | Khắc phục lỗi và lập báo cáo kiểm thử | Khải | 2 | 4 | 6 | 4,0 | 0,67 | Trung bình | Ghi log, phân loại lỗi, phối hợp sửa Critical/Major và tổng hợp báo cáo. |
| 6.1 | Đóng gói và triển khai phiên bản MVP | Huyền | 4 | 6 | 8 | 6,0 | 0,67 | Trung bình | Cấu hình khởi chạy Frontend, Backend, DB; có walkthrough quy trình triển khai để Huyền nắm các bước vận hành cơ bản. |
| 6.2 | Hoàn thiện tài liệu kỹ thuật và hướng dẫn sử dụng | Thủy | 3 | 4 | 5 | 4,0 | 0,33 | Thấp | Hướng dẫn cài đặt môi trường và sử dụng cho 2 vai trò. |
| 6.3 | Chuẩn bị báo cáo tổng kết, slide và demo nghiệm thu | Huyền | 3 | 5 | 7 | 5,0 | 0,67 | Trung bình | Tổng hợp báo cáo, slide thuyết trình và diễn tập kịch bản demo. |
| HID-01 | Công việc ẩn: Họp nhóm định kỳ và đồng bộ GitHub Projects | Cả 4 TV | 3 | 5 | 7 | 5,0 | 0,67 | Trung bình | 4 buổi rà soát tiến độ, quản lý thay đổi và cập nhật Board/Table; Huyền 2h, Thủy 1h, Hưng 1h, Khải 1h. |
| HID-02 | Công việc ẩn: Tích hợp hệ thống và sửa lỗi phát sinh | Cả 4 TV | 3 | 5 | 7 | 5,0 | 0,67 | Trung bình | Kết nối Frontend–Backend–Embedding/DB và xử lý lỗi khi ghép module; Huyền 1h, Thủy 1h, Hưng 2h, Khải 1h. |
| **TỔNG** | **34 gói lá WBS + 02 công việc ẩn** | **04 thành viên** | **119** | **180** | **241** | **180,0** | **3,73 (dự án)** | — | **160h baseline ban đầu + 10h điều chỉnh kỹ thuật + 10h công việc ẩn = 180h.** |

### Phân bổ 10 giờ công việc ẩn

| Thành viên | HID-01 | HID-02 | Tổng |
|---|---:|---:|---:|
| Nguyễn Thanh Huyền | 2 | 1 | 3 |
| Vũ Thu Thủy | 1 | 1 | 2 |
| Trần Viết Hưng | 1 | 2 | 3 |
| Bùi Đình Quang Khải | 1 | 1 | 2 |
| **Tổng** | **5** | **5** | **10** |

---

## 2.3. Tổng hợp Bottom-Up theo WBS cấp 2 và quỹ dự phòng

| Giai đoạn / hạng mục | Số gói | Tổng O | Tổng M | Tổng P | Tổng E (giờ) | Tỷ trọng Base | Ghi chú |
|---|---:|---:|---:|---:|---:|---:|---|
| 1.0 Khởi tạo và quản lý dự án | 4 | 11 | 16 | 21 | 16,0 | 8,9% | Hồ sơ dự án, tiến độ, rủi ro |
| 2.0 Nghiên cứu và phân tích yêu cầu | 4 | 22 | 32 | 42 | 32,0 | 17,8% | Có nghiên cứu NLP/Embedding và trao đổi kỹ thuật |
| 3.0 Thiết kế hệ thống và dữ liệu | 4 | 11 | 17 | 23 | 17,0 | 9,4% | Có walkthrough schema, API và luồng xử lý |
| 4.0 Phát triển hệ thống | 15 | 44 | 66 | 88 | 66,0 | 36,7% | Có hướng dẫn/kiểm tra trong các gói tìm kiếm |
| 5.0 Dữ liệu, kiểm thử và đánh giá | 4 | 15 | 24 | 33 | 24,0 | 13,3% | Có hướng dẫn chạy và đọc kết quả đánh giá |
| 6.0 Triển khai và bàn giao | 3 | 10 | 15 | 20 | 15,0 | 8,3% | Có walkthrough triển khai |
| Công việc ẩn HID-01, HID-02 | 2 | 6 | 10 | 14 | 10,0 | 5,6% | Họp, đồng bộ, tích hợp và sửa lỗi |
| **TỔNG NỖ LỰC CƠ BẢN** | **36** | **119** | **180** | **241** | **180,0** | **100%** | Chưa gồm dự phòng |
| **Dự phòng rủi ro 15%** | — | — | — | — | **27,0** | — | 15% × 180 giờ |
| **TỔNG KẾ HOẠCH** | **36** | — | — | — | **207,0** | — | Đối chiếu với năng lực khả dụng 276,86 giờ |

> **Lưu ý:** Tổng O/M/P ở bảng tổng hợp là tổng cộng các kịch bản theo từng gói; E toàn dự án được tính theo tổng E của từng gói. σ dự án được tính theo căn bậc hai của tổng phương sai từng gói, không phải tổng các σ.

---

## 2.4. Ước lượng tài nguyên phi nhân sự

| Nhóm RBS | Hạng mục | Định mức dự kiến | Đơn vị | Chi phí tiền mặt | Nguồn cung cấp / dự phòng |
|---|---|---|---|---:|---|
| Hạ tầng | Máy tính cá nhân | 4 máy; cấu hình chi tiết kiểm kê tại File 01 | Máy | 0 VNĐ | Thiết bị sẵn có của thành viên |
| Hạ tầng | GPU Cloud dự phòng | 0–8 giờ nếu cần | Giờ GPU | 0 VNĐ mục tiêu | Colab/Kaggle Free Tier; phụ thuộc hạn mức |
| Phần mềm | Công cụ quản lý, thiết kế và IDE | GitHub, GitHub Projects, VS Code, Draw.io | Tài khoản | 0 VNĐ | Gói miễn phí |
| Phần mềm | Framework và mô hình mã nguồn mở | ReactJS, FastAPI, PostgreSQL, FAISS, Sentence-Transformers | Bộ công cụ | 0 VNĐ | Mã nguồn mở |
| Dữ liệu | Bộ tài liệu học tập mẫu | 40–60 tệp PDF/DOCX/PPTX có lớp văn bản, dưới 1 GB | Tệp/GB | 0 VNĐ mục tiêu | Học liệu có quyền sử dụng hợp lệ |

---

## 2.5. Dự toán chi phí nhân công quy đổi và ngân sách

Đơn giá dưới đây là **đơn giá quy đổi giả định phục vụ bài tập**, không phải khoản tiền nhóm trả cho thành viên.

| Hạng mục | Giờ sau cân bằng | Đơn giá quy đổi | Thành tiền giả định | Thực chi |
|---|---:|---:|---:|---:|
| Nguyễn Thanh Huyền – PM/Admin Dev | 44 giờ | 60.000 VNĐ/giờ | 2.640.000 VNĐ | 0 VNĐ |
| Vũ Thu Thủy – BA/UI Wireframe | 43 giờ | 60.000 VNĐ/giờ | 2.580.000 VNĐ | 0 VNĐ |
| Trần Viết Hưng – Technical Dev | 44 giờ | 70.000 VNĐ/giờ | 3.080.000 VNĐ | 0 VNĐ |
| Bùi Đình Quang Khải – Data & QA | 49 giờ | 60.000 VNĐ/giờ | 2.940.000 VNĐ | 0 VNĐ |
| **Tổng chi phí nhân công cơ bản** | **180 giờ** | — | **11.240.000 VNĐ** | **0 VNĐ** |
| Hạ tầng, phần mềm, API và dữ liệu | — | Gói miễn phí/thiết bị sẵn có | 0 VNĐ | 0 VNĐ |
| **Dự phòng quy đổi 15%** | **27 giờ** | 15% × chi phí nhân công cơ bản | **1.686.000 VNĐ** | **0 VNĐ** |
| **TỔNG DỰ TOÁN** | **207 giờ** | — | **12.926.000 VNĐ** | **0 VNĐ** |

---

## 2.6. Đối chiếu Demand với Capacity

| Chỉ tiêu | Giá trị |
|---|---:|
| Năng lực khả dụng mỗi thành viên | 69,21 giờ |
| Năng lực khả dụng toàn nhóm | 276,86 giờ |
| Nỗ lực cơ bản theo PERT | 180 giờ |
| Quỹ dự phòng 15% | 27 giờ |
| Tổng kế hoạch gồm dự phòng | 207 giờ |
| Năng lực còn lại sau kế hoạch | 69,86 giờ |
| Mức sử dụng năng lực theo Base Demand | 65,02% |
| Mức sử dụng năng lực theo Total Demand | 74,77% |

Phân bổ cơ bản sau cân bằng là Huyền 44 giờ, Thủy 43 giờ, Hưng 44 giờ và Khải 49 giờ. Mỗi thành viên đều nằm trong giới hạn 69,21 giờ khả dụng.

---

## 2.7. Kết luận

Bảng PERT bao phủ 34 gói lá WBS và 02 công việc ẩn, với tổng nỗ lực cơ bản **180 giờ**. Quỹ dự phòng 15% tương ứng **27 giờ**, đưa tổng kế hoạch lên **207 giờ**. So với năng lực khả dụng **276,86 giờ**, kế hoạch nằm trong giới hạn năng lực của nhóm.

Theo yêu cầu bổ sung về Skill Gap và SPOF, thời gian học, Pair Work, Upskilling và chuyển giao được phản ánh trong cơ sở ước lượng của các gói công việc liên quan, đặc biệt là nghiên cứu NLP/Embedding, thiết kế API, tìm kiếm ngữ nghĩa, đánh giá chất lượng và triển khai MVP. Nhóm phải ghi nhận giờ thực tế trên GitHub Projects và tính lại PERT nếu hoạt động đào tạo phát sinh vượt phần đã dự kiến. Chi phí tiền mặt mục tiêu vẫn là **0 VNĐ**; chi phí nhân công là giá trị quy đổi giả định.

## Rà soát BTL #36

> **Rà soát BTL #36 (28/12/2026):** Baseline MVP 30/11/2026–02/01/2027 (34 ngày lịch); BTL 28/12/2026–14/01/2027; thi 15/01/2027. Kế hoạch hiệu chỉnh chờ PM xác nhận, không phải kết quả thực tế.
| Thành viên | Issues đầu mối | E WBS | HID | E tổng | Utilization | E + 15% | Utilization gồm dự phòng |
|---|---|---:|---:|---:|---:|---:|---:|
| Huyền | #2, #4, #5, #15, #16, #20, #26, #27, #28, #33, #35 | 41 | 3 | 44 | 63,57% | 50,60 | 73,11% |
| Thủy | #6, #8, #9, #12, #23, #24, #30, #34 | 41 | 2 | 43 | 62,13% | 49,45 | 71,44% |
| Hưng | #7, #10, #13, #14, #19, #22 | 41 | 3 | 44 | 63,57% | 50,60 | 73,11% |
| Khải | #3, #11, #17, #18, #21, #25, #29, #31, #32 | 47 | 2 | 49 | 70,79% | 56,35 | 81,41% |
| **Nhóm** | 34 | 170 | 10 | 180 | 65,02% | 207 | 74,77% |

Chi phí TH3 theo đơn giá quy đổi lịch sử (60–70 nghìn/giờ), khác BAC BTL. Hưng #37 lập BAC với đơn giá 150–250 nghìn/giờ và 10% dự phòng chi phí theo đề; không cộng trùng dự phòng 15% giờ công với 10% chi phí.
