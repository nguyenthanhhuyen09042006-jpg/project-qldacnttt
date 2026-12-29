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
- **Tài liệu đầu vào & kế thừa:** Kết quả khảo sát nhu cầu sinh viên (`WBS 2.1`, `#6`, $N = 8$), nghiên cứu NLP/Embedding/Semantic Search (`WBS 2.2`, `#7`), nghiên cứu gợi ý tài liệu thông minh (`WBS 2.3`, `#8`) và phạm vi MVP đã xác định.

---

## 2. Mục tiêu và tổng hợp đầu vào (Khảo sát & Nghiên cứu kỹ thuật)

### 2.1. Mục tiêu
Phân tích và tổng hợp kết quả khảo sát nhu cầu sinh viên cùng các nội dung nghiên cứu kỹ thuật để xây dựng tài liệu đặc tả yêu cầu cho phiên bản **MVP** của hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh.

### 2.2. Bám sát kết quả khảo sát WBS 2.1 ($N = 8$)
Từ dữ liệu khảo sát ($N = 8$), thứ tự ưu tiên các nhóm chức năng cho bản đặc tả yêu cầu được xác định như sau:
1. **[Must-have] Lưu trữ tập trung & Phân loại theo môn học / chủ đề:** Giải quyết tình trạng lưu trữ rải rác ở nhiều nơi (`Zalo`, `Google Drive`, `Máy tính` cùng `75.0%`, `Điện thoại` `50.0%`), không phân loại theo môn và chủ đề (`50.0%`), tài liệu nằm rải rác (`25.0%`), đồng thời đáp ứng nhu cầu lọc theo môn học (`50.0%`) và lọc theo chủ đề (`25.0%`).
2. **[Must-have] Tìm kiếm theo từ khóa kết hợp bộ lọc:** Đáp ứng thói quen gõ từ khóa (`50.0%`) và khắc phục tình trạng tìm từ khóa không ra (`12.5%`).
3. **[Should-have] Tìm kiếm ngữ nghĩa (tìm theo câu hỏi / ý nghĩa):** Hỗ trợ nhu cầu gõ cả câu hỏi (`12.5%`) và các đề xuất tìm kiếm theo ngữ nghĩa/câu hỏi tự nhiên.
4. **[Could-have] Gợi ý tài liệu cá nhân hóa:** Đáp ứng nhu cầu gợi ý theo môn học (`62.5%`), chủ đề quan tâm (`62.5%`) và lịch sử tìm kiếm (`25.0%`).

### 2.3. Định hướng kỹ thuật & gợi ý kế thừa từ WBS 2.2 & WBS 2.3
- **Tìm kiếm ngữ nghĩa (`WBS 2.2` / `#7`):** Hệ thống hỗ trợ trích xuất văn bản từ các định dạng tài liệu phổ biến trong MVP (`PDF`, `DOCX`, `PPTX`), xử lý phân đoạn văn bản để tính độ tương đồng ngữ nghĩa, cảnh báo/gắn cờ khi tệp không trích xuất được văn bản (như file scan ảnh) và hỗ trợ kết hợp tìm kiếm từ khóa với tìm kiếm ngữ nghĩa.
- **Gợi ý tài liệu thông minh (`WBS 2.3` / `#8`):** Hệ thống gợi ý dựa trên nội dung (môn học, chủ đề quan tâm, mức độ tương đồng ngữ nghĩa) kết hợp lịch sử tìm kiếm gần đây, có cơ chế xử lý khi người dùng thiếu dữ liệu ban đầu (`Cold-Start`), chỉ gợi ý tài liệu đã được kiểm duyệt (`approved`) và không gợi ý lại chính tài liệu đang mở xem.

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
  - Tài khoản, hồ sơ môn học/chủ đề quan tâm của `Student` và quản trị danh mục/tài khoản/kiểm duyệt của `Admin`.
  - Lưu trữ tập trung, tải lên (`PDF`, `DOCX`, `PPTX`), phân loại và lọc theo môn học/chủ đề, quản lý tài liệu cá nhân của `Student`.
  - Tìm kiếm theo từ khóa kết hợp bộ lọc (`Must-have`), tìm kiếm ngữ nghĩa bằng câu hỏi tự nhiên có xếp hạng (`Should-have`), và gợi ý tài liệu theo môn học, chủ đề quan tâm, lịch sử tìm kiếm (`Could-have` trong MVP).
- **Ngoài phạm vi MVP (Out-of-Scope / để giai đoạn sau):**
  - Nhận diện chữ từ ảnh chụp/file scan không có lớp văn bản (OCR) — ở MVP chỉ phát hiện/cảnh báo và chuyển kiểm duyệt.
  - Lọc cộng tác quy mô lớn phụ thuộc ma trận tương tác nhiều người dùng.
  - Các tính năng mở rộng nằm ngoài luồng quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập cốt lõi.

### 4.2. Danh sách yêu cầu chức năng chính (Functional Requirements)

