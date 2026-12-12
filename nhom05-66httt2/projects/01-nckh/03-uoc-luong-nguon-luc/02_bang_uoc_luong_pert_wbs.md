# 2. BẢNG ƯỚC LƯỢNG NGUỒN LỰC PERT THEO WBS CẤP 3 VÀ DỰ TOÁN

## Thông tin chung

- **Tên dự án:** Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên.
- **Nhóm thực hiện:** Nhóm 05 – 66HTTT2 (`nhom05-66httt2`).
- **Học phần:** Quản Lý Dự Án Công Nghệ Thông Tin (QLDACNTT).
- **Nhóm trưởng (Project Manager):** Nguyễn Thanh Huyền.
- **Người phụ trách tài liệu:** Bùi Đình Quang Khải (MSV: `2251172380` – Data & Testing).
- **Giảng viên hướng dẫn:** Đỗ Oanh Cường.
- **Khung thời gian thực hiện:** `30/11/2026 – 25/12/2026` (`26 ngày` ≈ `3,7 tuần`, quỹ giờ khả dụng toàn nhóm `210,0 giờ` với `Focus Factor = 0.75`).
- **Tài liệu đối chiếu:** [03_wbs_phan_ra_cong_viec.md](../01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md), [04_raci_va_kiem_soat_pham_vi.md](../01-pham-vi-du-an/04_raci_va_kiem_soat_pham_vi.md), [02_tuyen_bo_pham_vi.md](../01-pham-vi-du-an/02_tuyen_bo_pham_vi.md), [TH2_anh_xa_github_projects.md](../TH2_anh_xa_github_projects.md), [01_co_cau_va_nang_luc_nguon_luc.md](./01_co_cau_va_nang_luc_nguon_luc.md), [03_danh_gia_va_can_bang_nguon_luc.md](./03_danh_gia_va_can_bang_nguon_luc.md) và [04_checklist_kiem_tra_uoc_luong.md](./04_checklist_kiem_tra_uoc_luong.md).

---

## 2.1. Bảng ước lượng PERT 3 điểm cho 100% gói công việc WBS Cấp 3 và công việc ẩn

### Quy ước và công thức tính toán

- **Phương pháp áp dụng:** Ước lượng Bottom-Up kết hợp PERT 3 điểm (`O`: Lạc quan, `M`: Khả dĩ nhất, `P`: Bi quan; đơn vị: **`person-hours`**), thỏa mãn ràng buộc `O <= M <= P`:
  ```text
  Giờ công kỳ vọng:   E     = (O + 4*M + P) / 6
  Độ lệch chuẩn:      sigma = (P - O) / 6
  Phương sai dự án:   Var   = Tổng(sigma_i^2)  =>  sigma_dự_án = sqrt(Var)
  ```
- **Phạm vi ước lượng:** Bao phủ đủ **34 gói công việc chi tiết** từ `1.1` đến `6.3` (khớp 100% cây WBS và 24 nhiệm vụ trên GitHub Projects `TH2`) cộng thêm **02 hạng mục công việc ẩn** (`HID-01`, `HID-02`). Không đưa bất kỳ hạng mục Out-of-Scope nào của Task 01 vào bảng ước lượng.
- **Mức cảnh báo bất định (`sigma`):** `Thấp` (`sigma <= 0,33`), `Trung bình` (`0,34 <= sigma <= 0,67`), `Trung bình – Cao` (`0,68 <= sigma <= 1,00`), `Cao` (`sigma > 1,00` – cần theo dõi sát và trích quỹ dự phòng).

### Bảng ước lượng chi tiết (WBS 1.1 – 6.3 và HID-01 – HID-02)

