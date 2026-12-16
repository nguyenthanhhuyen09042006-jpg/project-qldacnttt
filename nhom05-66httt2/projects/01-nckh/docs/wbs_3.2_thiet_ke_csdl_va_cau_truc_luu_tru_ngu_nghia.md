# WBS 3.2 – THIẾT KẾ CƠ SỞ DỮ LIỆU VÀ CẤU TRÚC LƯU TRỮ NGỮ NGHĨA

## 1. Thông tin chung

- **Mã WBS:** `3.2` (Giai đoạn `3.0 – Thiết kế hệ thống và Dữ liệu`)
- **GitHub Issue liên kết:** `#11` (`[WBS 3.2] Thiết kế cơ sở dữ liệu và cấu trúc lưu trữ ngữ nghĩa`)
- **Đề tài NCKH:** Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên.
- **Nhóm thực hiện:** Nhóm 05 – 66HTTT2 (`nhom05-66httt2`)
- **Người thực hiện thiết kế (`R`):** Bùi Đình Quang Khải (`qkhai2512`)
- **Người chịu trách nhiệm cuối (`A`):** Trần Viết Hưng (`tviethung786-del`)
- **Tài liệu đối chiếu:**
  - Kiến trúc tổng thể: [WBS 3.1](./wbs_3.1_thiet_ke_kien_truc_tong_the_he_thong.md) (`#10`)
  - Thiết kế giao diện: [WBS 3.3](./wbs_3.3_ui_ux_wireframe.md) (`#12`)
  - Phương pháp gợi ý: [WBS 2.3](./wbs_2.3_nghien_cuu_phuong_phap_goi_y.md) (`#8`)
  - Nguồn lực & định mức MVP: [01_co_cau_va_nang_luc_nguon_luc.md](../03-uoc-luong-nguon-luc/01_co_cau_va_nang_luc_nguon_luc.md), [02_bang_uoc_luong_pert_wbs.md](../03-uoc-luong-nguon-luc/02_bang_uoc_luong_pert_wbs.md) (`Estimate: 5.0 giờ`)

---

## 2. Mục tiêu và nguyên tắc thiết kế dữ liệu

- **Phù hợp kiến trúc 3 tầng (WBS 3.1):** Tách biệt dữ liệu có cấu trúc trong **PostgreSQL** (dự phòng: **SQLite**), tệp tài liệu gốc trong thư mục `backend/storage/files/` và chỉ mục vector ngữ nghĩa trong **FAISS** (`IndexFlatIP`, dự phòng: NumPy).
- **Đảm bảo toàn vẹn và chuẩn hóa (3NF):** Tránh dư thừa dữ liệu giữa người dùng, môn học, chủ đề và tài liệu; sử dụng khóa ngoại và ràng buộc kiểm tra trạng thái rõ ràng.
- **Đồng bộ chặt giữa CSDL và FAISS:** Chỉ các tài liệu đã kiểm duyệt (`approval_status = 'approved'`) mới được đưa vào chỉ mục tìm kiếm ngữ nghĩa và gợi ý.
- **Tối ưu cho phần cứng MVP (`0 VNĐ`):** Dung lượng dữ liệu và chỉ mục vector gọn nhẹ, chạy mượt trên laptop `8–16 GB RAM`.

---

## 3. Sơ đồ quan hệ thực thể (ERD)

```mermaid
erDiagram
    USERS ||--o{ DOCUMENTS : "tai_len (uploader_id)"
    USERS ||--o{ USER_COURSES : "theo_doi"
    COURSES ||--o{ USER_COURSES : "duoc_theo_doi"
    USERS ||--o{ USER_TOPICS : "quan_tam"
    TOPICS ||--o{ USER_TOPICS : "duoc_quan_tam"
    COURSES ||--o{ DOCUMENTS : "thuoc_mon"
    DOCUMENTS ||--o{ DOCUMENT_TOPICS : "co_chu_de"
    TOPICS ||--o{ DOCUMENT_TOPICS : "gan_cho"
    DOCUMENTS ||--o{ DOCUMENT_CHUNKS : "tach_doan"
    USERS ||--o{ SEARCH_HISTORY : "truy_van"
    USERS ||--o{ VIEW_HISTORY : "tuong_tac"
    DOCUMENTS ||--o{ VIEW_HISTORY : "duoc_xem_tai"

    USERS {
        bigint id PK
        varchar full_name
        varchar email UK
        varchar student_code
        varchar class_name
        varchar password_hash
        varchar role
        boolean is_active
        timestamp created_at
    }

    COURSES {
        bigint id PK
        varchar course_code UK
        varchar course_name
        varchar department
    }

    TOPICS {
        bigint id PK
        varchar topic_name UK
        text description
    }

    DOCUMENTS {
        bigint id PK
        varchar title
        text description
        varchar file_path
        varchar file_type
        bigint file_size_bytes
        bigint course_id FK
        bigint uploader_id FK
        varchar approval_status
        int download_count
        timestamp created_at
        timestamp approved_at
    }

    DOCUMENT_CHUNKS {
        bigint id PK
        bigint document_id FK
        int chunk_index
        text chunk_text
        int token_count
        bigint faiss_vector_id UK
    }

    SEARCH_HISTORY {
        bigint id PK
        bigint user_id FK
        text query_text
        varchar search_mode
        int result_count
        timestamp created_at
    }

    VIEW_HISTORY {
        bigint id PK
        bigint user_id FK
        bigint document_id FK
        varchar action_type
        timestamp created_at
    }
```

