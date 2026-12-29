# 3. CẤU TRÚC PHÂN RÃ CÔNG VIỆC (WBS)

## 3.1. Thông tin chung

- **Tên dự án:** Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên.
- **Nhóm thực hiện:** Nhóm 05 – 66HTTT2.
- **Nhóm trưởng:** Nguyễn Thanh Huyền.
- **Người phụ trách tài liệu:** Trần Viết Hưng.
- **Giảng viên hướng dẫn:** Đỗ Oanh Cường.
- **Mục tiêu tài liệu:** Phân rã toàn bộ phạm vi công việc của dự án thành các gói công việc cụ thể, rõ ràng đầu ra và dễ kiểm soát tiến độ, đồng thời tập trung làm rõ 5 nhóm chức năng cốt lõi của hệ thống ở mức độ MVP.

## 3.2. Nguyên tắc phân rã công việc

Để tránh đề tài bị mở rộng quá mức và đảm bảo bám sát mục tiêu nghiên cứu, cấu trúc phân rã công việc (Work Breakdown Structure – WBS) được xây dựng theo các nguyên tắc sau:

- **Phân rã theo vòng đời thực hiện dự án kết hợp theo chức năng:** Kết hợp giữa các giai đoạn quản lý – nghiên cứu – thiết kế – phát triển – kiểm thử – bàn giao và 5 nhóm chức năng chính của hệ thống.
- **Định hướng theo sản phẩm bàn giao (Deliverable-oriented):** Mỗi gói công việc ở cấp chi tiết đều gắn với một kết quả đầu ra cụ thể (tài liệu, sơ đồ, module chức năng, dữ liệu hoặc báo cáo kiểm thử).
- **Quy tắc 100%:** Toàn bộ công việc cần thực hiện trong phạm vi dự án đều được phản ánh trong WBS, không bỏ sót và không đưa các hạng mục ngoài phạm vi.
- **Quy ước đánh mã WBS:** Sử dụng hệ thống mã phân cấp dạng số (`1.0`, `1.1`, `1.1.1`) để thuận tiện liên kết với ma trận RACI và kế hoạch tiến độ.

## 3.3. Sơ đồ phân cấp WBS tổng quan

**Kiểm đếm:** 6 giai đoạn, 34 gói công việc lá (19 gói cấp 2 và 15 gói cấp 3 thuộc 5 module GĐ4); không tính nút cha hay HID-01/02.

```text
0.0 DỰ ÁN: HỆ THỐNG QUẢN LÝ, TÌM KIẾM NGỮ NGHĨA VÀ GỢI Ý TÀI LIỆU HỌC TẬP THÔNG MINH
│
├── 1.0 Khởi tạo và Quản lý dự án
│   ├── 1.1 Xây dựng tổng quan và mục tiêu dự án
│   ├── 1.2 Xác định tuyên bố phạm vi, WBS và ma trận RACI
│   ├── 1.3 Lập kế hoạch tiến độ, theo dõi và điều phối nhóm
│   └── 1.4 Quản lý rủi ro và tổng hợp báo cáo dự án
│
├── 2.0 Nghiên cứu và Phân tích yêu cầu
│   ├── 2.1 Khảo sát nhu cầu quản lý và tìm kiếm tài liệu của sinh viên
│   ├── 2.2 Nghiên cứu kỹ thuật NLP, Embedding và Semantic Search
│   ├── 2.3 Nghiên cứu phương pháp gợi ý tài liệu học tập thông minh
│   └── 2.4 Phân tích, đặc tả yêu cầu chức năng và phi chức năng (MVP)
│
├── 3.0 Thiết kế hệ thống và Dữ liệu
│   ├── 3.1 Thiết kế kiến trúc tổng thể hệ thống
│   ├── 3.2 Thiết kế cơ sở dữ liệu và cấu trúc lưu trữ ngữ nghĩa
│   ├── 3.3 Thiết kế giao diện người dùng (UI/UX Wireframe)
│   └── 3.4 Thiết kế API và luồng xử lý tìm kiếm, gợi ý
│
├── 4.0 Phát triển hệ thống (5 nhóm chức năng cốt lõi)
│   ├── 4.1 Quản lý người dùng
│   │   ├── 4.1.1 Đăng ký và đăng nhập
│   │   ├── 4.1.2 Quản lý thông tin cá nhân
│   │   └── 4.1.3 Quản lý tài khoản sinh viên
│   ├── 4.2 Quản lý tài liệu
│   │   ├── 4.2.1 Tải lên tài liệu
│   │   ├── 4.2.2 Phân loại theo môn học, chủ đề
│   │   └── 4.2.3 Xem, tải xuống, cập nhật và xóa tài liệu
│   ├── 4.3 Tìm kiếm ngữ nghĩa
│   │   ├── 4.3.1 Tìm kiếm bằng từ khóa
│   │   ├── 4.3.2 Tìm kiếm bằng câu hỏi tự nhiên
│   │   └── 4.3.3 Tìm tài liệu theo mức độ liên quan về ngữ nghĩa
│   ├── 4.4 Gợi ý tài liệu thông minh
│   │   ├── 4.4.1 Gợi ý theo môn học
│   │   ├── 4.4.2 Gợi ý theo chủ đề quan tâm
│   │   └── 4.4.3 Gợi ý dựa trên lịch sử tìm kiếm
│   └── 4.5 Quản trị hệ thống
│       ├── 4.5.1 Quản lý tài khoản
│       ├── 4.5.2 Kiểm duyệt tài liệu
│       └── 4.5.3 Quản lý danh mục tài liệu
│
├── 5.0 Dữ liệu thử nghiệm, Kiểm thử và Đánh giá
│   ├── 5.1 Thu thập, chuẩn hóa và phân loại bộ tài liệu mẫu
│   ├── 5.2 Kiểm thử chức năng cho 5 nhóm chức năng hệ thống
│   ├── 5.3 Đánh giá hiệu quả tìm kiếm ngữ nghĩa và gợi ý tài liệu
│   └── 5.4 Khắc phục lỗi và lập báo cáo kiểm thử
│
└── 6.0 Triển khai MVP và Bàn giao
    ├── 6.1 Đóng gói và triển khai phiên bản MVP
    ├── 6.2 Hoàn thiện tài liệu kỹ thuật và hướng dẫn sử dụng
    └── 6.3 Chuẩn bị báo cáo tổng kết, slide và demo nghiệm thu
```

## 3.4. Chi tiết phân rã công việc theo giai đoạn

> **Quy ước trạng thái công nghệ trong từng gói WBS:**
> - **Đang dùng thực tế:** Công cụ đã và đang sử dụng trực tiếp trong repository/hồ sơ dự án (`Git`, `GitHub`, `GitHub Projects`, `Markdown`, `Draw.io`, `Figma/Excalidraw`, `Jotform`).
> - **Đã chọn trong thiết kế (chưa có mã nguồn triển khai):** Công nghệ đã được nhóm phân tích và lựa chọn trong tài liệu nghiên cứu/kiến trúc (`docs/wbs_2.2`, `docs/wbs_2.3`, `docs/wbs_3.1`), hiện chưa có thư mục mã nguồn trong repository.
> - **Định hướng / Đề xuất MVP (chưa triển khai):** Công nghệ, thư viện cụ thể hóa tầng trung gian được PM thống nhất định hướng cho phiên bản MVP để bảo đảm tính tương thích giữa Frontend, Backend, CSDL, NLP và Kiểm thử.

### 3.4.1. Giai đoạn 1.0 – Khởi tạo và Quản lý dự án

Giai đoạn này đảm bảo dự án được định hướng đúng mục tiêu, phân công rõ ràng giữa các thành viên và kiểm soát chặt chẽ phạm vi thực hiện.

#### 1.1. Xây dựng tổng quan và mục tiêu dự án

- **Mục tiêu:** Xác lập bối cảnh, bài toán thực tiễn của sinh viên Trường Đại học Thủy lợi, mục tiêu tổng quát/cụ thể và định hướng công nghệ sơ bộ cho phiên bản MVP.
- **Nội dung công việc kỹ thuật:** Chuẩn hóa cấu trúc tài liệu khởi tạo theo quy chuẩn kho lưu trữ học phần; định nghĩa 5 nhóm chức năng cốt lõi ở mức MVP (`4.1`–`4.5`), đối tượng người dùng (`Sinh viên`, `Quản trị viên`) và khung kiến trúc định hướng (Frontend, Backend, CSDL, NLP/Vector Search).
- **Công nghệ sử dụng:** `Markdown (.md)`, `VS Code`, `Git` / `GitHub` (nhánh `nhom05-66httt2`) — *đang dùng thực tế*.
- **Phương pháp / Thuật toán:** Phân tích mục tiêu theo khung `SMART`, phân nhóm yêu cầu theo 5 module nghiệp vụ và rà soát đối chiếu quy chuẩn thư mục trong `README.md`.
- **Sản phẩm bàn giao:** Tệp `01_tong_quan_va_muc_tieu.md` và thông tin nhóm tại `danhsachnhom.md`.
- **Tiêu chí nghiệm thu:**
  - [ ] Trình bày đủ bối cảnh, mục tiêu tổng quát/cụ thể cho 5 nhóm chức năng MVP và giới hạn nghiên cứu.
  - [ ] Tệp đặt đúng thư mục `nhom05-66httt2/projects/01-nckh/01-pham-vi-du-an/` và commit hợp lệ trên nhánh `nhom05-66httt2`.

#### 1.2. Xác định tuyên bố phạm vi, WBS và ma trận RACI

- **Mục tiêu:** Khóa đường cơ sở phạm vi (Scope Baseline), phân rã 100% công việc dự án thành 34 gói WBS chi tiết, gắn trách nhiệm RACI và quy trình kiểm soát thay đổi.
- **Nội dung công việc kỹ thuật:** Phân định ranh giới `In-Scope` / `Out-of-Scope` (loại trừ OCR ảnh scan, LLM Chatbot, SSO, Native App); thiết kế cây WBS 3 cấp theo chuẩn `Deliverable-oriented`; ánh xạ ma trận `RACI` (`A`, `R`, `C`, `I`) bảo đảm không chồng chéo và cân bằng theo giờ PERT và quỹ thời gian, không giả định đóng góp thực tế bằng nhau; thiết lập biểu mẫu `Change Request (CR)` và quy tắc Git branching/commit.
- **Công nghệ sử dụng:** `Markdown (.md)`, `VS Code`, `Git` / `GitHub` — *đang dùng thực tế*.
- **Phương pháp / Thuật toán:** Nguyên tắc phân rã `100% Rule`, kiểm tra ràng buộc RACI (`mỗi dòng đúng 1 A, >= 1 R`), quy trình Change Control 6 bước phân cấp tác động (`Nhỏ` / `Vừa` / `Lớn`).
- **Sản phẩm bàn giao:** Bộ 3 tệp `02_tuyen_bo_pham_vi.md`, `03_wbs_phan_ra_cong_viec.md`, `04_raci_va_kiem_soat_pham_vi.md`.
- **Tiêu chí nghiệm thu:**
  - [ ] Thống nhất 100% mã WBS (`1.1`–`6.3`) giữa 3 tệp và ma trận RACI đủ `34/34` dòng.
  - [ ] Có sự tham gia commit trên nhánh `nhom05-66httt2` của cả 4 thành viên theo phân công RACI.

