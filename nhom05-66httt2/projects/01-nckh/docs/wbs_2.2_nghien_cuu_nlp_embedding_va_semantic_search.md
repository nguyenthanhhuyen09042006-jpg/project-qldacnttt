# WBS 2.2 – NGHIÊN CỨU KỸ THUẬT NLP, EMBEDDING VÀ SEMANTIC SEARCH

## 1. Thông tin chung

- **Mã WBS:** `2.2` (Giai đoạn `2.0 – Nghiên cứu và Phân tích yêu cầu`)
- **GitHub Issue liên kết:** `#7` (`[WBS 2.2] Nghiên cứu kỹ thuật NLP, Embedding và Semantic Search`)
- **Đề tài NCKH:** Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên.
- **Nhóm thực hiện:** Nhóm 05 – 66HTTT2 (`nhom05-66httt2`)
- **Người thực hiện nghiên cứu:** Trần Viết Hưng (`tviethung786-del`)
- **Tài liệu đầu vào & kế thừa:** [01_tong_quan_va_muc_tieu.md](../01-pham-vi-du-an/01_tong_quan_va_muc_tieu.md), [02_tuyen_bo_pham_vi.md](../01-pham-vi-du-an/02_tuyen_bo_pham_vi.md); làm cơ sở cho thiết kế kiến trúc (`WBS 3.1` / `#10`), thiết kế API (`WBS 3.4` / `#13`), module Tìm kiếm ngữ nghĩa (`WBS 4.3`) và đánh giá chất lượng (`WBS 5.3`).

---

## 2. Giới hạn bài toán Tìm kiếm từ khóa truyền thống và vai trò của Semantic Search

Trong hệ thống lưu trữ tài liệu học tập của sinh viên, tìm kiếm truyền thống dựa trên **khớp từ khóa chính xác** (`LIKE`, `Full-Text Search` cơ bản) gặp các hạn chế phổ biến:

1. **Từ đồng nghĩa / cách diễn đạt khác nhau:** Sinh viên gõ *"cách chuẩn hóa bảng tránh dư thừa dữ liệu"*, trong khi tiêu đề tài liệu ghi *"Các dạng chuẩn 1NF, 2NF, 3NF trong Cơ sở dữ liệu"* -> không trùng từ khóa nên dễ bị bỏ sót.
2. **Câu hỏi tự nhiên (Natural Language Query):** Sinh viên thường đặt câu hỏi mô tả ý nghĩa thay vì nhớ chính xác tên giáo trình hoặc thuật ngữ chuyên ngành.
3. **Đa ngôn ngữ Anh – Việt:** Tài liệu CNTT thường xen kẽ thuật ngữ tiếng Anh (*Normalization*, *Backpropagation*, *Semantic Search*) và giải thích tiếng Việt.

**Tìm kiếm ngữ nghĩa (Semantic Search)** giải quyết các hạn chế trên bằng cách ánh xạ cả **văn bản tài liệu** và **câu truy vấn** vào cùng một không gian vector nhiều chiều (**Text Embedding**), sau đó xếp hạng mức độ liên quan dựa trên **khoảng cách / độ tương đồng ngữ nghĩa** thay vì đếm từ khóa rời rạc.

---

## 3. Nghiên cứu quy trình xử lý NLP và Embedding cho tài liệu học tập (MVP)

### 3.1. Trích xuất và tiền xử lý văn bản (Text Extraction & Preprocessing)

Bám sát phạm vi MVP (loại trừ OCR ảnh viết tay / PDF scan không có lớp text), pipeline xử lý đầu vào gồm 4 bước:

1. **Trích xuất văn bản thô:**
   - `PDF`: sử dụng `PyMuPDF` (`fitz`) hoặc `pdfplumber`.
   - `DOCX`: sử dụng `python-docx`.
   - `PPTX`: sử dụng `python-pptx`.
