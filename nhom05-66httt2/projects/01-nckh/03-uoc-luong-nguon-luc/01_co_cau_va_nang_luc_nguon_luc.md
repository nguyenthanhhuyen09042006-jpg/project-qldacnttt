# 1. CƠ CẤU VÀ NĂNG LỰC NGUỒN LỰC DỰ ÁN

## Thông tin chung

- **Tên dự án:** Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên.
- **Nhóm:** Nhóm 05 – 66HTTT2 (`nhom05-66httt2`).
- **Học phần:** Quản Lý Dự Án Công Nghệ Thông Tin (QLDACNTT).
- **Nhóm trưởng:** Nguyễn Thanh Huyền.
- **Người phụ trách tài liệu:** Vũ Thu Thủy – BA.
- **Giảng viên:** Đỗ Oanh Cường.
- **Thời gian:** 30/11/2026 – 02/01/2027 (34 ngày, khoảng 4,86 tuần).
- **Phạm vi:** MVP.

> **Lưu ý số liệu:** 276,86 person-hours là năng lực khả dụng của nhóm; 180 person-hours là khối lượng công việc cơ bản theo PERT ở File 02. Điểm Skill Matrix là đánh giá phục vụ lập kế hoạch, cần từng thành viên rà soát và xác nhận trước khi chốt.

---

## 1.1. Cấu trúc phân rã nguồn lực (RBS)

```text
RBS 0.0: NGUỒN LỰC DỰ ÁN NCKH – NHÓM 05
├── 1.0 Nhân lực
│   ├── 1.1 Nguyễn Thanh Huyền – PM / Admin Dev
│   ├── 1.2 Vũ Thu Thủy – BA / UI Wireframe
│   ├── 1.3 Trần Viết Hưng – Technical Dev
│   └── 1.4 Bùi Đình Quang Khải – Data & QA
├── 2.0 Hạ tầng & thiết bị
│   ├── 2.1 Máy tính cá nhân của 04 thành viên
│   └── 2.2 Cloud miễn phí dự phòng (Colab / Kaggle)
├── 3.0 Phần mềm, công cụ & dữ liệu
│   ├── 3.1 Git, GitHub, GitHub Projects, VS Code, Draw.io
│   ├── 3.2 ReactJS + Vite, FastAPI, PostgreSQL, FAISS
│   └── 3.3 Bộ tài liệu học tập mẫu dự kiến 40–60 tệp
└── 4.0 Ngân sách & dự phòng
    ├── 4.1 Chi phí trực tiếp mục tiêu: 0 VNĐ
    ├── 4.2 Chi phí nhân công quy đổi giả định
    └── 4.3 Quỹ dự phòng: 15% giờ công cơ bản
```

| Nhóm RBS | Thành phần / quy mô | Đơn vị | Vai trò |
|---|---|---|---|
| Nhân lực | 04 thành viên: PM, BA, Dev, Data/QA | person-hours | Thực hiện WBS |
| Hạ tầng | 04 máy cá nhân; Cloud miễn phí khi cần | cấu hình / giờ / GB RAM | Phát triển, thử nghiệm, demo |
| Phần mềm & dữ liệu | Công cụ quản lý, framework mã nguồn mở, mô hình Embedding, tài liệu mẫu | tài khoản / bộ mẫu / GB | Thiết kế, lập trình, tìm kiếm, kiểm thử |
| Ngân sách & dự phòng | Chi phí tiền mặt và quỹ giờ dự phòng | VNĐ / person-hours | Kiểm soát chi phí và rủi ro |

---

## 1.2. Ma trận kỹ năng nhân sự (Skill Matrix)

### 1.2.1. Thang điểm 1–5

- **`1` — Chưa biết hoặc cần hướng dẫn nhiều:** Chưa có kinh nghiệm thực hành, cần người kèm trực tiếp khi triển khai.
- **`2` — Hiểu cơ bản, chưa tự làm trọn vẹn:** Nắm được khái niệm nền tảng, làm được phần nhỏ khi có mẫu hoặc hướng dẫn.
- **`3` — Làm được công việc cơ bản độc lập:** Đáp ứng mức yêu cầu tối thiểu của gói WBS ở phạm vi MVP.
- **`4` — Thành thạo, xử lý được vấn đề phức tạp:** Chủ động thiết kế, xử lý lỗi và hướng dẫn lại thành viên khác.
- **`5` — Chuyên gia, có thể hỗ trợ người khác:** Làm chủ kỹ thuật nòng cốt, chịu trách nhiệm chính và đóng vai trò mentor/backup cấp nhóm.

