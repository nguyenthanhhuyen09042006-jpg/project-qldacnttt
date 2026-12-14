# WBS 2.4 – Phân tích, đặc tả yêu cầu chức năng và phi chức năng (MVP)

## 1. Thông tin chung
- **Mã WBS:** `2.4` (Giai đoạn `2.0 – Nghiên cứu và Phân tích yêu cầu`)
- **GitHub Issue liên kết:** `#9` (`[WBS 2.4] Phân tích, đặc tả yêu cầu chức năng và phi chức năng (MVP)`)
- **Đề tài NCKH:** Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên.
- **Nhóm thực hiện:** Nhóm 05 – 66HTTT2 (`nhom05-66httt2`)
- **Phân công trách nhiệm:**
  - **Vũ Thu Thủy (`thuthuy2207` – BA):** `A/R` – Chịu trách nhiệm chính và trực tiếp phân tích, đặc tả yêu cầu.
  - **Nguyễn Thanh Huyền (PM):** `C` – Tham vấn, góp ý và kiểm tra sự phù hợp với phạm vi dự án.
  - **Trần Viết Hưng (`tviethung786-del` – Technical Developer):** `C` – Tư vấn tính khả thi về kỹ thuật (`WBS 2.2` / `#7`).
  - **Bùi Đình Quang Khải (`qkhai2512` – Data & Testing):** `C` – Tư vấn yêu cầu liên quan đến dữ liệu và kiểm thử (`WBS 2.3` / `#8`).
- **Tài liệu đầu vào & kế thừa:** Kết quả khảo sát nhu cầu sinh viên (`WBS 2.1`, `#6`, $N = 8$), nghiên cứu NLP/Embedding/Semantic Search (`WBS 2.2`, `#7`), nghiên cứu gợi ý tài liệu thông minh (`WBS 2.3`, `#8`), và phạm vi MVP đã xác định.

---

## 2. Mục tiêu và tổng hợp đầu vào (Khảo sát & Nghiên cứu kỹ thuật)

### 2.1. Mục tiêu
Phân tích và tổng hợp kết quả khảo sát nhu cầu sinh viên cùng các nội dung nghiên cứu kỹ thuật để xây dựng tài liệu đặc tả yêu cầu cho phiên bản **MVP** của hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh.

### 2.2. Tổng hợp từ khảo sát WBS 2.1 ($N = 8$)
- **Thực trạng lưu trữ & thất lạc:** Sinh viên lưu tài liệu ở nhiều nơi như `Zalo` (`75.0%`), `Google Drive` (`75.0%`), `Máy tính` (`75.0%`) và `Điện thoại` (`50.0%`). 100% (`8/8`) người khảo sát từng không tìm lại được tài liệu đã lưu (`75.0%` thỉnh thoảng, `25.0%` thường xuyên).
- **Khó khăn chính:** **Không phân loại theo môn và chủ đề** chiếm `50.0%`, **tài liệu nằm rải rác** chiếm `25.0%`, **quên tên file** (`12.5%`) và **tìm bằng từ khóa không ra** (`12.5%`).
- **Nhu cầu tìm kiếm & gợi ý:** Sinh viên mong muốn **lọc theo môn học** (`50.0%`), **gõ từ khóa** (`50.0%`), **lọc theo chủ đề** (`25.0%`) và **gõ cả câu hỏi** (`12.5%`). Về gợi ý, **môn học** (`62.5%`) và **chủ đề quan tâm** (`62.5%`) dẫn đầu, tiếp đến là **lịch sử tìm kiếm** (`25.0%`); câu hỏi mở ghi nhận nhu cầu quản lý/lọc theo môn học, tìm kiếm theo từ khóa/ngữ nghĩa bằng câu hỏi tự nhiên, phân loại môn/chủ đề và gợi ý tài liệu phù hợp.

### 2.3. Tổng hợp từ nghiên cứu kỹ thuật WBS 2.2 & WBS 2.3
- **NLP & Semantic Search (`WBS 2.2`):** Trích xuất văn bản từ `PDF` (`PyMuPDF`/`pdfplumber`), `DOCX` (`python-docx`), `PPTX` (`python-pptx`), làm sạch Unicode và chia đoạn (`chunk_size` ~`300–500` từ, `overlap` ~`50` từ); phát hiện tệp không trích xuất được văn bản (như file scan ảnh) để cảnh báo/chuyển kiểm duyệt. Mô hình Embedding mặc định cho MVP (`0 VNĐ`): `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` (`384` chiều), đối chiếu `vietnamese-bi-encoder` ở `WBS 5.3`; tính Cosine Similarity (lấy điểm cao nhất trong các chunk của tài liệu), lưu vector qua `FAISS` (`IndexFlatIP`) hoặc phương án tương thích và hỗ trợ kết hợp điểm ngữ nghĩa + từ khóa.
- **Gợi ý tài liệu thông minh (`WBS 2.3`):** Áp dụng hướng tiếp cận **Hybrid nhẹ** kết hợp lọc dựa trên nội dung (môn học, chủ đề, vector Embedding) và lịch sử tìm kiếm gần đây (`K = 5` truy vấn trong 14 ngày với trọng số suy giảm theo thời gian), có cơ chế xử lý Cold-Start khi thiếu lịch sử hoặc chưa chọn môn/chủ đề; **chỉ gợi ý tài liệu đã được kiểm duyệt (`approved`)** và không gợi ý lại chính tài liệu đang xem.