---

## 4. Chi tiết lược đồ các bảng PostgreSQL

### 4.1. Nhóm quản lý người dùng và sở thích (`WBS 4.1`, `WBS 3.3` mục 3.5)

| Tên bảng | Cột chính | Kiểu dữ liệu & Ràng buộc | Mô tả nghiệp vụ |
| :--- | :--- | :--- | :--- |
| **`users`** | `id` | `BIGSERIAL PRIMARY KEY` | Khóa chính tài khoản |
| | `full_name` | `VARCHAR(120) NOT NULL` | Họ và tên sinh viên / quản trị viên |
| | `email` | `VARCHAR(150) UNIQUE NOT NULL` | Email đăng nhập |
| | `student_code` | `VARCHAR(20) NULL` | Mã sinh viên (dùng cho tài khoản sinh viên) |
| | `class_name` | `VARCHAR(30) NULL` | Lớp sinh hoạt / ngành học |
| | `password_hash` | `VARCHAR(255) NOT NULL` | Mật khẩu đã băm bằng `bcrypt` |
| | `role` | `VARCHAR(20) NOT NULL DEFAULT 'student'` | Giá trị: `'student'` \| `'admin'` |
| | `is_active` | `BOOLEAN NOT NULL DEFAULT TRUE` | Trạng thái hoạt động (khóa/mở bởi Admin ở `WBS 4.5.1`) |
| | `created_at` | `TIMESTAMP NOT NULL DEFAULT NOW()` | Thời điểm tạo tài khoản |
| **`user_courses`** | `user_id`, `course_id` | `BIGINT FK`, `PRIMARY KEY (user_id, course_id)` | Danh sách môn học sinh viên đang theo dõi (`WBS 4.4.1`) |
| **`user_topics`** | `user_id`, `topic_id` | `BIGINT FK`, `PRIMARY KEY (user_id, topic_id)` | Danh sách chủ đề sinh viên quan tâm (`WBS 4.4.2`) |

### 4.2. Nhóm danh mục và quản lý tài liệu (`WBS 4.2`, `WBS 4.5.2–4.5.3`)

| Tên bảng | Cột chính | Kiểu dữ liệu & Ràng buộc | Mô tả nghiệp vụ |
| :--- | :--- | :--- | :--- |
| **`courses`** | `id` | `BIGSERIAL PRIMARY KEY` | Khóa chính môn học |
| | `course_code` | `VARCHAR(30) UNIQUE NOT NULL` | Mã môn học chuẩn hóa (ví dụ: `IT3090`, `QLDA`) |
| | `course_name` | `VARCHAR(150) NOT NULL` | Tên môn học |
| | `department` | `VARCHAR(100) NULL` | Bộ môn / Khoa quản lý |
| **`topics`** | `id` | `BIGSERIAL PRIMARY KEY` | Khóa chính chủ đề |
| | `topic_name` | `VARCHAR(100) UNIQUE NOT NULL` | Tên chủ đề (Giáo trình, Slide, Đề cương, NLP...) |
| | `description` | `TEXT NULL` | Mô tả ngắn hỗ trợ gợi ý ngữ nghĩa |
| **`documents`** | `id` | `BIGSERIAL PRIMARY KEY` | Khóa chính tài liệu |
| | `title` | `VARCHAR(255) NOT NULL` | Tiêu đề tài liệu |
| | `description` | `TEXT NULL` | Mô tả tóm tắt nội dung |
| | `file_path` | `VARCHAR(500) NOT NULL` | Đường dẫn tệp trong `backend/storage/files/` |
| | `file_type` | `VARCHAR(10) NOT NULL` | Định dạng hợp lệ: `'pdf'` \| `'docx'` \| `'pptx'` |
| | `file_size_bytes` | `BIGINT NOT NULL` | Dung lượng tệp (`<= 20 MB`) |
| | `course_id` | `BIGINT NOT NULL REFERENCES courses(id)` | Môn học của tài liệu (`WBS 4.2.2`) |
| | `uploader_id` | `BIGINT NOT NULL REFERENCES users(id)` | Người tải lên tài liệu |
| | `approval_status` | `VARCHAR(20) NOT NULL DEFAULT 'pending'` | Giá trị: `'pending'` \| `'approved'` \| `'rejected'` |
| | `rejection_reason` | `TEXT NULL` | Lý do từ chối khi Admin không duyệt (`WBS 4.5.2`) |
| | `download_count` | `INTEGER NOT NULL DEFAULT 0` | Số lượt tải (hỗ trợ xếp hạng Cold-Start) |
| | `created_at`, `approved_at` | `TIMESTAMP` | Thời điểm tải lên và thời điểm được duyệt |
| **`document_topics`** | `document_id`, `topic_id` | `BIGINT FK`, `PRIMARY KEY (document_id, topic_id)` | Gắn 1 hoặc nhiều chủ đề cho tài liệu |

