# WBS 3.3 – Thiết kế giao diện người dùng (UI/UX Wireframe)

## 1. Thông tin chung
- **Mã WBS:** `3.3` (Giai đoạn `3.0 – Thiết kế hệ thống`)
- **GitHub Issue:** `#12`
- **Người thực hiện:** Vũ Thu Thủy (`thuthuy2207`)
- **Công cụ thiết kế:** Figma / Excalidraw
- **Minh chứng hiện có:** [5 ảnh wireframe sinh viên đã lưu trong repository](images/). Link chỉnh sửa Figma/Excalidraw gốc chưa được xác nhận; Thủy cần bổ sung nếu có. Các bản phác thảo quản trị dưới đây là wireframe low-fidelity bổ sung, chờ review.

## 2. Nguyên tắc thiết kế (UX Guidelines)
- **Tối giản, tập trung tìm kiếm:** Thanh tìm kiếm ngữ nghĩa đặt ở vị trí trung tâm, giảm thao tác rườm rà cho sinh viên.
- **Nhất quán bộ lọc:** Mọi màn hình danh sách đều dùng chung bộ lọc theo *Môn học* và *Chủ đề*.
- **Phản hồi rõ ràng:** Hiển thị độ phù hợp và đoạn trích dẫn nội dung giúp người dùng kiểm chứng nhanh tài liệu tìm được.

## 3. Danh sách màn hình Wireframe (MVP)

### 3.1. Màn hình Đăng ký & Đăng nhập
- **Mục tiêu:** Cho phép sinh viên tạo tài khoản mới hoặc đăng nhập nhanh vào hệ thống.
- **Thành phần chính:** Input Email/MSSV, Mật khẩu, nút xác nhận, liên kết chuyển đổi Đăng ký/Đăng nhập.
- **Minh họa:** ![Wireframe Đăng nhập](images/wf_login.png)

### 3.2. Màn hình Trang chủ & Kho tài liệu
- **Mục tiêu:** Quản lý tài liệu cá nhân/nhóm và nhận gợi ý học tập ngay khi vào hệ thống.
- **Thành phần chính:** Thanh tìm kiếm nhanh, Sidebar lọc theo Môn học/Chủ đề, Khu vực *"Tài liệu gợi ý cho bạn"*, Danh sách tài liệu gần đây, Nút *Tải lên tài liệu*.
- **Minh họa:** ![Wireframe Trang chủ](images/wf_dashboard.png)

### 3.3. Màn hình Tìm kiếm ngữ nghĩa (Semantic Search)
- **Mục tiêu:** Hỗ trợ sinh viên tìm tài liệu bằng câu hỏi tự nhiên hoặc từ khóa.
- **Thành phần chính:** Ô nhập truy vấn dài, Bộ lọc nhanh, Thẻ kết quả hiển thị: Tên tài liệu, Môn học, Điểm tương đồng (%), Đoạn văn bản trích xuất khớp nội dung.
- **Minh họa:** ![Wireframe Tìm kiếm](images/wf_search.png)

### 3.4. Màn hình Chi tiết tài liệu & Tải lên
- **Mục tiêu:** Xem trước nội dung file mà không cần tải về và hỗ trợ đóng góp tài liệu mới.
- **Thành phần chính:** Khung xem trước (PDF/Slide viewer), Metadata (Môn học, Chủ đề, Người đăng, Ngày tải), Danh sách tài liệu liên quan; Modal Upload (Chọn file, Gắn thẻ môn/chủ đề).
- **Minh họa:** ![Wireframe Chi tiết](images/wf_detail.png)

### 3.5. Màn hình Quản lý thông tin cá nhân
- **Mục tiêu:** Cập nhật thông tin học tập và tùy chỉnh sở thích để cải thiện độ chính xác của hệ thống gợi ý.
- **Thành phần chính:** Thông tin cơ bản (Họ tên, MSSV, Lớp), Cấu hình *Môn học đang theo dõi* & *Chủ đề quan tâm*, Lịch sử tìm kiếm gần đây.
- **Minh họa:** ![Wireframe Hồ sơ](images/wf_profile.png)

## 4. Luồng thao tác người dùng chính (User Flow)
1. **Luồng tìm kiếm & xem tài liệu:** Đăng nhập $\rightarrow$ Trang chủ $\rightarrow$ Nhập câu hỏi vào thanh tìm kiếm $\rightarrow$ Lọc theo môn học $\rightarrow$ Chọn tài liệu phù hợp $\rightarrow$ Xem chi tiết / Tải về.
2. **Luồng nhận gợi ý & tải lên:** Trang chủ $\rightarrow$ Xem mục *Gợi ý theo môn học* (hoặc bấm *Tải tài liệu lên* $\rightarrow$ Chọn file & gán môn học $\rightarrow$ Lưu vào kho).

## 5. Wireframe quản trị viên bổ sung (WBS 4.5)

Các bản phác thảo dưới đây dùng chung thanh điều hướng Quản trị: Tài khoản | Kiểm duyệt | Danh mục | Đăng xuất. Chỉ vai trò admin được truy cập; sinh viên nhận 403.

### 5.1. Quản lý tài khoản (#26)

```text
+----------------------------------------------------------+
| QUẢN TRỊ / TÀI KHOẢN          [Tìm] [Vai trò] [Trạng thái] |
+----------------------------------------------------------+
| Họ tên / email | Vai trò | Trạng thái | Thao tác        |
| ...             | student | active     | [Khóa] [Sửa]   |
| ...             | admin   | active     | [Chi tiết]     |
+----------------------------------------------------------+
| [Trang trước]  1 / n  [Trang sau]                        |
+----------------------------------------------------------+
```
Xác nhận trước khi khóa/mở hoặc đổi quyền, không tự khóa/hạ quyền admin đang đăng nhập; báo lỗi và giữ trạng thái khi API thất bại.

### 5.2. Kiểm duyệt tài liệu (#27)

```text
+----------------------------------------------------------+
| KIỂM DUYỆT                     [Pending / Approved / ...]|
+-------------------------+--------------------------------+
| Hàng đợi tài liệu        | Chi tiết + xem trước tệp       |
| Tên / người gửi / ngày  | Môn học, chủ đề, người tải     |
| [Chọn tài liệu]         | [Duyệt] [Từ chối] [Lý do ...]  |
+-------------------------+--------------------------------+
```
Từ chối bắt buộc nhập lý do; chỉ approved xuất hiện trong tìm kiếm/gợi ý; trạng thái chờ lập chỉ mục và lỗi phải hiển thị rõ.

### 5.3. Quản lý danh mục (#28)

```text
+----------------------------------------------------------+
| DANH MỤC       [Môn học] [Chủ đề]       [+ Thêm mới]      |
+----------------------------------------------------------+
| Mã | Tên | Số tài liệu liên kết | [Sửa] [Xóa]          |
| ...                                                       |
+----------------------------------------------------------+
| Hộp thoại: mã / tên   [Lưu] [Hủy]                        |
+----------------------------------------------------------+
```
Kiểm tra tên/mã trùng và cảnh báo không xóa danh mục đang được liên kết.

Luồng admin: Đăng nhập → kiểm tra RBAC → chọn một trong ba màn hình → xem/chỉnh sửa → xác nhận → thông báo kết quả → quay về danh sách. Thủy/Hưng kiểm tra với SRS và xác nhận #12 trước khi đóng.
