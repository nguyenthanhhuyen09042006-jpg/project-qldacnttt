# WBS 3.4 – THIẾT KẾ API VÀ LUỒNG XỬ LÝ TÌM KIẾM, GỢI Ý

## 1. Thông tin chung

- **Mã WBS:** `3.4` (Giai đoạn `3.0 – Thiết kế hệ thống`)
- **GitHub Issue:** `#13`
- **Đề tài:** Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên.
- **Nhóm thực hiện:** Nhóm 05 – 66HTTT2 (`nhom05-66httt2`)
- **Phân công (RACI):** Trần Viết Hưng (A/R), Vũ Thu Thủy (C), Bùi Đình Quang Khải (C), Nguyễn Thanh Huyền (I)
- **Tài liệu đầu vào:** `WBS 2.2` (`#7`), `WBS 2.3` (`#8`), `WBS 2.4` (`#9`), `WBS 3.1` (`#10`), `WBS 3.2` (`#11`), `WBS 3.3` (`#12`)

## 2. Quy ước chung

| Nội dung | Quy ước |
| :--- | :--- |
| Địa chỉ gốc | `http://localhost:8000/api/v1` |
| Kiểu dữ liệu | JSON (UTF-8). Riêng tải file dùng `multipart/form-data` |
| Đăng nhập | Gửi header `Authorization: Bearer <token>` (JWT) |
| Vai trò | `student`, `admin` |
| Trạng thái tài liệu (`approval_status`) | `pending` (chờ duyệt), `approved` (đã duyệt), `rejected` (từ chối), `flagged` (không đọc được chữ) |
| Phân trang | `?page=1&page_size=10` (tối đa 50) |
| Thời gian | Dạng ISO 8601, ví dụ `2026-12-16T09:00:00+07:00` |

**Khung phản hồi thành công:**

```json
{ "success": true, "data": {}, "message": "OK" }
```

**Khung phản hồi lỗi:**

```json
{ "success": false, "error": { "code": "FILE_TOO_LARGE", "message": "File vượt quá 20 MB" } }
```

Các ví dụ ở mục 4 chỉ ghi phần `data`.

## 3. Danh sách API

Cột "Quyền": **Công khai** = không cần đăng nhập; **SV** = đã đăng nhập; **Chủ** = người tải tài liệu; **Admin** = quản trị viên.

### 3.1. Tài khoản và hồ sơ (FR-01)

| Phương thức | Đường dẫn | Chức năng | Quyền |
| :---: | :--- | :--- | :---: |
| POST | `/auth/register` | Đăng ký | Công khai |
| POST | `/auth/login` | Đăng nhập bằng email hoặc MSSV | Công khai |
| POST | `/auth/logout` | Đăng xuất (phía giao diện xóa token) | SV |
| GET | `/users/me` | Xem hồ sơ | SV |
| PUT | `/users/me` | Sửa `full_name`, `student_code`, `class_name` | SV |
| PUT | `/users/me/password` | Đổi mật khẩu | SV |
| PUT | `/users/me/interests` | Chọn môn học, chủ đề quan tâm | SV |
| GET | `/users/me/search-history` | Xem lịch sử tìm kiếm | SV |

### 3.2. Tài liệu và danh mục (FR-02, FR-03)

| Phương thức | Đường dẫn | Chức năng | Quyền |
| :---: | :--- | :--- | :---: |
| POST | `/documents` | Tải tài liệu lên | SV |
| GET | `/documents` | Danh sách tài liệu đã duyệt (lọc `course_id`, `topic_id`) | SV |
| GET | `/documents/mine` | Tài liệu của tôi (mọi trạng thái) | SV |
| GET | `/documents/{id}` | Xem chi tiết | SV |
| GET | `/documents/{id}/preview` | Xem trước file PDF | SV |
| GET | `/documents/{id}/download` | Tải xuống | SV |
| PUT | `/documents/{id}` | Sửa tiêu đề, mô tả, môn, chủ đề | Chủ, Admin |
| DELETE | `/documents/{id}` | Xóa tài liệu | Chủ, Admin |
| GET | `/courses` | Danh sách môn học | SV |
| GET | `/topics` | Danh sách chủ đề | SV |

Tài liệu chưa duyệt chỉ có Chủ và Admin xem được. Xem trước ở MVP chỉ hỗ trợ PDF; DOCX và PPTX thì tải về.