Điểm số dưới đây kế thừa đánh giá năng lực đã lập trong kế hoạch, dùng để phân công và nhận diện rủi ro. Nhóm cần xác nhận lại qua trao đổi hoặc thực hành; đây không phải kết quả kiểm tra/chứng chỉ chính thức.

### 1.2.2. Bảng Skill Matrix

| STT | Nhóm kỹ năng | Huyền (PM) | Thủy (BA) | Hưng (Dev) | Khải (Data/QA) | Yêu cầu MVP |
|---:|---|---:|---:|---:|---:|---:|
| 1 | Quản lý dự án & GitHub Projects | **5** | 4 | 3 | 3 | 3 |
| 2 | Phân tích nghiệp vụ & đặc tả MVP | 4 | **5** | 3 | 3 | 3 |
| 3 | UI/UX Wireframe & ReactJS | 2 | **4** | **4** | 2 | 3 |
| 4 | Backend API (Python / FastAPI) | 2 | 1 | **5** | 2 | 3 |
| 5 | Thiết kế CSDL & lưu trữ vector | 2 | 2 | **4** | **4** | 3 |
| 6 | NLP, Embedding & tìm kiếm ngữ nghĩa | 1 | 2 | **4** | 2 | 3 |
| 7 | Thuật toán gợi ý & chuẩn hóa dữ liệu | 2 | 2 | 3 | **4** | 3 |
| 8 | Kiểm thử & đánh giá chất lượng | 3 | 3 | 2 | **5** | 3 |

**Nhận xét theo vai trò:**

- **Huyền:** Thế mạnh quản lý dự án, GitHub Projects và điều phối; cần bổ sung thực hành Backend, NLP và ReactJS.
- **Thủy:** Thế mạnh phân tích nghiệp vụ và Wireframe; cần bổ sung kiến thức Backend API để hiểu luồng tích hợp và hỗ trợ kiểm tra.
- **Hưng:** Năng lực nòng cốt ở Backend API, NLP/Embedding, CSDL và triển khai giao diện; có nguy cơ tập trung kiến thức kỹ thuật.
- **Khải:** Thế mạnh dữ liệu, thuật toán gợi ý và kiểm thử; có thể phối hợp với Hưng ở CSDL/vector, cần bổ sung ReactJS và Backend cơ bản.

### 1.2.3. Phân tích Skill Gap

**Skill Gap** là mức kỹ năng hiện có thấp hơn mức yêu cầu của công việc. Đối chiếu bảng trên với ngưỡng tối thiểu 3:

| Kỹ năng | Thành viên có Skill Gap | Điểm hiện tại | Yêu cầu | Hướng xử lý |
|---|---|---:|---:|---|
| UI/UX Wireframe & ReactJS | Huyền, Khải | 2 | 3 | Pair Work với Thủy/Hưng; thực hành tác vụ giao diện nhỏ |
| Backend API / FastAPI | Huyền, Thủy, Khải | 2, 1, 2 | 3 | Hưng hướng dẫn cấu trúc API, request/response và Swagger |
| CSDL & lưu trữ vector | Huyền, Thủy | 2, 2 | 3 | Hưng/Khải hướng dẫn truy vấn, metadata và lưu vector |
| NLP, Embedding & tìm kiếm ngữ nghĩa | Huyền, Thủy, Khải | 1, 2, 2 | 3 | Hưng chia sẻ Embedding, chunking; Khải thực hành đánh giá |
| Thuật toán gợi ý & chuẩn hóa dữ liệu | Huyền, Thủy | 2, 2 | 3 | Khải hướng dẫn quy tắc chuẩn hóa và đánh giá gợi ý |
| Kiểm thử & đánh giá chất lượng | Hưng | 2 | 3 | Khải hướng dẫn Test Case, kiểm thử API và ghi nhận lỗi |