---

## 3. Nhóm người dùng, vai trò và quyền hạn

| Nhóm người dùng | Vai trò trong hệ thống | Quyền hạn & nhóm chức năng được phép thực hiện |
| :--- | :--- | :--- |
| **Sinh viên (`Student`)** | Người dùng chính tạo, quản lý, tìm kiếm và tiêu thụ tài liệu học tập | - Đăng ký, đăng nhập, đăng xuất và quản lý hồ sơ cá nhân (môn học đang theo dõi, chủ đề quan tâm).<br>- Tải lên tài liệu kèm thông tin phân loại (môn học, chủ đề, mô tả); xem chi tiết, tải xuống, chỉnh sửa hoặc xóa tài liệu thuộc quyền quản lý của mình.<br>- Tìm kiếm tài liệu theo từ khóa, bộ lọc (môn học, chủ đề) và câu hỏi tự nhiên / ngữ nghĩa; xem lịch sử tìm kiếm/tương tác của bản thân.<br>- Nhận danh sách gợi ý tài liệu học tập theo môn học, chủ đề quan tâm và lịch sử tìm kiếm. |
| **Quản trị viên (`Admin`)** | Người vận hành, quản lý danh mục và kiểm duyệt chất lượng tài liệu | - Quản lý tài khoản người dùng và phân quyền/trạng thái hoạt động.<br>- Quản lý danh mục chuẩn về môn học và chủ đề trong hệ thống.<br>- Kiểm duyệt tài liệu (phê duyệt `approved`, từ chối hoặc gắn cờ xử lý các tài liệu không hợp lệ / không trích xuất được văn bản như file scan ảnh).<br>- Quản lý, gỡ bỏ các tài liệu vi phạm hoặc không còn phù hợp. |

---

## 4. Phạm vi chức năng phiên bản MVP và đặc tả yêu cầu chức năng

### 4.1. Phạm vi triển khai MVP
- **Trong phạm vi MVP (In-Scope):**
  - Quản lý tài khoản cơ bản, hồ sơ môn học/chủ đề quan tâm của `Student` và quản trị danh mục/tài khoản/kiểm duyệt của `Admin`.
  - Tải lên (`PDF`, `DOCX`, `PPTX`), phân loại theo môn học/chủ đề, xem chi tiết, tải xuống, sửa/xóa tài liệu của `Student`.
  - Tìm kiếm theo từ khóa + bộ lọc môn học/chủ đề, và tìm kiếm ngữ nghĩa bằng câu hỏi tự nhiên có xếp hạng độ liên quan.
  - Gợi ý tài liệu theo môn học, chủ đề quan tâm và lịch sử tìm kiếm (chỉ trên các tài liệu `approved`).
- **Ngoài phạm vi MVP (Out-of-Scope / để giai đoạn sau):**
  - OCR nhận diện chữ từ ảnh chụp/file PDF scan không có lớp văn bản (chỉ phát hiện/cảnh báo ở MVP).
  - Lọc cộng tác (Collaborative Filtering) quy mô lớn dựa trên ma trận tương tác đông người dùng.
  - Các tính năng nâng cao ngoài luồng quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu cốt lõi.

### 4.2. Danh sách yêu cầu chức năng chính (Functional Requirements)

| Mã FR | Tên chức năng | Mô tả yêu cầu | Đối tượng | Mức ưu tiên MVP |
| :--- | :--- | :--- | :---: | :---: |
| **FR-01** | Đăng ký, đăng nhập & quản lý hồ sơ | Đăng ký tài khoản, đăng nhập/đăng xuất, cập nhật thông tin cá nhân, chọn môn học đang học và chủ đề quan tâm. | `Student` | **Must-have** |
| **FR-02** | Tải lên & khai báo thông tin tài liệu | Tải tệp (`PDF`, `DOCX`, `PPTX`), gán môn học, chủ đề, tiêu đề/mô tả; hệ thống trích xuất văn bản, tạo chunk/vector và cảnh báo nếu file không trích xuất được text. | `Student` | **Must-have** |
| **FR-03** | Quản lý & phân loại tài liệu | Xem danh sách tài liệu, lọc/phân loại theo môn học và chủ đề, xem chi tiết/tải xuống, cập nhật hoặc xóa tài liệu thuộc quyền của mình. | `Student` | **Must-have** |
| **FR-04** | Tìm kiếm từ khóa & bộ lọc | Tìm kiếm theo từ khóa trên tiêu đề/mô tả/nội dung kết hợp lọc theo môn học và chủ đề. | `Student` | **Must-have** |
| **FR-05** | Tìm kiếm ngữ nghĩa & xếp hạng kết quả | Cho phép nhập câu hỏi tự nhiên/mô tả ý nghĩa, tính độ tương đồng ngữ nghĩa với tài liệu đã duyệt và trả về danh sách xếp hạng theo mức độ liên quan. | `Student` | **Should-have** |
| **FR-06** | Gợi ý tài liệu thông minh | Gợi ý tài liệu đã duyệt theo môn học, chủ đề quan tâm và lịch sử tìm kiếm gần đây (có cơ chế xử lý khi thiếu dữ liệu/Cold-Start và loại trừ tài liệu đang xem). | `Student` | **Could-have** *(trong MVP)* |
| **FR-07** | Kiểm duyệt tài liệu & quản trị hệ thống | Kiểm duyệt trạng thái tài liệu (`approved` / từ chối / xử lý file nghi scan), quản lý danh mục môn học/chủ đề và quản lý tài khoản người dùng. | `Admin` | **Must-have** |

