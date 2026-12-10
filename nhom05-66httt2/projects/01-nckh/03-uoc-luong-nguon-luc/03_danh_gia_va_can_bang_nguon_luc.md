# 3. ĐÁNH GIÁ VÀ CÂN BẰNG NGUỒN LỰC

## 3.1. Thông tin chung và đối chiếu tổng quan Demand vs Capacity

- **Tên dự án:** Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên.
- **Nhóm thực hiện:** Nhóm 05 – 66HTTT2 (`nhom05-66httt2`).
- **Học phần:** Quản Lý Dự Án Công Nghệ Thông Tin (QLDACNTT).
- **Nhóm trưởng (Project Manager):** Nguyễn Thanh Huyền.
- **Giảng viên hướng dẫn:** Đỗ Oanh Cường.
- **Mục tiêu tài liệu:** Đánh giá khoảng trống kỹ năng (Skill Gap), điểm nghẽn nhân sự (SPOF), tính khả thi về dữ liệu – hạ tầng – chi phí và thực hiện cân bằng tải công việc để bảo đảm không có thành viên nào quá tải (`Utilization <= 100%`) và độ chênh lệch tải giữa các thành viên ở mức hợp lý (`<= 20%`).
- **Cơ sở đối chiếu:** Bộ WBS 34 gói ([03_wbs_phan_ra_cong_viec.md](../01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md)), ma trận RACI ([04_raci_va_kiem_soat_pham_vi.md](../01-pham-vi-du-an/04_raci_va_kiem_soat_pham_vi.md)), phạm vi MVP ([02_tuyen_bo_pham_vi.md](../01-pham-vi-du-an/02_tuyen_bo_pham_vi.md)), bảng tiến độ `30/11/2026 – 25/12/2026` ([TH2_anh_xa_github_projects.md](../TH2_anh_xa_github_projects.md)) và checklist `C08–C13` ([04_checklist_kiem_tra_uoc_luong.md](./04_checklist_kiem_tra_uoc_luong.md)).

**Bảng đối chiếu tổng quan nhu cầu (`Demand`) và năng lực khả dụng (`Capacity`) toàn nhóm:**

| Chỉ tiêu tổng hợp | Giá trị (`giờ`) | Tỷ lệ / Ghi chú |
| :--- | :---: | :--- |
| Nhu cầu sơ bộ ban đầu trên TH2 (24 nhiệm vụ) | `160,0` | Chưa tính độ bất định PERT và công việc ẩn |
| Điều chỉnh PERT (`+10,0`) & Công việc ẩn `HID-01`, `HID-02` (`+10,0`) | `+20,0` | Tập trung ở nghiên cứu NLP (`2.2`), Semantic Search (`4.3`) và kiểm thử (`5.x`) |
| **Tổng nhu cầu thực thi cơ bản (`Base Demand`)** | **`180,0`** | Tương đương `85,7%` năng lực khả dụng toàn nhóm |
| **Quỹ dự phòng rủi ro (`Contingency Reserve` – 15%)** | **`27,0`** | Tách riêng `15% × 180,0` theo tiêu chí `C08` |
| **Tổng nhu cầu có dự phòng (`Total Demand`)** | **`207,0`** | `180,0 + 27,0` giờ |
| **Tổng năng lực khả dụng (`Total Capacity`)** | **`210,0`** | `4 thành viên × 52,5 giờ` (đã áp dụng `Focus Factor = 0.75`) |
| **Độ dư an toàn (`Capacity - Total Demand`)** | **`+3,0`** | Đáp ứng đủ cả `Base Demand` lẫn toàn bộ `15% Contingency Reserve` |

---

## 3.2. Đánh giá năng lực nhân sự, Skill Gap và Single Point of Failure

### 3.2.1. Tổng hợp năng lực kỹ thuật theo Skill Matrix (Thang 1–5)

Đối chiếu với `Skill Matrix` (thang điểm **1–5**: `1: Mới tiếp cận`, `2: Cơ bản`, `3: Khá – làm được mức MVP`, `4: Thành thạo`, `5: Chuyên sâu/Nòng cốt`) tại `01_co_cau_va_nang_luc_nguon_luc.md` (Mục 1.2):