| Mã WBS | Gói công việc (khớp WBS & Issue TH2) | Phụ trách (`TH2 -> Sau cân bằng`) | `O` | `M` | `P` | `E` (`giờ`) | `sigma` | Cảnh báo bất định | Cơ sở ước lượng (`Basis of Estimates`) |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **1.1** | Xây dựng tổng quan và mục tiêu dự án | Huyền | 3 | 4 | 5 | **4,0** | 0,33 | Thấp | Biên soạn ~250 dòng tài liệu mục tiêu SMART, bối cảnh và 5 nhóm chức năng MVP. |
| **1.2** | Xác định tuyên bố phạm vi, WBS và ma trận RACI | Huyền *(phối hợp 4 TV)* | 4 | 6 | 8 | **6,0** | 0,67 | Trung bình | Rà soát chéo 3 tệp `02`, `03`, `04` (34 gói WBS, In/Out-of-Scope, quy trình CR). |
| **1.3** | Lập kế hoạch tiến độ, theo dõi và điều phối nhóm | Huyền | 2 | 3 | 4 | **3,0** | 0,33 | Thấp | Thiết lập GitHub Projects (24 Issues, Views Board/Table, mốc 26 ngày). |
| **1.4** | Quản lý rủi ro và tổng hợp báo cáo dự án | Huyền | 2 | 3 | 4 | **3,0** | 0,33 | Thấp | Tổng hợp rủi ro kỹ thuật NLP/tiến độ và kiểm tra tính nhất quán hồ sơ nhóm. |
| **2.1** | Khảo sát nhu cầu quản lý và tìm kiếm tài liệu của sinh viên | Thủy | 4 | 6 | 8 | **6,0** | 0,67 | Trung bình | Khảo sát mẫu nhu cầu sinh viên CNTT/HTTT ĐH Thủy lợi và tổng hợp pain-points. |
| **2.2** | Nghiên cứu kỹ thuật NLP, Embedding và Semantic Search | Thủy *(Hưng hỗ trợ)* | 8 | 12 | 16 | **12,0** | 1,33 | **Cao** | So sánh các model Embedding tiếng Việt/đa ngôn ngữ và thử nghiệm vector cosine search (`+2h` so với TH2). |
| **2.3** | Nghiên cứu phương pháp gợi ý tài liệu học tập thông minh | Thủy *(Khải hỗ trợ)* | 6 | 8 | 10 | **8,0** | 0,67 | Trung bình | Nghiên cứu 3 cơ chế gợi ý MVP: theo môn học, chủ đề quan tâm và lịch sử truy vấn. |
| **2.4** | Phân tích, đặc tả yêu cầu chức năng và phi chức năng (MVP) | Thủy | 4 | 6 | 8 | **6,0** | 0,67 | Trung bình | Đặc tả 5 nhóm chức năng cốt lõi, phân quyền Sinh viên/Quản trị viên và tiêu chí phản hồi. |
| **3.1** | Thiết kế kiến trúc tổng thể hệ thống | Hưng | 3 | 4 | 5 | **4,0** | 0,33 | Thấp | Vẽ sơ đồ kiến trúc ReactJS – FastAPI – DB – Embedding trên Draw.io (`+0,5h` so với TH2). |
| **3.2** | Thiết kế cơ sở dữ liệu và cấu trúc lưu trữ ngữ nghĩa | Hưng *(Khải hỗ trợ)* | 3 | 5 | 7 | **5,0** | 0,67 | Trung bình | Thiết kế ERD quan hệ + bảng/chỉ mục lưu vector Embedding (`+0,5h` so với TH2). |
| **3.3** | Thiết kế giao diện người dùng (UI/UX Wireframe) | Hưng `->` **Thủy** | 2 | 3 | 4 | **3,0** | 0,33 | Thấp | Vẽ wireframe 5 màn hình chính (đăng nhập, kho tài liệu, tìm kiếm, gợi ý, quản trị). |
| **3.4** | Thiết kế API và luồng xử lý tìm kiếm, gợi ý | Hưng | 3 | 5 | 7 | **5,0** | 0,67 | Trung bình | Đặc tả RESTful API endpoints và sequence flow trích xuất text – tạo vector – truy vấn. |
| **4.1.1** | Đăng ký và đăng nhập | Thủy | 3 | 4 | 5 | **4,0** | 0,33 | Thấp | Xây dựng luồng đăng ký, đăng nhập, xác thực phiên/token và phân quyền cơ bản. |
| **4.1.2** | Quản lý thông tin cá nhân | Thủy | 1 | 2 | 3 | **2,0** | 0,33 | Thấp | Màn hình & API xem/cập nhật họ tên, lớp, ngành học và chủ đề quan tâm. |
| **4.1.3** | Quản lý tài khoản sinh viên | Thủy `->` **Huyền** | 3 | 4 | 5 | **4,0** | 0,33 | Thấp | Lưu trữ hồ sơ sinh viên, trạng thái tài khoản và chức năng đổi mật khẩu. |
| **4.2.1** | Tải lên tài liệu | Hưng | 3 | 5 | 7 | **5,0** | 0,67 | Trung bình | Upload tệp `PDF`/`DOCX`/`PPTX`, kiểm tra định dạng và trích xuất văn bản đầu vào. |
| **4.2.2** | Phân loại theo môn học, chủ đề | Hưng `->` **Khải** | 2 | 3 | 4 | **3,0** | 0,33 | Thấp | Gắn nhãn phân loại theo danh mục môn học, chủ đề và định dạng tài liệu. |
| **4.2.3** | Xem, tải xuống, cập nhật và xóa tài liệu | Hưng | 4 | 6 | 8 | **6,0** | 0,67 | Trung bình | Triển khai 4 thao tác CRUD + xem chi tiết/tải tệp theo phân quyền sở hữu. |
| **4.3.1** | Tìm kiếm bằng từ khóa | Hưng | 3 | 4 | 5 | **4,0** | 0,33 | Thấp | Truy vấn toàn văn theo tiêu đề, mô tả, môn học và từ khóa (`+1h` so với TH2). |
| **4.3.2** | Tìm kiếm bằng câu hỏi tự nhiên | Hưng | 4 | 6 | 8 | **6,0** | 0,67 | Trung bình | Tiền xử lý câu hỏi tiếng Việt và chuyển câu truy vấn thành vector Embedding (`+1h` so với TH2). |
| **4.3.3** | Tìm tài liệu theo mức độ liên quan về ngữ nghĩa | Hưng | 6 | 10 | 14 | **10,0** | 1,33 | **Cao** | Tính độ tương đồng cosine, xếp hạng top-K và tinh chỉnh ngưỡng phù hợp (`+2h` so với TH2). |
| **4.4.1** | Gợi ý theo môn học | Khải | 2 | 3 | 4 | **3,0** | 0,33 | Thấp | Truy vấn và lọc danh sách tài liệu cùng môn học sinh viên đang theo dõi/xem. |
| **4.4.2** | Gợi ý theo chủ đề quan tâm | Khải | 2 | 3 | 4 | **3,0** | 0,33 | Thấp | Ghép cặp chủ đề trong hồ sơ cá nhân với nhãn chủ đề của kho tài liệu đã duyệt. |
| **4.4.3** | Gợi ý dựa trên lịch sử tìm kiếm | Khải | 4 | 6 | 8 | **6,0** | 0,67 | Trung bình | Tổng hợp lịch sử truy vấn gần nhất để đề xuất tài liệu tương đồng liên quan. |
| **4.5.1** | Quản lý tài khoản (Quản trị hệ thống) | Huyền | 2 | 3 | 4 | **3,0** | 0,33 | Thấp | Giao diện và API quản trị viên xem danh sách, khóa/mở và phân quyền tài khoản. |
| **4.5.2** | Kiểm duyệt tài liệu | Huyền | 2 | 3 | 4 | **3,0** | 0,33 | Thấp | Luồng duyệt/từ chối tài liệu mới tải lên để ngăn tài liệu trùng lặp, kém chất lượng. |
| **4.5.3** | Quản lý danh mục tài liệu | Huyền | 3 | 4 | 5 | **4,0** | 0,33 | Thấp | Chức năng CRUD danh mục môn học và chủ đề chuẩn hóa toàn hệ thống. |
| **5.1** | Thu thập, chuẩn hóa và phân loại bộ tài liệu mẫu | Khải | 4 | 6 | 8 | **6,0** | 0,67 | Trung bình | Thu thập 40–60 tệp sạch văn bản cho 4–5 môn CNTT/HTTT và chuẩn hóa metadata. |
| **5.2** | Kiểm thử chức năng cho 5 nhóm chức năng hệ thống | Khải | 6 | 8 | 10 | **8,0** | 0,67 | Trung bình | Thiết kế ~30–40 Test Case cho luồng Sinh viên & Quản trị viên và chạy kiểm thử. |
| **5.3** | Đánh giá hiệu quả tìm kiếm ngữ nghĩa và gợi ý tài liệu | Khải | 3 | 6 | 9 | **6,0** | 1,00 | **TB – Cao** | So sánh kết quả tìm kiếm từ khóa vs ngữ nghĩa trên bộ câu hỏi mẫu (`+1h` so với TH2). |
| **5.4** | Khắc phục lỗi và lập báo cáo kiểm thử | Khải *(Hưng sửa lỗi)* | 2 | 4 | 6 | **4,0** | 0,67 | Trung bình | Log lỗi, phối hợp fix bug Critical/Major và tổng hợp báo cáo đánh giá (`+1h` so với TH2). |
| **6.1** | Đóng gói và triển khai phiên bản MVP | Khải *(Hưng hỗ trợ)* | 4 | 6 | 8 | **6,0** | 0,67 | Trung bình | Cấu hình script khởi chạy môi trường Backend, Frontend, DB và kiểm tra chạy thử. |
| **6.2** | Hoàn thiện tài liệu kỹ thuật và hướng dẫn sử dụng | Huyền | 3 | 4 | 5 | **4,0** | 0,33 | Thấp | Viết hướng dẫn cài đặt môi trường và tài liệu hướng dẫn sử dụng cho 2 vai trò (`+0,5h` so với TH2). |
| **6.3** | Chuẩn bị báo cáo tổng kết, slide và demo nghiệm thu | Huyền *(cả 4 TV)* | 3 | 5 | 7 | **5,0** | 0,67 | Trung bình | Tổng hợp báo cáo đồ án, slide thuyết trình và diễn tập kịch bản demo (`+0,5h` so với TH2). |
| **HID-01** | *Công việc ẩn:* Họp nhóm định kỳ & đồng bộ GitHub Projects | Cả 4 thành viên *(Huyền 2h, Thủy 1h, Hưng 1h, Khải 1h)* | 3 | 5 | 7 | **5,0** | 0,67 | Trung bình | 4 buổi họp tuần rà soát tiến độ, quản lý CR và cập nhật Board/Table GitHub Projects. |
| **HID-02** | *Công việc ẩn:* Tích hợp hệ thống & sửa lỗi phát sinh | Cả 4 thành viên *(Hưng 2h, Huyền 1h, Thủy 1h, Khải 1h)* | 3 | 5 | 7 | **5,0** | 0,67 | Trung bình | Kết nối chéo Frontend – Backend – Embedding/DB và xử lý bug phát sinh khi ghép module. |
| **TỔNG** | **34 gói WBS Cấp 3 + 02 công việc ẩn (`Base Demand`)** | **04 thành viên** | **119** | **180** | **241** | **180,0** | **3,73** *(dự án)* | — | **160,0h (TH2) + 10,0h (điều chỉnh PERT) + 10,0h (HID-01, HID-02) = 180,0h** |