#### 1.3. Lập kế hoạch tiến độ, theo dõi và điều phối nhóm

- **Mục tiêu:** Thiết lập không gian quản lý công việc tập trung, ánh xạ 1-1 toàn bộ 34 gói WBS lên backlog theo dõi tiến độ và phụ thuộc.
- **Nội dung công việc kỹ thuật:** Tạo GitHub Project (`[QLDACNTT] nhom05-66httt2 - Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên`), thiết lập 34 GitHub Issues (`#2`–`#35`) theo `Issue Template` chuẩn 5 phần; cấu hình Custom Fields (`Status`, `Phụ Trách`, `Start Date`, `Target Date`, `Estimate`, `Priority`), Milestones và 3 khung nhìn (`Table`, `Board`, `Roadmap`); liên kết commit qua `Refs #<id>`.
- **Công nghệ sử dụng:** `GitHub Projects`, `GitHub Issues`, `GitHub Milestones`, `Markdown (.md)` — *đang dùng thực tế*.
- **Phương pháp / Thuật toán:** Lập lịch dựa trên mạng phụ thuộc (`Depends on #...`), bảng ánh xạ WBS–Issues và cân bằng tải theo ngưỡng `Utilization %`.
- **Sản phẩm bàn giao:** Bảng công việc trên GitHub Projects và bộ tài liệu trong `02-github-projects/` (`01`–`04`).
- **Tiêu chí nghiệm thu:**
  - [ ] Ánh xạ đủ 34 gói WBS sang Issues `#2`–`#35`, hiển thị đầy đủ `Table`, `Board`, `Roadmap`.
  - [ ] Có quy chế đồng bộ trạng thái (`Todo` → `In Progress` → `In Review` → `Done`; chỉ Done sau khi có đầu ra và review) và cơ chế xử lý chậm tiến độ.

#### 1.4. Quản lý rủi ro và tổng hợp báo cáo dự án

- **Mục tiêu:** Nhận diện sớm các rủi ro kỹ thuật (NLP/Embedding, lệch đồng bộ CSDL–FAISS, SPOF nhân lực), rủi ro dữ liệu/tiến độ và tổng hợp kiểm soát dự án.
- **Nội dung công việc kỹ thuật:** Lập danh mục rủi ro trọng yếu kèm mức tác động và phương án dự phòng (`SQLite + NumPy`, `Google Colab/Kaggle Free Tier`, đào tạo chéo FastAPI/NLP); thiết lập quỹ dự phòng `15%` (`27 giờ`) và checklist kiểm tra chất lượng hồ sơ.
- **Công nghệ sử dụng:** `Markdown (.md)`, `GitHub Issues / Projects` — *đang dùng thực tế*.
- **Phương pháp / Thuật toán:** Phân tích `Skill Gap` (thang 1–5), nhận diện điểm nghẽn đơn điểm (`SPOF`), dự phòng rủi ro định lượng (`15% Base Demand`) và kiểm tra chéo theo `35 tiêu chí` checklist.
- **Sản phẩm bàn giao:** Hồ sơ rủi ro, phân tích `SPOF` và checklist kiểm soát tích hợp trong `04_raci_va_kiem_soat_pham_vi.md` và `03-uoc-luong-nguon-luc/`.
- **Tiêu chí nghiệm thu:**
  - [ ] Liệt kê đủ các rủi ro về mô hình Embedding tiếng Việt, chất lượng dữ liệu scan, phụ thuộc nhân sự kỹ thuật (`SPOF`) và phương án ứng phó.
  - [ ] Các tài liệu quản lý dự án được đối chiếu nhất quán trước mỗi mốc bàn giao.

### 3.4.2. Giai đoạn 2.0 – Nghiên cứu và Phân tích yêu cầu

Giai đoạn này tập trung làm rõ bài toán thực tế của sinh viên và cơ sở lý thuyết để lựa chọn giải pháp phù hợp với năng lực nhóm.

#### 2.1. Khảo sát nhu cầu quản lý và tìm kiếm tài liệu của sinh viên

- **Mục tiêu:** Thu thập bằng chứng định lượng về hành vi lưu trữ, khó khăn tìm kiếm và mức độ ưu tiên nhu cầu của sinh viên làm đầu vào cho đặc tả MVP.
- **Nội dung công việc kỹ thuật:** Thiết kế biểu mẫu khảo sát ẩn danh 6 nhóm câu hỏi (nơi lưu trữ, tần suất thất lạc, pain-points, phương thức tìm kiếm, tiêu chí gợi ý, câu hỏi mở); phát hành trực tuyến, tổng hợp thống kê tỷ lệ phần trăm và phân loại ưu tiên tính năng theo `MoSCoW`.
- **Công nghệ sử dụng:** `Jotform` (`https://form.jotform.com/263461334756057`), `Markdown (.md)` — *đang dùng thực tế*.
- **Phương pháp / Thuật toán:** Khảo sát định lượng bằng bảng hỏi trực tuyến (chọn một / chọn nhiều trên mẫu $N$ sinh viên) kết hợp sắp xếp độ ưu tiên `MoSCoW` (`Must-have`, `Should-have`, `Could-have`).
- **Sản phẩm bàn giao:** Tài liệu `docs/wbs_2.1_khao_sat_nhu_cau_quan_ly_va_tim_kiem_tai_lieu_cua_sinh_vien.md` hoàn chỉnh số liệu thực tế.
- **Tiêu chí nghiệm thu:**
  - [ ] Có dữ liệu thống kê đầy đủ cho 6 câu hỏi khảo sát (thay thế toàn bộ giá trị giữ chỗ `[x]`).
  - [ ] Rút ra danh sách yêu cầu ưu tiên làm căn cứ đầu vào trực tiếp cho `WBS 2.4`.

#### 2.2. Nghiên cứu kỹ thuật NLP, Embedding và Semantic Search

- **Mục tiêu:** Lựa chọn pipeline trích xuất văn bản, phân đoạn (chunking), mô hình Embedding hỗ trợ tiếng Việt/Anh–Việt và phương án lưu trữ–truy vấn vector khả thi ở chi phí `0 VNĐ`.
- **Nội dung công việc kỹ thuật:** Khảo sát các thư viện đọc file không OCR (`PyMuPDF`, `python-docx`, `python-pptx`); đánh giá các mô hình `Sentence-BERT` mã nguồn mở chạy trên CPU laptop `8–16 GB RAM`; xác định kích thước chunk thử nghiệm theo token (`80–100 token`, `overlap 10–20 token`) và kiểm tra giới hạn đầu vào của model (`128 token` trên `MiniLM`) trước khi chốt cấu hình cuối; so sánh `FAISS` với `pgvector`/`NumPy`; xác định kiến trúc kết hợp tìm kiếm từ khóa (`PostgreSQL Full-Text Search + unaccent`, không dùng `rank-bm25`) và tìm kiếm ngữ nghĩa (`FAISS`).
- **Công nghệ sử dụng:** `Python`, `Sentence-BERT` (`sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` làm mô hình chính; `bkai-foundation-models/vietnamese-bi-encoder` làm mô hình đối chiếu ở `5.3`), `FAISS`, `PyMuPDF`, `python-docx`, `python-pptx`, `PostgreSQL Full-Text Search + unaccent` — *đã chọn trong thiết kế / định hướng MVP, chưa có code triển khai*.
- **Phương pháp / Thuật toán:** Chuẩn hóa vector đơn vị L2 và tính `Cosine Similarity` (tích vô hướng `IndexFlatIP`), tổng hợp điểm tài liệu theo `max(chunk_score)`, công thức kết hợp thử nghiệm $\text{FinalScore} = 0.7 \cdot S_{\text{semantic}} + 0.3 \cdot S_{\text{keyword}}$, bộ chỉ số đánh giá `Recall@5`, `MRR`.
- **Sản phẩm bàn giao:** Tài liệu nghiên cứu `docs/wbs_2.2_nghien_cuu_nlp_embedding_va_semantic_search.md` đã đồng bộ thông số chunking theo token.
- **Tiêu chí nghiệm thu:**
  - [ ] So sánh định lượng ít nhất 2 mô hình Embedding tiếng Việt/đa ngôn ngữ về số chiều vector, dung lượng và khả năng chạy CPU.
  - [ ] Chốt được pipeline tiền xử lý, thông số chunking thử nghiệm (`80–100 token`, `overlap 10–20 token`) và phương án `FAISS` + `PostgreSQL FTS`.

#### 2.3. Nghiên cứu phương pháp gợi ý tài liệu học tập thông minh

- **Mục tiêu:** Thiết kế cơ chế gợi ý tài liệu phù hợp ngữ cảnh học tập của sinh viên ngay từ giai đoạn dữ liệu tương tác còn ít (xử lý bài toán Cold-Start).
- **Nội dung công việc kỹ thuật:** So sánh Content-Based Filtering (CBF), Collaborative Filtering (CF) và Hybrid nhẹ; thiết kế 3 luồng gợi ý (`4.4.1` theo môn học, `4.4.2` theo chủ đề quan tâm, `4.4.3` theo lịch sử tìm kiếm); quy định ràng buộc lọc chỉ tài liệu `approved`, loại trừ tài liệu đang xem và chuẩn hóa trọng số khi thiếu tín hiệu lịch sử.
- **Công nghệ sử dụng:** `Python`, `Sentence-BERT` (tái sử dụng embedding từ `2.2`), `FAISS` / `NumPy` (tính Cosine), `PostgreSQL` (truy vấn metadata môn học, chủ đề, `search_history`) — *đã chọn trong thiết kế / định hướng MVP, chưa có code triển khai*.
- **Phương pháp / Thuật toán:** Content-Based + Weighted Hybrid ($\text{Score} = 0.35 \cdot S_{\text{course}} + 0.25 \cdot S_{\text{topic}} + 0.40 \cdot S_{\text{history}}$); hệ số `Jaccard Similarity` cho nhãn chủ đề; vector hồ sơ truy vấn có suy giảm theo thời gian trên `K = 5` truy vấn gần nhất trong `14` ngày ($\alpha \in (0.7, 0.85)$); đánh giá bằng `Precision@5`, `Hit Rate@5`.
- **Sản phẩm bàn giao:** Tài liệu nghiên cứu `docs/wbs_2.3_nghien_cuu_phuong_phap_goi_y.md`.
- **Tiêu chí nghiệm thu:**
  - [ ] Đặc tả rõ đầu vào, công thức tính điểm và cơ chế xử lý Cold-Start cho cả 3 luồng gợi ý.
  - [ ] Tái sử dụng được vector Embedding của `WBS 2.2` và tuân thủ ràng buộc lọc tài liệu đã kiểm duyệt.