### 3.3. Tìm kiếm và gợi ý (FR-04, FR-05, FR-06)

| Phương thức | Đường dẫn | Chức năng | WBS | Quyền |
| :---: | :--- | :--- | :---: | :---: |
| GET | `/search/keyword` | Tìm theo từ khóa và bộ lọc | `4.3.1` | SV |
| POST | `/search/semantic` | Tìm bằng câu hỏi tự nhiên, xếp theo độ liên quan | `4.3.2`, `4.3.3` | SV |
| GET | `/recommendations` | Gợi ý cho trang chủ | `4.4` | SV |
| GET | `/documents/{id}/related` | Gợi ý tài liệu liên quan | `4.4.1` | SV |

### 3.4. Quản trị (FR-07)

| Phương thức | Đường dẫn | Chức năng | Quyền |
| :---: | :--- | :--- | :---: |
| GET | `/admin/users` | Danh sách tài khoản | Admin |
| PATCH | `/admin/users/{id}` | Đổi vai trò, khóa hoặc mở tài khoản | Admin |
| GET | `/admin/documents?approval_status=pending` | Danh sách tài liệu cần xử lý | Admin |
| POST | `/admin/documents/{id}/approve` | Duyệt tài liệu | Admin |
| POST | `/admin/documents/{id}/reject` | Từ chối (kèm lý do) | Admin |
| POST | `/admin/courses`, `/admin/topics` | Thêm môn học, chủ đề | Admin |
| PUT, DELETE | `/admin/courses/{id}`, `/admin/topics/{id}` | Sửa, xóa danh mục | Admin |
| POST | `/admin/index/rebuild` | Tạo lại chỉ mục FAISS từ CSDL | Admin |

Không xóa được môn học hoặc chủ đề đang có tài liệu (trả lỗi `409`).

## 4. Ví dụ Request / Response

### 4.1. Đăng ký và đăng nhập

```json
// POST /auth/register
{ "full_name": "Nguyễn Văn A", "student_code": "2251000001", "class_name": "66HTTT2",
  "email": "a@example.edu.vn", "password": "MatKhau123" }

// 201
{ "user_id": 12, "role": "student" }
```

```json
// POST /auth/login
{ "login": "2251000001", "password": "MatKhau123" }

// 200
{ "access_token": "eyJhbGciOi...", "token_type": "bearer", "expires_in": 3600,
  "user": { "id": 12, "full_name": "Nguyễn Văn A", "role": "student" } }
```

### 4.2. Chọn môn học và chủ đề quan tâm

```json
// PUT /users/me/interests
{ "course_ids": [1, 3], "topic_ids": [5, 8] }
```

### 4.3. Tải tài liệu lên

`POST /documents` (`multipart/form-data`)

| Trường | Bắt buộc | Ghi chú |
| :--- | :---: | :--- |
| `file` | Có | PDF, DOCX, PPTX; tối đa 20 MB |
| `title` | Có | Tối đa 200 ký tự |
| `description` | Không | Tối đa 1000 ký tự |
| `course_id` | Có | Mã môn học |
| `topic_ids` | Có | Một hoặc nhiều chủ đề |

```json
// 201
{ "id": 45, "title": "Chuẩn hóa cơ sở dữ liệu", "approval_status": "pending", "chunk_count": 32 }

// 201 – file scan, không đọc được chữ
{ "id": 46, "title": "Đề thi scan", "approval_status": "flagged", "chunk_count": 0,
  "warning": "Không đọc được chữ trong file. Quản trị viên sẽ kiểm tra." }
```

### 4.4. Tìm theo từ khóa

`GET /search/keyword?q=chuẩn hóa&course_id=1&page=1&page_size=10`

```json
{ "total": 1, "page": 1, "page_size": 10,
  "items": [
    { "id": 45, "title": "Chuẩn hóa cơ sở dữ liệu", "course": "Cơ sở dữ liệu",
      "topics": ["Chuẩn hóa"], "score": 1.0 }
  ] }
```

### 4.5. Tìm kiếm ngữ nghĩa

