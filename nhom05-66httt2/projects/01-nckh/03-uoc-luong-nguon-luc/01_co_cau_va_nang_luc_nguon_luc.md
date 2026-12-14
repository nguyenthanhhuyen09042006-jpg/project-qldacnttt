# 1. CƠ CẤU VÀ NĂNG LỰC NGUỒN LỰC DỰ ÁN

## Thông tin chung

- **Tên dự án:** Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên.
- **Nhóm thực hiện:** Nhóm 05 – 66HTTT2 (`nhom05-66httt2`).
- **Học phần:** Quản Lý Dự Án Công Nghệ Thông Tin (QLDACNTT).
- **Nhóm trưởng (Project Manager):** Nguyễn Thanh Huyền.
- **Người phụ trách tài liệu:** Vũ Thu Thủy (MSV: `2451160836` – Business Analyst).
- **Giảng viên hướng dẫn:** Đỗ Oanh Cường.
- **Khung thời gian thực hiện:** `30/11/2026 – 25/12/2026` (`26 ngày` ≈ `3,7 tuần`).
- **Tài liệu đối chiếu:** [danhsachnhom.md](../../../danhsachnhom.md), [02_tuyen_bo_pham_vi.md](../01-pham-vi-du-an/02_tuyen_bo_pham_vi.md), [03_wbs_phan_ra_cong_viec.md](../01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md), [04_raci_va_kiem_soat_pham_vi.md](../01-pham-vi-du-an/04_raci_va_kiem_soat_pham_vi.md), [TH2_anh_xa_github_projects.md](../TH2_anh_xa_github_projects.md), [03_danh_gia_va_can_bang_nguon_luc.md](./03_danh_gia_va_can_bang_nguon_luc.md) và [04_checklist_kiem_tra_uoc_luong.md](./04_checklist_kiem_tra_uoc_luong.md).

---

## 1.1. Cấu trúc phân rã nguồn lực (RBS — Resource Breakdown Structure)

Để đảm bảo thống nhất đơn vị đo lường khi ước lượng PERT và đánh giá khả thi ở các tài liệu tiếp theo, toàn bộ nguồn lực phục vụ đề tài NCKH được phân loại thành **04 nhóm theo chuẩn RBS**:

```text
RBS 0.0: NGUỒN LỰC DỰ ÁN NCKH (NHÓM 05 – 66HTTT2)
├── 1.0 Nhân lực (Human Resources)                         [Đơn vị: person-hours]
│   ├── 1.1 Quản lý dự án & Quản trị hệ thống (PM / Admin Dev) – Nguyễn Thanh Huyền
│   ├── 1.2 Phân tích nghiệp vụ & UI Wireframe (BA)            – Vũ Thu Thủy
│   ├── 1.3 Kiến trúc, Backend/Frontend & NLP (Technical Dev)  – Trần Viết Hưng
│   └── 1.4 Dữ liệu, Gợi ý & Kiểm thử chất lượng (Data & QA)   – Bùi Đình Quang Khải
│
├── 2.0 Hạ tầng tính toán & Thiết bị (Hardware / Compute)  [Đơn vị: cấu hình / giờ / GB RAM]
│   ├── 2.1 Máy trạm cá nhân (04 laptop Windows 10/11 phát triển & demo cục bộ)
│   └── 2.2 Tài nguyên Cloud miễn phí dự phòng (Google Colab / Kaggle Free Tier)
│
├── 3.0 Phần mềm, Công cụ & Dữ liệu (Software, APIs & Data)[Đơn vị: tài khoản / bộ mẫu / GB]
│   ├── 3.1 Công cụ quản trị & soạn thảo (GitHub, GitHub Projects, VS Code, Draw.io)
│   ├── 3.2 Nền tảng phần mềm & mô hình mã nguồn mở (ReactJS, FastAPI, PostgreSQL/MySQL, Embedding)
│   └── 3.3 Bộ dữ liệu tài liệu học tập mẫu (40–60 tệp PDF/DOCX/PPTX sạch văn bản)
│
└── 4.0 Ngân sách & Dự phòng (Budget & Contingency)        [Đơn vị: VNĐ]
    ├── 4.1 Chi phí trực tiếp hạ tầng, phần mềm & API (0 VNĐ – dùng gói miễn phí/mã nguồn mở)
    ├── 4.2 Chi phí nhân công quy đổi giả định (tham chiếu lập dự toán ở tệp 02)
    └── 4.3 Quỹ dự phòng rủi ro (Contingency Reserve: 15% tổng giờ công cơ bản)     
```

**Bảng tổng hợp chi tiết 04 nhóm nguồn lực RBS và đơn vị đo chuẩn hóa:**