**Kết luận Skill Gap:** Khoảng cách tập trung ở Backend API, NLP/Embedding và một số kỹ năng hỗ trợ giao diện/kiểm thử. Nhóm cần bố trí thời gian học, thực hành và chuyển giao trước hoặc trong các WBS liên quan. Thời gian này phải được tính vào ước lượng PERT ở File 02, không mặc định là thời gian miễn phí ngoài kế hoạch.

### 1.2.4. Phân tích SPOF (Single Point of Failure)

**SPOF** là tình trạng một gói công việc quan trọng chỉ có một người đủ năng lực thực hiện, không có người dự phòng nắm được quy trình để tiếp quản khi người chính vắng mặt hoặc gặp sự cố. SPOF khác Skill Gap: Skill Gap là thiếu hụt kỹ năng; SPOF là rủi ro phụ thuộc vào một cá nhân.

| Gói kỹ năng trọng yếu | Người chính | Người dự phòng dự kiến | Mức SPOF | Hành động |
|---|---|---|---|---|
| Backend API / FastAPI | Hưng | Khải sau hướng dẫn; Huyền hỗ trợ tài liệu/tích hợp | **Cao** – hiện chỉ Hưng đạt ngưỡng yêu cầu | Pair Work Hưng–Khải; ghi tài liệu API; hướng dẫn chạy và kiểm tra API |
| NLP, Embedding & tìm kiếm ngữ nghĩa | Hưng | Khải phối hợp dữ liệu và đánh giá | **Cao** – Hưng là người duy nhất đạt mức 3 trở lên | Chia sẻ luồng xử lý; Khải thực hành chunking, dữ liệu đầu vào và đánh giá |
| Phân tích nghiệp vụ & đặc tả | Thủy | Huyền, Hưng, Khải | Thấp – các thành viên còn lại đạt mức 3 | Lưu yêu cầu, sơ đồ và lịch sử quyết định |
| UI/UX Wireframe & ReactJS | Thủy / Hưng | Người còn lại trong hai thành viên | Thấp – có hai thành viên đạt mức 4 | Thống nhất component và lưu hướng dẫn chạy |
| CSDL & lưu trữ vector | Hưng / Khải | Khải / Hưng | Thấp – có hai thành viên đạt mức 4 | Cùng rà soát schema, chỉ mục và quy trình sao lưu |
| Kiểm thử & đánh giá chất lượng | Khải | Huyền, Thủy | Thấp – có thành viên đạt mức 3 để tiếp nhận cơ bản | Chuẩn hóa Test Case, mẫu báo lỗi và checklist |

**Kết luận SPOF:** Hai khu vực có nguy cơ SPOF cao nhất là Backend API/FastAPI và NLP/Embedding/tìm kiếm ngữ nghĩa. Nhóm ưu tiên đào tạo chéo cho Khải, đồng thời hướng dẫn Huyền/Thủy ở mức vận hành và kiểm tra cơ bản. Người dự phòng chỉ được xem là đã sẵn sàng khi thực hành được các bước tiếp nhận, không chỉ được chỉ định trên giấy.

### 1.2.5. Năm biện pháp xử lý Skill Gap và SPOF

| STT | Biện pháp | Cách áp dụng trong Nhóm 05 | Kết quả mong đợi |
|---:|---|---|---|
| 1 | **Ghép cặp (Pair Work)** | Ghép Hưng–Khải ở Backend/NLP; ghép Thủy với Huyền/Khải ở Wireframe và nghiệp vụ | Người dự phòng được thực hành cùng người có kinh nghiệm |
| 2 | **Đào tạo ngắn (Upskilling)** | Hướng dẫn nội bộ về FastAPI, Embedding, PostgreSQL/FAISS, ReactJS và kiểm thử API | Nâng kỹ năng để làm tác vụ cơ bản độc lập |
| 3 | **Bố trí người dự phòng (Backup)** | Khải dự phòng một phần Backend/NLP sau hướng dẫn; Huyền hỗ trợ tài liệu, cấu hình và tích hợp | Giảm phụ thuộc vào một cá nhân |
| 4 | **Cộng giờ học vào PERT** | Tính thời gian nghiên cứu, làm thử và chuyển giao vào M/P của WBS liên quan | Ước lượng bao gồm cả thời gian học và thực hiện |
| 5 | **Điều chuyển phân công (Resource Reallocation)** | Điều chỉnh người phụ trách khi cần thiết để phù hợp năng lực và tiến độ; người cũ phối hợp chuyển giao. Việc điều chỉnh phải được cập nhật thống nhất trong bảng phân công WBS và GitHub Issues | Phân công phù hợp năng lực, giảm rủi ro tiến độ |