| Nhóm kỹ năng / Năng lực | Huyền (PM) | Thủy (BA) | Hưng (Dev) | Khải (Data/QA) | Yêu cầu tối thiểu | Nhận xét |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| Quản lý dự án & GitHub Projects | **5** | 4 | 3 | 3 | 3 | Đáp ứng tốt |
| Phân tích nghiệp vụ & Đặc tả MVP | 4 | **5** | 3 | 3 | 3 | Đáp ứng tốt |
| Thiết kế UI/UX Wireframe & ReactJS | 2 | **4** | **4** | 2 | 3 | Thủy mạnh Wireframe, Hưng mạnh ReactJS |
| Backend API (Python / FastAPI) | 2 | 1 | **5** | 2 | 3 | **SPOF tập trung ở Hưng** |
| Thiết kế CSDL & Lưu trữ vector | 2 | 2 | **4** | **4** | 3 | Đáp ứng tốt |
| NLP, Embedding & Tìm kiếm ngữ nghĩa | 1 | 2 | **4** | 2 | 3 | **Skill Gap & SPOF** |
| Thuật toán gợi ý & Chuẩn hóa dữ liệu | 2 | 2 | 3 | **4** | 3 | Đáp ứng mức MVP |
| Kiểm thử & Đánh giá chất lượng | 3 | 3 | 2 | **5** | 3 | Đáp ứng tốt |

### 3.2.2. Nhận diện Skill Gap và Single Point of Failure (SPOF)

| Mã | Hạng mục phát hiện | Loại vấn đề | Nhân sự liên quan | Mức độ | Mô tả chi tiết |
| :---: | :--- | :---: | :--- | :---: | :--- |
| **SG-01** | Tích hợp Embedding tiếng Việt & Vector Search | Skill Gap + SPOF | Trần Viết Hưng | **Cao** | Chỉ Hưng làm chủ kỹ thuật (`4/5`), các thành viên khác ở mức `1–2/5`; dễ tắc nghẽn ở nhóm chức năng `4.3`. |
| **SG-02** | Xây dựng & kết nối Backend FastAPI với ReactJS | SPOF | Trần Viết Hưng | **Cao** | Phần lớn tác vụ lập trình (`3.x`, `4.2`, `4.3`) tập trung ở Hưng (`5/5`). |
| **SG-03** | Chuẩn hóa quy tắc gợi ý & đánh giá độ chính xác | Skill Gap | Bùi Đình Quang Khải | **Trung bình** | Cần bộ tiêu chí đánh giá rõ cho tìm kiếm ngữ nghĩa và gợi ý trên tập tài liệu mẫu nhỏ. |
| **SG-04** | Đồng bộ đặc tả nghiệp vụ sang Wireframe & Quản trị | Skill Gap | Vũ Thu Thủy, Nguyễn Thanh Huyền | **Trung bình** | Dễ phát sinh sửa chéo giữa `4.1` và `4.5` nếu đặc tả `2.4` và wireframe `3.3` không chốt sớm. |

### 3.2.3. Phương án đào tạo chéo và nhân sự dự phòng (Training & Backup)

- **Đào tạo chéo nội bộ:** Hưng tổ chức 01 buổi chia sẻ kỹ thuật (2 giờ) đầu Giai đoạn `3.0` để hướng dẫn Huyền và Khải cấu trúc FastAPI, cách chạy script tạo Embedding và API tìm kiếm mẫu; Thủy phối hợp Khải chốt quy tắc gợi ý MVP (`2.3`–`2.4`) trước ngày `08/12/2026`.
- **Phân công nhân sự dự phòng (`Backup Owner`):**
  - **Nhóm `4.1` & `4.5` (Người dùng & Quản trị):** Huyền và Thủy hỗ trợ chéo (Huyền phụ trách `4.5` và `4.1.3`; Thủy phụ trách luồng nghiệp vụ `4.1.1–4.1.2`).
  - **Nhóm `4.2` & `4.3` (Tài liệu & Tìm kiếm ngữ nghĩa):** Khải làm dự phòng cấp 1 cho phần xử lý văn bản đầu vào, phân loại (`4.2.2`) và kiểm thử truy vấn ngữ nghĩa (`5.3`).
  - **Nhóm `1.0` & `6.0` (Quản lý & Bàn giao):** Thủy làm dự phòng cho Huyền về cập nhật GitHub Projects và tổng hợp báo cáo nghiệm thu.

---

## 3.3. Đánh giá tính khả thi dữ liệu, hạ tầng và chi phí