| Nhóm RBS | Thành phần nguồn lực | Số lượng / Quy mô | Đơn vị đo chuẩn | Vai trò trong dự án |
| :--- | :--- | :--- | :---: | :--- |
| **1. Nhân lực** | 04 thành viên kiêm nhiệm (`PM`, `BA`, `Dev`, `Data/QA`) | `210,0` giờ khả dụng toàn nhóm | `person-hours` | Thực hiện 100% gói công việc WBS (`1.0–6.0`) và các công việc ẩn |
| **2. Hạ tầng tính toán** | 04 laptop cá nhân + Google Colab/Kaggle Free Tier (dự phòng) | 4 máy (`8–16 GB RAM`) + GPU miễn phí | `cấu hình / giờ / GB RAM` | Phát triển Backend/Frontend, chạy mô hình Embedding và demo MVP |
| **3. Phần mềm & Dữ liệu** | Công cụ quản lý, framework mã nguồn mở, model Embedding & 40–60 tài liệu mẫu | 4 tài khoản GitHub + 1 bộ mẫu (`< 1 GB`) | `tài khoản / bộ mẫu / GB` | Thiết kế, lập trình 5 nhóm chức năng và kiểm thử tìm kiếm ngữ nghĩa, gợi ý |
| **4. Ngân sách & Dự phòng** | Ngân sách trực tiếp (`0 VNĐ`) + Quỹ dự phòng rủi ro ước lượng (`15%`) | `0 VNĐ` trực tiếp / `27,0 giờ` dự phòng | `VNĐ` / `person-hours` | Đảm bảo khả thi tài chính sinh viên và bù đắp rủi ro kỹ thuật/tiến độ |

---

## 1.2. Ma trận kỹ năng nhân sự (Skill Matrix — Thang điểm 1–5)

Năng lực kỹ thuật thực tế của từng thành viên được đánh giá theo **thang điểm 1–5**:
- **`1`** — Mới tiếp cận (chưa có kinh nghiệm thực hành, cần hướng dẫn chi tiết).
- **`2`** — Cơ bản (nắm được khái niệm, làm được tác vụ đơn giản khi có mẫu).
- **`3`** — Khá (tự triển khai được các tác vụ tiêu chuẩn ở mức độ MVP).
- **`4`** — Thành thạo (chủ động thiết kế, xử lý lỗi tốt và hỗ trợ được thành viên khác).
- **`5`** — Chuyên sâu / Nòng cốt (làm chủ kỹ thuật, chịu trách nhiệm chính trong nhóm).

| STT | Nhóm kỹ năng / Năng lực | Nguyễn Thanh Huyền (PM) | Vũ Thu Thủy (BA) | Trần Viết Hưng (Dev) | Bùi Đình Quang Khải (Data/QA) | Yêu cầu tối thiểu (MVP) | Ghi chú năng lực |
| :-: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| 1 | Quản lý dự án & GitHub Projects | **5** | 4 | 3 | 3 | 3 | Huyền điều phối chính, Thủy hỗ trợ dự phòng |
| 2 | Phân tích nghiệp vụ & Đặc tả MVP | 4 | **5** | 3 | 3 | 3 | Thủy phụ trách chính đặc tả 5 nhóm chức năng |
| 3 | Thiết kế UI/UX Wireframe & ReactJS | 2 | **4** | **4** | 2 | 3 | Thủy mạnh thiết kế Wireframe, Hưng mạnh code ReactJS |
| 4 | Backend API (Python / FastAPI) | 2 | 1 | **5** | 2 | 3 | Cần đào tạo chéo để giảm phụ thuộc duy nhất vào Hưng |
| 5 | Thiết kế CSDL & Lưu trữ vector | 2 | 2 | **4** | **4** | 3 | Hưng và Khải cùng đáp ứng tốt |
| 6 | NLP, Embedding & Tìm kiếm ngữ nghĩa | 1 | 2 | **4** | 2 | 3 | Trọng tâm rủi ro kỹ thuật, cần phối hợp nghiên cứu từ `WBS 2.2` |
| 7 | Thuật toán gợi ý & Chuẩn hóa dữ liệu | 2 | 2 | 3 | **4** | 3 | Khải chủ lực chuẩn hóa dữ liệu và quy tắc gợi ý |
| 8 | Kiểm thử & Đánh giá chất lượng | 3 | 3 | 2 | **5** | 3 | Khải phụ trách chính Test Case và đo chất lượng tìm kiếm |