Sau mỗi hoạt động Pair Work/Upskilling, nhóm kiểm tra lại bằng một tác vụ nhỏ hoặc checklist. Chỉ xác nhận backup khi thành viên đã thực hành và có thể tiếp nhận các bước cơ bản.

---

## 1.3. Quỹ giờ khả dụng (Available Hours) và Focus Factor

Dùng số chưa làm tròn: 19 × 34/7 × 0,75 = 69,2142857 giờ/người; 4 người = 276,8571429 giờ. Quỹ 400h trước đó không có căn cứ 27,45h/tuần; thay thế bằng quỹ xác nhận. Phần cứng/Skill Matrix do từng thành viên xác nhận.

### 1.3.1. Tham số và công thức

- Thời gian dự án: 34 ngày, khoảng 4,86 tuần.
- Năng lực thời gian thô bình quân dùng để lập kế hoạch: khoảng 19 giờ/tuần/người (4 thành viên đã xác nhận).
- Focus Factor: `0,75`, phản ánh hao hụt do lịch học, hoạt động ngoài dự án và gián đoạn/chuyển đổi không thuộc công việc dự án. Họp nhóm và đồng bộ thuộc dự án đã dự trù trong HID-01 (5 giờ công); thiết lập, tích hợp thuộc WBS/HID tương ứng, không trừ thêm vào Focus Factor.

```text
Gross Hours = Số tuần thực hiện × Số giờ có thể bố trí mỗi tuần
Available Hours = Gross Hours × Focus Factor
```

### 1.3.2. Bảng quỹ giờ khả dụng

| Thành viên | Vai trò | Gross Hours dự kiến | Focus Factor | Available Hours |
|---|---|---:|---:|---:|
| Nguyễn Thanh Huyền | PM / Admin Dev | 92,29 | 0,75 | 69,21 |
| Vũ Thu Thủy | BA / UI Wireframe | 92,29 | 0,75 | 69,21 |
| Trần Viết Hưng | Technical Dev | 92,29 | 0,75 | 69,21 |
| Bùi Đình Quang Khải | Data & QA | 92,29 | 0,75 | 69,21 |
| **Tổng nhóm** | **04 thành viên** | **369,14** | **0,75** | **276,86** |

*Giá trị làm tròn phục vụ lập kế hoạch. 276,86 person-hours là năng lực khả dụng sau Focus Factor, không phải khối lượng công việc cần thực hiện.*

**Nhận xét:**

- Quỹ giờ khả dụng dự kiến: **276,86 person-hours**, tương đương khoảng **69,21 giờ/người**.
- Khối lượng công việc cơ bản theo PERT ở File 02: **180 giờ**.
- Dự phòng 15%: **27 giờ**; tổng kế hoạch gồm dự phòng: **207 giờ**.
- Năng lực còn lại sau khi tính kế hoạch và dự phòng: **69,86 giờ** (276,86 − 207). Đây là khoảng đệm năng lực, không phải giờ công bắt buộc phải sử dụng.
- Nhóm cần theo dõi giờ thực tế và cập nhật nếu lịch học, tiến độ hoặc độ khó kỹ thuật thay đổi.

---

## 1.4. Hiện trạng hạ tầng, phần mềm, công cụ và dữ liệu

### 1.4.1. Phần cứng và môi trường phát triển

Nhóm sử dụng máy tính cá nhân của 04 thành viên làm môi trường phát triển chính. Cấu hình được tổng hợp từ thông tin kiểm kê và xác nhận của các thành viên.

