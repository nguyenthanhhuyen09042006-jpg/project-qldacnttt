# 1. CƠ CẤU VÀ NĂNG LỰC NGUỒN LỰC DỰ ÁN

## Thông tin chung

- **Tên dự án:** Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên.
- **Nhóm thực hiện:** Nhóm 05 – 66HTTT2 (`nhom05-66httt2`).
- **Học phần:** Quản Lý Dự Án Công Nghệ Thông Tin (QLDACNTT).
- **Nhóm trưởng (Project Manager):** Nguyễn Thanh Huyền.
- **Người phụ trách tài liệu:** Vũ Thu Thủy (MSV: `2451160836` – Business Analyst).
- **Giảng viên hướng dẫn:** Đỗ Oanh Cường.
- **Khung thời gian thực hiện:** `30/11/2026 – 02/01/2027` (`34 ngày`, tương đương khoảng `4,86 tuần`).
- **Tài liệu đối chiếu:** [danhsachnhom.md](../../../danhsachnhom.md), [02_tuyen_bo_pham_vi.md](../01-pham-vi-du-an/02_tuyen_bo_pham_vi.md), [03_wbs_phan_ra_cong_viec.md](../01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md), [04_raci_va_kiem_soat_pham_vi.md](../01-pham-vi-du-an/04_raci_va_kiem_soat_pham_vi.md), [TH2_anh_xa_github_projects.md](../TH2_anh_xa_github_projects.md), [02_bang_uoc_luong_pert_wbs.md](./02_bang_uoc_luong_pert_wbs.md), [03_danh_gia_va_can_bang_nguon_luc.md](./03_danh_gia_va_can_bang_nguon_luc.md) và [04_checklist_kiem_tra_uoc_luong.md](./04_checklist_kiem_tra_uoc_luong.md).

---

## 1.1. Cấu trúc phân rã nguồn lực (RBS — Resource Breakdown Structure)

Để đảm bảo thống nhất đơn vị đo lường khi ước lượng PERT và đánh giá tính khả thi, toàn bộ nguồn lực phục vụ đề tài NCKH được phân loại thành **04 nhóm theo cấu trúc RBS**:

```text
RBS 0.0: NGUỒN LỰC DỰ ÁN NCKH (NHÓM 05 – 66HTTT2)
├── 1.0 Nhân lực (Human Resources)
│   [Đơn vị: person-hours]
│   ├── 1.1 Quản lý dự án & Quản trị hệ thống (PM / Admin Dev)
│   │   – Nguyễn Thanh Huyền
│   ├── 1.2 Phân tích nghiệp vụ & UI Wireframe (BA)
│   │   – Vũ Thu Thủy
│   ├── 1.3 Kiến trúc, Backend/Frontend & NLP (Technical Dev)
│   │   – Trần Viết Hưng
│   └── 1.4 Dữ liệu, Gợi ý & Kiểm thử chất lượng (Data & QA)
│       – Bùi Đình Quang Khải
│
├── 2.0 Hạ tầng tính toán & Thiết bị (Hardware / Compute)
│   [Đơn vị: cấu hình / giờ / GB RAM]
│   ├── 2.1 Máy tính cá nhân của 04 thành viên
│   └── 2.2 Tài nguyên Cloud miễn phí dự phòng
│       (Google Colab / Kaggle Free Tier)
│
├── 3.0 Phần mềm, Công cụ & Dữ liệu (Software, APIs & Data)
│   [Đơn vị: tài khoản / bộ mẫu / GB]
│   ├── 3.1 Công cụ quản trị & soạn thảo
│   │   (GitHub, GitHub Projects, VS Code, Draw.io)
│   ├── 3.2 Nền tảng phần mềm & mô hình định hướng MVP
│   │   (ReactJS + Vite, FastAPI, PostgreSQL, FAISS, Sentence-BERT)
│   └── 3.3 Bộ dữ liệu tài liệu học tập mẫu
│       (40–60 tệp PDF/DOCX/PPTX dự kiến)
│
└── 4.0 Ngân sách & Dự phòng (Budget & Contingency)
    [Đơn vị: VNĐ / person-hours]
    ├── 4.1 Chi phí trực tiếp hạ tầng, phần mềm & API
    │   (dự kiến 0 VNĐ – sử dụng gói miễn phí/mã nguồn mở)
    ├── 4.2 Chi phí nhân công quy đổi giả định
    │   (tham chiếu lập dự toán ở tệp 02)
    └── 4.3 Quỹ dự phòng rủi ro
        (15% tổng giờ công cơ bản)
```

