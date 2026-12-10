# 3. ĐÁNH GIÁ VÀ CÂN BẰNG NGUỒN LỰC

## 3.1. Thông tin chung và cơ sở đối chiếu

- **Tên dự án:** Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên.
- **Nhóm thực hiện:** Nhóm 05 – 66HTTT2 (`nhom05-66httt2`).
- **Học phần:** Quản Lý Dự Án Công Nghệ Thông Tin (QLDACNTT).
- **Nhóm trưởng (Project Manager):** Nguyễn Thanh Huyền.
- **Giảng viên hướng dẫn:** Đỗ Oanh Cường.
- **Mục tiêu tài liệu:** Đánh giá toàn diện khoảng trống kỹ năng (Skill Gap), điểm nghẽn nhân sự (Single Point of Failure), tính khả thi về dữ liệu – hạ tầng – chi phí và thực hiện cân bằng tải công việc (Resource Leveling) để bảo đảm không có thành viên nào bị quá tải (`Utilization <= 100%`) và mức chênh lệch tải giữa các thành viên nằm trong ngưỡng an toàn (`<= 20%`).

**Cơ sở dữ liệu đầu vào dùng để đánh giá:**
- Danh mục 34 gói công việc trong [03_wbs_phan_ra_cong_viec.md](../01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md) và bảng phân công trách nhiệm trong [04_raci_va_kiem_soat_pham_vi.md](../01-pham-vi-du-an/04_raci_va_kiem_soat_pham_vi.md).
- Phạm vi MVP (In-Scope / Out-of-Scope) tại [02_tuyen_bo_pham_vi.md](../01-pham-vi-du-an/02_tuyen_bo_pham_vi.md).
- Kế hoạch 24 nhiệm vụ (tổng `160 giờ` ước lượng sơ bộ trong khung thời gian **30/11/2026 – 25/12/2026**) tại [TH2_anh_xa_github_projects.md](../TH2_anh_xa_github_projects.md), kết hợp điều chỉnh theo ước lượng 3 điểm PERT và các công việc ẩn (họp nhóm, chuẩn hóa dữ liệu, tích hợp và sửa lỗi).
- Các tiêu chí kiểm tra `C10`, `C11`, `C12`, `C13` trong [04_checklist_kiem_tra_uoc_luong.md](./04_checklist_kiem_tra_uoc_luong.md).

---

## 3.2. Đánh giá năng lực nhân sự, Skill Gap và Single Point of Failure

### 3.2.1. Tổng hợp mức độ đáp ứng kỹ năng (Skill Matrix)

Dựa trên yêu cầu kỹ thuật của phiên bản MVP (Frontend ReactJS, Backend Python FastAPI, CSDL PostgreSQL/MySQL, xử lý Embedding/Semantic Search, Gợi ý tài liệu, Kiểm thử và Quản lý GitHub), năng lực hiện tại của 4 thành viên được đánh giá theo thang 1–4 (`1: Mới tiếp cận`, `2: Cơ bản`, `3: Thành thạo`, `4: Nòng cốt/Chuyên sâu`):

| Nhóm kỹ năng / Năng lực | Huyền (PM) | Thủy (BA) | Hưng (Dev) | Khải (Data/QA) | Yêu cầu tối thiểu (MVP) | Nhận xét |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| Quản lý dự án, lập kế hoạch & GitHub Projects | **4** | 3 | 3 | 3 | 3 | Đáp ứng tốt |
| Khảo sát, phân tích nghiệp vụ & đặc tả MVP | 3 | **4** | 2 | 3 | 3 | Đáp ứng tốt |
| Thiết kế giao diện (UI/UX Wireframe) & ReactJS | 2 | 3 | **3** | 2 | 3 | Cần hỗ trợ chéo UI |
| Backend API (Python / FastAPI) & Tích hợp | 2 | 1 | **4** | 2 | 3 | Tập trung cao ở Hưng |
| Thiết kế CSDL (PostgreSQL/MySQL) & Lưu vector | 2 | 2 | **3** | **3** | 3 | Đáp ứng mức MVP |
| NLP, Embedding & Tìm kiếm ngữ nghĩa | 1 | 2 | **3** | 2 | 3 | **Skill Gap & SPOF** |
| Thuật toán gợi ý & Xử lý/Chuẩn hóa dữ liệu | 2 | 2 | 3 | **3** | 3 | Đáp ứng mức MVP |
| Kiểm thử chức năng, đánh giá tìm kiếm & QA | 3 | 3 | 2 | **4** | 3 | Đáp ứng tốt |