> **Lưu ý về phân bổ công việc ẩn (`HID-01`, `HID-02` = `10,0 giờ`):** Được phân bổ theo mức đóng góp thực tế cho từng thành viên gồm: Nguyễn Thanh Huyền **`3,0 giờ`** (`2h + 1h`), Vũ Thu Thủy **`2,0 giờ`** (`1h + 1h`), Trần Viết Hưng **`3,0 giờ`** (`1h + 2h`) và Bùi Đình Quang Khải **`2,0 giờ`** (`1h + 1h`), khớp với bảng đối chiếu tại [03_danh_gia_va_can_bang_nguon_luc.md](./03_danh_gia_va_can_bang_nguon_luc.md).

---

## 2.2. Tổng hợp Bottom-Up theo giai đoạn WBS Cấp 2 và Quỹ dự phòng rủi ro

| Giai đoạn / Hạng mục | Số gói công việc | Giờ TH2 sơ bộ | Điều chỉnh PERT | Tổng `E` (`giờ`) | Tỷ trọng (`% Base`) | Ghi chú quản trị |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **1.0 Khởi tạo và Quản lý dự án** | 4 (`1.1–1.4`) | `16,0` | `0,0` | **`16,0`** | `8,9%` | Đã chốt bộ hồ sơ phạm vi, WBS, RACI |
| **2.0 Nghiên cứu và Phân tích yêu cầu** | 4 (`2.1–2.4`) | `30,0` | `+2,0` | **`32,0`** | `17,8%` | Tăng `2h` cho nghiên cứu NLP/Embedding (`2.2`) |
| **3.0 Thiết kế hệ thống và Dữ liệu** | 4 (`3.1–3.4`) | `16,0` | `+1,0` | **`17,0`** | `9,4%` | Chuyển `3.3` (`3h`) sang Thủy để giảm tải cho Hưng |
| **4.0 Phát triển hệ thống (5 nhóm chức năng)** | 15 (`4.1.1–4.5.3`) | `62,0` | `+4,0` | **`66,0`** | `36,7%` | Tăng `4h` cho Semantic Search (`4.3`); chuyển `4.1.3` & `4.2.2` |
| **5.0 Dữ liệu mẫu, Kiểm thử và Đánh giá** | 4 (`5.1–5.4`) | `22,0` | `+2,0` | **`24,0`** | `13,3%` | Tăng `2h` đánh giá ngữ nghĩa (`5.3`) & xử lý lỗi (`5.4`) |
| **6.0 Triển khai MVP và Bàn giao** | 3 (`6.1–6.3`) | `14,0` | `+1,0` | **`15,0`** | `8,3%` | Tăng `1h` hoàn thiện tài liệu, slide và diễn tập demo |
| **Công việc ẩn (`HID-01`, `HID-02`)** | 2 | `0,0` | `+10,0` | **`10,0`** | `5,6%` | Họp tuần, đồng bộ TH2, tích hợp liên module & fix bug |
| **TỔNG NỖ LỰC CƠ BẢN (`Base Demand`)** | **36** | **`160,0`** | **`+20,0`** | **`180,0`** | **`100,0%`** | **Chưa bao gồm quỹ dự phòng rủi ro** |
| **Quỹ dự phòng rủi ro (`Contingency Reserve – 15%`)** | — | — | — | **`27,0`** | `15,0%` | Tách riêng `15% × 180,0` theo tiêu chí `C08` (xử lý `WBS 2.2`, `4.3.3`, `5.3`) |
| **TỔNG NỖ LỰC DỰ KIẾN (`Total Demand`)** | **36** | — | — | **`207,0`** | — | **Đảm bảo nằm trong trần `Total Capacity = 210,0 giờ` (dư `+3,0 giờ`)** |