```json
// POST /search/semantic
{ "query": "làm sao thiết kế bảng để tránh dư thừa dữ liệu",
  "course_id": 1, "topic_id": null, "top_k": 10 }

// 200
{ "total": 1,
  "items": [
    { "id": 45, "title": "Chuẩn hóa cơ sở dữ liệu", "course": "Cơ sở dữ liệu",
      "semantic_score": 0.72, "keyword_score": 0.40, "final_score": 0.62,
      "snippet": "Chuẩn hóa là quá trình tách bảng nhằm giảm dư thừa..." }
  ] }
```

Không có kết quả thì trả `200` với `items` rỗng, không coi là lỗi.

### 4.6. Gợi ý

`GET /recommendations?limit=5`

```json
{ "items": [
    { "id": 51, "title": "Bài tập dạng chuẩn 3NF", "course": "Cơ sở dữ liệu",
      "score": 0.81, "reason": "Cùng môn bạn đang theo dõi" }
  ] }
```

### 4.7. Duyệt và từ chối

```json
// POST /admin/documents/45/approve  → 200
{ "id": 45, "approval_status": "approved" }

// POST /admin/documents/46/reject
{ "reason": "File scan, không đọc được chữ" }
```

## 5. Luồng xử lý

### 5.1. Tải lên, trích xuất và tạo Embedding

```mermaid
flowchart TB
    A[SV gửi file và thông tin] --> B{Đúng loại và dung lượng?}
    B -- Không --> X[Trả lỗi]
    B -- Có --> C[Lưu file, lấy chữ, làm sạch]
    C --> D{Đọc được chữ?}
    D -- Không --> E[Lưu trạng thái flagged]
    D -- Có --> F[Chia đoạn, lưu trạng thái pending]
    F --> G{Admin duyệt?}
    E --> G
    G -- Từ chối --> H[rejected]
    G -- Duyệt file có chữ --> I[Tạo vector cho từng đoạn]
    I --> J[Thêm vào FAISS, đổi thành approved]
```

- Chia đoạn khoảng **80 từ, gối nhau 20 từ** (theo `WBS 3.1`, vì mô hình chỉ đọc 128 token đầu).
- Mô hình: `paraphrase-multilingual-MiniLM-L12-v2`, vector 384 chiều, chuẩn hóa độ dài bằng 1.
- Dùng `IndexIDMap(IndexFlatIP)`, mã vector = `document_embeddings.id`, để xóa được đúng vector.
- File `flagged` không có chữ nên không duyệt thành `approved` được (trả lỗi `409`).
- Xóa tài liệu: xóa vector, xóa đoạn, xóa file.
- Sửa tiêu đề, mô tả hoặc môn của tài liệu đã duyệt: tạo lại vector.

### 5.2. Tìm kiếm ngữ nghĩa

```mermaid
sequenceDiagram
    actor SV
    participant API as FastAPI
    participant VEC as FAISS
    participant DB as CSDL
    SV->>API: POST /search/semantic
    API->>API: Kiểm tra và tạo vector câu hỏi
    API->>VEC: Lấy 50 đoạn gần nhất
    VEC-->>API: Mã đoạn và điểm
    API->>DB: Lấy tài liệu approved, lọc môn và chủ đề
    API->>API: Gộp theo tài liệu, tính điểm, xếp hạng
    API->>DB: Lưu lịch sử tìm kiếm
    API-->>SV: Top K tài liệu kèm đoạn trích
```

- `semantic_score` = điểm cao nhất trong các đoạn của tài liệu (số âm tính là 0).
- Bỏ tài liệu có `semantic_score < 0.25`.
- `keyword_score` = số từ của câu hỏi có trong tài liệu / tổng số từ của câu hỏi.
- `final_score = 0.7 × semantic_score + 0.3 × keyword_score`.
- Nếu lọc xong còn ít hơn `top_k`, lấy thêm đoạn từ FAISS rồi lọc lại.

### 5.3. Gợi ý tài liệu

```mermaid
flowchart TB
    A[Yêu cầu gợi ý] --> B[Lấy tài liệu approved]
    B --> C{Có môn, chủ đề hoặc lịch sử?}
    C -- Không --> D[Trả tài liệu đã duyệt mới nhất]
    C -- Có --> E[Tính điểm theo dữ liệu đang có]
    E --> F[Bỏ trùng, bỏ tài liệu đang xem]
    F --> G[Trả Top N kèm lý do]
    D --> F
```

`score = 0.35 × S_course + 0.25 × S_topic + 0.40 × S_history`