### 3.2.2. Nhận diện Skill Gap và Single Point of Failure (SPOF)

| Mã rủi ro | Hạng mục phát hiện | Loại vấn đề | Thành viên liên quan | Mức độ ảnh hưởng | Mô tả chi tiết rủi ro |
| :---: | :--- | :---: | :--- | :---: | :--- |
| **SG-01** | Mô hình Embedding tiếng Việt & Vector Search | Skill Gap + SPOF | Trần Viết Hưng | **Cao** | Chỉ có Hưng từng tìm hiểu sâu về tích hợp mô hình Embedding và tính tương đồng vector trên FastAPI. Nếu gặp lỗi hiệu năng hoặc Hưng quá tải, tiến độ nhóm chức năng `4.3` sẽ bị đình trệ. |
| **SG-02** | Xây dựng và kết nối Backend FastAPI với Frontend ReactJS | SPOF | Trần Viết Hưng | **Cao** | Phần lớn tác vụ lập trình (`3.1`, `3.4`, `4.2`, `4.3`) tập trung vào Hưng; các thành viên còn lại mới ở mức cơ bản với FastAPI/ReactJS. |
| **SG-03** | Thiết kế luồng gợi ý dựa trên lịch sử & đánh giá độ chính xác | Skill Gap | Bùi Đình Quang Khải | **Trung bình** | Việc kết hợp nhiều tín hiệu gợi ý (môn học, chủ đề, lịch sử tìm kiếm) và đo chất lượng kết quả tìm kiếm/gợi ý đòi hỏi bộ tiêu chí rõ ràng trên tập dữ liệu mẫu nhỏ. |
| **SG-04** | Chuyển hóa đặc tả nghiệp vụ sang Wireframe & Test Case đồng bộ | Skill Gap | Vũ Thu Thủy, Nguyễn Thanh Huyền | **Trung bình** | Nếu tài liệu phân tích (`2.4`) và thiết kế giao diện (`3.3`) không thống nhất sớm, phần `4.5` (Quản trị) do Huyền phụ trách và phần `4.1` dễ phát sinh sửa đổi chéo. |

### 3.2.3. Phương án đào tạo chéo và nhân sự dự phòng (Training & Backup Plan)

Để xử lý triệt để các Skill Gap và loại bỏ SPOF ở mức dự án sinh viên:

1. **Đào tạo chéo nội bộ (Pair-working & Knowledge Sharing):**
   - **Với SG-01 & SG-02 (Hưng làm đầu mối):** Tổ chức 01 buổi chia sẻ kỹ thuật (2 giờ) ngay đầu Giai đoạn `3.0` để Hưng hướng dẫn Khải và Huyền cấu trúc thư mục FastAPI, cách chạy thử script tạo Embedding và API tìm kiếm mẫu. Huyền phụ trách nhánh giao diện/API của module Quản trị (`4.5`) theo đúng khung mẫu có sẵn để giảm phụ thuộc vào Hưng.
   - **Với SG-03 (Khải làm đầu mối):** Thủy phối hợp cùng Khải chốt trước quy tắc gợi ý ở mức MVP (lọc theo môn học/chủ đề + xếp hạng theo độ tương đồng truy vấn gần nhất) trong tài liệu `2.3` và `2.4` trước ngày `08/12/2026`.
2. **Phân công nhân sự dự phòng (Backup Owner):**
   - **Module `4.1` (Quản lý người dùng) & `4.5` (Quản trị):** Nguyễn Thanh Huyền và Vũ Thu Thủy hỗ trợ chéo cho nhau (Huyền nắm chính API/luồng quản trị `4.5`, Thủy chuẩn hóa luồng nghiệp vụ và hỗ trợ tài khoản `4.1`).
   - **Module `4.2` (Quản lý tài liệu) & `4.3` (Tìm kiếm ngữ nghĩa):** Bùi Đình Quang Khải là nhân sự dự phòng cấp 1 cho phần xử lý dữ liệu văn bản đầu vào, phân loại (`4.2.2`) và kiểm thử kịch bản truy vấn ngữ nghĩa (`5.3`).
   - **Quản lý tiến độ & Hồ sơ (`1.0`, `6.0`):** Vũ Thu Thủy là nhân sự dự phòng cho Nguyễn Thanh Huyền trong việc tổng hợp biên bản, cập nhật GitHub Projects và chuẩn bị slide nghiệm thu.