**Bảng tổng hợp chi tiết 04 nhóm nguồn lực RBS và đơn vị đo chuẩn hóa:**

| Nhóm RBS | Thành phần nguồn lực | Số lượng / Quy mô | Đơn vị đo chuẩn | Vai trò trong dự án |
| :--- | :--- | :---: | :---: | :--- |
| **1. Nhân lực** | 04 thành viên kiêm nhiệm (`PM`, `BA`, `Dev`, `Data/QA`) | `400,00` giờ khả dụng toàn nhóm | `person-hours` | Thực hiện các gói công việc WBS (`1.0–6.0`) và công việc hỗ trợ |
| **2. Hạ tầng tính toán** | Máy tính cá nhân của 04 thành viên và tài nguyên Cloud miễn phí dự phòng | 04 máy tính cá nhân; cấu hình chi tiết theo thiết bị thực tế | `cấu hình / giờ / GB RAM` | Phát triển Backend/Frontend, chạy mô hình Embedding và demo MVP |
| **3. Phần mềm & Dữ liệu** | Công cụ quản lý, framework mã nguồn mở, mô hình Embedding và bộ tài liệu mẫu | 04 thành viên tham gia; bộ dữ liệu mục tiêu 40–60 tệp, dưới 1 GB | `tài khoản / bộ mẫu / GB` | Thiết kế, lập trình các nhóm chức năng và kiểm thử tìm kiếm ngữ nghĩa, gợi ý |
| **4. Ngân sách & Dự phòng** | Ngân sách trực tiếp dự kiến `0 VNĐ` và quỹ dự phòng `15%` | `0 VNĐ` trực tiếp / `27,0 giờ` dự phòng | `VNĐ` / `person-hours` | Đảm bảo tính khả thi tài chính và bù đắp rủi ro kỹ thuật, tiến độ |

---

## 1.2. Ma trận kỹ năng nhân sự (Skill Matrix — Thang điểm 1–5)

Năng lực của từng thành viên được đánh giá theo thang điểm 1–5. Các điểm số dưới đây là đánh giá năng lực phục vụ lập kế hoạch phân công và cần được các thành viên rà soát, xác nhận.

- **`1` — Chưa biết hoặc cần hướng dẫn nhiều:** Chưa có kinh nghiệm thực hành, cần người kèm trực tiếp khi triển khai.
- **`2` — Hiểu cơ bản, chưa tự làm trọn vẹn:** Nắm được khái niệm nền tảng, làm được phần nhỏ khi có mẫu hoặc hướng dẫn.
- **`3` — Làm được công việc cơ bản độc lập:** Đáp ứng mức yêu cầu tối thiểu của gói WBS ở phạm vi MVP.
- **`4` — Thành thạo, xử lý được vấn đề phức tạp:** Chủ động thiết kế, xử lý lỗi và hướng dẫn lại thành viên khác.
- **`5` — Chuyên gia, có thể hỗ trợ người khác:** Làm chủ kỹ thuật nòng cốt, chịu trách nhiệm chính và đóng vai trò mentor/backup cấp nhóm.