**Tóm tắt phân tích nhanh từ Skill Matrix:**
- **Điểm mạnh chung:** Nhóm cân đối rõ ràng theo từng khâu: quản lý (`Huyền`), phân tích nghiệp vụ & giao diện (`Thủy`), lập trình Backend/Frontend/NLP (`Hưng`) và dữ liệu/kiểm thử (`Khải`).
- **Điểm cần lưu ý (chuyển sang phân tích sâu ở `03_danh_gia_va_can_bang_nguon_luc.md`):** Hai nhóm kỹ năng **Backend FastAPI** và **NLP/Embedding/Semantic Search** đang tập trung chủ yếu ở Trần Viết Hưng, do đó cần bổ sung giờ nghiên cứu dự phòng (`PERT`) và kế hoạch đào tạo chéo/hỗ trợ từ đầu Giai đoạn `3.0`.

---

## 1.3. Quỹ giờ khả dụng thực tế (`Available Hours`) và `Focus Factor`

### 1.3.1. Công thức và tham số tính toán

- **Khung thời gian thực hiện:** `30/11/2026 – 02/01/2027` (`34 ngày` ≈ `4,9 tuần`), theo lịch các GitHub Issues đã thiết lập tại TH2.
- **Hệ số hiệu suất thực tế (`Focus Factor`):** Áp dụng thống nhất **`0.75`** (nằm trong ngưỡng chuẩn `0.70–0.80`), phản ánh phần thời gian hao hụt do chuyển đổi giữa các môn học, họp trao đổi nhanh, thiết lập môi trường và xử lý gián đoạn.
- **Công thức tính quỹ giờ khả dụng:**

```text
Tổng giờ thô (Gross Hours)      = Số tuần thực hiện (≈ 3,7 tuần) × Số giờ rảnh/tuần (đã trừ lịch học/thi)
Quỹ giờ khả dụng (Available)    = Gross Hours × Focus Factor (0.75)
```

### 1.3.2. Bảng quỹ giờ khả dụng của từng thành viên

| STT | Thành viên | Vai trò chính | Số giờ rảnh/tuần (đã trừ lịch học/thi) | Tổng giờ thô (`Gross Hours`) | `Focus Factor` | Quỹ giờ khả dụng (`Available Hours`) | Ghi chú lịch bận / thi cử (30/11 – 25/12/2026) |
| :-: | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | **Nguyễn Thanh Huyền** | PM / Admin Dev | `~19,0 giờ/tuần` | `70,0 giờ` | `0.75` | **`52,5 giờ`** | Đã trừ 20 tiết học chính khóa/tuần và lịch ôn kiểm tra giữa/cuối học phần tháng 12 |
| 2 | **Vũ Thu Thủy** | BA / UI Wireframe | `~19,0 giờ/tuần` | `70,0 giờ` | `0.75` | **`52,5 giờ`** | Đã trừ lịch học trên lớp, bài tập lớn các môn khác và 2 buổi ôn thi cuối tuần |
| 3 | **Trần Viết Hưng** | Technical Dev | `~19,0 giờ/tuần` | `70,0 giờ` | `0.75` | **`52,5 giờ`** | Đã trừ lịch học chính khóa và lịch thi kết thúc học phần đợt giữa tháng 12 |
| 4 | **Bùi Đình Quang Khải** | Data & QA | `~19,0 giờ/tuần` | `70,0 giờ` | `0.75` | **`52,5 giờ`** | Đã trừ lịch học lớp `64KTPM5`, lịch làm đồ án/thi cuối kỳ và thời gian di chuyển |
| | **Tổng toàn nhóm** | **04 thành viên** | **`~76,0 giờ/tuần`** | **`280,0 giờ`** | **`0.75`** | **`210,0 giờ`** | **Đảm bảo nguyên tắc không giả định hiệu suất 100%** |

---

## 1.4. Hiện trạng hạ tầng, phần mềm, công cụ và nguồn dữ liệu hiện có

### 1.4.1. Phần cứng và môi trường phát triển cá nhân

| Thành viên | Thiết bị hiện có | Cấu hình tối thiểu | Hệ điều hành | Khả năng đáp ứng cho dự án |
| :--- | :--- | :--- | :--- | :--- |
| Nguyễn Thanh Huyền | Laptop cá nhân | CPU Intel Core i5 / RAM 8–16 GB / SSD 256+ GB | Windows 10/11 | Đáp ứng tốt soạn thảo tài liệu, GitHub Projects, chạy thử Backend/Frontend |
| Vũ Thu Thủy | Laptop cá nhân | CPU Intel Core i5/Ryzen 5 / RAM 8–16 GB / SSD 256+ GB | Windows 10/11 | Đáp ứng tốt phân tích tài liệu, Draw.io, UI Wireframe, kiểm thử luồng MVP |
| Trần Viết Hưng | Laptop cá nhân | CPU Intel Core i5/Ryzen 5 / RAM 16 GB / SSD 512 GB | Windows 10/11 | Đáp ứng tốt lập trình ReactJS, FastAPI, DB local và chạy model Embedding nhẹ |
| Bùi Đình Quang Khải | Laptop cá nhân | CPU Intel Core i5/Ryzen 5 / RAM 8–16 GB / SSD 256+ GB | Windows 10/11 | Đáp ứng tốt chuẩn hóa dữ liệu mẫu, chạy script gợi ý và thực hiện Test Case |