2. **Làm sạch văn bản:** Chuẩn hóa Unicode tiếng Việt (UTF-8 / NFC), loại bỏ ký tự điều khiển, khoảng trắng thừa, số trang hoặc header/footer lặp lại.
3. **Phân đoạn văn bản (Chunking):** Với tài liệu dài (giáo trình, slide nhiều trang), chia thành các đoạn nhỏ thử nghiệm theo **token** (`chunk_size` khoảng **`80–100` token**, `overlap` khoảng **`10–20` token**) kết hợp trường **tiêu đề + mô tả + tên môn học** để giữ ngữ cảnh khi tạo vector. Cần **kiểm tra giới hạn tokenizer đầu vào của model Embedding** (mặc định `128 token` trên `paraphrase-multilingual-MiniLM-L12-v2`) trước khi xác nhận thông số cuối cùng.
4. **Phát hiện tệp không trích xuất được văn bản:** Nếu tổng số ký tự trích xuất quá thấp so với số trang (nghi ngờ file scan ảnh), hệ thống cảnh báo người tải lên hoặc gắn cờ để Quản trị viên kiểm duyệt (`WBS 4.5.2`).

### 3.2. So sánh và lựa chọn mô hình Embedding cho phiên bản MVP (`0 VNĐ`)

Tiêu chí lựa chọn: hỗ trợ tiếng Việt tốt (kèm thuật ngữ CNTT tiếng Anh), chạy ổn định trên CPU laptop phổ thông (`8–16 GB RAM`), mã nguồn mở hoàn toàn (`0 VNĐ`), không phụ thuộc API trả phí.

| Mô hình (HuggingFace / Sentence-Transformers) | Số chiều Vector | Hỗ trợ Tiếng Việt & Anh-Việt | Tài nguyên CPU | Nhận xét cho MVP |
| :--- | :---: | :---: | :---: | :--- |
| `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` | `384` | Tốt (đa ngôn ngữ, xử lý tốt từ khóa Anh–Việt) | Nhẹ (~470 MB, phản hồi nhanh trên CPU) | **Ưu tiên chọn cho MVP** vì nhẹ, ổn định, đa ngôn ngữ |
| `bkai-foundation-models/vietnamese-bi-encoder` | `768` | Rất tốt cho câu văn thuần tiếng Việt | Trung bình (~540 MB, cần tách từ `pyvi` / `underthesea`) | **Phương án thay thế/so sánh** khi tinh chỉnh ở `WBS 5.3` |
| `intfloat/multilingual-e5-small` | `384` | Tốt (cần tiền tố `query:` / `passage:`) | Nhẹ (~470 MB) | Phù hợp cho bài toán truy vấn bất đối xứng (câu hỏi ngắn – đoạn văn dài) |

> **Kết luận lựa chọn MVP:** Sử dụng **`paraphrase-multilingual-MiniLM-L12-v2`** (`384` chiều) qua thư viện `sentence-transformers` làm mô hình mặc định cho giai đoạn phát triển, và giữ `vietnamese-bi-encoder` làm phương án đối chiếu thực nghiệm ở `WBS 5.3`.

---

## 4. Nghiên cứu cơ chế lưu trữ Vector và Tìm kiếm kết hợp (Hybrid Search)

### 4.1. So khớp độ tương đồng ngữ nghĩa (Cosine Similarity)

Khi chuẩn hóa vector về độ dài đơn vị ($\|\vec{v}\|_2 = 1$), độ tương đồng ngữ nghĩa giữa vector truy vấn $\vec{q}$ và vector đoạn/tài liệu $\vec{d}$ được tính bằng tích vô hướng (Cosine Similarity):

$$\text{CosineSim}(\vec{q}, \vec{d}) = \frac{\vec{q} \cdot \vec{d}}{\|\vec{q}\|_2 \|\vec{d}\|_2} \in [-1, 1]$$

Với tài liệu gồm nhiều đoạn (chunks), điểm ngữ nghĩa của tài liệu được xác định bằng **điểm cao nhất trong các đoạn thuộc tài liệu đó** ($\max_{c \in d} \text{CosineSim}(\vec{q}, \vec{c})$) để tránh bị loãng ý nghĩa ở các tài liệu dài.

### 4.2. So sánh giải pháp lưu trữ & truy vấn Vector cho MVP (`40–60` tài liệu)