#### 2.4. Phân tích, đặc tả yêu cầu chức năng và phi chức năng (MVP)

- **Mục tiêu:** Chuyển hóa kết quả khảo sát (`2.1`) và định hướng kỹ thuật (`2.2`, `2.3`) thành bản đặc tả yêu cầu hệ thống (SRS) hoàn chỉnh cho 5 nhóm chức năng MVP.
- **Nội dung công việc kỹ thuật:** Đặc tả Use Case / User Story, luồng chính – luồng ngoại lệ cho 15 gói chức năng (`4.1.1`–`4.5.3`); xây dựng ma trận phân quyền RBAC giữa `Sinh viên` và `Quản trị viên`; chuẩn hóa yêu cầu phi chức năng định lượng (thời gian tìm kiếm `< 500 ms`, gợi ý `< 100 ms`, mã hóa mật khẩu `bcrypt`, token `PyJWT`, giới hạn định dạng/dung lượng upload).
- **Công nghệ sử dụng:** `Markdown (.md)` (*đang dùng thực tế*); tham chiếu ràng buộc kỹ thuật của `ReactJS`, `FastAPI`, `PostgreSQL`, `PyJWT`, `bcrypt` (*định hướng MVP*).
- **Phương pháp / Thuật toán:** Phân tích yêu cầu theo mô hình Use Case, lập ma trận phân quyền `RBAC`, xác định tiêu chí phi chức năng (`NFR`) đo kiểm được.
- **Sản phẩm bàn giao:** Tài liệu đặc tả SRS `docs/wbs_2.4_phan_tich_dac_ta_yeu_cau_chuc_nang_va_phi_chuc_nang_MPV.md`.
- **Tiêu chí nghiệm thu:**
  - [ ] Bao phủ 100% 5 nhóm chức năng cốt lõi (`4.1`–`4.5`), rõ quy tắc nghiệp vụ và điều kiện lỗi.
  - [ ] Không chứa tính năng `Out-of-Scope` và có ngưỡng đo cho các yêu cầu phi chức năng.

### 3.4.3. Giai đoạn 3.0 – Thiết kế hệ thống và Dữ liệu

Giai đoạn này chuyển hóa các yêu cầu đã phân tích thành bản thiết kế kỹ thuật trước khi lập trình.

#### 3.1. Thiết kế kiến trúc tổng thể hệ thống

- **Mục tiêu:** Xác định kiến trúc tổng thể Client–Server 3 tầng, phân tách module rõ ràng cho nhóm 4 thành viên cùng triển khai ở mức MVP (`0 VNĐ`).
- **Nội dung công việc kỹ thuật:** Xây dựng sơ đồ kiến trúc 3 tầng: Tầng giao diện (`ReactJS + Vite`), Tầng xử lý (`FastAPI` Modular Monolith gồm `api/`, `services/`, `nlp/`, `models/`), Tầng dữ liệu (`PostgreSQL`, thư mục `storage/` và chỉ mục `FAISS`); thiết kế sequence diagram / flowchart cho 3 luồng chính (tải lên & duyệt tạo vector, tìm kiếm ngữ nghĩa, gợi ý) và cấu trúc thư mục `source/`.
- **Công nghệ sử dụng:** `Draw.io`, `Mermaid` (*đang dùng thực tế*); kiến trúc chọn `ReactJS + Vite` (port `3000`), `Python + FastAPI` (port `8000`), `PostgreSQL` (port `5432`), `FAISS IndexFlatIP`, `Sentence-BERT`, `PyJWT`, `bcrypt` (*đã chọn trong thiết kế / định hướng MVP, chưa có code*).
- **Phương pháp / Thuật toán:** Kiến trúc phân tầng (3-tier Client–Server) kết hợp Modular Monolith để tránh chi phí vận hành microservice ở quy mô MVP.
- **Sản phẩm bàn giao:** Tài liệu `docs/wbs_3.1_thiet_ke_kien_truc_tong_the_he_thong.md` kèm sơ đồ kiến trúc và luồng xử lý.
- **Tiêu chí nghiệm thu:**
  - [ ] Thể hiện đầy đủ 6 module nghiệp vụ (`4.1`–`4.5` + `NLP`) và giao tiếp giữa Frontend, Backend, PostgreSQL, FAISS, File Storage.
  - [ ] Khớp với đặc tả `WBS 2.4` và chạy được trên máy cá nhân 8–16 GB RAM.

#### 3.2. Thiết kế cơ sở dữ liệu và cấu trúc lưu trữ ngữ nghĩa

- **Mục tiêu:** Thiết kế lược đồ cơ sở dữ liệu quan hệ `PostgreSQL` và cơ chế ánh xạ đồng bộ với chỉ mục vector `FAISS` cho toàn bộ dữ liệu nghiệp vụ.
- **Nội dung công việc kỹ thuật:** Xây dựng sơ đồ `ERD` và định nghĩa bảng (`users`, `courses`, `topics`, `user_interests`, `documents`, `document_topics`, `document_chunks`, `search_history`); thiết kế chỉ mục `GIN`/`tsvector` kết hợp extension `unaccent` phục vụ tìm kiếm từ khóa tiếng Việt; thiết kế trường ánh xạ `faiss_id` (hoặc `IndexIDMap2`) giữa bảng `document_chunks` và tệp chỉ mục `FAISS` trên đĩa để hỗ trợ xóa/cập nhật khi gỡ tài liệu.
- **Công nghệ sử dụng:** `Draw.io` / `Mermaid` (*công cụ thiết kế*); `PostgreSQL` (mở rộng `unaccent`), `SQLAlchemy 2.x` models, `FAISS` (`IndexFlatIP` / `IndexIDMap2`) — *đã chọn `PostgreSQL + FAISS` trong thiết kế; `SQLAlchemy 2.x` & `unaccent` là định hướng đề xuất MVP, chưa có code*.
- **Phương pháp / Thuật toán:** Chuẩn hóa CSDL quan hệ (`3NF`), đánh chỉ mục `B-Tree` cho khóa ngoại/trạng thái `status`, `GIN` cho Full-Text Search tiếng Việt, đồng bộ ID 1-1 giữa chunk DB và vector FAISS.
- **Sản phẩm bàn giao:** Tài liệu `docs/wbs_3.2_thiet_ke_csdl_va_cau_truc_luu_tru_ngu_nghia.md` (ERD, đặc tả bảng, script DDL khởi tạo tham khảo).
- **Tiêu chí nghiệm thu:**
  - [ ] Đủ bảng và khóa ngoại phục vụ cả 5 module chức năng, đặc biệt lưu trữ trạng thái duyệt (`pending`/`approved`/`rejected`) và lịch sử tìm kiếm.
  - [ ] Giải quyết rõ cơ chế ánh xạ và xóa/tạo lại vector giữa `PostgreSQL` và `FAISS`.

#### 3.3. Thiết kế giao diện người dùng (UI/UX Wireframe)

- **Mục tiêu:** Xây dựng bộ khung giao diện trực quan, tối giản, nhất quán luồng thao tác cho cả Sinh viên và Quản trị viên trước khi lập trình ReactJS.
- **Nội dung công việc kỹ thuật:** Thiết kế wireframe cho các màn hình cốt lõi: Đăng ký/Đăng nhập, Trang chủ & Kho tài liệu, Tìm kiếm ngữ nghĩa (hiển thị `%` độ tương đồng và đoạn trích khớp), Chi tiết tài liệu (khung xem trước `iframe`) & Modal Tải lên, Hồ sơ cá nhân (chọn môn học/chủ đề quan tâm, lịch sử tìm kiếm) và bổ sung màn hình Quản trị (tài khoản, kiểm duyệt, danh mục); thiết kế bố cục tương thích hệ lưới `Bootstrap`.
- **Công nghệ sử dụng:** `Figma` / `Excalidraw` (*đang dùng thực tế cho 5 wireframe Sinh viên*); định hướng triển khai bằng `ReactJS + Vite`, `Bootstrap`, `iframe` (*đề xuất MVP*).
- **Phương pháp / Thuật toán:** Thiết kế lấy tìm kiếm làm trung tâm (Search-first UX), nhất quán bộ lọc môn học/chủ đề trên mọi trang danh sách và mô tả User Flow end-to-end.
- **Sản phẩm bàn giao:** Tài liệu `docs/wbs_3.3_ui_ux_wireframe.md`, tệp ảnh trong `docs/images/wf_*.png` (bổ sung thêm wireframe trang Quản trị `4.5`).
- **Tiêu chí nghiệm thu:**
  - [ ] Đủ wireframe cho tất cả luồng thao tác của Sinh viên và Quản trị viên theo `WBS 2.4`.
  - [ ] Thể hiện rõ vị trí hiển thị điểm tương đồng ngữ nghĩa, đoạn trích khớp và danh sách gợi ý.

#### 3.4. Thiết kế API và luồng xử lý tìm kiếm, gợi ý

