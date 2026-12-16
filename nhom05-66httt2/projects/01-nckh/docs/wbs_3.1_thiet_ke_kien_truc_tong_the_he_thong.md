# WBS 3.1 – THIẾT KẾ KIẾN TRÚC TỔNG THỂ HỆ THỐNG

## 1. Thông tin chung

- **Mã WBS:** `3.1` (Giai đoạn `3.0 – Thiết kế hệ thống`)
- **GitHub Issue liên kết:** `#10` (`[WBS 3.1] Thiết kế kiến trúc tổng thể hệ thống`)
- **Đề tài NCKH:** Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên.
- **Nhóm thực hiện:** Nhóm 05 – 66HTTT2 (`nhom05-66httt2`)
- **Người thực hiện thiết kế:** Trần Viết Hưng (`tviethung786-del`)
- **Tài liệu đầu vào & kế thừa:** [02_tuyen_bo_pham_vi.md](../01-pham-vi-du-an/02_tuyen_bo_pham_vi.md), kết quả khảo sát ([WBS 2.1](./wbs_2.1_khao_sat_nhu_cau_quan_ly_va_tim_kiem_tai_lieu_cua_sinh_vien.md)), nghiên cứu NLP ([WBS 2.2](./wbs_2.2_nghien_cuu_nlp_embedding_va_semantic_search.md)) và phương pháp gợi ý ([WBS 2.3](./wbs_2.3_nghien_cuu_phuong_phap_goi_y.md)), đặc tả yêu cầu (`WBS 2.4` / `#9`), wireframe ([WBS 3.3](./wbs_3.3_ui_ux_wireframe.md)); làm cơ sở cho thiết kế CSDL (`WBS 3.2` / `#11`), thiết kế API (`WBS 3.4` / `#13`) và lập trình các module (`WBS 4.x`).

## 2. Mục tiêu và nguyên tắc thiết kế

Tài liệu này cho biết hệ thống gồm những phần nào, mỗi phần làm gì và các phần nói chuyện với nhau ra sao.

- **Đơn giản:** đủ cho bản MVP, nhóm 4 người làm được.
- **Chi phí 0 VNĐ:** chỉ dùng công cụ miễn phí, mã nguồn mở.
- **Chạy được trên laptop** 8–16 GB RAM, không cần GPU.
- **Dễ chia việc:** giao diện, xử lý và dữ liệu tách riêng.

## 3. Người dùng hệ thống

| Người dùng | Việc được làm |
| :--- | :--- |
| **Sinh viên** | Đăng ký, đăng nhập, sửa hồ sơ, tải lên, xem, tải xuống, tìm kiếm, nhận gợi ý |
| **Quản trị viên** | Quản lý tài khoản, vai trò, danh mục môn học/chủ đề, duyệt tài liệu |

## 4. Kiến trúc tổng thể

Hệ thống theo mô hình **Client – Server**, chia 3 tầng. Backend là **một ứng dụng FastAPI duy nhất**, chia thành nhiều module (không dùng microservice để tránh phức tạp).

```mermaid
flowchart TB
    SV[Sinh viên] --> FE
    QT[Quản trị viên] --> FE

    subgraph T1[Tầng giao diện]
        FE[ReactJS Web App]
    end

    subgraph T2[Tầng xử lý - FastAPI]
        AUTH[Tài khoản và phân quyền]
        DOC[Quản lý tài liệu]
        SEARCH[Tìm kiếm]
        REC[Gợi ý]
        ADMIN[Quản trị]
        NLP[Xử lý NLP và Embedding]
    end

    subgraph T3[Tầng dữ liệu]
        DB[(PostgreSQL)]
        FILE[(Thư mục lưu file)]
        VEC[(Chỉ mục FAISS)]
    end

    FE -- HTTP/JSON --> AUTH
    FE --> DOC
    FE --> SEARCH
    FE --> REC
    FE --> ADMIN

    DOC --> NLP
    SEARCH --> NLP
    REC --> VEC
    SEARCH --> VEC
    NLP --> VEC

    AUTH --> DB
    DOC --> DB
    DOC --> FILE
    SEARCH --> DB
    REC --> DB
    ADMIN --> DB
```

## 5. Công nghệ định hướng / lựa chọn thiết kế cho MVP