| STT | Nhóm kỹ năng / Năng lực | Nguyễn Thanh Huyền (PM) | Vũ Thu Thủy (BA) | Trần Viết Hưng (Dev) | Bùi Đình Quang Khải (Data/QA) | Yêu cầu tối thiểu (MVP) | Ghi chú năng lực |
| :-: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| 1 | Quản lý dự án & GitHub Projects | **5** | 4 | 3 | 3 | 3 | Huyền điều phối chính, Thủy hỗ trợ dự phòng |
| 2 | Phân tích nghiệp vụ & Đặc tả MVP | 4 | **5** | 3 | 3 | 3 | Thủy phụ trách chính đặc tả 5 nhóm chức năng |
| 3 | Thiết kế UI/UX Wireframe & ReactJS | 2 | **4** | **4** | 2 | 3 | Thủy phụ trách Wireframe, Hưng hỗ trợ triển khai ReactJS |
| 4 | Backend API (Python / FastAPI) | 2 | 1 | **5** | 2 | 3 | Cần đào tạo chéo để giảm phụ thuộc vào Hưng |
| 5 | Thiết kế CSDL & Lưu trữ vector | 2 | 2 | **4** | **4** | 3 | Hưng và Khải phối hợp thiết kế, xử lý dữ liệu |
| 6 | NLP, Embedding & Tìm kiếm ngữ nghĩa | 1 | 2 | **4** | 2 | 3 | Trọng tâm rủi ro kỹ thuật, cần phối hợp nghiên cứu từ WBS 2.2 |
| 7 | Thuật toán gợi ý & Chuẩn hóa dữ liệu | 2 | 2 | 3 | **4** | 3 | Khải phụ trách chính chuẩn hóa dữ liệu và quy tắc gợi ý |
| 8 | Kiểm thử & Đánh giá chất lượng | 3 | 3 | 2 | **5** | 3 | Khải phụ trách chính Test Case và đánh giá chất lượng tìm kiếm |

**Tóm tắt phân tích từ Skill Matrix (Skill Gap & SPOF):**

- **Điểm mạnh chung:** Nhóm phân công theo thế mạnh: Huyền phụ trách quản lý dự án (`5`); Thủy phụ trách phân tích nghiệp vụ (`5`) và UI Wireframe (`4`); Hưng phụ trách Backend FastAPI (`5`) và NLP/Embedding (`4`); Khải phụ trách dữ liệu (`4`) và kiểm thử (`5`).
- **Phân biệt 2 rủi ro nhân sự cần kiểm soát:**
  - **Skill Gap (Khoảng trống kỹ năng):** Xuất hiện khi mức kỹ năng của người phụ trách chính thấp hơn mức yêu cầu tối thiểu (`3`) của gói WBS (ví dụ: Thủy ở `WBS 2.2` NLP mức `2` và `WBS 4.1.1` Backend mức `1`; Huyền ở `WBS 4.1.3`, `4.5.x`, `6.1` Backend mức `2`; Khải ở `WBS 5.3` NLP mức `2`).
  - **SPOF (Single Point of Failure – Điểm nghẽn đơn điểm):** Xuất hiện khi một mảng kỹ thuật quan trọng chỉ có duy nhất `01` người đạt mức `4–5` và chưa có người dự phòng (`Backend FastAPI` và `NLP/Embedding` đều tập trung ở Trần Viết Hưng; `Kiểm thử & Dữ liệu` chuyên sâu tập trung ở Bùi Đình Quang Khải).
- **Biện pháp xử lý áp dụng (4 biện pháp đầu, giữ nguyên phân công WBS):** Nhóm áp dụng đồng bộ **(1) Ghép cặp (Pair Work)** người mức `4–5` kèm người mức `1–2`, **(2) Đào tạo ngắn (Upskilling)** nội bộ trước gói việc, **(3) Bố trí người dự phòng (Backup)** cho từng gói trọng yếu, và **(4) Cộng giờ học/nghiên cứu vào `M` và `P` trong bảng PERT** (chi tiết đối chiếu từng gói WBS được trình bày tại Mục `3.4` của [03_danh_gia_va_can_bang_nguon_luc.md](./03_danh_gia_va_can_bang_nguon_luc.md)). Nhóm **không áp dụng biện pháp điều chuyển phân công** đối với các gói chuyên môn đã chốt để giữ ổn định cấu trúc WBS và GitHub Issues.

---

## 1.3. Quỹ giờ khả dụng thực tế (`Available Hours`) và `Focus Factor`

### 1.3.1. Công thức và tham số tính toán