- **Mục tiêu:** Đặc tả hợp đồng giao tiếp RESTful API chuẩn hóa giữa Frontend (`ReactJS`) và Backend (`FastAPI`) cùng luồng xử lý nội bộ chi tiết.
- **Nội dung công việc kỹ thuật:** Liệt kê toàn bộ endpoints theo 6 nhóm (`auth`, `users`, `documents`, `search`, `recommendations`, `admin`), HTTP method, Header xác thực `Authorization: Bearer <JWT>`, schema Request/Response bằng `Pydantic v2`, định dạng `multipart/form-data` cho upload, mã lỗi HTTP (`400/401/403/404/422`) và cấu hình `CORS`; vẽ chi tiết luồng xử lý trích xuất text – chunking token – sinh vector khi duyệt tài liệu và luồng truy vấn kết hợp FTS + FAISS.
- **Công nghệ sử dụng:** `OpenAPI` / `Swagger` (tự sinh bởi `FastAPI`), `Pydantic v2`, `PyJWT`, `Markdown (.md)` / `Mermaid` — *định hướng/đề xuất MVP, chưa có code*.
- **Phương pháp / Thuật toán:** Thiết kế API theo chuẩn `RESTful`, xác thực stateless `JWT`, mô hình hóa DTO đầu vào/đầu ra bằng `Pydantic` schema.
- **Sản phẩm bàn giao:** Tài liệu đặc tả API `docs/wbs_3.4_thiet_ke_api_va_luong_xu_ly_tim_kiem_goi_y.md`.
- **Tiêu chí nghiệm thu:**
  - [ ] Đủ endpoint cho 15 gói chức năng `4.1.1`–`4.5.3` kèm ví dụ JSON payload và phân quyền truy cập từng endpoint.
  - [ ] Mô tả nhất quán luồng dữ liệu với `WBS 3.1` và `WBS 3.2`.

### 3.4.4. Giai đoạn 4.0 – Phát triển hệ thống (5 nhóm chức năng cốt lõi)

Đây là giai đoạn trọng tâm nhằm hiện thực hóa phiên bản MVP với 5 nhóm chức năng đã đề xuất. *(Lưu ý: Toàn bộ công nghệ triển khai mã nguồn ở Giai đoạn 4.0 là công nghệ đã chọn trong thiết kế hoặc định hướng đề xuất cho MVP; hiện chưa có mã nguồn triển khai trong repository).*

#### 4.1. Nhóm chức năng 1: Quản lý người dùng

##### 4.1.1. Đăng ký và đăng nhập
- **Mục tiêu:** Cung cấp chức năng tạo tài khoản, đăng nhập an toàn, cấp phát phiên làm việc và kiểm soát phân quyền cơ bản theo vai trò (`student`, `admin`).
- **Nội dung công việc kỹ thuật:** Xây dựng API `/api/auth/register` và `/api/auth/login` trên `FastAPI`; validate dữ liệu đầu vào bằng `Pydantic v2`; băm mật khẩu bằng `bcrypt` trước khi lưu `PostgreSQL` qua `SQLAlchemy 2.x`; sinh `JWT` bằng `PyJWT` chứa `user_id`, `role`, `exp`; xây dựng dependency kiểm tra token (`get_current_user`, `require_admin`); xây dựng trang Đăng ký/Đăng nhập trên `ReactJS + Vite` dùng `Bootstrap`, `fetch` và điều hướng bảo vệ route qua `react-router-dom`.
- **Công nghệ sử dụng:** `ReactJS + Vite`, `react-router-dom`, `fetch`, `Bootstrap`, `Python + FastAPI`, `SQLAlchemy 2.x`, `Pydantic v2`, `PostgreSQL`, `psycopg2-binary`, `PyJWT`, `bcrypt` — *đề xuất/định hướng MVP, chưa triển khai code*.
- **Phương pháp / Thuật toán:** Xác thực stateless bằng `JWT` (HS256) và băm mật khẩu một chiều có salt bằng `bcrypt` (work factor mặc định).
- **Sản phẩm bàn giao:** Module auth Backend (`api/auth.py`, `services/auth_service.py`) và trang Login/Register Frontend.
- **Tiêu chí nghiệm thu:**
  - [ ] Đăng ký không lưu mật khẩu dạng plain-text trong `PostgreSQL`; đăng nhập trả về JWT hợp lệ.
  - [ ] Tài khoản `student` bị chặn (`HTTP 403`) khi gọi endpoint quản trị; route Frontend tự chuyển hướng khi chưa đăng nhập.

##### 4.1.2. Quản lý thông tin cá nhân
- **Mục tiêu:** Cho phép sinh viên xem và cập nhật thông tin hồ sơ học tập (họ tên, lớp, ngành học, môn học theo dõi, chủ đề quan tâm) phục vụ cá nhân hóa gợi ý.
- **Nội dung công việc kỹ thuật:** Xây dựng API `GET /api/users/me` và `PUT /api/users/me` dùng `Pydantic v2` cập nhật bảng `users` và bảng quan hệ `user_interests` trong `PostgreSQL` qua `SQLAlchemy 2.x`; xây dựng giao diện Hồ sơ cá nhân bằng `ReactJS + Bootstrap`, gọi API bằng `fetch` và hiển thị danh sách môn học/chủ đề để người dùng tích chọn.
- **Công nghệ sử dụng:** `ReactJS + Vite`, `Bootstrap`, `fetch`, `react-router-dom`, `Python + FastAPI`, `SQLAlchemy 2.x`, `Pydantic v2`, `PostgreSQL`, `psycopg2-binary`, `PyJWT` — *đề xuất/định hướng MVP, chưa triển khai code*.
- **Phương pháp / Thuật toán:** Cập nhật giao dịch (transactional update) trên ORM để đồng bộ danh sách môn học/chủ đề quan tâm làm đầu vào cho `WBS 4.4.1` và `4.4.2`.
- **Sản phẩm bàn giao:** API hồ sơ cá nhân và trang Profile trên Frontend.
- **Tiêu chí nghiệm thu:**
  - [ ] Sinh viên xem và cập nhật đúng họ tên, lớp, ngành và danh sách môn/chủ đề quan tâm; dữ liệu giữ nguyên sau khi tải lại trang.
  - [ ] Thay đổi chủ đề/môn học quan tâm phản ánh vào kết quả gợi ý ở `WBS 4.4`.

##### 4.1.3. Quản lý tài khoản sinh viên
- **Mục tiêu:** Quản lý trạng thái hoạt động của tài khoản sinh viên và cung cấp chức năng đổi mật khẩu an toàn, lưu vết thông tin tài khoản.
- **Nội dung công việc kỹ thuật:** Xây dựng API `PUT /api/users/me/password` xác thực mật khẩu cũ bằng `bcrypt.checkpw` và cập nhật hash mới bằng `bcrypt`; kiểm tra trạng thái tài khoản (`active` / `locked`) tại tầng xác thực đăng nhập và dependency JWT; xây dựng form đổi mật khẩu và hiển thị trạng thái tài khoản trên `ReactJS + Bootstrap`.
- **Công nghệ sử dụng:** `ReactJS + Vite`, `Bootstrap`, `fetch`, `Python + FastAPI`, `SQLAlchemy 2.x`, `Pydantic v2`, `PostgreSQL`, `psycopg2-binary`, `PyJWT`, `bcrypt` — *đề xuất/định hướng MVP, chưa triển khai code*.
- **Phương pháp / Thuật toán:** Kiểm tra đối chiếu hash `bcrypt` trước khi ghi đè mật khẩu mới và kiểm tra cờ trạng thái `is_active` ở mỗi phiên xác thực.
- **Sản phẩm bàn giao:** Chức năng đổi mật khẩu và kiểm soát trạng thái tài khoản sinh viên (Frontend + Backend).
- **Tiêu chí nghiệm thu:**
  - [ ] Nhập sai mật khẩu hiện tại trả về lỗi rõ ràng; đổi mật khẩu thành công đăng nhập được bằng mật khẩu mới.
  - [ ] Tài khoản ở trạng thái bị khóa không thể đăng nhập hoặc gọi API bảo vệ.

#### 4.2. Nhóm chức năng 2: Quản lý tài liệu

##### 4.2.1. Tải lên tài liệu
- **Mục tiêu:** Cho phép sinh viên tải lên tài liệu học tập đúng định dạng hỗ trợ, tự động trích xuất – làm sạch văn bản và chuẩn bị phân đoạn cho bước lập chỉ mục.
- **Nội dung công việc kỹ thuật:** Xây dựng API `POST /api/documents` nhận `multipart/form-data` (`python-multipart`); kiểm tra phần mở rộng, MIME type và giới hạn dung lượng tệp; lưu tệp gốc vào thư mục `backend/storage/`; trích xuất text bằng `PyMuPDF` (`PDF`), `python-docx` (`DOCX`), `python-pptx` (`PPTX`); phát hiện file scan nếu số ký tự trích xuất quá thấp so với số trang; chuẩn hóa Unicode UTF-8 NFC và thử nghiệm phân đoạn `80–100 token`, `overlap 10–20 token` (có kiểm tra giới hạn `128 token` của `paraphrase-multilingual-MiniLM-L12-v2`); lưu bản ghi trạng thái `pending` và các đoạn vào `PostgreSQL`; xây dựng modal Upload trên `ReactJS + Bootstrap` dùng `fetch` (`FormData`).
- **Công nghệ sử dụng:** `ReactJS + Vite`, `Bootstrap`, `fetch`, `Python + FastAPI`, `python-multipart`, `PyMuPDF`, `python-docx`, `python-pptx`, `SQLAlchemy 2.x`, `Pydantic v2`, `PostgreSQL`, `psycopg2-binary` — *định hướng/đề xuất MVP, chưa triển khai code*.
- **Phương pháp / Thuật toán:** Trích xuất văn bản phân lớp theo định dạng, chuẩn hóa Unicode (`NFC`), loại ký tự điều khiển, kiểm tra mật độ text phát hiện PDF scan, phân đoạn văn bản (`80–100 token`, `overlap 10–20 token`) bằng tokenizer của mô hình Embedding.
- **Sản phẩm bàn giao:** API Upload & pipeline trích xuất/phân đoạn (`nlp/extractor.py`, `nlp/chunker.py`) và giao diện Upload trên Frontend.
- **Tiêu chí nghiệm thu:**
  - [ ] Tải lên thành công tệp `PDF`, `DOCX`, `PPTX` có lớp text, lưu file vật lý và bản ghi DB ở trạng thái `pending`.
  - [ ] Từ chối hoặc cảnh báo đúng khi tệp sai định dạng, vượt dung lượng hoặc là PDF scan không có text.

