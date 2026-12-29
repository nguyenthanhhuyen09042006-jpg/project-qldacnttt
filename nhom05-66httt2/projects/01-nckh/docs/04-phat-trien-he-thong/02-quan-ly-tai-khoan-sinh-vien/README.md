# WBS 4.1.3 – Quản lý tài khoản sinh viên (Issue #16)

**Nhóm 05 – 66HTTT2 | Smart Study | 29/12/2026**

Bản mô-đun chạy độc lập tích hợp giao diện web với API FastAPI và CSDL SQLite (phương án dự phòng PostgreSQL theo WBS 3.2). Dữ liệu thử nghiệm được tạo cục bộ; không đưa mật khẩu, token, CSDL hay dữ liệu sinh viên thật lên GitHub. Có trợ lý AI hỗ trợ triển khai và kiểm thử; cần Hưng (A/R kỹ thuật), Huyền (R phối hợp) review theo RACI Task 01. Khải có thể kiểm thử độc lập. Không xác nhận đã tích hợp toàn bộ MVP.

## Chạy trên Windows / PowerShell

Tại thư mục này, dùng Python 3.10 trở lên:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

Mở http://127.0.0.1:8000/ để đăng ký tài khoản **thử nghiệm**, đăng nhập bằng email hoặc mã sinh viên, sửa thông tin và đổi mật khẩu. Mở http://127.0.0.1:8000/docs để dùng Swagger API. Dữ liệu lưu trong `student_accounts.sqlite3` tại thư mục này; không commit tệp đó. Nếu cần tạo Admin cục bộ: `python app.py --create-admin` (nhập tài khoản thử nghiệm và mật khẩu qua prompt); đăng nhập bằng endpoint API, dùng token Admin để PATCH trạng thái của một tài khoản sinh viên. Đăng ký công khai chỉ tạo role student.

## Phạm vi và API

| API (tiền tố /api/v1) | Quyền | Kết quả |
|---|---|---|
| POST /auth/register | Công khai | Tạo sinh viên thử nghiệm |
| POST /auth/login | Công khai | Đăng nhập, JWT 1 giờ |
| POST /auth/logout | Đã đăng nhập | Thu hồi phiên |
| GET /users/me | Sinh viên | Hiển thị hồ sơ và trạng thái |
| PUT /users/me | Sinh viên | Sửa full_name, student_code, class_name |
| PUT /users/me/password | Sinh viên | Kiểm tra mật khẩu cũ; băm mật khẩu mới; thu hồi phiên |
| PATCH /admin/users/{id} | Admin | Khóa/mở tài khoản sinh viên bằng is_active (điểm nối #26) |

Email đăng nhập, role và trạng thái không được tự sửa bởi sinh viên; user ID lấy từ JWT. Kiểm tra trường bắt buộc, độ dài, email, mã sinh viên, dữ liệu trùng, quyền Admin. Mật khẩu không lưu dạng rõ; bcrypt cost 12; JWT. Hạn chế của bản local: secret sinh ngẫu nhiên mỗi lần chạy nếu chưa cấu hình SMART_STUDY_JWT_SECRET >= 32 byte; cần HTTPS, rate limiting và review bảo mật trước khi triển khai thực. Không sử dụng mật khẩu thật để demo.

## Kiểm thử

```powershell
.\.venv\Scripts\python.exe -m unittest -v test_accounts.py
```

Kết quả chạy thực tế ngày 29/12/2026 trong môi trường Python 3.12.16, FastAPI 0.141.1, Pydantic 2.13.4, SQLite 3.55.0, PyJWT 2.13.0: **10/10 test PASS (22,678 giây)**. Do mạng môi trường kiểm thử không tải được thư viện bcrypt, sử dụng chế độ test Linux `SMART_STUDY_TEST_CRYPT=1` với bcrypt chuẩn qua libcrypt; đường dẫn thư viện bcrypt trong requirements cần được Hưng kiểm thử lại trên máy nhóm. Không dùng chế độ test trên máy triển khai.

| Mã | Kịch bản thực thi | Kết quả |
|---|---|---|
| TC01 | Xem hồ sơ, hash bcrypt, không trả password_hash | PASS |
| TC02 | Sửa hồ sơ; khởi tạo lại app và kiểm tra dữ liệu SQLite | PASS |
| TC03 | Dữ liệu trống/sai, gửi trường role/is_active trái phép | PASS |
| TC04 | Email/mã sinh viên trùng | PASS |
| TC05 | Đổi mật khẩu, mật khẩu cũ và token cũ bị từ chối | PASS |
| TC06 | Mật khẩu hiện tại sai, mật khẩu mới ngắn | PASS |
| TC07 | Thiếu/token không hợp lệ và sinh viên không thể khóa tài khoản | PASS |
| TC08 | Admin khóa/mở; token cũ bị thu hồi | PASS |
| TC09 | Đăng xuất và thu hồi phiên | PASS |
| TC10 | Hai tài khoản độc lập; endpoint HTML trả giao diện | PASS |

Đây là kiểm thử API, CSDL và phục vụ HTML trên TestClient, không phải kết quả UAT giao diện hay tích hợp PostgreSQL. Cần review độc lập trên máy nhóm và chạy thử thao tác UI. Giao diện chỉ làm #16; chứa đăng ký/đăng nhập tối thiểu để demo và không thay thế nghiệm thu #14/#15/#26.

## Cổng nghiệm thu

- [x] Mã nguồn API + giao diện lưu trong nhánh nhóm; có test tự động.
- [x] Đối chiếu trường dữ liệu và đường dẫn API WBS 3.2/3.4.
- [ ] Hưng review thư viện bcrypt, tích hợp xác thực #14 và dữ liệu PostgreSQL khi MVP ghép.
- [ ] Khải kiểm thử lại độc lập và ghi kết quả; Huyền xác nhận.
- [ ] Chỉ chuyển Done/Closes #16 sau nghiệm thu. Giữ nguyên mốc kế hoạch lịch sử; không coi ngày 29/12 là hoàn thành đúng hạn 16/12.

Refs #16.
