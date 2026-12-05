# 1. TỔNG QUAN VÀ MỤC TIÊU DỰ ÁN

## 1.1. Thông tin chung

- **Tên dự án:** Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên.
- **Nhóm thực hiện:** Nhóm 05 – 66HTTT2.
- **Nhóm trưởng:** Nguyễn Thanh Huyền.
- **Giảng viên hướng dẫn:** Đỗ Oanh Cường.
- **Lĩnh vực:** Công nghệ thông tin, trí tuệ nhân tạo và quản lý dữ liệu.

## 1.2. Bối cảnh và lý do lựa chọn đề tài

Trong quá trình học tập, sinh viên thường xuyên phải tìm kiếm tài liệu từ nhiều nguồn khác nhau như website, thư viện điện tử, Google Drive và các nền tảng chia sẻ tài liệu. Tuy nhiên, việc tìm kiếm và quản lý tài liệu hiện nay vẫn tồn tại một số hạn chế:

- Tài liệu học tập phân tán ở nhiều nền tảng, gây khó khăn trong việc quản lý.
- Sinh viên mất nhiều thời gian để tìm kiếm tài liệu phù hợp với nhu cầu.
- Công cụ tìm kiếm thông thường chủ yếu dựa trên từ khóa, chưa thực sự hiểu ý nghĩa câu truy vấn.
- Có nhiều tài liệu trùng lặp, thiếu phân loại hoặc chưa được đánh giá chất lượng.
- Việc đề xuất tài liệu phù hợp với nhu cầu và nội dung học tập của từng sinh viên còn hạn chế.

Xuất phát từ những vấn đề trên, nhóm lựa chọn nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên.

Đề tài hướng đến việc ứng dụng các phương pháp xử lý ngôn ngữ và tìm kiếm thông minh nhằm nâng cao hiệu quả khai thác nguồn tài liệu học tập.

## 1.3. Mục tiêu tổng quát

Nghiên cứu và xây dựng một hệ thống hỗ trợ sinh viên quản lý, tìm kiếm và tiếp cận tài liệu học tập một cách nhanh chóng, thuận tiện và hiệu quả thông qua việc kết hợp tìm kiếm thông thường, tìm kiếm ngữ nghĩa và gợi ý tài liệu thông minh.

## 1.4. Mục tiêu cụ thể

### 1.4.1. Về quản lý tài liệu

- Xây dựng kho lưu trữ tài liệu học tập tập trung.
- Cho phép thêm, sửa, xóa và cập nhật thông tin tài liệu.
- Phân loại tài liệu theo môn học, chủ đề và định dạng.
- Hỗ trợ sinh viên xem và lưu tài liệu quan tâm.

### 1.4.2. Về tìm kiếm ngữ nghĩa

- Xây dựng chức năng tìm kiếm tài liệu theo từ khóa.
- Nghiên cứu phương pháp phân tích ý nghĩa câu truy vấn.
- Thử nghiệm tìm kiếm dựa trên mức độ tương đồng ngữ nghĩa.
- Cải thiện khả năng tìm được tài liệu phù hợp ngay cả khi từ khóa tìm kiếm không trùng khớp hoàn toàn với nội dung tài liệu.

### 1.4.3. Về gợi ý tài liệu thông minh

- Đề xuất tài liệu dựa trên môn học và chủ đề quan tâm.
- Gợi ý các tài liệu có nội dung liên quan.
- Hỗ trợ sinh viên khám phá thêm những tài liệu phù hợp với nhu cầu học tập.

### 1.4.4. Về quản lý và vận hành

- Xây dựng giao diện thân thiện, dễ sử dụng.
- Hỗ trợ quản lý tài khoản người dùng.
- Đảm bảo dữ liệu được tổ chức và lưu trữ có hệ thống.
- Kiểm tra và đánh giá các chức năng trước khi bàn giao sản phẩm.

## 1.5. Đối tượng sử dụng

| Đối tượng | Vai trò và nhu cầu |
|---|---|
| Sinh viên | Đăng nhập, tìm kiếm, xem, lưu và tiếp cận tài liệu học tập. |
| Quản trị viên | Quản lý tài khoản, tài liệu, danh mục và kiểm duyệt nội dung. |