---

## 3.3. Đánh giá tính khả thi dữ liệu, hạ tầng và chi phí

### 3.3.1. Tính khả thi về nguồn dữ liệu học tập

- **Yêu cầu dữ liệu MVP:** Cần tập tài liệu mẫu đủ đa dạng để kiểm chứng phân loại theo môn học/chủ đề, tìm kiếm từ khóa và tìm kiếm ngữ nghĩa bằng câu hỏi tự nhiên.
- **Đánh giá thực tế:**
  - *Thuận lợi:* Nhóm là sinh viên ngành Hệ thống thông tin và Kỹ thuật phần mềm (ĐH Thủy lợi) nên có sẵn nguồn giáo trình, slide bài giảng, đề cương môn học (`PDF`, `DOCX`, `PPTX` có lớp văn bản trích xuất được).
  - *Hạn chế:* Một số tài liệu thực tế dạng ảnh scan hoặc PDF không có lớp văn bản; thời gian gắn nhãn thủ công có giới hạn.
- **Giải pháp và phương án dự phòng khả thi:**
  - Giới hạn bộ dữ liệu mẫu MVP ở quy mô **40–60 tài liệu sạch văn bản**, tập trung vào **4–5 môn học cốt lõi** (ví dụ: *Cơ sở dữ liệu*, *Nhập môn Trí tuệ nhân tạo*, *Phân tích thiết kế hệ thống*, *Quản lý dự án CNTT*, *Mạng máy tính*).
  - Loại bỏ các tệp ảnh scan chữ viết tay ngay từ bước thu thập (`5.1`) theo đúng danh mục Out-of-Scope trong `02_tuyen_bo_pham_vi.md`.
  - Nếu thiếu tài liệu tiếng Việt chuẩn cho một số chủ đề, bổ sung tài liệu tóm tắt/bài giảng dạng Markdown hoặc PDF chuẩn từ nguồn học liệu mở hợp lệ.

### 3.3.2. Tính khả thi về phần cứng và hạ tầng triển khai

| Thành phần hạ tầng | Nhu cầu cho phiên bản MVP | Cấu hình hiện có của nhóm | Đánh giá khả thi | Phương án dự phòng miễn phí |
| :--- | :--- | :--- | :---: | :--- |
| **Máy trạm phát triển** | Chạy IDE (VS Code), ReactJS, FastAPI và cơ sở dữ liệu cục bộ | 4 laptop cá nhân (Windows 10/11, CPU Core i5/Ryzen 5 trở lên, RAM 8–16 GB) | **Khả thi** | Chia tách chạy thử từng dịch vụ riêng hoặc dùng Docker/venv nhẹ |
| **Xử lý mô hình Embedding (NLP)** | Tạo vector ngữ nghĩa cho ~50 tài liệu (tách đoạn) và truy vấn người dùng | Chạy CPU trên máy cá nhân (không có GPU rời đồng bộ ở cả 4 máy) | **Cần tối ưu** | Sử dụng mô hình nhẹ (`paraphrase-multilingual-MiniLM-L12-v2` hoặc `vietnamese-bi-encoder` chạy CPU); nếu nặng, tiền xử lý vector trước trên **Google Colab (Free Tier)** rồi nạp vào DB |
| **Lưu trữ dữ liệu & Vector** | Lưu metadata tài liệu, tài khoản, lịch sử tìm kiếm và vector embedding | PostgreSQL / MySQL cục bộ + thư viện tìm kiếm vector nhẹ | **Khả thi** | Dùng **FAISS** / **pgvector** cục bộ hoặc **SQLite + NumPy cosine similarity** cho tập mẫu MVP để cài đặt nhanh khi demo |
| **Quản lý mã nguồn & tài liệu** | Lưu trữ code, phân nhánh nhóm, theo dõi tiến độ 24 tác vụ | GitHub (tài khoản sinh viên miễn phí) & GitHub Projects | **Khả thi 100%** | Không cần nâng cấp gói trả phí |