- **Khung thời gian thực hiện:** `30/11/2026 – 02/01/2027`, tương đương `34 ngày` nếu tính cả ngày bắt đầu và ngày kết thúc, khoảng `4,86 tuần`.
- **Số giờ rảnh mỗi tuần:** Cả 04 thành viên đã thống nhất phương án phân bổ khoảng `27,45 giờ/tuần/người` cho dự án trong thời gian thực hiện, sau khi cân đối lịch học và các công việc cá nhân.
- **Hệ số hiệu suất thực tế (`Focus Factor`):** Áp dụng thống nhất `0,75`, phản ánh thời gian hao hụt do chuyển đổi giữa các môn học, họp trao đổi, thiết lập môi trường và xử lý gián đoạn.
- **Công thức tính quỹ giờ khả dụng:**

```text
Số tuần thực hiện = 34 / 7 ≈ 4,86 tuần

Tổng giờ thô (Gross Hours)
    = Số tuần thực hiện × Số giờ rảnh/tuần

Quỹ giờ khả dụng (Available Hours)
    = Gross Hours × Focus Factor (0,75)

Tổng quỹ giờ khả dụng của nhóm
    = Quỹ giờ khả dụng mỗi thành viên × 4
```

### 1.3.2. Bảng quỹ giờ khả dụng của từng thành viên

Căn cứ phương án thời gian mới đã được cả 04 thành viên thống nhất, mỗi người dự kiến dành khoảng 27,45 giờ mỗi tuần cho dự án. Quỹ giờ được tính theo thời gian thực hiện 34 ngày và hệ số hiệu suất 0,75.

| STT | Thành viên | Vai trò chính | Số giờ rảnh/tuần | Tổng giờ thô (`Gross Hours`) | `Focus Factor` | Quỹ giờ khả dụng (`Available Hours`) | Ghi chú lịch bận |
| :-: | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | **Nguyễn Thanh Huyền** | PM / Admin Dev | `27,45 giờ` | `133,33 giờ` | `0,75` | **`100,00 giờ`** | Đã cân đối lịch học chính khóa và lịch kiểm tra, thi học phần |
| 2 | **Vũ Thu Thủy** | BA / UI Wireframe | `27,45 giờ` | `133,33 giờ` | `0,75` | **`100,00 giờ`** | Đã cân đối lịch học, bài tập lớn và lịch ôn thi |
| 3 | **Trần Viết Hưng** | Technical Dev | `27,45 giờ` | `133,33 giờ` | `0,75` | **`100,00 giờ`** | Đã cân đối lịch học chính khóa và lịch thi học phần |
| 4 | **Bùi Đình Quang Khải** | Data & QA | `27,45 giờ` | `133,33 giờ` | `0,75` | **`100,00 giờ`** | Đã cân đối lịch học lớp `64KTPM5`, lịch làm đồ án/thi cuối kỳ và thời gian di chuyển |
| | **Tổng toàn nhóm** | **04 thành viên** | **`109,80 giờ/tuần`** | **`533,31 giờ`** | **`0,75`** | **`400,00 giờ`** | **Quỹ thời gian theo phương án nhóm đã thống nhất** |

*Lưu ý: Các giá trị được làm tròn đến hai chữ số thập phân. Mức 27,45 giờ/tuần/người là số liệu quy đổi gần đúng để đạt mục tiêu khoảng 400 giờ khả dụng toàn nhóm trong 34 ngày. Tổng quỹ giờ được tính từ số liệu chưa làm tròn.*

**Nhận xét:**

- Tổng quỹ giờ khả dụng theo phương án mới của nhóm là khoảng `400,00 person-hours`.
- Mỗi thành viên có khoảng `100,00 giờ` khả dụng trong thời gian thực hiện dự án.
- Quỹ giờ đã áp dụng Focus Factor `0,75`, không giả định các thành viên sử dụng 100% thời gian rảnh để làm dự án.
- Đây là năng lực nguồn lực theo phương án thời gian đã được các thành viên thống nhất; trong quá trình triển khai, nhóm vẫn cần theo dõi giờ thực tế để điều chỉnh nếu có thay đổi.
- Quỹ giờ khả dụng là căn cứ để đối chiếu với tổng khối lượng công việc trong File 02 và File 03. Việc tăng năng lực khả dụng không đồng nghĩa với việc tự động tăng tổng khối lượng công việc PERT.