| Giải pháp | Ưu điểm | Hạn chế | Mức độ phù hợp MVP |
| :--- | :--- | :--- | :---: |
| **PostgreSQL + FAISS (`IndexFlatIP`)** | Tốc độ tìm kiếm vector rất nhanh, hỗ trợ trực tiếp tích vô hướng/Cosine, kết hợp lưu dữ liệu quan hệ & Full-Text Search trên `PostgreSQL` | Chỉ số `FAISS` nằm trên RAM/tệp riêng, cần đồng bộ ID với bảng `document_chunks` trong `PostgreSQL` | **Lựa chọn kiến trúc chính (`wbs_3.1`)** |
| **PostgreSQL + `pgvector`** | Lưu cả dữ liệu quan hệ và vector trong 1 CSDL, dễ lọc theo môn học/trạng thái duyệt | Cài đặt extension `pgvector` trên Windows đôi khi phức tạp | Phương án tham khảo nếu triển khai Linux/Docker |
| **SQLite + NumPy** | Cài đặt bằng `0` cấu hình phụ, chạy ngay trên mọi máy | Chỉ phù hợp tập nhỏ (`< 5.000` đoạn) | **Phương án dự phòng khi demo** |

> *(Lưu ý trạng thái: Các lựa chọn trên là định hướng nghiên cứu/thiết kế cho phiên bản MVP, hiện chưa có mã nguồn triển khai thực tế trong repository).*

### 4.3. Kiến trúc tìm kiếm kết hợp (Keyword + Semantic Search) cho `WBS 4.3`

Để đáp ứng đầy đủ cả 3 chức năng con của nhóm `4.3` (`4.3.1` Từ khóa, `4.3.2` Câu hỏi tự nhiên, `4.3.3` Xếp hạng theo mức độ liên quan ngữ nghĩa):

1. **Chế độ Tìm kiếm từ khóa (`4.3.1`):** Lọc và tính điểm khớp từ khóa trên tiêu đề, mô tả, môn học, nội dung đã trích xuất bằng **`PostgreSQL Full-Text Search + unaccent`** (**không sử dụng `rank-bm25`** trong phạm vi MVP hiện tại).
2. **Chế độ Tìm kiếm ngữ nghĩa (`4.3.2` & `4.3.3`):** Sinh vector $\vec{q}$ cho câu hỏi tự nhiên, lọc các tài liệu đã kiểm duyệt (`status = approved`), truy vấn Top-K trên **`FAISS` (`IndexFlatIP`)** bằng Cosine Similarity và trả về kèm điểm tương đồng (`similarity_score`), loại bỏ kết quả dưới ngưỡng tối thiểu (ví dụ `< 0.25`).
3. **Kết hợp xếp hạng (Hybrid tùy chọn):**
   $$\text{FinalScore}(q, d) = \alpha \cdot S_{\text{semantic}}(q, d) + (1 - \alpha) \cdot S_{\text{keyword}}(q, d), \quad \alpha = 0.7$$
   (trong đó $S_{\text{keyword}}$ lấy từ điểm `PostgreSQL Full-Text Search + unaccent` đã chuẩn hóa về `[0, 1]`), giúp câu truy vấn vừa hiểu đúng ngữ nghĩa, vừa ưu tiên tài liệu có chứa chính xác mã môn hoặc thuật ngữ đặc biệt.

---

## 5. Phương án đánh giá chất lượng Tìm kiếm ngữ nghĩa (đầu vào `WBS 5.3`)

Trên bộ dữ liệu mẫu **40–60 tài liệu** (tập trung 4–5 môn CNTT/HTTT), xây dựng bộ **15–20 câu truy vấn tự nhiên** có sẵn đáp án kỳ vọng (ground-truth) và so sánh giữa **Tìm kiếm từ khóa** và **Tìm kiếm ngữ nghĩa** theo:
- **Recall@5 / Hit Rate@5:** Tỷ lệ câu hỏi tìm thấy tài liệu đúng trong Top 5 kết quả.
- **MRR (Mean Reciprocal Rank):** Đánh giá thứ hạng xuất hiện đầu tiên của tài liệu phù hợp.
- **Thời gian phản hồi trung bình:** Mục tiêu `< 500 ms` cho mỗi lượt truy vấn ở môi trường demo cục bộ.