##### 4.2.2. Phân loại theo môn học, chủ đề
- **Mục tiêu:** Gắn nhãn và phân loại tài liệu theo môn học, chủ đề và định dạng nhằm chuẩn hóa dữ liệu cho tìm kiếm lọc và gợi ý.
- **Nội dung công việc kỹ thuật:** Xây dựng API gắn/cập nhật khóa ngoại `course_id` và bảng trung gian `document_topics` trong `PostgreSQL` qua `SQLAlchemy 2.x`; cung cấp endpoint lấy danh sách tài liệu lọc đa tiêu chí (`course_id`, `topic_id`, `file_type`, chỉ hiển thị `status = approved` với người dùng thường); xây dựng bộ lọc dropdown/checkbox và thẻ nhãn (tag) trên giao diện `ReactJS + Bootstrap`.
- **Công nghệ sử dụng:** `ReactJS + Vite`, `Bootstrap`, `fetch`, `Python + FastAPI`, `SQLAlchemy 2.x`, `Pydantic v2`, `PostgreSQL`, `psycopg2-binary` — *định hướng/đề xuất MVP, chưa triển khai code*.
- **Phương pháp / Thuật toán:** Chuẩn hóa quan hệ nhiều–nhiều (`documents` – `topics`) và truy vấn lọc có điều kiện kết hợp chỉ mục `B-Tree` trên `course_id`, `status`.
- **Sản phẩm bàn giao:** API lọc/phân loại tài liệu và thành phần Sidebar/Filter Tags trên Frontend.
- **Tiêu chí nghiệm thu:**
  - [ ] Mỗi tài liệu gắn được 1 môn học và nhiều chủ đề hợp lệ từ danh mục quản trị; lọc kết hợp nhiều điều kiện trả về kết quả chính xác.
  - [ ] Sinh viên khác chỉ thấy tài liệu đã có trạng thái `approved`.

##### 4.2.3. Xem, tải xuống, cập nhật và xóa tài liệu
- **Mục tiêu:** Hỗ trợ sinh viên xem chi tiết, xem trước nội dung tệp trực tiếp trên trình duyệt, tải xuống và chỉnh sửa/xóa tài liệu thuộc quyền quản lý mà không làm sai lệch chỉ mục tìm kiếm.
- **Nội dung công việc kỹ thuật:** Xây dựng các API `GET /api/documents/{id}` (kèm ghi nhận lịch sử xem/tăng bộ đếm lượt tải), `GET /api/documents/{id}/file` (trả `FileResponse` để xem trực tuyến hoặc tải xuống), `PUT /api/documents/{id}`, `DELETE /api/documents/{id}` kiểm tra quyền sở hữu hoặc quyền `admin`; đồng bộ xóa bản ghi DB, tệp vật lý trong `storage/` và xóa/tái dựng vector tương ứng trong `FAISS`; xây dựng trang Chi tiết tài liệu trên `ReactJS + Bootstrap` dùng thẻ `<iframe>` để xem trước PDF.
- **Công nghệ sử dụng:** `ReactJS + Vite`, `react-router-dom`, `Bootstrap`, `fetch`, `iframe` (xem PDF), `Python + FastAPI`, `SQLAlchemy 2.x`, `PostgreSQL`, `psycopg2-binary`, `FAISS` — *định hướng/đề xuất MVP, chưa triển khai code*.
- **Phương pháp / Thuật toán:** Streaming tệp HTTP (`Content-Disposition: inline` cho `iframe` và `attachment` cho tải xuống); kiểm soát quyền sở hữu (`owner_id == current_user.id` hoặc `admin`) và đồng bộ xóa giao dịch DB – File – FAISS index.
- **Sản phẩm bàn giao:** Bộ endpoint CRUD tài liệu, cơ chế đồng bộ xóa FAISS và trang Chi tiết tài liệu tích hợp `iframe` preview.
- **Tiêu chí nghiệm thu:**
  - [ ] Xem trước được tệp PDF qua `iframe`, tải xuống nguyên vẹn tệp gốc và cập nhật đúng metadata.
  - [ ] Khi xóa tài liệu `approved`, tài liệu không còn xuất hiện trong kết quả tìm kiếm từ khóa hay vector `FAISS`.

#### 4.3. Nhóm chức năng 3: Tìm kiếm ngữ nghĩa

##### 4.3.1. Tìm kiếm bằng từ khóa
- **Mục tiêu:** Xây dựng chức năng tìm kiếm truyền thống dựa trên sự khớp từ khóa ở tiêu đề, mô tả, tên môn học và nội dung đã trích xuất, hỗ trợ tốt tiếng Việt có dấu và không dấu.
- **Nội dung công việc kỹ thuật:** Xây dựng API `GET /api/search/keyword` truy vấn trên `PostgreSQL` sử dụng **PostgreSQL Full-Text Search (`tsvector`, `plainto_tsquery` / `websearch_to_tsquery`) kết hợp extension `unaccent`** (không sử dụng `rank-bm25` trong phạm vi MVP); lọc `status = approved` cùng bộ lọc tùy chọn `course_id`, `topic_id`; tính điểm xếp hạng (`ts_rank` / chuẩn hóa về `[0, 1]`) và trích đoạn snippet khớp; tích hợp trên thanh tìm kiếm `ReactJS + Bootstrap` qua `fetch`.
- **Công nghệ sử dụng:** `ReactJS + Vite`, `Bootstrap`, `fetch`, `Python + FastAPI`, `SQLAlchemy 2.x`, `PostgreSQL` (`Full-Text Search` + `unaccent`), `psycopg2-binary` — *định hướng/đề xuất MVP (không dùng `rank-bm25`), chưa triển khai code*.
- **Phương pháp / Thuật toán:** Khớp từ vựng chuẩn hóa bỏ dấu qua `PostgreSQL Full-Text Search + unaccent`, xếp hạng bằng `ts_rank` và chuẩn hóa điểm về khoảng `[0, 1]` để có thể kết hợp với tìm kiếm ngữ nghĩa ở `4.3.3`.
- **Sản phẩm bàn giao:** Endpoint tìm kiếm từ khóa dùng PostgreSQL FTS + `unaccent` và giao diện hiển thị kết quả trên Frontend.
- **Tiêu chí nghiệm thu:**
  - [ ] Truy vấn tiếng Việt có dấu hoặc không dấu đều khớp đúng tiêu đề, mô tả và nội dung đoạn tài liệu đã duyệt.
  - [ ] Trả về mảng rỗng hợp lệ (không lỗi server) khi không có tài liệu khớp.

##### 4.3.2. Tìm kiếm bằng câu hỏi tự nhiên
- **Mục tiêu:** Cho phép sinh viên nhập câu hỏi hoặc mô tả nhu cầu học tập bằng ngôn ngữ tự nhiên tiếng Việt (hoặc xen thuật ngữ tiếng Anh) và chuyển đổi thành vector truy vấn phục vụ so khớp ngữ nghĩa, đồng thời lưu lịch sử tìm kiếm.
- **Nội dung công việc kỹ thuật:** Nạp mô hình `Sentence-BERT` (`sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`, 384 chiều) dưới dạng singleton khi khởi động `FastAPI` để tránh tải lại model mỗi request; xây dựng pipeline tiền xử lý câu hỏi (làm sạch, chuẩn hóa Unicode NFC, kiểm tra giới hạn token đầu vào); sinh vector truy vấn và chuẩn hóa L2; ghi lại câu hỏi, `user_id`, `created_at` vào bảng `search_history` trong `PostgreSQL`; xây dựng giao diện nhập câu hỏi tự nhiên và chuyển đổi chế độ tìm kiếm trên `ReactJS + Bootstrap`.
- **Công nghệ sử dụng:** `ReactJS + Vite`, `Bootstrap`, `fetch`, `Python + FastAPI`, `Sentence-BERT` (`sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2`), `SQLAlchemy 2.x`, `Pydantic v2`, `PostgreSQL`, `psycopg2-binary` — *`Sentence-BERT` & `MiniLM` đã chọn trong thiết kế; phần code API/UI là định hướng MVP, chưa triển khai*.
- **Phương pháp / Thuật toán:** Mã hóa câu hỏi tự nhiên thành vector 384 chiều bằng Bi-Encoder đa ngôn ngữ, chuẩn hóa vector đơn vị L2 ($\|\vec{q}\|_2 = 1$) và lưu nhật ký truy vấn phục vụ `WBS 4.4.3`.
- **Sản phẩm bàn giao:** Service sinh embedding truy vấn (`nlp/embedder.py`), API nhận câu hỏi tự nhiên và ghi `search_history`.
- **Tiêu chí nghiệm thu:**
  - [ ] Câu hỏi tiếng Việt tự nhiên (có hoặc không xen thuật ngữ tiếng Anh) sinh được vector 384 chiều chuẩn hóa L2 với độ trễ hợp lý.
  - [ ] Mỗi lượt truy vấn của người dùng đã đăng nhập được lưu chính xác vào `search_history`.

##### 4.3.3. Tìm tài liệu theo mức độ liên quan về ngữ nghĩa
- **Mục tiêu:** So khớp vector câu hỏi với chỉ mục vector đoạn văn bản tài liệu, xếp hạng tài liệu liên quan nhất về mặt ý nghĩa ngay cả khi không trùng nguyên văn từ khóa, và hỗ trợ kết hợp điểm từ khóa.
- **Nội dung công việc kỹ thuật:** Xây dựng và nạp chỉ mục `FAISS` (`IndexFlatIP`) trên bộ vector đã chuẩn hóa L2 của các đoạn thuộc tài liệu `approved`; thực hiện truy vấn Top-K đoạn gần nhất từ `FAISS`, ánh xạ ngược về `doc_id` trong `PostgreSQL`, lọc theo môn học/chủ đề (nếu chọn) và loại kết quả dưới ngưỡng tối thiểu (khởi tạo `0.25`); gộp điểm đoạn theo tài liệu bằng giá trị lớn nhất (`max`) và trích xuất đoạn nội dung khớp nhất để hiển thị; hỗ trợ tùy chọn kết hợp điểm từ `PostgreSQL Full-Text Search` (`0.7 * semantic + 0.3 * keyword`); hiển thị thẻ kết quả kèm phần trăm tương đồng và đoạn trích trên `ReactJS + Bootstrap`.
- **Công nghệ sử dụng:** `ReactJS + Vite`, `Bootstrap`, `fetch`, `Python + FastAPI`, `FAISS` (`IndexFlatIP`), `Sentence-BERT`, `PostgreSQL` (`Full-Text Search + unaccent` khi bật hybrid), `SQLAlchemy 2.x`, `psycopg2-binary` — *`FAISS + Cosine Similarity` đã chọn trong thiết kế; tích hợp kết hợp với FTS là định hướng MVP, chưa triển khai code*.
- **Phương pháp / Thuật toán:** Tìm kiếm láng giềng gần nhất bằng tích vô hướng trên vector chuẩn hóa (`Cosine Similarity`), tổng hợp điểm cấp tài liệu bằng $\max_{c \in d} \text{CosineSim}(\vec{q}, \vec{c})$, tùy chọn kết hợp tuyến tính $0.7 \cdot S_{\text{semantic}} + 0.3 \cdot S_{\text{keyword}}$.
- **Sản phẩm bàn giao:** API `POST /api/search/semantic` (và chế độ hybrid) + thẻ kết quả hiển thị điểm tương đồng & đoạn trích dẫn trên Frontend.
- **Tiêu chí nghiệm thu:**
  - [ ] Câu truy vấn đồng nghĩa/diễn đạt khác từ khóa vẫn trả về đúng tài liệu liên quan trong Top 5.
  - [ ] Trả về kèm `similarity_score` và đoạn văn bản khớp nhất; thời gian phản hồi mục tiêu `< 500 ms` trên tập mẫu MVP.

