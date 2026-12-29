# 4.3.1 – Tìm kiếm bằng từ khóa (Issue #20)

Nhóm 05 – 66HTTT2 | Dự án Smart Study | Nguyễn Thanh Huyền (phụ trách theo issue)
Ngày triển khai thực tế: 29/12/2026. Mốc kế hoạch TH2 giữ nguyên, không sửa ngày để che chênh lệch tiến độ.

## Phạm vi và kết quả bàn giao

- Sinh viên đang hoạt động đăng nhập bằng cơ chế JWT của mô-đun #16.
- Tìm theo tiêu đề, mô tả, mã/tên học phần, chủ đề và văn bản trích xuất. Chuẩn hóa tiếng Việt có dấu/không dấu, không phân biệt hoa thường; tất cả từ tìm kiếm phải khớp.
- Chỉ trả tài liệu `approved`; các trạng thái pending/rejected/flagged không xuất hiện. Lọc theo môn, chủ đề, phân trang, xếp hạng liên quan, đoạn trích.
- `GET /api/v1/search/keyword?q=chuan%20hoa&course_id=1&page=1&page_size=10` (tương thích đường dẫn thiết kế `/api/search/keyword`); `GET /api/v1/search/keyword/facets` cung cấp danh mục lọc.
- Trang HTML/JavaScript `/search` để trình diễn độc lập; chưa phải giao diện React/Bootstrap tích hợp toàn hệ thống.
- Không tự tạo tài liệu người dùng hoặc tệp PDF. Seed chỉ chứa 9 bản ghi metadata giả lập (6 đã duyệt, 3 chưa được phép hiển thị), phục vụ kiểm thử.
- SQLite chạy độc lập; PostgreSQL FTS (tsvector, unaccent, plainto_tsquery, ts_rank, ts_headline) đã có adapter, cần kiểm thử với CSDL thật. Không tuyên bố đã tích hợp #17, #18, #27 hoặc hoàn thành tìm kiếm ngữ nghĩa (#21).

## Hướng dẫn chạy thử

Từ thư mục này, có thư mục #16 `02-quan-ly-tai-khoan-sinh-vien` ở cùng cấp:

```sh
python -m pip install -r ../02-quan-ly-tai-khoan-sinh-vien/requirements.txt
python app_search.py --seed-demo
python app_search.py
```

Khi seed lần đầu, nhập mật khẩu thử nghiệm (tối thiểu 8 ký tự; không dùng mật khẩu thật). Mở http://127.0.0.1:8000/search, đăng nhập mã sinh viên `DEMO20` và mật khẩu vừa đặt. Thử `chuan hoa`, `chuẩn hóa`, `lập trình`, lọc môn học/chủ đề, phân trang và đăng xuất. Xem OpenAPI tại http://127.0.0.1:8000/docs.

Lưu ý: không seed lại trên DB đã có dữ liệu; muốn dùng DB tài khoản #16 có sẵn, sao lưu trước và chạy `python app_search.py --db <đường-dẫn-db>` (không dùng seed). JWT mặc định sinh khóa ngẫu nhiên mỗi tiến trình; cấu hình khóa riêng qua biến `SMART_STUDY_JWT_SECRET` khi triển khai, không đưa khóa vào GitHub.

## PostgreSQL và tích hợp

1. Dùng CSDL phù hợp thiết kế WBS 3.2, với bảng documents, courses, topics, document_topics, document_chunks; DBA có thẩm quyền bật extension `unaccent` bằng `CREATE EXTENSION IF NOT EXISTS unaccent;` trên DB kiểm thử.
2. Cài `python -m pip install -r requirements-postgres.txt`, thiết lập biến môi trường `SMART_STUDY_SEARCH_POSTGRES_DSN` (không ghi secret vào tài liệu/Git). Dùng tài khoản read-only cho truy vấn.
3. Chạy `python app_search.py` và đăng nhập qua DB tài khoản #16; trạng thái API báo `postgresql-fts`. Kiểm thử tương thích schema thực tế, truy vấn tiếng Việt, snippet và hiệu năng với dữ liệu thật trước khi nghiệm thu. Hiện truy vấn tính véc-tơ tức thời, phân trang tại ứng dụng; production cần xem xét index và phân trang DB.
4. Liên kết với #17/#18/#27 sau khi các module liên quan hoàn thành. Chưa tích hợp môi trường triển khai hoặc kiểm thử UAT với thành viên.

## Kiểm thử

Chạy `python -m unittest -v test_search` trong thư mục này, sau khi cài dependency của #16.
15 ca kiểm thử gồm tiếng Việt, tiêu đề/mô tả, nội dung trích xuất, môn/chủ đề, trạng thái duyệt, không kết quả, query sai, SQL injection, phân trang, điểm xếp hạng, xác thực/thu hồi token, facets/HTML, cập nhật trạng thái dữ liệu, đường dẫn API tương thích, tài khoản bị khóa.

Kết quả ngày 29/12/2026: **15/15 ca API/SQLite PASS**. Kiểm tra cú pháp Python và JavaScript PASS. Môi trường kiểm thử Linux thiếu package bcrypt cho Python 3.12 nên dùng cờ test-only `SMART_STUDY_TEST_CRYPT=1` của #16 (bcrypt qua thư viện crypt hệ điều hành); khi chạy bình thường phải cài bcrypt. Kiểm thử trình duyệt tự động chưa chạy được do Chromium của môi trường không khởi động; cần chạy UAT UI trên máy thành viên. PostgreSQL chưa được kết nối/kiểm thử.

## Nghiệm thu

- [x] Mã nguồn, API và dữ liệu mẫu tách riêng, không sửa module #16.
- [x] Kiểm thử API/SQLite và cú pháp.
- [ ] Review độc lập bởi thành viên được phân công.
- [ ] UAT giao diện và kiểm thử tích hợp PostgreSQL trên DB thực tế.
- [ ] Sau review, cập nhật trạng thái Issue/Projects, đóng issue bằng Closes #20 hoặc xác nhận nghiệm thu thực tế.

Refs #20