---

## 2.3. Ước lượng tài nguyên phi nhân sự và Dự toán ngân sách

### 2.3.1. Ước lượng nguồn lực phi nhân sự (theo cấu trúc RBS)

| Nhóm RBS | Hạng mục tài nguyên | Định mức ước lượng cho toàn dự án | Đơn vị đo | Chi phí thực tế | Nguồn cung cấp / Dự phòng |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **2. Hạ tầng tính toán** | Máy trạm phát triển cá nhân | `4 laptop` (Windows 10/11, CPU i5/Ryzen 5, RAM `8–16 GB`) | Máy / GB RAM | `0 VNĐ` | Thiết bị sẵn có của 4 thành viên |
| **2. Hạ tầng tính toán** | GPU Cloud xử lý Embedding (dự phòng) | `0 – 8 giờ` trên Google Colab / Kaggle Free Tier | Giờ GPU | `0 VNĐ` | Gói miễn phí (chỉ kích hoạt nếu CPU xử lý chậm) |
| **3. Phần mềm & Công cụ** | Công cụ quản lý, thiết kế & IDE | `4 tài khoản` GitHub, GitHub Projects, VS Code, Draw.io | Tài khoản | `0 VNĐ` | Tài khoản miễn phí hiện có |
| **3. Phần mềm & Công cụ** | Framework & Model AI mã nguồn mở | ReactJS, FastAPI, PostgreSQL/MySQL + `Sentence-Transformers` | Bộ mã nguồn | `0 VNĐ` | 100% mã nguồn mở, không dùng LLM API trả phí |
| **3. Dữ liệu NCKH** | Bộ tài liệu học tập mẫu (MVP) | `40–60 tệp` (`PDF`/`DOCX`/`PPTX` có lớp text), tổng `< 1 GB` | Tệp / GB | `0 VNĐ` | Tự thu thập & chuẩn hóa từ học liệu mở của sinh viên ĐH Thủy lợi |