### 3.3.3. Đánh giá tính khả thi về chi phí (Budget Feasibility)

Dự án thuộc phạm vi nghiên cứu khoa học sinh viên và học phần QLDACNTT, **không có ngân sách thương mại**. Toàn bộ công cụ, thư viện và hạ tầng được lựa chọn theo định hướng **0 VNĐ (100% miễn phí / mã nguồn mở)**:

| Hạng mục chi phí | Công cụ / Giải pháp sử dụng | Chi phí dự kiến | Rủi ro phát sinh chi phí | Phương án thay thế miễn phí |
| :--- | :--- | :---: | :--- | :--- |
| Giao diện & Backend | ReactJS, Python, FastAPI | 0 VNĐ | Không | Mã nguồn mở hoàn toàn |
| Cơ sở dữ liệu & Vector | PostgreSQL / MySQL, FAISS / pgvector | 0 VNĐ | Không | Chạy cục bộ trên máy demo (localhost) |
| Mô hình NLP / Embedding | HuggingFace Open-Source Models | 0 VNĐ | Nếu dùng API trả phí (OpenAI...) sẽ tốn phí | **Bắt buộc ưu tiên model local mã nguồn mở** hoặc Google Colab Free |
| Công cụ thiết kế & QLDA | VS Code, Draw.io, GitHub, GitHub Projects | 0 VNĐ | Không | Các công cụ đều miễn phí |
| Triển khai demo | Chạy trình diễn trên máy cá nhân (Local MVP) | 0 VNĐ | Nếu thuê VPS/Cloud có thể tốn phí duy trì | Triển khai local ổn định + cung cấp hướng dẫn chạy lại trên máy khác (`6.2`); tùy chọn Render/Vercel free tier nếu cần public link |

**Kết luận mục 3.3:** Dự án hoàn toàn **khả thi về dữ liệu, phần cứng và chi phí (`0 VNĐ`)** khi giữ chặt quy mô MVP theo `02_tuyen_bo_pham_vi.md`.

---

## 3.4. Phân tích tải công việc và cân bằng nguồn lực (Resource Leveling)

### 3.4.1. Thiết lập quỹ giờ khả dụng thực tế (`Available Hours`)

- **Khung thời gian thực hiện (theo TH2):** Từ **30/11/2026 đến 25/12/2026** (26 ngày lịch, tương đương khoảng **3,7 tuần** thực hiện liên tục).
- **Quỹ thời gian thô (`Gross Hours`):** Sau khi trừ lịch học chính khóa trên lớp, lịch ôn thi cuối kỳ và sinh hoạt cá nhân, mỗi thành viên cam kết trung bình khoảng **18 giờ/tuần** cho dự án, tương đương **`66,7 giờ` thô/người** trong toàn đợt.
- **Hệ số tập trung (`Focus Factor`):** Áp dụng `Focus Factor = 0.75` (nằm trong chuẩn `0.70–0.80` để trừ hao thời gian chuyển ngữ cảnh, cài đặt môi trường và gián đoạn ngắn).
- **Quỹ giờ khả dụng thực tế mỗi thành viên:**
  `Available Hours = 66,7 giờ × 0.75 ≈ 50,0 giờ / người` (tổng quỹ giờ khả dụng toàn nhóm = **`200,0 giờ`**).

### 3.4.2. Tổng hợp tải công việc trước khi cân bằng tải (Baseline PERT + Công việc ẩn)

Khi đối chiếu bảng 24 nhiệm vụ sơ bộ ở [TH2_anh_xa_github_projects.md](../TH2_anh_xa_github_projects.md) (tổng `160,0 giờ`) với độ bất định của ước lượng PERT (đặc biệt ở nhóm công việc NLP/Semantic Search `4.3`, nghiên cứu `2.2` và kiểm thử `5.x`) và bổ sung các **công việc ẩn** (`HID-01`: họp nhóm định kỳ & điều phối; `HID-02`: tích hợp chéo, đồng bộ nhánh GitHub và sửa lỗi phát sinh), tổng khối lượng công việc thực tế dự kiến tăng từ `160,0 giờ` lên **`180,0 giờ`** (còn lại `20,0 giờ` tương đương `11,1%` làm quỹ dự phòng rủi ro tiến độ chung cho cả nhóm).