> **Lưu ý trạng thái:** Các công nghệ dưới đây là phương án thiết kế và định hướng thống nhất cho phiên bản MVP (`0 VNĐ`), hiện **chưa phải công nghệ đã triển khai mã nguồn thực tế** trong repository.

| Thành phần | Công nghệ định hướng thiết kế | Lý do chọn |
| :--- | :--- | :--- |
| Giao diện | `ReactJS + Vite`, `react-router-dom`, `fetch`, `Bootstrap`, `iframe` (xem PDF) | Chia được thành nhiều phần nhỏ, nhẹ và dễ triển khai ở mức MVP |
| Backend | `Python (>= 3.10)`, `FastAPI`, `SQLAlchemy 2.x`, `Pydantic v2` | Dùng chung môi trường Python với NLP, kiểm tra schema và tự tạo tài liệu OpenAPI |
| CSDL & Tìm từ khóa | `PostgreSQL` (driver `psycopg2-binary`), `PostgreSQL Full-Text Search + unaccent` | Miễn phí, lưu dữ liệu quan hệ tốt và hỗ trợ tìm kiếm từ khóa tiếng Việt không cần `rank-bm25` |
| Tìm vector | `FAISS` (`IndexFlatIP`) + Cosine Similarity | Nhanh, cài đặt đơn giản trong Python |
| Mô hình Embedding | `Sentence-BERT` (`paraphrase-multilingual-MiniLM-L12-v2`, 384 chiều) | Nhẹ, hiểu cả tiếng Việt và tiếng Anh |
| Đọc file | `PyMuPDF`, `python-docx`, `python-pptx` | Đọc được lớp văn bản của PDF, DOCX, PPTX |
| Lưu file | Thư mục trên máy chủ (`backend/storage/`) | Đủ cho 40–60 tài liệu mẫu MVP |
| Đăng nhập | `PyJWT`, mật khẩu băm bằng `bcrypt` | Xác thực stateless và bảo vệ mật khẩu tiêu chuẩn |

**Phương án dự phòng:** nếu cài `PostgreSQL` hoặc `FAISS` gặp lỗi môi trường trên máy demo, dùng **`SQLite + NumPy`**.

## 6. Nhiệm vụ của từng module

| Module | Nhiệm vụ | WBS |
| :--- | :--- | :---: |
| Tài khoản và phân quyền | Đăng ký, đăng nhập, hồ sơ, kiểm tra quyền | `4.1` |
| Quản lý tài liệu | Tải lên, phân loại, xem, tải xuống, sửa, xóa | `4.2` |
| Xử lý NLP | Lấy chữ từ file, làm sạch, chia đoạn, tạo vector | `4.2`, `4.3` |
| Tìm kiếm | Tìm theo từ khóa, câu hỏi tự nhiên, mức độ liên quan | `4.3` |
| Gợi ý | Gợi ý theo môn học, chủ đề, lịch sử tìm kiếm | `4.4` |
| Quản trị | Quản lý tài khoản, vai trò, danh mục, duyệt tài liệu | `4.5` |

## 7. Luồng xử lý chính

### 7.1. Tải lên và duyệt tài liệu

```mermaid
sequenceDiagram
    actor SV as Sinh viên
    actor QT as Quản trị viên
    participant BE as Backend
    participant DB as PostgreSQL
    participant VEC as FAISS

    SV->>BE: Tải file, chọn môn học và chủ đề
    BE->>BE: Kiểm tra loại file, dung lượng
    BE->>BE: Lấy chữ, làm sạch, chia đoạn
    BE->>DB: Lưu thông tin (trạng thái pending)
    BE-->>SV: Báo đang chờ duyệt
    QT->>BE: Duyệt tài liệu
    BE->>BE: Tạo vector cho từng đoạn
    BE->>VEC: Thêm vector vào chỉ mục
    BE->>DB: Đổi trạng thái thành approved
```

- Chỉ tài liệu `approved` mới có trong chỉ mục FAISS.
- Khi xóa hoặc gỡ tài liệu, phải xóa luôn vector của nó.
- File không lấy được chữ (file scan) thì báo lỗi cho người tải.

**Lưu ý về chia đoạn (Chunking):** Mô hình `paraphrase-multilingual-MiniLM-L12-v2` mặc định giới hạn **`128 token`** đầu vào cho mỗi đoạn, phần vượt quá sẽ bị cắt. Vì vậy, thiết kế áp dụng chia đoạn thử nghiệm khoảng **`80–100 token`**, **`overlap 10–20 token`**, và phải **kiểm tra trực tiếp giới hạn tokenizer của model Embedding** trước khi xác nhận thông số cuối cùng khi lập trình.