---

## 1.4. Hiện trạng hạ tầng, phần mềm, công cụ và nguồn dữ liệu

### 1.4.1. Phần cứng và môi trường phát triển cá nhân

Nhóm sử dụng máy tính cá nhân của các thành viên để thực hiện công việc. Cấu hình chi tiết được ghi nhận theo kết quả kiểm tra thực tế. Đối với thành viên chưa cung cấp thông tin cấu hình, nhóm ghi nhận trạng thái chưa kiểm kê và không tự giả định cấu hình thiết bị.

### Cấu hình thiết bị máy tính cá nhân

| Thành viên | CPU | RAM | GPU | Ổ cứng | Trạng thái |
|---|---|---:|---|---|---|
| Nguyễn Thanh Huyền | Intel Core i7-8665U @ 1.90GHz | 8GB | Intel UHD Graphics 620 | SSD NVMe SK hynix BC711 256GB | Đã kiểm kê |
| Vũ Thu Thủy | 12th Gen Intel(R) Core(TM) i5-12450HX (12 CPUs) | 24GB | Intel(R) UHD Graphics (DirectX 12) | SSD NVMe Micron MTFDKCD512QFM-1BD1AABLA 476.9GB (512GB) | Đã kiểm kê |
| Trần Viết Hưng | 12th Gen Intel(R) Core(TM) i5-12450H | 16GB | NVIDIA GeForce RTX 3050 Laptop GPU | 512GB | Đã kiểm kê |
| Bùi Đình Quang Khải | AMD Ryzen 5 5600H with Radeon Graphics | 24GB | NVIDIA GeForce RTX 3050 Ti Laptop GPU | 512GB | Đã kiểm kê |

**Ghi chú:** Cấu hình máy tính của Nguyễn Thanh Huyền được ghi nhận theo kết quả kiểm tra PowerShell; của Vũ Thu Thủy theo DxDiag và PowerShell; của Trần Viết Hưng và Bùi Đình Quang Khải theo thông tin thành viên cung cấp.

- **Tài nguyên tính toán dự phòng (Cloud Free Tier):** Nhóm dự kiến có thể sử dụng Google Colab hoặc Kaggle Notebooks phiên bản miễn phí khi cần thử nghiệm mô hình Embedding hoặc xử lý dữ liệu vượt quá khả năng tính toán của máy cá nhân.
- **Giới hạn:** Việc sử dụng tài nguyên miễn phí phụ thuộc vào chính sách, hạn mức GPU/CPU, bộ nhớ và thời lượng phiên làm việc của từng nền tảng tại thời điểm triển khai. Nhóm cần kiểm tra hạn mức thực tế trước khi sử dụng, không xem tài nguyên miễn phí là năng lực luôn sẵn có.
- **Phương án thay thế:** Khi hết quota hoặc không thể sử dụng GPU Cloud, nhóm ưu tiên chạy các tác vụ nhẹ trên CPU, giảm quy mô dữ liệu thử nghiệm hoặc sử dụng mô hình Embedding nhẹ hơn. Các tác vụ vượt quá khả năng thiết bị cá nhân sẽ được điều chỉnh kế hoạch hoặc thực hiện khi có tài nguyên phù hợp.

### 1.4.2. Phần mềm, thư viện mã nguồn mở và công cụ quản trị

Các công cụ quản trị/thiết kế (`Git`, `GitHub`, `VS Code`, `Draw.io`) đang được nhóm sử dụng trực tiếp; riêng nhóm công nghệ lập trình hệ thống dưới đây là **định hướng thiết kế thống nhất cho phiên bản MVP** (chưa có mã nguồn triển khai thực tế trong repository).