### 4.3. Nhóm đoạn văn bản và lịch sử tương tác (`WBS 4.3`, `WBS 4.4.3`)

| Tên bảng | Cột chính | Kiểu dữ liệu & Ràng buộc | Mô tả nghiệp vụ |
| :--- | :--- | :--- | :--- |
| **`document_chunks`** | `id` | `BIGSERIAL PRIMARY KEY` | Khóa chính đoạn văn bản |
| | `document_id` | `BIGINT NOT NULL REFERENCES documents(id) ON DELETE CASCADE` | Tài liệu gốc chứa đoạn văn bản |
| | `chunk_index` | `INTEGER NOT NULL` | Thứ tự đoạn trong tài liệu (`0, 1, 2...`) |
| | `chunk_text` | `TEXT NOT NULL` | Nội dung đoạn văn bản đã làm sạch (~80 từ, gối 20 từ) |
| | `token_count` | `INTEGER NOT NULL` | Số token kiểm tra không vượt giới hạn `128 token` |
| | `faiss_vector_id` | `BIGINT UNIQUE NULL` | ID vector tương ứng trong chỉ mục FAISS (`NULL` nếu chưa duyệt) |
| **`search_history`** | `id` | `BIGSERIAL PRIMARY KEY` | Khóa chính lịch sử tìm kiếm |
| | `user_id` | `BIGINT NOT NULL REFERENCES users(id) ON DELETE CASCADE` | Sinh viên thực hiện truy vấn |
| | `query_text` | `TEXT NOT NULL` | Câu hỏi tự nhiên hoặc từ khóa đã nhập |
| | `search_mode` | `VARCHAR(20) NOT NULL DEFAULT 'semantic'` | Giá trị: `'keyword'` \| `'semantic'` |
| | `result_count` | `INTEGER NOT NULL DEFAULT 0` | Số tài liệu trả về |
| | `created_at` | `TIMESTAMP NOT NULL DEFAULT NOW()` | Thời điểm truy vấn (dùng tính suy giảm thời gian ở `WBS 4.4.3`) |
| **`view_history`** | `id` | `BIGSERIAL PRIMARY KEY` | Khóa chính lịch sử xem/tải |
| | `user_id` | `BIGINT NOT NULL REFERENCES users(id) ON DELETE CASCADE` | Sinh viên tương tác |
| | `document_id` | `BIGINT NOT NULL REFERENCES documents(id) ON DELETE CASCADE` | Tài liệu được xem hoặc tải xuống |
| | `action_type` | `VARCHAR(20) NOT NULL` | Giá trị: `'view'` \| `'download'` |
| | `created_at` | `TIMESTAMP NOT NULL DEFAULT NOW()` | Thời điểm tương tác |

**Chỉ mục tối ưu truy vấn (Database Indexes):**
- `idx_documents_status_course` trên `documents(approval_status, course_id)` để lọc nhanh tài liệu đã duyệt theo môn học.
- `idx_chunks_doc_id` trên `document_chunks(document_id)` và `idx_chunks_faiss_id` trên `document_chunks(faiss_vector_id)` để tra ngược nhanh từ kết quả FAISS về tài liệu gốc và đoạn trích dẫn hiển thị trên UI (`WBS 3.3` mục 3.3).
- `idx_search_history_user_time` trên `search_history(user_id, created_at DESC)` để lấy nhanh `K = 5` truy vấn gần nhất cho gợi ý.

---