#### 4.4. Nhóm chức năng 4: Gợi ý tài liệu thông minh

##### 4.4.1. Gợi ý theo môn học
- **Mục tiêu:** Đề xuất các tài liệu hợp lệ thuộc cùng môn học mà sinh viên đang theo dõi trong hồ sơ hoặc đang mở xem.
- **Nội dung công việc kỹ thuật:** Xây dựng logic truy vấn các tài liệu `status = approved` trong `PostgreSQL` có `course_id` trùng môn học đang xem hoặc danh sách môn học theo dõi (`user_interests`), loại trừ `doc_id` đang mở; nếu đang ở trang chi tiết tài liệu, xếp hạng các tài liệu cùng môn theo độ tương đồng Cosine giữa vector trung bình tài liệu đang xem với ứng viên (hoặc theo độ mới/lượt tải); xử lý Cold-Start bằng tài liệu phổ biến khi người dùng chưa chọn môn học; hiển thị khối *"Tài liệu liên quan / Gợi ý theo môn học"* trên `ReactJS + Bootstrap`.
- **Công nghệ sử dụng:** `ReactJS + Vite`, `Bootstrap`, `fetch`, `Python + FastAPI`, `SQLAlchemy 2.x`, `PostgreSQL`, `psycopg2-binary`, `FAISS` / `NumPy` — *thuật toán đã thiết kế ở `wbs_2.3`; code triển khai là định hướng MVP*.
- **Phương pháp / Thuật toán:** Content-Based Filtering theo thuộc tính `course_id` kết hợp `Cosine Similarity` giữa các tài liệu cùng môn và fallback theo độ phổ biến (lượt tải/ngày duyệt) khi Cold-Start.
- **Sản phẩm bàn giao:** Service gợi ý theo môn học (`services/recommend_service.py`) và UI component gợi ý trên Trang chủ / Chi tiết tài liệu.
- **Tiêu chí nghiệm thu:**
  - [ ] Chỉ gợi ý tài liệu `approved`, cùng `course_id`, không trùng chính tài liệu đang mở.
  - [ ] Sinh viên mới chưa chọn môn học vẫn nhận được danh sách gợi ý mặc định hợp lệ (không trả rỗng).

##### 4.4.2. Gợi ý theo chủ đề quan tâm
- **Mục tiêu:** Đề xuất tài liệu phù hợp với các chủ đề học tập mà sinh viên đã chọn trong hồ sơ cá nhân hoặc tương tác gần đây.
- **Nội dung công việc kỹ thuật:** Truy xuất tập `topic_ids` trong hồ sơ sinh viên từ `PostgreSQL`, tính điểm trùng khớp nhãn chủ đề với từng tài liệu `approved`; kết hợp so khớp ngữ nghĩa giữa vector tên/mô tả chủ đề quan tâm với vector tài liệu để gợi ý thêm các tài liệu gần gũi về nội dung; tích hợp vào API `GET /api/recommendations` và hiển thị nhãn lý do gợi ý trên giao diện `ReactJS + Bootstrap`.
- **Công nghệ sử dụng:** `ReactJS + Vite`, `Bootstrap`, `fetch`, `Python + FastAPI`, `SQLAlchemy 2.x`, `PostgreSQL`, `psycopg2-binary`, `Sentence-BERT`, `FAISS` / `NumPy` — *thuật toán đã thiết kế ở `wbs_2.3`; code triển khai là định hướng MVP*.
- **Phương pháp / Thuật toán:** Tính độ trùng nhãn theo hệ số `Jaccard Similarity` ($S_{\text{topic\_tag}} = |U_{\text{topics}} \cap D_{\text{topics}}| / |U_{\text{topics}} \cup D_{\text{topics}}|$) kết hợp điểm Cosine ngữ nghĩa theo chủ đề.
- **Sản phẩm bàn giao:** Thành phần tính điểm gợi ý theo chủ đề và hiển thị trên Dashboard sinh viên.
- **Tiêu chí nghiệm thu:**
  - [ ] Khi sinh viên thay đổi chủ đề quan tâm ở `4.1.2`, danh sách gợi ý thay đổi tương ứng theo chủ đề mới.
  - [ ] Không hiển thị tài liệu `pending` hoặc `rejected`.

##### 4.4.3. Gợi ý dựa trên lịch sử tìm kiếm
- **Mục tiêu:** Phân tích chuỗi truy vấn tìm kiếm gần đây của sinh viên để chủ động đề xuất các tài liệu có nội dung liên quan, đồng thời tổng hợp điểm gợi ý Hybrid.
- **Nội dung công việc kỹ thuật:** Truy vấn `K = 5` câu truy vấn gần nhất trong `14` ngày từ bảng `search_history` trong `PostgreSQL`; tổng hợp thành một vector hồ sơ truy vấn có trọng số suy giảm theo thời gian; truy vấn `FAISS` lấy Top-N tài liệu `approved` tương đồng nhất với vector lịch sử; hợp nhất cả 3 thành phần (`4.4.1`, `4.4.2`, `4.4.3`) theo trọng số `0.35 / 0.25 / 0.40` (tự chuẩn hóa lại nếu chưa có lịch sử tìm kiếm), khử trùng lặp và trả về cho `ReactJS + Bootstrap`.
- **Công nghệ sử dụng:** `ReactJS + Vite`, `Bootstrap`, `fetch`, `Python + FastAPI`, `SQLAlchemy 2.x`, `PostgreSQL`, `psycopg2-binary`, `Sentence-BERT`, `FAISS` (`IndexFlatIP`) / `NumPy` — *thuật toán đã thiết kế ở `wbs_2.3`; code triển khai là định hướng MVP*.
- **Phương pháp / Thuật toán:** Tổng hợp vector suy giảm theo thời gian ($\vec{v}_{\text{history}} = \text{normalize}(\sum_{i=1}^{K} \alpha^{i-1} \vec{v}_{q_i})$, $\alpha \in (0.7, 0.85)$), so khớp Cosine trong `FAISS` và xếp hạng tổng hợp có trọng số $\text{Score} = 0.35 \cdot S_{\text{course}} + 0.25 \cdot S_{\text{topic}} + 0.40 \cdot S_{\text{history}}$.
- **Sản phẩm bàn giao:** API gợi ý tổng hợp `GET /api/recommendations` và mục *"Gợi ý cho bạn"* trên Frontend.
- **Tiêu chí nghiệm thu:**
  - [ ] Sau khi sinh viên thực hiện tìm kiếm mới ở `4.3.2`, danh sách gợi ý ưu tiên đề xuất tài liệu liên quan ngữ nghĩa với truy vấn gần nhất.
  - [ ] Danh sách trả về không trùng lặp tài liệu, thời gian phản hồi mục tiêu `< 100 ms` trên tập mẫu MVP.

#### 4.5. Nhóm chức năng 5: Quản trị hệ thống

##### 4.5.1. Quản lý tài khoản
- **Mục tiêu:** Cung cấp cho Quản trị viên công cụ xem danh sách tài khoản, kích hoạt/khóa tài khoản và phân quyền (`student` / `admin`) an toàn.
- **Nội dung công việc kỹ thuật:** Xây dựng các API `/api/admin/users` (`GET` danh sách, phân trang/tìm kiếm; `PATCH` cập nhật `is_active` hoặc `role`) bảo vệ bằng dependency `require_admin` (`PyJWT`); ngăn quản trị viên tự khóa tài khoản của chính mình; xây dựng bảng quản lý người dùng trên giao diện quản trị `ReactJS + Vite` với `Bootstrap`.
- **Công nghệ sử dụng:** `ReactJS + Vite`, `react-router-dom`, `Bootstrap`, `fetch`, `Python + FastAPI`, `SQLAlchemy 2.x`, `Pydantic v2`, `PostgreSQL`, `psycopg2-binary`, `PyJWT` — *định hướng/đề xuất MVP, chưa triển khai code*.
- **Phương pháp / Thuật toán:** Kiểm soát truy cập dựa trên vai trò (`RBAC`) tại middleware/dependency Backend và cập nhật nguyên tử trạng thái tài khoản trên `PostgreSQL`.
- **Sản phẩm bàn giao:** API quản trị tài khoản (`api/admin.py`) và màn hình Admin Users trên Frontend.
- **Tiêu chí nghiệm thu:**
  - [ ] Chỉ tài khoản `admin` truy cập được; thao tác khóa/mở hoặc đổi vai trò có hiệu lực ngay ở phiên đăng nhập/gọi API tiếp theo.
  - [ ] Không cho phép tự khóa hoặc tự hạ quyền tài khoản admin đang thao tác.