| Thành viên | CPU | RAM | GPU | Ổ cứng | Trạng thái |
|---|---|---:|---|---|---|
| Nguyễn Thanh Huyền | Intel Core i7-8665U @ 1.90GHz | 8GB | Intel UHD Graphics 620 | SSD NVMe SK hynix BC711 256GB | Đã kiểm kê |
| Vũ Thu Thủy | 12th Gen Intel(R) Core(TM) i5-12450HX (12 CPUs) | 24GB | Intel(R) UHD Graphics (DirectX 12) | SSD NVMe Micron MTFDKCD512QFM-1BD1AABLA 476.9GB (512GB) | Đã kiểm kê |
| Trần Viết Hưng | 12th Gen Intel(R) Core(TM) i5-12450H | 16GB | NVIDIA GeForce RTX 3050 Laptop GPU | 512GB | Đã kiểm kê |
| Bùi Đình Quang Khải | AMD Ryzen 5 5600H with Radeon Graphics | 24GB | NVIDIA GeForce RTX 3050 Ti Laptop GPU | 512GB | Đã kiểm kê |

**Ghi chú:** Cấu hình máy tính của Nguyễn Thanh Huyền được ghi nhận theo kết quả kiểm tra PowerShell; của Vũ Thu Thủy theo DxDiag và PowerShell; của Trần Viết Hưng và Bùi Đình Quang Khải theo thông tin thành viên cung cấp.

- Có thể sử dụng Google Colab hoặc Kaggle bản miễn phí để thử nghiệm Embedding khi máy cá nhân không đáp ứng.
- Tài nguyên miễn phí phụ thuộc hạn mức và chính sách nền tảng; không xem là tài nguyên được bảo đảm liên tục.

### 1.4.2. Phần mềm, thư viện và công cụ

Các công cụ quản trị/soạn thảo đang được sử dụng; công nghệ lập trình dưới đây là định hướng cho MVP, không đồng nghĩa toàn bộ hệ thống đã triển khai hoàn chỉnh.

| Hạng mục | Công cụ / công nghệ định hướng | Mục đích |
|---|---|---|
| Quản lý mã nguồn | Git, GitHub, GitHub Issues, GitHub Projects | Quản lý nhánh `nhom05-66httt2`, tài liệu, Issues và tiến độ |
| Soạn thảo/thiết kế | VS Code, Antigravity, Markdown, Draw.io, Mermaid, Figma/Excalidraw | Tài liệu, sơ đồ và Wireframe |
| Frontend | ReactJS + Vite, Bootstrap, fetch, iframe | Giao diện MVP và xem trước tài liệu |
| Backend | Python, FastAPI, SQLAlchemy 2.x, Pydantic v2, PyJWT, bcrypt | API, nghiệp vụ và xác thực |
| CSDL/tìm kiếm | PostgreSQL, PostgreSQL Full-Text Search + unaccent, FAISS, Cosine Similarity | Lưu dữ liệu, tìm kiếm từ khóa và vector |
| NLP/Embedding | Sentence-BERT `paraphrase-multilingual-MiniLM-L12-v2` | Biểu diễn ngữ nghĩa tài liệu và truy vấn |
| Kiểm thử | pytest, Postman, Swagger UI (`/docs`) | Kiểm thử API và luồng nghiệp vụ |

**Định hướng kỹ thuật:**

- PostgreSQL là CSDL chính; tìm kiếm từ khóa dùng PostgreSQL Full-Text Search + `unaccent`, không dùng `rank-bm25`.
- Tìm kiếm vector dùng FAISS (`IndexFlatIP`); phương án dự phòng đơn giản là SQLite kết hợp NumPy cosine similarity.
- Chunking dự kiến 80–100 token, overlap 10–20 token; cần kiểm tra giới hạn tokenizer đầu vào của MiniLM trước khi chốt.
- Dữ liệu MVP dự kiến 40–60 tệp PDF/DOCX/PPTX có quyền sử dụng hợp lệ; đây là mục tiêu, không phải số lượng đã thu thập xong.

### 1.4.3. Nguồn dữ liệu học tập