| Thành phần | Cách tính |
| :--- | :--- |
| `S_course` | 1 nếu tài liệu thuộc môn đang theo dõi, ngược lại 0 |
| `S_topic` | Số chủ đề chung / tổng số chủ đề của cả hai (Jaccard) |
| `S_history` | Độ giống giữa vector tài liệu (đoạn cao nhất) và vector lịch sử |

- **Vector lịch sử:** lấy tối đa 5 câu tìm gần nhất trong 14 ngày, câu mới có trọng số lớn hơn (`α = 0.8`: 1; 0.8; 0.64...), cộng lại rồi chuẩn hóa.
- **Thiếu dữ liệu:** chỉ tính phần đang có và chia lại trọng số. Ví dụ chưa có lịch sử thì môn = 0.58, chủ đề = 0.42.
- **Tài liệu liên quan** (`/documents/{id}/related`): lấy tài liệu cùng môn, xếp theo độ giống vector với tài liệu đang xem.

## 6. Kiểm tra dữ liệu và xử lý lỗi

| Mã HTTP | Mã lỗi | Khi nào | Cách xử lý |
| :---: | :--- | :--- | :--- |
| 400 | `UNSUPPORTED_FILE` | File không phải PDF, DOCX, PPTX | Báo loại file được phép |
| 400 | `CORRUPTED_FILE` | File hỏng, không mở được | Không lưu, yêu cầu tải lại |
| 401 | `UNAUTHORIZED` | Thiếu hoặc hết hạn token, sai mật khẩu | Yêu cầu đăng nhập lại |
| 403 | `FORBIDDEN` | Không đủ quyền, tài khoản bị khóa | Từ chối |
| 404 | `NOT_FOUND` | Không có dữ liệu, hoặc không được xem | Báo không tìm thấy |
| 409 | `DUPLICATE` | Trùng email hoặc MSSV | Yêu cầu nhập khác |
| 409 | `CONFLICT` | Thao tác không hợp với trạng thái hiện tại | Báo lý do |
| 413 | `FILE_TOO_LARGE` | File lớn hơn 20 MB | Yêu cầu chọn file nhỏ hơn |
| 422 | `VALIDATION_ERROR` | Thiếu hoặc sai dữ liệu nhập | Chỉ ra trường bị sai |
| 500 | `SERVER_ERROR` | Lỗi hệ thống | Ghi log, không trả chi tiết lỗi ra ngoài |

**Quy tắc kiểm tra đầu vào:**

- Email đúng định dạng; mật khẩu ít nhất 8 ký tự, được băm bằng bcrypt.
- Câu tìm kiếm từ 2 đến 500 ký tự; `top_k` từ 1 đến 20.
- Kiểm tra cả đuôi file và nội dung file; tên file lưu do máy chủ tự đặt.
- Nếu FAISS lỗi khi tìm ngữ nghĩa, trả kết quả tìm từ khóa kèm cảnh báo.

## 7. Liên hệ với kiến trúc và CSDL

### 7.1. API dùng bảng nào (theo `WBS 3.2`)

| Nhóm API | Bảng dữ liệu |
| :--- | :--- |
| `/auth`, `/users` | `users`, `search_history` |
| `/documents`, `/courses`, `/topics` | `documents`, `document_topics`, `courses`, `topics`, `document_embeddings` |
| `/search` | `documents`, `document_topics`, `document_embeddings`, `search_history` |
| `/recommendations` | `documents`, `document_topics`, `search_history` |
| `/admin` | `users`, `documents`, `courses`, `topics` |

Tên trường trong API giống tên cột. Riêng `topic_ids` được lưu qua bảng `document_topics`, `uploader_id` lấy từ token, `file_path` và `file_type` do máy chủ tự ghi.

### 7.2. Phần đề xuất bổ sung cho `WBS 3.2`

| Bảng | Cần thêm | Dùng để làm gì |
| :--- | :--- | :--- |
| `users` | `password_hash` | Đăng nhập |
| Bảng mới `user_courses` | `user_id`, `course_id` | Lưu môn đang theo dõi, gợi ý theo môn |
| Bảng mới `user_topics` | `user_id`, `topic_id` | Lưu chủ đề quan tâm, gợi ý theo chủ đề |
| `document_embeddings` | `id`, `chunk_text` | Xóa đúng vector trong FAISS, hiện đoạn trích |
| `documents` | `reject_reason` | Lưu lý do từ chối |