##### 4.5.2. Kiểm duyệt tài liệu
- **Mục tiêu:** Cho phép Quản trị viên xem xét, phê duyệt hoặc từ chối tài liệu do sinh viên tải lên, và chỉ đưa vector của tài liệu đã duyệt vào chỉ mục tìm kiếm ngữ nghĩa.
- **Nội dung công việc kỹ thuật:** Xây dựng API `/api/admin/documents/pending` và `PATCH /api/admin/documents/{id}/review` (chuyển `status` sang `approved` hoặc `rejected` kèm lý do từ chối); khi chuyển sang `approved`, gọi module `Sentence-BERT` tạo embedding cho toàn bộ các đoạn `80–100 token` của tài liệu đó và nạp vào chỉ mục `FAISS` (`IndexFlatIP`), lưu `faiss_id` vào bảng `document_chunks` trong `PostgreSQL`; nếu từ chối/gỡ duyệt tài liệu đã duyệt trước đó, xóa vector tương ứng khỏi `FAISS`; xây dựng hàng đợi kiểm duyệt và xem trước nhanh qua `iframe` trên `ReactJS + Bootstrap`.
- **Công nghệ sử dụng:** `ReactJS + Vite`, `Bootstrap`, `fetch`, `iframe`, `Python + FastAPI`, `SQLAlchemy 2.x`, `Pydantic v2`, `PostgreSQL`, `psycopg2-binary`, `Sentence-BERT`, `FAISS`, `PyJWT` — *luồng duyệt tạo vector `FAISS` đã thiết kế ở `wbs_3.1`; code triển khai là định hướng MVP*.
- **Phương pháp / Thuật toán:** Máy trạng thái kiểm duyệt (`pending -> approved / rejected`), lập chỉ mục vector lười/theo sự kiện duyệt (`on-approve indexing`) nhằm đảm bảo 100% vector trong `FAISS` là tài liệu hợp lệ.
- **Sản phẩm bàn giao:** API kiểm duyệt kích hoạt lập chỉ mục FAISS và giao diện hàng đợi kiểm duyệt cho Quản trị viên.
- **Tiêu chí nghiệm thu:**
  - [ ] Tài liệu `pending` hoặc `rejected` không xuất hiện khi tìm kiếm hay gợi ý; ngay sau khi bấm duyệt (`approved`), tài liệu tìm được bằng cả từ khóa và ngữ nghĩa.
  - [ ] Toàn bộ đoạn văn bản của tài liệu `approved` được lưu đồng bộ giữa bảng `document_chunks` (`PostgreSQL`) và chỉ mục `FAISS`.

##### 4.5.3. Quản lý danh mục tài liệu
- **Mục tiêu:** Cho phép Quản trị viên thêm, sửa, xóa và chuẩn hóa danh mục môn học (`courses`) và chủ đề (`topics`) sử dụng thống nhất trên toàn hệ thống.
- **Nội dung công việc kỹ thuật:** Xây dựng bộ API CRUD `/api/admin/courses` và `/api/admin/topics` trong `FastAPI` dùng `Pydantic v2` kiểm tra trùng tên/mã môn học; xử lý ràng buộc toàn vẹn khóa ngoại trong `PostgreSQL` (chặn xóa hoặc cảnh báo khi danh mục đang gắn với tài liệu/hồ sơ người dùng); xây dựng giao diện quản lý danh mục trên `ReactJS + Bootstrap`.
- **Công nghệ sử dụng:** `ReactJS + Vite`, `Bootstrap`, `fetch`, `Python + FastAPI`, `SQLAlchemy 2.x`, `Pydantic v2`, `PostgreSQL`, `psycopg2-binary`, `PyJWT` — *định hướng/đề xuất MVP, chưa triển khai code*.
- **Phương pháp / Thuật toán:** Kiểm tra ràng buộc toàn vẹn tham chiếu (`Foreign Key Constraint`) và chuẩn hóa tên danh mục duy nhất trước khi ghi CSDL.
- **Sản phẩm bàn giao:** API CRUD danh mục môn học/chủ đề và giao diện Admin Categories trên Frontend.
- **Tiêu chí nghiệm thu:**
  - [ ] Thêm/sửa danh mục cập nhật đồng bộ ngay lập tức tại trang Upload (`4.2.1`), Bộ lọc (`4.2.2`) và Hồ sơ (`4.1.2`).
  - [ ] Không gây lỗi server (`500`) khi xóa danh mục đang có tài liệu liên kết.

### 3.4.5. Giai đoạn 5.0 – Dữ liệu thử nghiệm, Kiểm thử và Đánh giá

Giai đoạn này đảm bảo hệ thống hoạt động ổn định và các chức năng thông minh mang lại kết quả thực tế đạt yêu cầu.

#### 5.1. Thu thập, chuẩn hóa và phân loại bộ tài liệu mẫu
- **Mục tiêu:** Tạo lập tập dữ liệu học tập sạch, hợp lệ về bản quyền/chia sẻ và đồng nhất nhãn phân loại để phục vụ kiểm thử toàn hệ thống.
- **Nội dung công việc kỹ thuật:** Thu thập `40–60` tệp học liệu (`PDF`, `DOCX`, `PPTX`, tổng `< 1 GB`) thuộc 4–5 môn CNTT/HTTT (CSDL, Nhập môn AI, PTTKHT, QLDACNTT...); viết script `Python` kiểm tra khả năng trích xuất văn bản bằng `PyMuPDF`/`python-docx`/`python-pptx` nhằm loại bỏ tệp scan không có lớp text; chuẩn hóa bảng metadata (tiêu đề, mô tả, môn học, chủ đề) và xây dựng tập `15–20` câu truy vấn tự nhiên có gắn nhãn đáp án kỳ vọng (ground-truth) phục vụ `WBS 5.3`.
- **Công nghệ sử dụng:** `Python`, `PyMuPDF`, `python-docx`, `python-pptx`, `CSV/JSON` (hoặc script seed `PostgreSQL`) — *định hướng/đề xuất MVP*.
- **Phương pháp / Thuật toán:** Làm sạch dữ liệu theo quy tắc (loại trùng lặp, kiểm tra mật độ text/trang, chuẩn hóa nhãn từ danh mục `4.5.3`) và gắn nhãn ground-truth thủ công cho tập câu hỏi đánh giá.
- **Sản phẩm bàn giao:** Thư mục bộ tài liệu mẫu (hoặc liên kết lưu trữ theo quy định dung lượng repo), bảng metadata chuẩn hóa và tập `15–20` câu hỏi ground-truth.
- **Tiêu chí nghiệm thu:**
  - [ ] Đủ `40–60` tệp mở đọc bình thường, 100% trích xuất được văn bản tiếng Việt sạch, tổng dung lượng `< 1 GB`.
  - [ ] 100% tài liệu mẫu được gắn đúng môn học/chủ đề và có bộ câu hỏi ground-truth đi kèm.

#### 5.2. Kiểm thử chức năng cho 5 nhóm chức năng hệ thống
- **Mục tiêu:** Xác minh toàn bộ API Backend và luồng giao diện Frontend hoạt động đúng theo đặc tả `WBS 2.4` cho cả 2 vai trò (`Sinh viên`, `Quản trị viên`).
- **Nội dung công việc kỹ thuật:** Xây dựng bộ Test Case (`30–40` kịch bản gồm luồng chính, biên, phân quyền và xử lý lỗi); viết unit/integration test API bằng `pytest` (kèm `FastAPI TestClient`) và xuất bộ collection kiểm thử API trên `Postman`; thực hiện kiểm thử giao diện end-to-end trên trình duyệt cho 5 nhóm chức năng.
- **Công nghệ sử dụng:** `pytest`, `FastAPI TestClient`, `Postman`, `Swagger UI (/docs)` — *định hướng/đề xuất MVP*.
- **Phương pháp / Thuật toán:** Kiểm thử hộp đen theo phân vùng tương đương/giá trị biên (E2E trên UI + API contract testing với `Postman` và `pytest`).
- **Sản phẩm bàn giao:** Tài liệu bộ Test Case (`30–40` cases), tập script `pytest`, collection `Postman` và bảng ghi nhận kết quả Pass/Fail.
- **Tiêu chí nghiệm thu:**
  - [ ] Bao phủ đủ cả 5 nhóm chức năng và kiểm tra phân quyền (`401`/`403`) cho toàn bộ API bảo vệ.
  - [ ] Ghi nhận đầy đủ kết quả chạy `pytest`/`Postman` và danh sách lỗi phát hiện.

#### 5.3. Đánh giá hiệu quả tìm kiếm ngữ nghĩa và gợi ý tài liệu
- **Mục tiêu:** Đo lường định lượng chất lượng và tốc độ của tìm kiếm ngữ nghĩa so với tìm kiếm từ khóa, kiểm chứng thông số chunking và chất lượng gợi ý.
- **Nội dung công việc kỹ thuật:** Viết script đánh giá bằng `Python` chạy bộ `15–20` câu truy vấn tự nhiên trên tập `40–60` tài liệu để so sánh 3 cấu hình: `PostgreSQL Full-Text Search + unaccent`, `FAISS + MiniLM` (chunking `80–100 token`, `overlap 10–20 token`), và phương án kết hợp Hybrid (`0.7 / 0.3`); thực nghiệm đối chiếu thêm với mô hình `vietnamese-bi-encoder` (`768` chiều, `pyvi`/`underthesea`) nếu cần cải thiện tiếng Việt; đo thời gian phản hồi trung bình của tìm kiếm (`< 500 ms`) và gợi ý (`< 100 ms`), đồng thời đánh giá chất lượng gợi ý trên 3 kịch bản đại diện.
- **Công nghệ sử dụng:** `Python`, `pytest` / script đánh giá (`time.perf_counter()`), `Sentence-BERT` (`paraphrase-multilingual-MiniLM-L12-v2` và đối chiếu `vietnamese-bi-encoder`), `FAISS`, `PostgreSQL Full-Text Search + unaccent` — *định hướng/đề xuất MVP*.
- **Phương pháp / Thuật toán:** Đánh giá truy hồi thông tin bằng các chỉ số `Recall@5`, `Hit Rate@5`, `MRR (Mean Reciprocal Rank)`, `Precision@5` và đo độ trễ phản hồi (latency).
- **Sản phẩm bàn giao:** Bảng số liệu so sánh đối chứng từ khóa vs. ngữ nghĩa vs. hybrid và báo cáo đánh giá kết quả gợi ý.
- **Tiêu chí nghiệm thu:**
  - [ ] Có số liệu định lượng `Recall@5`, `MRR` cho tìm kiếm và `Precision@5`, `Hit Rate@5` cho gợi ý trên tập mẫu thực tế.
  - [ ] Chốt được thông số chunking (`80–100 token` hoặc cấu hình tối ưu sau kiểm tra giới hạn model) và ngưỡng điểm tối thiểu trước khi đóng gói MVP.