### 7.2. Tìm kiếm ngữ nghĩa

```mermaid
flowchart LR
    A[Nhập câu hỏi] --> B[Tạo vector câu hỏi]
    B --> C[Tìm đoạn gần nhất trong FAISS]
    C --> D[Gộp đoạn theo tài liệu, lấy điểm cao nhất]
    D --> E[Lọc theo môn, chủ đề, bỏ điểm thấp]
    E --> F[Trả kết quả và lưu lịch sử]
```

- Ngưỡng điểm tối thiểu ban đầu: `0.25` (chỉnh lại khi kiểm thử).
- Tìm kiếm từ khóa (`4.3.1`) dùng **`PostgreSQL Full-Text Search + unaccent`** (không dùng `rank-bm25` trong MVP). Có thể kết hợp hai kết quả: `Điểm = 0.7 × ngữ nghĩa + 0.3 × từ khóa` (hai điểm cùng chuẩn hóa về thang `0–1`).

### 7.3. Gợi ý tài liệu

`Điểm gợi ý = 0.35 × môn học + 0.25 × chủ đề + 0.40 × lịch sử tìm kiếm`

- Người dùng mới chưa có lịch sử: chỉ tính môn học và chủ đề.
- Người dùng chưa chọn gì: hiện tài liệu được tải nhiều.
- Không gợi ý lại tài liệu đang xem.

## 8. Dữ liệu chính (chi tiết ở WBS 3.2)

| Nhóm dữ liệu | Nội dung |
| :--- | :--- |
| Người dùng | Tài khoản, vai trò, môn đang theo dõi, chủ đề quan tâm |
| Tài liệu | Tên, mô tả, đường dẫn file, người đăng, trạng thái |
| Danh mục | Môn học, chủ đề |
| Đoạn văn bản | Nội dung đoạn, mã tài liệu, mã vector |
| Lịch sử | Câu đã tìm, tài liệu đã xem, thời gian |

## 9. Yêu cầu phi chức năng (mức đề xuất)

| Yêu cầu | Mục tiêu |
| :--- | :--- |
| Tốc độ tìm kiếm | Dưới 500 ms |
| Tốc độ gợi ý | Dưới 100 ms |
| Bảo mật | Băm mật khẩu, kiểm tra quyền ở Backend, giới hạn loại và dung lượng file |
| Dễ dùng | Giao diện theo wireframe `WBS 3.3` |
| Dễ bảo trì | Mỗi module một thư mục riêng |

## 10. Triển khai và cấu trúc thư mục

MVP chạy trên **một laptop**: ReactJS (cổng 3000), FastAPI (cổng 8000), PostgreSQL (cổng 5432).

```text
source/
├── frontend/          # Giao diện ReactJS
└── backend/
    ├── app/
    │   ├── api/       # Nhận yêu cầu và trả kết quả
    │   ├── services/  # Xử lý nghiệp vụ
    │   ├── nlp/       # Đọc file, chia đoạn, tạo vector
    │   └── models/    # Bảng dữ liệu
    └── storage/       # File tài liệu và chỉ mục FAISS
```

## 11. Rủi ro và cách xử lý

| Rủi ro | Cách xử lý |
| :--- | :--- |
| Chỉ một người nắm Backend và NLP | Tổ chức 1 buổi hướng dẫn cho Huyền và Khải |
| Tạo vector chậm trên CPU | Tạo trước, hoặc dùng Google Colab |
| Dữ liệu CSDL và FAISS bị lệch nhau | Viết sẵn chức năng tạo lại chỉ mục từ CSDL |
| Kết quả tiếng Việt chưa tốt | So sánh thêm với `vietnamese-bi-encoder` ở `WBS 5.3` |

## 12. Tiêu chí nghiệm thu

- [ ] Có sơ đồ kiến trúc tổng thể và mô tả các module.
- [ ] Có luồng xử lý tải lên, tìm kiếm, gợi ý.
- [ ] Công nghệ phù hợp phạm vi MVP và chi phí 0 VNĐ.
- [ ] Khớp với bản đặc tả yêu cầu `WBS 2.4`.
- [ ] Tệp được lưu đúng thư mục và được nhóm kiểm tra.