### 3.3.1. Tính khả thi về nguồn dữ liệu học tập
- **Quy mô mẫu MVP:** Thu thập **40–60 tài liệu sạch văn bản** (`PDF`, `DOCX`, `PPTX` có lớp text trích xuất được) thuộc **4–5 môn học cốt lõi** của sinh viên CNTT/HTTT (ĐH Thủy lợi) như *Cơ sở dữ liệu*, *Nhập môn AI*, *Phân tích thiết kế hệ thống*, *Quản lý dự án CNTT*.
- **Giải pháp dự phòng:** Loại bỏ ngay tệp ảnh scan chữ viết tay (thuộc Out-of-Scope trong `02_tuyen_bo_pham_vi.md`); bổ sung tài liệu Markdown/PDF chuẩn từ học liệu mở hợp lệ nếu thiếu mẫu tiếng Việt theo chủ đề.

### 3.3.2. Tính khả thi về phần cứng, Cloud và chi phí (`0 VNĐ`)

Dự án không có ngân sách thương mại nên 100% công cụ, mô hình và hạ tầng triển khai theo định hướng **0 VNĐ (mã nguồn mở / gói miễn phí)**:

| Thành phần | Hiện trạng / Giải pháp sử dụng | Chi phí | Đánh giá | Phương án dự phòng miễn phí |
| :--- | :--- | :---: | :---: | :--- |
| **Máy trạm phát triển** | 4 laptop cá nhân (Windows 10/11, i5/Ryzen 5, RAM 8–16 GB) chạy ReactJS, FastAPI, DB local | `0 VNĐ` | Khả thi | Chạy tách từng dịch vụ hoặc dùng `venv` nhẹ |
| **Xử lý Embedding (NLP)** | Model mã nguồn mở nhẹ (`paraphrase-multilingual-MiniLM-L12-v2` / `vietnamese-bi-encoder`) trên CPU | `0 VNĐ` | Cần tối ưu | Tiền xử lý vector trên **Google Colab / Kaggle (Free Tier)** rồi nạp vào DB |
| **Lưu trữ dữ liệu & Vector** | PostgreSQL / MySQL cục bộ kết hợp FAISS / pgvector | `0 VNĐ` | Khả thi | Dùng **SQLite + NumPy cosine similarity** cho tập mẫu MVP |
| **Quản lý & Demo MVP** | VS Code, Draw.io, GitHub, GitHub Projects; trình diễn Local MVP | `0 VNĐ` | Khả thi 100% | Không dùng API trả phí; tùy chọn Render/Vercel free tier nếu cần public |

---

## 3.4. Phân tích tải công việc (`Demand` vs `Capacity`) và cân bằng nguồn lực

### 3.4.1. Thiết lập quỹ giờ khả dụng thực tế (`Capacity / Available Hours`)
- **Khung thời gian thực hiện:** Từ **30/11/2026 đến 25/12/2026** (`26 ngày` ≈ `3,7 tuần`).
- **Quỹ thời gian thô (`Gross Hours`):** Sau khi trừ lịch học chính khóa, lịch ôn thi cuối kỳ và việc cá nhân, mỗi thành viên dành trung bình `~19 giờ/tuần`, tương đương **`70,0 giờ` thô/người**.
- **Quỹ giờ khả dụng (`Focus Factor = 0.75`):** `Available Hours = 70,0 × 0.75 = 52,5 giờ/người` (tổng toàn nhóm = **`210,0 giờ`**).

### 3.4.2. Đối chiếu `Demand` vs `Capacity` trước cân bằng tải

| Thành viên | TH2 sơ bộ | Chênh lệch PERT | Công việc ẩn (`HID-01`, `HID-02`) | `Demand` trước cân bằng (`giờ`) | `Capacity` (`giờ`) | `Utilization %` | Trạng thái |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Nguyễn Thanh Huyền** (PM) | 34,0 | +1,0 | +3,0 | **38,0** | 52,5 | **72,4%** | Thấp |
| **Vũ Thu Thủy** (BA) | 40,0 | +2,0 | +2,0 | **44,0** | 52,5 | **83,8%** | Hợp lý |
| **Trần Viết Hưng** (Dev) | 46,0 | +5,0 | +3,0 | **54,0** | 52,5 | **102,9%** | **Quá tải (> 100%)** |
| **Bùi Đình Quang Khải** (Data/QA) | 40,0 | +2,0 | +2,0 | **44,0** | 52,5 | **83,8%** | Hợp lý |
| **Tổng cộng / Chênh lệch** | **160,0** | **+10,0** | **+10,0** | **180,0** | **210,0** | **Chênh lệch: 30,5%** | **Chưa đạt C10** |

**Phân tích bất cân đối:** Bảng TH2 ban đầu gộp cả phần Thiết kế UI/UX (`WBS 3.3`) và Phân loại tài liệu (`WBS 4.2.2`) cho Hưng, khiến Hưng bị quá tải **`102,9%`** (`> 100%`) và độ chênh lệch tải giữa cao nhất – thấp nhất là **`30,5%`** (`> 20%`).