| Hạng mục | Công cụ / Công nghệ định hướng MVP | Chi phí bản quyền dự kiến | Mục đích sử dụng | Phương án dự phòng |
| :--- | :--- | :---: | :--- | :--- |
| **Quản lý mã nguồn & Tiến độ** | `Git`, `GitHub`, `GitHub Issues`, `GitHub Projects` *(đang dùng)* | `0 VNĐ` với gói miễn phí phù hợp | Lưu trữ tài liệu, mã nguồn nhánh `nhom05-66httt2`, theo dõi tiến độ Board/Table/Roadmap | Sử dụng công cụ quản lý và soạn thảo hiện có |
| **Soạn thảo & Thiết kế** | `Visual Studio Code`, `Antigravity`, `Draw.io`, `Markdown (.md)` *(đang dùng)* | `0 VNĐ` với công cụ miễn phí | Soạn hồ sơ dự án, thiết kế sơ đồ kiến trúc, cơ sở dữ liệu và UI Wireframe | Sử dụng trình soạn thảo web GitHub khi cần |
| **Frontend (định hướng MVP)** | `ReactJS + Vite`, `react-router-dom`, `fetch`, `Bootstrap`, `iframe` (xem PDF) | `0 VNĐ` với công nghệ mã nguồn mở | Xây dựng giao diện cho sinh viên, quản trị viên và xem trước tài liệu | Tối giản giao diện để đảm bảo tiến độ MVP |
| **Backend & NLP (định hướng MVP)** | `Python (>= 3.10)`, `FastAPI`, `SQLAlchemy 2.x`, `Pydantic v2`, `PyJWT`, `bcrypt`, `Sentence-BERT` (`paraphrase-multilingual-MiniLM-L12-v2`) | `0 VNĐ` với thư viện mã nguồn mở | Xây dựng API nghiệp vụ, xác thực, trích xuất văn bản, chunking thử nghiệm (`80–100 token`, `overlap 10–20 token`) và tạo vector ngữ nghĩa | Sử dụng mô hình nhẹ hơn hoặc tiền xử lý trên Colab |
| **CSDL, Từ khóa & Vector Search (định hướng MVP)** | `PostgreSQL` (driver `psycopg2-binary`), `PostgreSQL Full-Text Search + unaccent`, `FAISS` + Cosine Similarity | `0 VNĐ` với phiên bản mã nguồn mở | Lưu tài khoản, danh mục, metadata, lịch sử tìm kiếm; tìm từ khóa (không dùng `rank-bm25`) và truy vấn vector | Sử dụng `SQLite` kết hợp `NumPy` cosine similarity cho tập mẫu MVP |
| **Kiểm thử (định hướng MVP)** | `pytest`, `Postman` | `0 VNĐ` với công cụ miễn phí | Kiểm thử API, luồng nghiệp vụ và hỗ trợ đánh giá chất lượng | Kiểm thử thủ công qua Swagger UI (`/docs`) |

**Một số định hướng kỹ thuật đã thống nhất từ giai đoạn thiết kế (`wbs_2.2`, `wbs_3.1`):**

- Mô hình Embedding ưu tiên thử nghiệm là `paraphrase-multilingual-MiniLM-L12-v2` (và có thể đối chiếu `vietnamese-bi-encoder` ở `WBS 5.3`); trước khi chốt thông số chunking cuối cùng (`80–100 token`, `overlap 10–20 token`), cần **kiểm tra giới hạn tokenizer đầu vào của model** (`128 token` trên `MiniLM`).
- Hệ quản trị cơ sở dữ liệu chính định hướng cho MVP là **`PostgreSQL`** (kèm `PostgreSQL Full-Text Search + unaccent` cho tìm kiếm từ khóa; không dùng `rank-bm25` và bỏ nhánh `MySQL`), kết hợp chỉ mục vector **`FAISS` (`IndexFlatIP`)** (dự phòng `SQLite + NumPy`).

*Lưu ý về API: Các công nghệ trong bảng hiện là định hướng triển khai MVP. Nhóm chưa xác nhận sử dụng API bên ngoài có tính phí. Nếu phát sinh tích hợp API bên ngoài, cần cập nhật tên dịch vụ, giới hạn request/token, tốc độ gọi, chi phí và phương án thay thế trước khi triển khai.*

### 1.4.3. Nguồn dữ liệu học tập phục vụ NCKH