- Nguồn dự kiến: tài liệu học tập được chia sẻ hợp lệ, giáo trình điện tử, slide bài giảng, đề cương và tài liệu tham khảo.
- Chủ đề: Cơ sở dữ liệu, Nhập môn Trí tuệ nhân tạo, Phân tích thiết kế hệ thống, Quản lý dự án CNTT và các môn liên quan.
- Quy mô mục tiêu: 40–60 tệp, tổng dung lượng dự kiến dưới 1 GB.
- Tài liệu cần có nội dung trích xuất được, nguồn chia sẻ hợp lệ và metadata môn học/chủ đề.
- Tệp scan hoặc chữ viết tay chưa có lớp văn bản nằm ngoài phạm vi xử lý chính, trừ khi nhóm bổ sung OCR và đủ thời gian kiểm thử.

*Lưu ý: Quy mô 40–60 tệp là mục tiêu dữ liệu của MVP, không được hiểu là số lượng tài liệu đã thu thập hoàn tất nếu nhóm chưa kiểm kê thực tế.*

### 1.4.4. Ngân sách và dự phòng

- **Tổng ngân sách tiền mặt trực tiếp dự kiến:** `0 VNĐ`, dựa trên phương án tận dụng thiết bị cá nhân, phần mềm mã nguồn mở và các gói miễn phí phù hợp. Đây là ngân sách mục tiêu, không có nghĩa mọi dịch vụ Cloud hoặc API đều chắc chắn miễn phí.
- **Chi phí nhân công quy đổi giả định:** Được tính toán riêng theo từng gói WBS cấp 3 tại [02_bang_uoc_luong_pert_wbs.md](./02_bang_uoc_luong_pert_wbs.md). Đây là giá trị quy đổi phục vụ lập dự toán, không phải khoản tiền nhóm thực tế phải chi trả.
- **Quỹ dự phòng:** Áp dụng tỷ lệ `15%` trên tổng giờ công cơ bản. Theo bảng ước lượng PERT hiện tại, nếu tổng giờ công cơ bản là `180 giờ`, quỹ dự phòng tương ứng là `27 giờ`.
- **Tổng kế hoạch gồm giờ công cơ bản và dự phòng:** `207 giờ`.
- **Theo dõi ngân sách:** Nhóm cần cập nhật chi phí phát sinh nếu có sử dụng dịch vụ trả phí, tài nguyên Cloud vượt hạn mức miễn phí hoặc phát sinh chi phí khác trong quá trình triển khai.
- **Phương án khi phát sinh chi phí:** Ưu tiên chuyển sang công cụ mã nguồn mở hoặc gói miễn phí tương đương; giảm quy mô thử nghiệm hoặc chuyển tác vụ sang môi trường máy cá nhân nếu đáp ứng được yêu cầu. Nhóm chỉ xem xét dịch vụ trả phí khi có sự thống nhất và xác nhận nguồn kinh phí trước khi sử dụng.

---

## Kết luận

Nhóm 05 có 04 thành viên với vai trò tương đối rõ ràng và quỹ giờ khả dụng dự kiến **276,86 person-hours**. Skill Matrix cho thấy nhóm có thế mạnh bổ trợ nhau ở BA/UI, Backend/NLP, dữ liệu và kiểm thử; tuy nhiên còn Skill Gap ở một số kỹ năng hỗ trợ và nguy cơ SPOF tập trung tại Backend API/FastAPI và NLP/Embedding.

Nhóm lựa chọn Pair Work, Upskilling, bố trí Backup, cộng giờ học vào PERT và điều chỉnh phân công khi cần thiết để giảm rủi ro. Điểm kỹ năng và khả năng Backup cần được thành viên xác nhận bằng thực hành trước khi coi là năng lực đã kiểm chứng.

Với 04 thành viên, quỹ giờ khả dụng dự kiến của nhóm trong thời gian từ 30/11/2026 đến 02/01/2027 là khoảng **276,86 person-hours**. Đây là cơ sở để đối chiếu với tổng khối lượng công việc, quỹ dự phòng và phương án cân bằng nguồn lực trong các tài liệu tiếp theo.