- **Tài nguyên tính toán dự phòng (Cloud Free Tier):** Sử dụng **Google Colab** hoặc **Kaggle Notebooks (gói miễn phí)** trong trường hợp cần tính toán trước vector Embedding cho tập tài liệu lớn hơn dự kiến mà CPU laptop xử lý chậm.

### 1.4.2. Phần mềm, thư viện mã nguồn mở và công cụ quản trị

| Hạng mục | Công cụ / Công nghệ hiện có | Chi phí bản quyền | Mục đích sử dụng trong dự án | Phương án dự phòng (nếu gặp trở ngại) |
| :--- | :--- | :---: | :--- | :--- |
| **Quản lý mã nguồn & Tiến độ** | Git, GitHub, GitHub Issues & GitHub Projects (`TH2 - Quan ly du an NCKH - nhom05-66httt2`) | `0 VNĐ` | Lưu trữ tài liệu/mã nguồn nhánh `nhom05-66httt2`, theo dõi Board/Table/Roadmap | Không phát sinh chi phí |
| **Soạn thảo & Thiết kế** | Visual Studio Code / Antigravity, Draw.io, Markdown (`.md`) | `0 VNĐ` | Soạn hồ sơ dự án, vẽ sơ đồ kiến trúc, lược đồ CSDL và UI Wireframe | Sử dụng trình soạn thảo web GitHub khi cần sửa nhanh |
| **Frontend (MVP)** | ReactJS, Node.js, HTML/CSS | `0 VNĐ` | Giao diện 5 nhóm chức năng cho Sinh viên và Quản trị viên | Dùng giao diện đơn giản tối ưu tốc độ hoàn thành MVP |
| **Backend & NLP (MVP)** | Python (`>= 3.10`), FastAPI, Sentence-Transformers (`paraphrase-multilingual-MiniLM-L12-v2` / `vietnamese-bi-encoder`) | `0 VNĐ` | API nghiệp vụ, trích xuất văn bản và tạo vector ngữ nghĩa tiếng Việt | Chạy model nhỏ hơn hoặc tiền xử lý vector trước trên Colab |
| **CSDL & Vector Search** | PostgreSQL hoặc MySQL kết hợp FAISS / `pgvector` | `0 VNĐ` | Lưu tài khoản, danh mục, metadata tài liệu, lịch sử tìm kiếm và chỉ mục vector | Dùng **SQLite + NumPy cosine similarity** cho tập mẫu MVP |

### 1.4.3. Nguồn dữ liệu học tập NCKH hiện có

- **Nguồn dữ liệu:** Tập tài liệu học tập thực tế của sinh viên Trường Đại học Thủy lợi (giáo trình điện tử, slide bài giảng, đề cương, tài liệu tham khảo môn học thuộc ngành CNTT/HTTT như *Cơ sở dữ liệu*, *Nhập môn Trí tuệ nhân tạo*, *Phân tích thiết kế hệ thống*, *Quản lý dự án CNTT*).
- **Quy mô tập mẫu thử nghiệm (MVP):** `40–60` tệp tài liệu ở định dạng trích xuất được văn bản (`PDF`, `DOCX`, `PPTX`), tổng dung lượng dưới `1 GB`, được gắn nhãn đầy đủ theo môn học và chủ đề.
- **Ràng buộc chất lượng đầu vào:** Chỉ sử dụng các tài liệu có lớp văn bản rõ ràng và nguồn chia sẻ học tập hợp lệ; **loại bỏ hoàn toàn** các tệp ảnh scan hoặc chữ viết tay không có lớp text (nằm ngoài phạm vi MVP theo [02_tuyen_bo_pham_vi.md](../01-pham-vi-du-an/02_tuyen_bo_pham_vi.md)).

### 1.4.4. Tổng hợp hiện trạng ngân sách

- **Tổng ngân sách tiền mặt trực tiếp:** **`0 VNĐ`** (tận dụng 100% thiết bị cá nhân, phần mềm/mô hình mã nguồn mở và gói miễn phí của GitHub, Google Colab/Kaggle).
- **Chi phí nhân công quy đổi giả định & Quỹ dự phòng (`15%`):** Được tính toán chi tiết theo từng gói WBS Cấp 3 tại [02_bang_uoc_luong_pert_wbs.md](./02_bang_uoc_luong_pert_wbs.md) và đối chiếu cân bằng tải tại [03_danh_gia_va_can_bang_nguon_luc.md](./03_danh_gia_va_can_bang_nguon_luc.md).