### 2.3.2. Dự toán chi phí thực chi và chi phí nhân công quy đổi giả định (`VNĐ`)

Để đáp ứng đầy đủ cả **thực tế tài chính sinh viên (`0 VNĐ`)** lẫn **yêu cầu thực hành lập dự toán chi phí CNTT** (như đã tham chiếu tại mục 1.1 RBS và mục 1.4.4 của [01_co_cau_va_nang_luc_nguon_luc.md](./01_co_cau_va_nang_luc_nguon_luc.md)), dự toán được tách thành 2 lớp rõ ràng:

| Hạng mục chi phí | Cơ sở định lượng (sau cân bằng tải) | Đơn giá quy đổi tham chiếu | Thành tiền giả định (`VNĐ`) | Thực chi tiền mặt (`VNĐ`) |
| :--- | :---: | :---: | :---: | :---: |
| **1. Nhân công PM / Admin Dev** (Nguyễn Thanh Huyền) | `42,0 giờ` | `60.000 VNĐ/giờ` | `2.520.000` | `0` |
| **2. Nhân công BA / UI Wireframe** (Vũ Thu Thủy) | `43,0 giờ` | `60.000 VNĐ/giờ` | `2.580.000` | `0` |
| **3. Nhân công Technical Dev** (Trần Viết Hưng) | `48,0 giờ` | `70.000 VNĐ/giờ` | `3.360.000` | `0` |
| **4. Nhân công Data & QA** (Bùi Đình Quang Khải) | `47,0 giờ` | `60.000 VNĐ/giờ` | `2.820.000` | `0` |
| **Tổng chi phí nhân công cơ bản (`Base Cost`)** | **`180,0 giờ`** | — | **`11.280.000`** | **`0`** |
| **5. Chi phí hạ tầng, phần mềm, API & dữ liệu** | `04 laptop`, OSS, Free Tier, `40–60` tệp | `0 VNĐ` | `0` | `0` |
| **6. Dự phòng rủi ro (`Contingency Reserve – 15%`)** | `27,0 giờ` dự phòng (`15% × Base Cost`) | `15%` | `1.692.000` | `0` |
| **TỔNG DỰ TOÁN TOÀN DỰ ÁN** | **`207,0 giờ`** | — | **`12.972.000 VNĐ`** | **`0 VNĐ`** |

---

## 2.4. Kết luận

Bảng ước lượng PERT 3 điểm đã định lượng đầy đủ cho toàn bộ **34 gói công việc WBS Cấp 3** cùng **02 hạng mục công việc ẩn** (`HID-01`, `HID-02`), cho tổng nỗ lực cơ bản là **`180,0 giờ`** và tổng nỗ lực có quỹ dự phòng `15%` là **`207,0 giờ`** — hoàn toàn khả thi trong quỹ thời gian khả dụng **`210,0 giờ`** của nhóm và ngân sách thực chi **`0 VNĐ`**. Kết quả này là đầu vào trực tiếp để đánh giá quá tải ở [03_danh_gia_va_can_bang_nguon_luc.md](./03_danh_gia_va_can_bang_nguon_luc.md) và cập nhật đồng bộ trường `Estimate` trên GitHub Projects.