Đối tượng hướng đến ban đầu là sinh viên Trường Đại học Thủy lợi.

## 1.6. Phạm vi nghiên cứu ban đầu

Dự án tập trung vào các nội dung chính:

1. Nghiên cứu các phương pháp quản lý và lưu trữ tài liệu học tập.
2. Nghiên cứu phương pháp tìm kiếm theo từ khóa và tìm kiếm ngữ nghĩa.
3. Nghiên cứu phương pháp gợi ý tài liệu dựa trên nội dung và nhu cầu người dùng.
4. Phân tích yêu cầu và thiết kế hệ thống.
5. Xây dựng phiên bản MVP để kiểm chứng các chức năng cốt lõi.

## 1.7. Công nghệ và định hướng triển khai

Ở giai đoạn đầu, nhóm chưa cố định công nghệ triển khai mà sẽ tiến hành nghiên cứu, so sánh và lựa chọn dựa trên tính phù hợp với yêu cầu dự án.

Các hướng nghiên cứu dự kiến:

- **Giao diện:** ReactJS.
- **Backend:** Python với FastAPI.
- **Cơ sở dữ liệu:** PostgreSQL hoặc MySQL.
- **Tìm kiếm ngữ nghĩa:** Embedding và mô hình xử lý ngôn ngữ tự nhiên.
- **Quản lý mã nguồn:** GitHub.
- **Thiết kế hệ thống:** Draw.io.

Các công nghệ trên là đề xuất ban đầu, cần được đánh giá và thống nhất trước khi triển khai chính thức.

## 1.8. Kết quả dự kiến

Sau khi hoàn thành, nhóm kỳ vọng đạt được:

- Bộ tài liệu phân tích và quản lý dự án đầy đủ.
- Mô hình thiết kế hệ thống và cơ sở dữ liệu.
- Phiên bản MVP có chức năng quản lý tài liệu.
- Chức năng tìm kiếm theo từ khóa và thử nghiệm tìm kiếm ngữ nghĩa.
- Chức năng gợi ý tài liệu cơ bản.
- Báo cáo kiểm thử và đánh giá kết quả.

## 1.9. Lợi ích dự kiến

**Đối với sinh viên:**
- Giảm thời gian tìm kiếm tài liệu.
- Tiếp cận nguồn học liệu phù hợp hơn.
- Hỗ trợ quá trình tự học và nghiên cứu.

**Đối với công tác quản lý tài liệu:**
- Tập trung hóa nguồn tài liệu.
- Hạn chế tình trạng tài liệu phân tán.
- Tăng khả năng phân loại và khai thác dữ liệu.

**Đối với nhóm thực hiện:**
- Vận dụng kiến thức quản lý dự án công nghệ thông tin.
- Có cơ hội nghiên cứu và ứng dụng các kỹ thuật tìm kiếm thông minh.
- Rèn luyện kỹ năng làm việc nhóm, phân tích và phát triển phần mềm.

## 1.10. Vai trò và trách nhiệm của nhóm trưởng

Nguyễn Thanh Huyền đảm nhiệm vai trò Project Manager với các nhiệm vụ:

- Xác định mục tiêu và định hướng chung của dự án.
- Lập kế hoạch và theo dõi tiến độ thực hiện.
- Phân công công việc cho các thành viên.
- Điều phối hoạt động và hỗ trợ giải quyết khó khăn.
- Theo dõi việc hoàn thành các tài liệu bàn giao.
- Kiểm tra tính thống nhất giữa các nội dung.
- Tổng hợp kết quả và chuẩn bị báo cáo cuối cùng.

## 1.11. Kết luận

Dự án hướng đến giải quyết những khó khăn trong việc quản lý và tìm kiếm tài liệu học tập của sinh viên. Việc kết hợp quản lý dữ liệu, tìm kiếm ngữ nghĩa và gợi ý thông minh được kỳ vọng sẽ tạo ra một nền tảng hỗ trợ học tập thuận tiện và hiệu quả.

Trong quá trình thực hiện, nhóm sẽ từng bước phân tích yêu cầu, xác định phạm vi, lựa chọn công nghệ, xây dựng MVP và đánh giá kết quả để đảm bảo sản phẩm đáp ứng mục tiêu đề ra.