Bảng phân bổ tải công việc **trước cân bằng** (giữ nguyên phân công ban đầu ở TH2):

| Thành viên | Giờ ước lượng TH2 sơ bộ | Chênh lệch PERT | Công việc ẩn (`HID-01`, `HID-02`) | Tổng tải trước cân bằng (`giờ`) | Quỹ giờ khả dụng (`giờ`) | Mức sử dụng (`Utilization %`) | Trạng thái |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Nguyễn Thanh Huyền** (PM) | 34,0 | +1,0 | +4,0 | **39,0** | 50,0 | **78,0%** | Thấp hơn trung bình |
| **Vũ Thu Thủy** (BA) | 40,0 | +2,0 | +2,0 | **44,0** | 50,0 | **88,0%** | Hợp lý |
| **Trần Viết Hưng** (Dev) | 46,0 | +4,0 | +3,0 | **53,0** | 50,0 | **106,0%** | **Quá tải (> 100%)** |
| **Bùi Đình Quang Khải** (Data/QA) | 40,0 | +2,0 | +2,0 | **44,0** | 50,0 | **88,0%** | Hợp lý |
| **Tổng cộng / Chênh lệch** | **160,0** | **+9,0** | **+11,0** | **180,0** | **200,0** | **Chênh lệch: 28,0%** | **Chưa đạt C10** |

**Phân tích bất cân đối trước cân bằng:**
1. **Trần Viết Hưng bị quá tải (`106,0% > 100%`):** Nguyên nhân do bảng TH2 đang gộp cả phần Thiết kế UI/UX (`3.3`) và Phân loại tài liệu theo môn học/chủ đề (`4.2.2`) vào người phụ trách Dev, trong khi theo ma trận RACI (`04_raci_va_kiem_soat_pham_vi.md`) thì Thủy là `R` của gói `3.3` và Khải là `R` của gói `4.2.2`.
2. **Độ chênh lệch tải giữa cao nhất và thấp nhất là `28,0%`** (`106,0% - 78,0%`), vượt mức khuyến nghị `<= 20%` của tiêu chí `C10`.

### 3.4.3. Phương án điều chuyển và cân bằng tải (Resource Leveling Actions)

Thực hiện **3 điều chỉnh điều chuyển công việc** mà vẫn giữ nguyên tổng giờ công (`180,0 giờ`) và bám sát ma trận RACI đã thống nhất:

| STT | Mã WBS điều chỉnh | Nội dung công việc điều chuyển | Chuyển từ | Chuyển sang | Số giờ điều chuyển | Cơ sở hợp lý theo RACI & Năng lực |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| **1** | `WBS 3.3` | Thiết kế giao diện người dùng (UI/UX Wireframe) | Trần Viết Hưng | Vũ Thu Thủy | **3,0 giờ** | Khớp RACI dòng `3.3` (Thủy là `R`, Hưng giữ vai trò `A` rà soát kỹ thuật). |
| **2** | `WBS 4.2.2` | Phân loại tài liệu theo môn học, chủ đề & gắn nhãn chuẩn hóa | Trần Viết Hưng | Bùi Đình Quang Khải | **3,0 giờ** | Khớp RACI dòng `4.2.2` (Khải là `R` dữ liệu/phân loại, Hưng giữ vai trò `A`). |
| **3** | `WBS 4.1.3` | Quản lý thông tin tài khoản sinh viên (trạng thái, đổi mật khẩu, đồng bộ phân quyền với `4.5.1`) | Vũ Thu Thủy | Nguyễn Thanh Huyền | **4,0 giờ** | Khớp trọn thẻ `[WBS 4.1.3]` (`4 giờ`) trên TH2; liên thông trực tiếp với module Quản trị tài khoản `4.5.1` do Huyền phụ trách và giảm tải cho Thủy sau khi nhận `3.3`. |

### 3.4.4. Kết quả cân bằng tải sau điều chỉnh (Post-Leveling Utilization)