---

## 5. Đặc tả yêu cầu phi chức năng (Non-Functional Requirements)

- **Tính dễ sử dụng (Usability):** Giao diện rõ ràng, trực quan, thao tác tải lên, gắn môn/chủ đề, tìm kiếm và xem gợi ý ít bước; hiển thị thông báo trạng thái và lỗi dễ hiểu cho cả `Student` và `Admin` trên màn hình máy tính và trình duyệt di động.
- **Hiệu năng & Khả năng đáp ứng (Performance & Responsiveness):** Giao diện phản hồi mượt mà khi chuyển trang hoặc lọc danh sách; tìm kiếm từ khóa/bộ lọc và truy vấn gợi ý/ngữ nghĩa trên tập dữ liệu thử nghiệm/MVP (`40–60` tài liệu) đạt tốc độ phản hồi nhanh (mục tiêu tìm kiếm ngữ nghĩa trung bình `< 500 ms` trên môi trường demo cục bộ, gợi ý `< 100 ms` khi đã tiền tính vector); các tác vụ xử lý tệp/embedding chạy không làm đơ giao diện người dùng.
- **An toàn & Phân quyền truy cập (Security & Access Control):** Xác thực tài khoản an toàn, phân quyền chặt chẽ giữa `Student` và `Admin`, kiểm tra quyền sở hữu trước khi sửa/xóa tài liệu cá nhân, và chỉ hiển thị tài liệu hợp lệ (`approved`) cho người dùng tìm kiếm/nhận gợi ý.
- **Khả năng bảo trì & Khả năng mở rộng (Maintainability & Scalability):** Tách bạch các lớp giao diện, nghiệp vụ/API, lưu trữ dữ liệu/vector và xử lý NLP/gợi ý để dễ bảo trì, thay thế mô hình embedding hoặc mở rộng tập tài liệu/người dùng ở các giai đoạn sau.

---

## 6. Tiêu chí nghiệm thu yêu cầu (Acceptance Criteria)

- **FR-01 (Tài khoản & hồ sơ):** `Student` đăng ký/đăng nhập thành công, lưu được môn học và chủ đề quan tâm; tài khoản không hợp lệ hoặc chưa đăng nhập bị từ chối truy cập các chức năng yêu cầu xác thực.
- **FR-02 & FR-03 (Tải lên, phân loại & quản lý tài liệu):** Tải lên thành công các định dạng hỗ trợ kèm môn học/chủ đề; lọc đúng theo môn/chủ đề; sửa/xóa được tài liệu của chính mình và không thể thao tác trái phép trên tài liệu của người khác. Nếu tệp không trích xuất được văn bản, hệ thống có cảnh báo/gắn cờ rõ ràng.
- **FR-04 & FR-05 (Tìm kiếm từ khóa, bộ lọc & ngữ nghĩa):** Nhập từ khóa và bộ lọc trả về đúng tài liệu khớp điều kiện; nhập câu hỏi tự nhiên trả về kết quả có xếp hạng mức độ liên quan ngữ nghĩa và đạt mức chính xác/tốc độ theo kịch bản kiểm thử (`WBS 5.3`).
- **FR-06 (Gợi ý tài liệu):** Danh sách gợi ý chỉ chứa tài liệu `approved`, không trùng lặp với tài liệu đang xem, và phản ánh được môn học, chủ đề quan tâm hoặc lịch sử tìm kiếm (kể cả khi người dùng mới chưa có lịch sử).
- **FR-07 (Quản trị & kiểm duyệt):** `Admin` thêm/sửa/xóa được danh mục môn học/chủ đề, quản lý tài khoản và duyệt/từ chối tài liệu; tài liệu chưa duyệt không xuất hiện trong kết quả tìm kiếm công khai hay gợi ý.
- **Yêu cầu phi chức năng & Bàn giao:** Đáp ứng các mục tiêu về tính dễ sử dụng, hiệu năng/độ trễ, phân quyền và tính mô-đun; tài liệu đặc tả được lưu trên nhánh `nhom05-66httt2` và liên kết đầy đủ với Issue `#9`.