### 3.4.3. Phương án điều chuyển cân bằng tải (Resource Leveling) theo RACI

| STT | Mã WBS | Nội dung công việc điều chuyển | Chuyển từ | Chuyển sang | Số giờ | Căn cứ RACI & Năng lực |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| **1** | `WBS 3.3` | Thiết kế giao diện người dùng (UI/UX Wireframe) | Trần Viết Hưng | Vũ Thu Thủy | `3,0` | Thủy là `R` trong RACI và đạt `4/5` kỹ năng Wireframe |
| **2** | `WBS 4.2.2` | Phân loại tài liệu theo môn học, chủ đề & gắn nhãn | Trần Viết Hưng | Bùi Đình Quang Khải | `3,0` | Khải là `R` dữ liệu/phân loại trong RACI |
| **3** | `WBS 4.1.3` | Quản lý thông tin tài khoản sinh viên | Vũ Thu Thủy | Nguyễn Thanh Huyền | `4,0` | Khớp trọn thẻ TH2, liên thông trực tiếp với `4.5.1` của Huyền |

### 3.4.4. Kết quả đối chiếu `Demand` vs `Capacity` sau cân bằng tải

| Thành viên | `Demand` trước (`giờ`) | Điều chỉnh (`giờ`) | `Demand` sau (`giờ`) | `Capacity` (`giờ`) | `Utilization %` sau cân bằng | Quỹ dư cá nhân (`giờ`) | Trạng thái |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Nguyễn Thanh Huyền** (PM) | 38,0 | +4,0 | **42,0** | 52,5 | **80,0%** | 10,5 | Đạt chuẩn |
| **Vũ Thu Thủy** (BA) | 44,0 | +3,0 / -4,0 | **43,0** | 52,5 | **81,9%** | 9,5 | Đạt chuẩn |
| **Trần Viết Hưng** (Dev) | 54,0 | -6,0 | **48,0** | 52,5 | **91,4%** | 4,5 | Đạt chuẩn |
| **Bùi Đình Quang Khải** (Data/QA) | 44,0 | +3,0 | **47,0** | 52,5 | **89,5%** | 5,5 | Đạt chuẩn |
| **Tổng cộng / Đánh giá** | **180,0** | **0,0** | **180,0** | **210,0** | **Max 91,4% – Min 80,0%** | **30,0 (phủ đủ 27,0 Reserve 15%)** | **Đạt C10** |

**Kiểm chứng đạt tiêu chí `C08` và `C10`:** Không còn thành viên nào quá tải (`Max = 91,4% <= 100%`), độ chênh lệch tải giữa cao nhất và thấp nhất giảm từ `30,5%` xuống **`11,4%`** (`<= 20%`), tỷ lệ đóng góp giữ đều quanh mức `23,3%–26,7%`, và phần quỹ dư `30,0 giờ` đủ bao phủ toàn bộ `15% Contingency Reserve` (`27,0 giờ`).

---

## 3.5. Đồng bộ GitHub Projects (`C13`) và Kết luận

- **Các cập nhật đã ánh xạ vào [TH2_anh_xa_github_projects.md](../TH2_anh_xa_github_projects.md) & GitHub Project `TH2 - Quan ly du an NCKH - nhom05-66httt2`:**
  1. Tách `[WBS 3.3]` (`3 giờ`) giao **Vũ Thu Thủy**, giữ `[WBS 3.4]` (`5 giờ`) cho **Trần Viết Hưng**.
  2. Tách `[WBS 4.2.2]` (`3 giờ`) giao **Bùi Đình Quang Khải**, giữ `[WBS 4.2.1]` (`5 giờ`) cho **Trần Viết Hưng**.
  3. Chuyển `[WBS 4.1.3]` (`4 giờ`) cho **Nguyễn Thanh Huyền**.
  4. Cập nhật `Estimate` theo kết quả PERT (`WBS 2.2`, `3.1-3.2`, `4.3.1-4.3.2`, `4.3.3`, `5.3-5.4`, `6.2-6.3`) và bổ sung 02 đầu việc ẩn `HID-01`, `HID-02` (tổng `180 giờ`).
- **Kết luận:** Với phương án đào tạo chéo, hạ tầng miễn phí `0 VNĐ`, dữ liệu mẫu tập trung và kế hoạch cân bằng tải hợp lý, Nhóm 05 – 66HTTT2 hoàn toàn **khả thi hoàn thành phiên bản MVP đúng hạn `30/11/2026 – 25/12/2026`**.