| Thành viên | Tải trước cân bằng (`giờ`) | Điều chỉnh (`giờ`) | Tải sau cân bằng (`giờ`) | Quỹ giờ khả dụng (`giờ`) | Utilization sau cân bằng | Chênh lệch với quỹ dự phòng cá nhân | Trạng thái |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Nguyễn Thanh Huyền** (PM) | 39,0 | +4,0 | **43,0** | 50,0 | **86,0%** | 7,0 giờ | Đạt chuẩn |
| **Vũ Thu Thủy** (BA) | 44,0 | +3,0 / -4,0 | **43,0** | 50,0 | **86,0%** | 7,0 giờ | Đạt chuẩn |
| **Trần Viết Hưng** (Dev) | 53,0 | -6,0 | **47,0** | 50,0 | **94,0%** | 3,0 giờ | Đạt chuẩn (sát tải, ưu tiên giám sát) |
| **Bùi Đình Quang Khải** (Data/QA) | 44,0 | +3,0 | **47,0** | 50,0 | **94,0%** | 3,0 giờ | Đạt chuẩn |
| **Tổng cộng / Đánh giá** | **180,0** | **0,0** | **180,0** | **200,0** | **Max 94,0% – Min 86,0%** | **20,0 giờ (Buffer 11,1%)** | **Đạt 100% tiêu chí C10** |

**Kiểm chứng đạt tiêu chí `C10`:**
- Không có thành viên nào bị quá tải (`Max Utilization = 94,0% <= 100%`).
- Chênh lệch `Utilization %` giữa thành viên cao nhất (`94,0%`) và thấp nhất (`86,0%`) là **`8,0%`** (`<= 20%`), phản ánh mức phân bổ đồng đều (~23,9%–26,1% tổng giờ công/người, tiệm cận mức cam kết `25%` trong `danhsachnhom.md`).
- Toàn nhóm còn giữ được **`20,0 giờ` dự phòng chung** (`11,1%` trên tổng `180,0 giờ`), đủ ứng phó với rủi ro kỹ thuật ở nhóm chức năng `4.3` (Tìm kiếm ngữ nghĩa) và `5.3` (Đánh giá chất lượng gợi ý).

---

## 3.5. Đề xuất cập nhật đồng bộ sang GitHub Projects và Kết luận

### 3.5.1. Danh mục cập nhật đồng bộ với Task 02 (`C13`)

Sau khi cân bằng tải, nhóm cần cập nhật lại bảng công việc trên GitHub Project **`TH2 - Quan ly du an NCKH - nhom05-66httt2`** và đồng bộ với `01_co_cau_va_nang_luc_nguon_luc.md`, `02_bang_uoc_luong_pert_wbs.md`:

1. Tách riêng nhiệm vụ `[WBS 3.3]` (*Thiết kế UI/UX Wireframe*) giao **Vũ Thu Thủy** phụ trách chính (`Assignees`), giữ `[WBS 3.4]` cho **Trần Viết Hưng**.
2. Tách riêng hoặc cập nhật người phụ trách `[WBS 4.2.2]` (*Phân loại tài liệu theo môn học, chủ đề*) sang **Bùi Đình Quang Khải**.
3. Chuyển `[WBS 4.1.3]` (*Quản lý tài khoản sinh viên*) sang **Nguyễn Thanh Huyền** để phối hợp đồng bộ với cụm quản trị `4.5.1`.
4. Bổ sung 02 thẻ công việc ẩn (`HID-01`: Họp nhóm định kỳ & điều phối; `HID-02`: Tích hợp hệ thống & sửa lỗi phát sinh) và cập nhật trường `Estimate` theo kết quả PERT sau cân bằng.

### 3.5.2. Kết luận

Qua đánh giá năng lực, điều kiện dữ liệu – hạ tầng – chi phí và cân bằng tải nguồn lực, dự án của Nhóm 05 – 66HTTT2 hoàn toàn **khả thi để triển khai phiên bản MVP trong khung thời gian 30/11/2026 – 25/12/2026** với chi phí `0 VNĐ`. Việc điều chuyển 3 đầu việc theo đúng ma trận RACI đã loại bỏ tình trạng quá tải của thành viên kỹ thuật chính (từ `106,0%` xuống `94,0%`), đưa độ chênh lệch tải toàn nhóm về mức `8,0%` và duy trì quỹ dự phòng `20,0 giờ` để bảo đảm tiến độ nghiệm thu.