- **Nguồn dữ liệu dự kiến:** Tài liệu học tập được chia sẻ hợp lệ của sinh viên Trường Đại học Thủy lợi, gồm giáo trình điện tử, slide bài giảng, đề cương và tài liệu tham khảo các môn học thuộc ngành CNTT/HTTT.
- **Nhóm chủ đề dự kiến:** Cơ sở dữ liệu, Nhập môn Trí tuệ nhân tạo, Phân tích thiết kế hệ thống, Quản lý dự án CNTT và các môn học liên quan.
- **Quy mô tập mẫu thử nghiệm MVP:** Mục tiêu thu thập và chuẩn hóa khoảng `40–60` tệp PDF/DOCX/PPTX có thể trích xuất văn bản, tổng dung lượng dự kiến dưới `1 GB`.
- **Yêu cầu chất lượng:** Tài liệu cần có nội dung văn bản rõ ràng, nguồn chia sẻ hợp lệ và được gắn nhãn theo môn học, chủ đề để phục vụ tìm kiếm và gợi ý.
- **Giấy phép và quyền sử dụng:** Nhóm ưu tiên tài liệu được phép chia sẻ, tài liệu có giấy phép mở hoặc được chủ sở hữu cho phép sử dụng cho mục đích nghiên cứu và kiểm thử. Với tài liệu chưa xác định được quyền sử dụng, nhóm cần kiểm tra nguồn và điều kiện chia sẻ trước khi đưa vào bộ dữ liệu.
- **Giới hạn dữ liệu:** Không đưa các tệp ảnh scan hoặc chữ viết tay không có lớp văn bản vào phạm vi xử lý chính của MVP, trừ khi nhóm bổ sung được công cụ OCR và có đủ thời gian kiểm thử.

*Lưu ý: Quy mô 40–60 tệp là mục tiêu dữ liệu của MVP, không được hiểu là số lượng tài liệu đã thu thập hoàn tất nếu nhóm chưa kiểm kê thực tế.*

### 1.4.4. Tổng hợp hiện trạng ngân sách

- **Tổng ngân sách tiền mặt trực tiếp dự kiến:** `0 VNĐ`, dựa trên phương án tận dụng thiết bị cá nhân, phần mềm mã nguồn mở và các gói miễn phí phù hợp. Đây là ngân sách mục tiêu, không có nghĩa mọi dịch vụ Cloud hoặc API đều chắc chắn miễn phí.
- **Chi phí nhân công quy đổi giả định:** Được tính toán riêng theo từng gói WBS cấp 3 tại [02_bang_uoc_luong_pert_wbs.md](./02_bang_uoc_luong_pert_wbs.md). Đây là giá trị quy đổi phục vụ lập dự toán, không phải khoản tiền nhóm thực tế phải chi trả.
- **Quỹ dự phòng:** Áp dụng tỷ lệ `15%` trên tổng giờ công cơ bản. Theo bảng ước lượng PERT hiện tại, nếu tổng giờ công cơ bản là `180 giờ`, quỹ dự phòng tương ứng là `27 giờ`.
- **Theo dõi ngân sách:** Nhóm cần cập nhật chi phí phát sinh nếu có sử dụng dịch vụ trả phí, tài nguyên Cloud vượt hạn mức miễn phí hoặc phát sinh chi phí khác trong quá trình triển khai.
- **Phương án khi phát sinh chi phí:** Ưu tiên chuyển sang công cụ mã nguồn mở hoặc gói miễn phí tương đương; giảm quy mô thử nghiệm hoặc chuyển tác vụ sang môi trường máy cá nhân nếu đáp ứng được yêu cầu. Nhóm chỉ xem xét dịch vụ trả phí khi có sự thống nhất và xác nhận nguồn kinh phí trước khi sử dụng.

**Kết luận:** Với 04 thành viên đã thống nhất phương án đóng góp khoảng `27,45 giờ/tuần/người`, quỹ giờ khả dụng dự kiến của nhóm trong thời gian từ 30/11/2026 đến 02/01/2027 là khoảng `400,00 person-hours`. Đây là cơ sở để đối chiếu với tổng khối lượng công việc, quỹ dự phòng và phương án cân bằng nguồn lực trong các tài liệu tiếp theo.
   