#### 5.4. Khắc phục lỗi và lập báo cáo kiểm thử
- **Mục tiêu:** Xử lý dứt điểm các lỗi nghiêm trọng phát sinh trong quá trình kiểm thử tích hợp và tổng hợp báo cáo chất lượng trước khi bàn giao MVP.
- **Nội dung công việc kỹ thuật:** Phân loại lỗi theo mức độ (`Critical`, `Major`, `Minor`) trên `GitHub Issues`; phối hợp sửa lỗi mã nguồn Backend/Frontend, chạy lại hồi quy (`pytest` và `Postman` collection) để xác nhận lỗi đã khắc phục; tổng hợp báo cáo kiểm thử và đánh giá mức độ sẵn sàng phát hành (Release Readiness).
- **Công nghệ sử dụng:** `GitHub Issues`, `Git` (branch `nhom05-66httt2`), `pytest`, `Postman` — *`GitHub`/`Git` đang dùng thực tế; `pytest`/`Postman` là đề xuất MVP*.
- **Phương pháp / Thuật toán:** Quy trình quản lý vòng đời lỗi (`New -> In Progress -> Fixed -> Retest -> Closed`) kết hợp kiểm thử hồi quy (Regression Testing).
- **Sản phẩm bàn giao:** Nhật ký xử lý lỗi tham chiếu `GitHub Issues` và Báo cáo kiểm thử tổng hợp MVP.
- **Tiêu chí nghiệm thu:**
  - [ ] 100% lỗi mức `Critical` và `Major` được khắc phục và kiểm thử hồi quy Pass.
  - [ ] Có báo cáo kiểm thử hoàn chỉnh kèm bằng chứng chạy `pytest`/`Postman` và bảng đánh giá từ `5.3`.

### 3.4.6. Giai đoạn 6.0 – Triển khai MVP và Bàn giao

#### 6.1. Đóng gói và triển khai phiên bản MVP
- **Mục tiêu:** Đóng gói mã nguồn, cấu hình môi trường và dữ liệu khởi tạo để hệ thống MVP chạy ổn định, tái lập được trên máy trình diễn.
- **Nội dung công việc kỹ thuật:** Chuẩn hóa danh sách phụ thuộc Backend (`requirements.txt` gồm `fastapi`, `uvicorn`, `sqlalchemy`, `psycopg2-binary`, `pydantic`, `pyjwt`, `bcrypt`, `python-multipart`, `sentence-transformers`, `faiss-cpu`, `pymupdf`, `python-docx`, `python-pptx`, `pytest`) và Frontend (`package.json` với `react`, `vite`, `react-router-dom`, `bootstrap`); tạo tệp cấu hình mẫu `.env.example`, script khởi tạo schema `PostgreSQL` (kèm lệnh bật extension `unaccent`), script nạp dữ liệu mẫu và tái tạo chỉ mục `FAISS`; kiểm tra khởi chạy đồng thời ReactJS (cổng `3000`/`5173`), FastAPI (`8000`) và PostgreSQL (`5432`).
- **Công nghệ sử dụng:** `Python` (`venv`, `uvicorn`, `requirements.txt`), `Node.js` (`npm`, `Vite`), `PostgreSQL`, `FAISS`, `GitHub` — *định hướng/đề xuất MVP, chưa triển khai code*.
- **Phương pháp / Thuật toán:** Đóng gói cấu hình theo biến môi trường (`.env.example`), tách biệt dữ liệu mẫu và mã nguồn theo đúng `.gitignore` của kho lưu trữ (`không đẩy venv/, node_modules/, .env`).
- **Sản phẩm bàn giao:** Thư mục mã nguồn MVP hoàn chỉnh kèm `requirements.txt`, `package.json`, `.env.example`, script khởi tạo DB/FAISS index.
- **Tiêu chí nghiệm thu:**
  - [ ] Cài đặt và khởi chạy lại thành công từ đầu trên máy sạch (hoặc máy thành viên khác trong nhóm) theo đúng hướng dẫn.
  - [ ] Không chứa tệp rác (`node_modules/`, `venv/`, `.env`, tệp nặng trái quy định) trên nhánh `nhom05-66httt2`.

#### 6.2. Hoàn thiện tài liệu kỹ thuật và hướng dẫn sử dụng
- **Mục tiêu:** Cung cấp tài liệu hướng dẫn cài đặt, vận hành kỹ thuật và hướng dẫn sử dụng chi tiết cho hai vai trò Sinh viên và Quản trị viên.
- **Nội dung công việc kỹ thuật:** Viết tài liệu hướng dẫn cài đặt môi trường (`Python`, `PostgreSQL` + extension `unaccent`, `Node.js`, tải model Embedding), hướng dẫn khởi chạy Backend/Frontend và lệnh chạy `pytest`; xuất tham chiếu API từ `Swagger UI (/docs)` / `Postman`; biên soạn hướng dẫn sử dụng kèm ảnh chụp màn hình thực tế cho 5 nhóm chức năng.
- **Công nghệ sử dụng:** `Markdown (.md)`, `Swagger UI (/docs)`, `Postman` (export docs/collection), `GitHub` — *`Markdown`/`GitHub` đang dùng thực tế; `Swagger`/`Postman` là đề xuất MVP*.
- **Phương pháp / Thuật toán:** Biên soạn tài liệu kỹ thuật từng bước (Step-by-step Runbook) và tài liệu hướng dẫn người dùng theo luồng vai trò.
- **Sản phẩm bàn giao:** Tài liệu kỹ thuật (README triển khai mã nguồn) và Tài liệu hướng dẫn sử dụng hệ thống MVP.
- **Tiêu chí nghiệm thu:**
  - [ ] Thành viên không trực tiếp code phần đó có thể làm theo tài liệu để cài đặt, chạy hệ thống và sử dụng đủ 5 nhóm chức năng.
  - [ ] Đồng bộ 100% đường dẫn, cổng dịch vụ và tên biến môi trường với mã nguồn ở `6.1`.

#### 6.3. Chuẩn bị báo cáo tổng kết, slide và demo nghiệm thu
- **Mục tiêu:** Tổng hợp toàn bộ kết quả nghiên cứu, quản lý dự án và sản phẩm phần mềm MVP phục vụ nghiệm thu học phần.
- **Nội dung công việc kỹ thuật:** Tổng hợp số liệu quản lý dự án (WBS, RACI, GitHub Projects, PERT, cân bằng nguồn lực) và kết quả kỹ thuật (kiến trúc, tìm kiếm ngữ nghĩa vs. từ khóa, gợi ý, kiểm thử); xây dựng kịch bản demo end-to-end không gián đoạn (từ đăng nhập -> tải tài liệu -> admin duyệt kích hoạt FAISS -> tìm câu hỏi tự nhiên -> nhận gợi ý); rà soát toàn bộ checklist quy chuẩn kho lưu trữ và mở Pull Request khi được phép.
- **Công nghệ sử dụng:** `Markdown (.md)`, `GitHub Projects` (chụp ảnh thực tế), công cụ trình chiếu (PowerPoint/Canva/Google Slides), môi trường demo MVP (`ReactJS + Vite`, `FastAPI`, `PostgreSQL`, `FAISS`) — *tổng hợp từ công cụ đang dùng và môi trường demo MVP*.
- **Phương pháp / Thuật toán:** Trình diễn kịch bản theo hành trình người dùng (End-to-End Demo Script) kết hợp kiểm tra chéo theo Checklist nghiệm thu dự án (`04_raci` và `04_checklist`).
- **Sản phẩm bàn giao:** Báo cáo tổng kết đồ án, Slide thuyết trình, Kịch bản demo 5 nhóm chức năng và hồ sơ nghiệm thu trên nhánh `nhom05-66httt2`.
- **Tiêu chí nghiệm thu:**
  - [ ] Demo thông suốt 5 nhóm chức năng cốt lõi trực tiếp trên bản MVP chạy thực tế.
  - [ ] Đáp ứng 100% quy chuẩn nộp bài trong `README.md` (đúng thư mục `nhom05-66httt2/`, đúng nhánh, đủ commit hợp lệ của cả 4 thành viên).

## 3.5. Bảng tổng hợp phân công gói công việc (WBS Summary)

Bảng nhóm chức năng phản ánh đầu mối chuyên môn/Accountable; R thực hiện từng gói theo ma trận RACI và assignee. Không suy ra giờ PERT từ số nút cha.

| Mã WBS | Gói công việc | Sản phẩm đầu ra (Deliverable) | Phụ trách chính |
| :---: | :--- | :--- | :--- |
| **1.0** | Khởi tạo và Quản lý dự án | Hồ sơ khởi tạo, kế hoạch và báo cáo tổng hợp | Nguyễn Thanh Huyền |
| **2.0** | Nghiên cứu và Phân tích yêu cầu | Tài liệu phân tích yêu cầu và giải pháp NLP/gợi ý | Vũ Thu Thủy |
| **3.0** | Thiết kế hệ thống và Dữ liệu | Kiến trúc hệ thống, lược đồ CSDL, wireframe, thiết kế API | Trần Viết Hưng |
| **4.1** | Nhóm chức năng: Quản lý người dùng | Module đăng ký, đăng nhập, quản lý hồ sơ và tài khoản | Trần Viết Hưng |
| **4.2** | Nhóm chức năng: Quản lý tài liệu | Module tải lên, phân loại, xem, tải xuống, sửa, xóa tài liệu | Trần Viết Hưng |
| **4.3** | Nhóm chức năng: Tìm kiếm ngữ nghĩa | Module tìm kiếm từ khóa, câu hỏi tự nhiên và xếp hạng ngữ nghĩa | Trần Viết Hưng |
| **4.4** | Nhóm chức năng: Gợi ý tài liệu thông minh | Module gợi ý theo môn học, chủ đề quan tâm và lịch sử tìm kiếm | Trần Viết Hưng |
| **4.5** | Nhóm chức năng: Quản trị hệ thống | Module quản lý tài khoản, kiểm duyệt tài liệu và danh mục | Nguyễn Thanh Huyền |
| **5.0** | Dữ liệu thử nghiệm, Kiểm thử và Đánh giá | Bộ dữ liệu mẫu, test case và báo cáo kiểm thử đánh giá | Bùi Đình Quang Khải |
| **6.0** | Triển khai MVP và Bàn giao | Phiên bản MVP hoàn chỉnh, tài liệu hướng dẫn và slide demo | Nguyễn Thanh Huyền |

## 3.6. Kết luận

Cấu trúc phân rã công việc (WBS) đã chia nhỏ dự án thành 6 giai đoạn rõ ràng với trọng tâm là 5 nhóm chức năng cốt lõi gồm: Quản lý người dùng, Quản lý tài liệu, Tìm kiếm ngữ nghĩa, Gợi ý tài liệu thông minh và Quản trị hệ thống. Việc phân rã chi tiết đến từng gói công việc giúp Nhóm 05 – 66HTTT2 kiểm soát tốt phạm vi đề tài, tránh dàn trải và làm cơ sở trực tiếp để xây dựng ma trận trách nhiệm RACI cũng như lập kế hoạch tiến độ triển khai tiếp theo.