| Mã FR | Tên chức năng | Mô tả yêu cầu | Đối tượng | Mức ưu tiên MVP |
| :--- | :--- | :--- | :---: | :---: |
| **FR-01** | Đăng ký, đăng nhập & quản lý hồ sơ | Đăng ký tài khoản, đăng nhập/đăng xuất, cập nhật hồ sơ cá nhân, chọn môn học đang học và chủ đề quan tâm. | `Student` | **Must-have** |
| **FR-02** | Lưu trữ tập trung & tải lên tài liệu | Tải tệp (`PDF`, `DOCX`, `PPTX`), gán môn học, chủ đề, tiêu đề/mô tả; trích xuất nội dung phục vụ tìm kiếm/gợi ý và cảnh báo nếu không trích xuất được văn bản. | `Student` | **Must-have** |
| **FR-03** | Phân loại & quản lý tài liệu | Tổ chức, lọc và phân loại tài liệu theo môn học và chủ đề; xem chi tiết/tải xuống, sửa hoặc xóa tài liệu thuộc quyền quản lý của mình. | `Student` | **Must-have** |
| **FR-04** | Tìm kiếm từ khóa & bộ lọc | Tìm kiếm theo từ khóa trên thông tin/nội dung tài liệu kết hợp bộ lọc theo môn học và chủ đề. | `Student` | **Must-have** |
| **FR-05** | Tìm kiếm ngữ nghĩa & xếp hạng kết quả | Nhập câu hỏi tự nhiên/mô tả ý nghĩa, đánh giá độ tương đồng ngữ nghĩa với tài liệu đã duyệt và trả về danh sách xếp hạng theo mức độ liên quan. | `Student` | **Should-have** |
| **FR-06** | Gợi ý tài liệu cá nhân hóa | Gợi ý tài liệu đã duyệt theo môn học, chủ đề quan tâm và lịch sử tìm kiếm gần đây; xử lý hợp lý khi thiếu dữ liệu (`Cold-Start`) và không gợi ý lại tài liệu đang xem. | `Student` | **Could-have** |
| **FR-07** | Kiểm duyệt tài liệu & quản trị hệ thống | Quản lý danh mục môn học/chủ đề, quản lý tài khoản và kiểm duyệt tài liệu (`approved` / từ chối / xử lý tệp không trích xuất được văn bản). | `Admin` | **Must-have** |

---

## 5. Đặc tả yêu cầu phi chức năng (Non-Functional Requirements)

- **Tính dễ sử dụng (Usability):** Giao diện rõ ràng, trực quan, thao tác tải lên, phân loại theo môn/chủ đề, tìm kiếm và xem gợi ý ít bước; hiển thị thông báo trạng thái và lỗi dễ hiểu cho cả `Student` và `Admin` trên máy tính lẫn trình duyệt di động.
- **Hiệu năng & Khả năng đáp ứng (Performance & Responsiveness):** Giao diện phản hồi nhanh khi lọc hoặc chuyển trang. Mục tiêu WBS 4.3.3, 4.4.3, 5.3: thời gian phản hồi trung bình tìm kiếm < 500 ms, gợi ý < 100 ms trên tập mẫu MVP 40–60 tài liệu. Đo từ lúc Backend nhận yêu cầu đến lúc trả kết quả; dùng cùng máy, dữ liệu, cấu hình model/chỉ mục đã nạp, 15–20 truy vấn và 3 kịch bản gợi ý. Ghi thời gian từng lượt, trung bình, cấu hình, ngày đo và Pass/Fail tại #31/#38; báo cáo riêng cold start và lỗi. Đây là tiêu chí mục tiêu, chưa phải kết quả đo.
- **An toàn & Phân quyền truy cập (Security & Access Control):** Xác thực tài khoản an toàn, phân quyền đúng giữa `Student` và `Admin`, kiểm soát quyền sở hữu khi chỉnh sửa/xóa tài liệu, và chỉ đưa tài liệu đã duyệt (`approved`) vào kết quả tìm kiếm/gợi ý công khai.
- **Khả năng bảo trì & Khả năng mở rộng (Maintainability & Scalability):** Tách biệt rõ các thành phần giao diện, nghiệp vụ/API, lưu trữ dữ liệu và xử lý tìm kiếm/gợi ý để dễ bảo trì, nâng cấp hoặc mở rộng về sau.

---

## 6. Tiêu chí nghiệm thu yêu cầu (Acceptance Criteria)

- **FR-01 (Tài khoản & hồ sơ):** `Student` đăng ký/đăng nhập được, lưu được môn học và chủ đề quan tâm; truy cập trái phép hoặc thiếu xác thực bị chặn đúng quy định.
- **FR-02 & FR-03 (Lưu trữ, phân loại & quản lý tài liệu):** Tải lên thành công các định dạng hỗ trợ kèm môn học/chủ đề; lọc và phân loại đúng theo môn/chủ đề; sửa/xóa được tài liệu của bản thân và không sửa/xóa được tài liệu của người khác; tệp không trích xuất được văn bản có cảnh báo/gắn cờ rõ ràng.
- **FR-04 & FR-05 (Tìm kiếm từ khóa, bộ lọc & ngữ nghĩa):** Tìm kiếm từ khóa + bộ lọc trả về đúng tài liệu; tìm kiếm bằng câu hỏi tự nhiên trả về kết quả có xếp hạng theo mức độ liên quan ngữ nghĩa và đáp ứng kỳ vọng kiểm thử.
- **FR-06 (Gợi ý tài liệu):** Danh sách gợi ý chỉ gồm tài liệu `approved`, không trùng lặp với tài liệu đang xem, và phản ánh được môn học, chủ đề quan tâm hoặc lịch sử tìm kiếm (kể cả khi chưa có lịch sử).
- **FR-07 (Quản trị & kiểm duyệt):** `Admin` quản lý được danh mục môn học/chủ đề, tài khoản và trạng thái kiểm duyệt tài liệu; tài liệu chưa duyệt không hiển thị trong tìm kiếm/gợi ý công khai.
- **Yêu cầu phi chức năng & Bàn giao:** Đáp ứng các tiêu chí về dễ sử dụng, hiệu năng/độ trễ, phân quyền và khả năng mở rộng; tài liệu được lưu trên nhánh `nhom05-66httt2` và gắn với Issue `#9`.