## 5. Cấu trúc lưu trữ và đồng bộ vector ngữ nghĩa (FAISS)

### 5.1. Tham số mô hình và chỉ mục vector (khớp WBS 3.1)

- **Mô hình Embedding:** `paraphrase-multilingual-MiniLM-L12-v2` (chiều vector `d = 384`).
- **Chuẩn hóa vector:** Thực hiện chuẩn hóa L2 (`normalize_embeddings = True`) trước khi lưu để phép đo tích vô hướng (`IndexFlatIP`) tương đương chính xác với **Cosine Similarity** trong khoảng `[-1, 1]`.
- **Cấu trúc chỉ mục FAISS:** Sử dụng `faiss.IndexIDMap(faiss.IndexFlatIP(384))` lưu tại `backend/storage/faiss.index`, cho phép gán trực tiếp khóa `faiss_vector_id` từ bảng `document_chunks` và hỗ trợ xóa vector theo ID (`remove_ids`) khi gỡ tài liệu.
- **Quy tắc chia đoạn (Chunking):** Trích xuất văn bản từ `PDF` (`PyMuPDF`), `DOCX` (`python-docx`), `PPTX` (`python-pptx`), làm sạch ký tự nhiễu và chia đoạn khoảng **80 từ, gối nhau 20 từ** (đảm bảo nằm trong giới hạn **128 token** của MiniLM).

### 5.2. Cơ chế đồng bộ PostgreSQL và FAISS theo vòng đời tài liệu

1. **Khi sinh viên tải lên (`pending`):** Backend lưu tệp gốc, trích xuất text, chia đoạn và lưu vào `document_chunks` với `faiss_vector_id = NULL`. Chưa đưa vào FAISS.
2. **Khi quản trị viên duyệt (`approved`):** Backend mã hóa từng `chunk_text` thành vector `384` chiều, gán `faiss_vector_id = document_chunks.id`, ghi vào `faiss.index` và cập nhật `documents.approval_status = 'approved'`.
3. **Khi tài liệu bị xóa hoặc gỡ duyệt (`rejected`):** Backend lấy danh sách `faiss_vector_id` thuộc `document_id`, gọi `remove_ids` trên `faiss.index`, lưu lại chỉ mục và đặt `faiss_vector_id = NULL` (hoặc xóa bản ghi).
4. **Phục hồi chống lệch dữ liệu (`rebuild_faiss_index`):** Xây dựng sẵn hàm tiện ích đọc toàn bộ `document_chunks` của các tài liệu đang `approved` để tái tạo lại `faiss.index` sạch sẽ khi cần bảo trì (xử lý rủi ro nêu tại mục 11 của `WBS 3.1`).

---

## 6. Ước lượng dung lượng lưu trữ cho tập mẫu MVP

Căn cứ quy mô nguồn lực tại `03-uoc-luong-nguon-luc/`:

| Thành phần lưu trữ | Quy mô MVP (`40–60` tài liệu) | Dung lượng ước tính | Đánh giá khả thi |
| :--- | :--- | :---: | :--- |
| Tệp gốc (`PDF`, `DOCX`, `PPTX`) | `40–60` tệp (`< 20 MB/tệp`) | `100 – 300 MB` | Đạt chuẩn `< 1 GB` của kế hoạch nguồn lực |
| Dữ liệu bảng PostgreSQL | `~2.000 – 5.000` đoạn `document_chunks` | `< 20 MB` | Truy vấn SQL dưới `10 ms` |
| Chỉ mục vector FAISS (`384 × 4 bytes`) | `~2.000 – 5.000` vector float32 | `3 – 8 MB` RAM | Tìm kiếm Top-K dưới `50 ms` trên CPU laptop |

---

## 7. Tiêu chí nghiệm thu WBS 3.2 (`#11`)

- [x] Có sơ đồ ERD thể hiện đầy đủ các thực thể cốt lõi và mối quan hệ khóa ngoại.
- [x] Đặc tả chi tiết bảng dữ liệu quan hệ đáp ứng đủ 5 nhóm chức năng MVP (`WBS 4.1`–`4.5`).
- [x] Thiết kế rõ cấu trúc lưu trữ vector ngữ nghĩa (`document_chunks` + FAISS `IndexFlatIP` 384 chiều) và cơ chế đồng bộ `pending`/`approved`/`rejected`.
- [x] Đảm bảo tính nhất quán với kiến trúc [WBS 3.1](./wbs_3.1_thiet_ke_kien_truc_tong_the_he_thong.md), wireframe [WBS 3.3](./wbs_3.3_ui_ux_wireframe.md) và định mức nguồn lực `03-uoc-luong-nguon-luc/`.
