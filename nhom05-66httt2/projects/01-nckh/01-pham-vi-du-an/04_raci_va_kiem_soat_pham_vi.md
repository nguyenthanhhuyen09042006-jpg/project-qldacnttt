# 4. MA TRẬN PHÂN CÔNG TRÁCH NHIỆM (RACI) VÀ KIỂM SOÁT PHẠM VI

## 4.1. Thông tin chung

- **Tên dự án:** Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên.
- **Nhóm thực hiện:** Nhóm 05 – 66HTTT2 (`nhom05-66httt2`).
- **Học phần:** Quản Lý Dự Án Công Nghệ Thông Tin (QLDACNTT).
- **Nhóm trưởng (Project Manager):** Nguyễn Thanh Huyền.
- **Người phụ trách tài liệu:** Bùi Đình Quang Khải (MSV: 2251172380).
- **Giảng viên hướng dẫn:** Đỗ Oanh Cường.
- **Phiên bản:** 1.0 (đã đối chiếu đồng bộ với `01_tong_quan_va_muc_tieu.md`, `02_tuyen_bo_pham_vi.md`, `03_wbs_phan_ra_cong_viec.md` và `danhsachnhom.md`).
- **Mục tiêu tài liệu:** Phân công rõ ràng vai trò, trách nhiệm cho từng thành viên đối với mọi gói công việc trong WBS; bảo đảm nguyên tắc không bỏ sót, không chồng chéo và cân đối mức độ đóng góp (25%/thành viên); đồng thời thiết lập quy trình kiểm soát phạm vi (Change Control) nhằm ngăn ngừa tình trạng phình phạm vi (Scope Creep) trong quá trình phát triển phiên bản MVP.

---

## 4.2. Thành viên và vai trò trong dự án

| STT | Họ và tên | MSV | Lớp sinh hoạt | Vai trò trong dự án | Phạm vi phụ trách chính |
| :---: | :--- | :---: | :---: | :--- | :--- |
| 1 | Nguyễn Thanh Huyền | 2451160794 | 66HTTT2 | Nhóm trưởng (Project Manager) | Lập kế hoạch, điều phối tiến độ, kiểm soát chất lượng, phát triển module Quản trị hệ thống và tổng hợp bàn giao |
| 2 | Vũ Thu Thủy | 2451160836 | 66HTTT2 | Phân tích yêu cầu (Business Analyst) | Khảo sát nhu cầu sinh viên, đặc tả yêu cầu MVP, xác định phạm vi, hỗ trợ thiết kế luồng nghiệp vụ/giao diện và tài liệu hướng dẫn |
| 3 | Trần Viết Hưng | 2451160787 | 66HTTT2 | Kỹ thuật và phát triển hệ thống (Technical Developer) | Nghiên cứu công nghệ NLP/Embedding, thiết kế kiến trúc – API, xây dựng WBS và phát triển các module cốt lõi (4.1–4.4) |
| 4 | Bùi Đình Quang Khải | 2251172380 | 64KTPM5 | Dữ liệu và kiểm thử (Data & Testing) | Thiết kế dữ liệu & cấu trúc lưu trữ, chuẩn hóa bộ tài liệu mẫu, xây dựng ma trận RACI, kiểm thử, đánh giá và theo dõi thay đổi phạm vi |

*Bên liên quan tham vấn và nghiệm thu bên ngoài nhóm:* **Giảng viên hướng dẫn Đỗ Oanh Cường** (định hướng chuyên môn, phê duyệt các thay đổi phạm vi mức độ lớn và đánh giá nghiệm thu đồ án).

---

## 4.3. Ma trận phân công trách nhiệm (RACI) theo WBS

### 4.3.1. Chú giải vai trò RACI

- **R (Responsible – Người thực hiện):** Thành viên trực tiếp thực hiện công việc và tạo ra sản phẩm bàn giao. Mỗi gói công việc phải có **ít nhất một R**.
- **A (Accountable – Người chịu trách nhiệm cuối cùng):** Thành viên chịu trách nhiệm cao nhất về chất lượng, tính đầy đủ và phê duyệt kết quả của gói công việc. Mỗi gói công việc chỉ có **duy nhất một A**.
- **A/R:** Thành viên vừa là người chịu trách nhiệm cuối cùng (A), vừa trực tiếp thực hiện chính (R).
- **C (Consulted – Người được tham vấn):** Thành viên cung cấp ý kiến chuyên môn, dữ liệu đầu vào hoặc phản biện trước khi hoàn thành gói công việc (giao tiếp hai chiều).
- **I (Informed – Người được thông báo):** Thành viên được cập nhật tiến độ hoặc kết quả sau khi gói công việc hoàn tất (giao tiếp một chiều).

### 4.3.2. Ma trận RACI chi tiết theo từng gói công việc WBS

Các mã WBS và tên gói công việc dưới đây khớp trực tiếp với cấu trúc phân rã trong tệp `03_wbs_phan_ra_cong_viec.md`:

| Mã WBS | Gói công việc | Huyền (PM) | Thủy (BA) | Hưng (Dev) | Khải (Data/QA) |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **1.0** | **Giai đoạn 1: Khởi tạo và Quản lý dự án** | | | | |
| 1.1 | Xây dựng tổng quan và mục tiêu dự án | **A/R** | C | C | I |
| 1.2 | Xác định tuyên bố phạm vi, WBS và ma trận RACI | **A** | R | R | R |
| 1.3 | Lập kế hoạch tiến độ, theo dõi và điều phối nhóm | **A/R** | C | C | C |
| 1.4 | Quản lý rủi ro và tổng hợp báo cáo dự án | **A/R** | C | C | C |
| **2.0** | **Giai đoạn 2: Nghiên cứu và Phân tích yêu cầu** | | | | |
| 2.1 | Khảo sát nhu cầu quản lý và tìm kiếm tài liệu của sinh viên | C | **A/R** | I | C |
| 2.2 | Nghiên cứu kỹ thuật NLP, Embedding và Semantic Search | I | **A** | R | C |
| 2.3 | Nghiên cứu phương pháp gợi ý tài liệu học tập thông minh | I | **A/R** | C | R |
| 2.4 | Phân tích, đặc tả yêu cầu chức năng và phi chức năng (MVP) | C | **A/R** | C | C |
| **3.0** | **Giai đoạn 3: Thiết kế hệ thống và Dữ liệu** | | | | |
| 3.1 | Thiết kế kiến trúc tổng thể hệ thống | C | C | **A/R** | I |
| 3.2 | Thiết kế cơ sở dữ liệu và cấu trúc lưu trữ ngữ nghĩa | I | C | **A** | R |
| 3.3 | Thiết kế giao diện người dùng (UI/UX Wireframe) | C | R | **A** | I |
| 3.4 | Thiết kế API và luồng xử lý tìm kiếm, gợi ý | I | C | **A/R** | C |
| **4.0** | **Giai đoạn 4: Phát triển hệ thống (5 nhóm chức năng cốt lõi)** | | | | |
| 4.1.1 | Đăng ký và đăng nhập | C | I | **A/R** | C |
| 4.1.2 | Quản lý thông tin cá nhân | I | C | **A/R** | I |
| 4.1.3 | Quản lý tài khoản sinh viên | C | I | **A/R** | I |
| 4.2.1 | Tải lên tài liệu | I | C | **A/R** | C |
| 4.2.2 | Phân loại theo môn học, chủ đề | I | C | **A** | R |
| 4.2.3 | Xem, tải xuống, cập nhật và xóa tài liệu | I | C | **A/R** | I |
| 4.3.1 | Tìm kiếm bằng từ khóa | I | C | **A/R** | C |
| 4.3.2 | Tìm kiếm bằng câu hỏi tự nhiên | I | C | **A/R** | C |
| 4.3.3 | Tìm tài liệu theo mức độ liên quan về ngữ nghĩa | I | I | **A/R** | C |
| 4.4.1 | Gợi ý theo môn học | I | C | **A/R** | I |
| 4.4.2 | Gợi ý theo chủ đề quan tâm | I | C | **A/R** | I |
| 4.4.3 | Gợi ý dựa trên lịch sử tìm kiếm | I | C | **A/R** | C |
| 4.5.1 | Quản lý tài khoản | **A/R** | I | C | I |
| 4.5.2 | Kiểm duyệt tài liệu | **A/R** | C | C | C |
| 4.5.3 | Quản lý danh mục tài liệu | **A/R** | C | C | C |
| **5.0** | **Giai đoạn 5: Dữ liệu thử nghiệm, Kiểm thử và Đánh giá** | | | | |
| 5.1 | Thu thập, chuẩn hóa và phân loại bộ tài liệu mẫu | I | C | C | **A/R** |
| 5.2 | Kiểm thử chức năng cho 5 nhóm chức năng hệ thống | C | R | C | **A/R** |
| 5.3 | Đánh giá hiệu quả tìm kiếm ngữ nghĩa và gợi ý tài liệu | I | C | C | **A/R** |
| 5.4 | Khắc phục lỗi và lập báo cáo kiểm thử | C | I | R | **A/R** |
| **6.0** | **Giai đoạn 6: Triển khai MVP và Bàn giao** | | | | |
| 6.1 | Đóng gói và triển khai phiên bản MVP | **A** | I | R | C |
| 6.2 | Hoàn thiện tài liệu kỹ thuật và hướng dẫn sử dụng | **A** | R | R | C |
| 6.3 | Chuẩn bị báo cáo tổng kết, slide và demo nghiệm thu | **A/R** | R | R | R |

> **Lưu ý về phân tách gói 1.2:** Gói `1.2` bao gồm ba tài liệu độc lập nên trách nhiệm thực hiện (`R`) được tách rõ theo từng tệp: Vũ Thu Thủy thực hiện `02_tuyen_bo_pham_vi.md`, Trần Viết Hưng thực hiện `03_wbs_phan_ra_cong_viec.md`, Bùi Đình Quang Khải thực hiện `04_raci_va_kiem_soat_pham_vi.md`, và Nguyễn Thanh Huyền chịu trách nhiệm cuối (`A`) về tính thống nhất của cả bộ tài liệu.

### 4.3.3. Kiểm tra quy tắc và cân bằng tải RACI

| Tiêu chí kiểm tra | Huyền | Thủy | Hưng | Khải | Kết quả đạt |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Số gói giữ vai trò chịu trách nhiệm cuối (**A** hoặc **A/R**) | 10 | 4 | 16 | 4 | Tổng = 34/34 gói (mỗi dòng đúng 1 **A**) |
| Số gói trực tiếp thực hiện (**R** hoặc **A/R**) | 7 | 8 | 19 | 9 | Tất cả 34 dòng đều có ít nhất 1 **R** |
| Số gói tham gia phản biện/hỗ trợ (**C**) | 8 | 19 | 11 | 16 | Phối hợp liên chức năng đầy đủ |
| Số gói nhận thông tin (**I**) | 16 | 6 | 1 | 9 | Minh bạch tiến độ toàn nhóm |

**Đánh giá phân bổ công việc:**
- Tuy số đầu việc mức chi tiết của Trần Viết Hưng nhiều hơn do nhóm chức năng `4.1–4.4` được tách thành 12 tác vụ lập trình nhỏ, nhưng xét theo khối lượng giờ công và độ phức tạp xuyên suốt 6 giai đoạn (quản lý dự án + module 4.5 của Huyền; khảo sát + BA + wireframe + hướng dẫn của Thủy; kiến trúc + code lõi của Hưng; dữ liệu + phân loại + kiểm thử + đánh giá NLP + RACI của Khải), tỷ lệ đóng góp thực tế hướng tới mức **25% cho mỗi thành viên** như đã cam kết trong `danhsachnhom.md`.
- Mọi thành viên đều có phần việc bắt buộc ở giai đoạn bàn giao (`6.3`) và trực tiếp commit, push phần tài liệu/mã nguồn của mình lên nhánh `nhom05-66httt2` bằng tài khoản GitHub cá nhân.

---

## 4.4. Quy trình kiểm soát phạm vi (Scope Control & Change Request)

### 4.4.1. Đường cơ sở phạm vi (Scope Baseline)

Đường cơ sở phạm vi của dự án được xác lập từ bộ tài liệu trong thư mục `nhom05-66httt2/projects/01-nckh/01-pham-vi-du-an/`:

| Tài liệu thuộc Baseline | Người phụ trách | Vai trò trong kiểm soát phạm vi | Trạng thái đồng bộ |
| :--- | :--- | :--- | :--- |
| `01_tong_quan_va_muc_tieu.md` | Nguyễn Thanh Huyền | Xác định mục tiêu tổng quát, 5 nhóm chức năng MVP và giới hạn nghiên cứu | Đã hoàn thiện nội dung chính |
| `02_tuyen_bo_pham_vi.md` | Vũ Thu Thủy | Xác định ranh giới trong/ngoài phạm vi (In-scope / Out-of-scope) và tiêu chí chấp nhận | Đã hoàn thiện nội dung chính |
| `03_wbs_phan_ra_cong_viec.md` | Trần Viết Hưng | Quy định danh mục 34 gói công việc hợp lệ theo quy tắc 100% | Đã hoàn thiện nội dung chính |
| `04_raci_va_kiem_soat_pham_vi.md` | Bùi Đình Quang Khải | Xác định trách nhiệm thực thi và quy trình kiểm soát thay đổi | Phiên bản 1.0 (đồng bộ với tệp 01, 02 và 03) |

**Nguyên tắc khóa phạm vi (Baseline Lock):**
- Sau khi nhóm thống nhất chốt rà soát chéo toàn bộ 4 tài liệu trên, mọi yêu cầu thêm, sửa, hoặc loại bỏ tính năng/gói công việc đều phải đi qua quy trình Yêu cầu thay đổi (Change Request – CR) dưới đây.
- Không thành viên nào được tự ý thêm chức năng mới ngoài 5 nhóm chức năng cốt lõi của phiên bản MVP hoặc tự ý cắt giảm sản phẩm bàn giao khi chưa có phê duyệt.

### 4.4.2. Các bước xử lý yêu cầu thay đổi (Change Control Process)

| Bước | Hoạt động | Mô tả chi tiết | Người thực hiện |
| :---: | :--- | :--- | :--- |
| **1** | **Đề xuất thay đổi** | Bất kỳ thành viên hoặc giảng viên hướng dẫn nêu nội dung cần thay đổi, lý do và bối cảnh phát sinh | Người đề xuất |
| **2** | **Ghi nhận CR** | Tạo mã định danh `CR-xx`, ghi nhận thông tin ban đầu vào Nhật ký thay đổi (mục 4.4.5) | Bùi Đình Quang Khải |
| **3** | **Đánh giá tác động** | Phân tích ảnh hưởng của đề xuất đến phạm vi (BA), kiến trúc/giờ công lập trình (Dev), dữ liệu/kiểm thử (Data/QA) | Vũ Thu Thủy, Trần Viết Hưng, Bùi Đình Quang Khải |
| **4** | **Xem xét và phê duyệt** | Đối chiếu mức độ tác động (mục 4.4.3) để quyết định **Chấp nhận**, **Từ chối** hoặc **Hoãn** sang giai đoạn sau MVP | Nguyễn Thanh Huyền (báo cáo GVHD nếu mức Lớn) |
| **5** | **Cập nhật Baseline** | Nếu được chấp nhận: cập nhật đồng bộ các tệp `01`, `02`, `03`, `04` (hoặc backlog/code tương ứng) và commit lên nhánh nhóm | Người phụ trách tài liệu/module liên quan |
| **6** | **Thông báo và đóng CR** | Thông báo quyết định đến toàn nhóm, cập nhật trạng thái CR thành `Đã đóng` trong Nhật ký thay đổi | Nguyễn Thanh Huyền & Bùi Đình Quang Khải |

### 4.4.3. Phân loại mức tác động và thẩm quyền phê duyệt

| Mức độ | Tiêu chí phân loại | Thẩm quyền quyết định |
| :---: | :--- | :--- |
| **Nhỏ** | Không làm thay đổi mục tiêu MVP hoặc cấu trúc WBS cấp 2; chỉ điều chỉnh chi tiết trình bày, dữ liệu mẫu hoặc phát sinh ≤ 4 giờ công; không ảnh hưởng mốc bàn giao | Nhóm trưởng (Nguyễn Thanh Huyền) |
| **Vừa** | Thêm, tách hoặc điều chỉnh gói công việc ở cấp 3 (`4.x.y`); ảnh hưởng tiến độ từ 1 đến 2 thành viên (từ 4 đến 12 giờ công) nhưng vẫn giữ nguyên 5 nhóm chức năng cốt lõi và hạn nộp chung | Nhóm trưởng sau khi họp thống nhất cả 4 thành viên |
| **Lớn** | Thay đổi mục tiêu đề tài, bổ sung/cắt bỏ một trong 5 nhóm chức năng cốt lõi, thay đổi sản phẩm bàn giao MVP hoặc có nguy cơ trễ hạn nghiệm thu học phần | Nhóm trưởng báo cáo và xin ý kiến phê duyệt của Giảng viên hướng dẫn (Đỗ Oanh Cường) |

### 4.4.4. Biểu mẫu yêu cầu thay đổi (Change Request Form)

Khi có thay đổi phát sinh sau khi chốt baseline, người ghi nhận sử dụng mẫu thông tin sau:

| Trường thông tin | Nội dung kê khai |
| :--- | :--- |
| **Mã CR** | `CR-01`, `CR-02`, ... |
| **Ngày đề xuất & Người đề xuất** | `YYYY-MM-DD` – Họ và tên |
| **Mô tả thay đổi** | Mô tả ngắn gọn, rõ phần cần thêm / sửa / bỏ |
| **Lý do đề xuất** | Nguyên nhân kỹ thuật, nghiệp vụ hoặc góp ý từ GVHD |
| **Mức độ tác động** | Nhỏ / Vừa / Lớn |
| **Tác động đến phạm vi (WBS)** | Liệt kê mã WBS bị ảnh hưởng (ví dụ: `4.3.2`, `5.3`) |
| **Tác động đến tiến độ & giờ công** | Ước lượng số giờ công tăng/giảm và ảnh hưởng mốc hạn |
| **Tác động đến nhân lực** | Thành viên nào phải thực hiện bổ sung hoặc điều chuyển |
| **Tác động đến chất lượng & kiểm thử** | Cần viết thêm test case, chuẩn bị thêm dữ liệu mẫu hay không |
| **Rủi ro phát sinh & phương án giảm thiểu** | Nêu rủi ro nếu áp dụng thay đổi |
| **Quyết định** | Chấp nhận / Từ chối / Hoãn |
| **Người quyết định & ngày duyệt** | Họ và tên – `YYYY-MM-DD` |

### 4.4.5. Nhật ký thay đổi phạm vi (Change Log)

*Ghi chú: Hiện tại dự án đang ở giai đoạn hoàn thiện bộ tài liệu phạm vi ban đầu nên chưa phát sinh yêu cầu thay đổi sau baseline. Bảng dưới đây dùng để theo dõi các CR phát sinh trong các giai đoạn tiếp theo.*

| Mã CR | Ngày đề xuất | Người đề xuất | Nội dung thay đổi | Mức tác động (WBS liên quan) | Quyết định | Trạng thái |
| :---: | :---: | :--- | :--- | :--- | :--- | :--- |
| CR-01 | *(Chưa phát sinh)* | | | | | |
| CR-02 | *(Chưa phát sinh)* | | | | | |

### 4.4.6. Quy chuẩn quản lý thay đổi trên GitHub

Để đồng bộ với quy định chung của kho lưu trữ học phần (`README.md`), mọi cập nhật liên quan đến phạm vi và CR phải tuân thủ:

1. **Làm việc đúng nhánh và đúng thư mục:** Toàn bộ thay đổi thực hiện trên nhánh riêng `nhom05-66httt2` của kho Fork nhóm và chỉ chỉnh sửa các tệp bên trong thư mục `nhom05-66httt2/`. Tuyệt đối không chỉnh sửa tệp gốc của kho (`README.md`, `.gitignore`, `_template_nhom/`) hoặc thư mục nhóm khác, và không commit trực tiếp vào `main`.
2. **Đồng bộ trước khi sửa:** Luôn chạy `git pull origin nhom05-66httt2` trước khi chỉnh sửa và kiểm tra `git status` để đảm bảo chỉ stage thư mục `nhom05-66httt2/`.
3. **Cú pháp commit:** Tuân thủ chuẩn `<loại>(nhom05-66httt2): <mô-tả-ngắn-gọn>` (riêng Nhiệm vụ 01 gắn thêm tiền tố `[task01]`), ví dụ:
   - `docs(nhom05-66httt2): [task01] lap ma tran RACI va quy trinh kiem soat pham vi`
   - `docs(nhom05-66httt2): cap nhat pham vi theo CR-01`
   - `feat(nhom05-66httt2): bo sung bo loc tim kiem theo CR-02`
   - `fix(nhom05-66httt2): dieu chinh ma WBS trong RACI cho dong bo`
4. **Quy trình nộp bài (Pull Request):** Khi hoàn tất giai đoạn hoặc nộp bài, nhóm trưởng mở Pull Request từ nhánh `nhom05-66httt2` của kho Fork về nhánh `main` của kho gốc `oanhcuongdo/project-qldacnttt` với tiêu đề `[Nộp bài] nhom05-66httt2 - Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên`.

### 4.4.7. Dấu hiệu nhận diện phình phạm vi (Scope Creep) và biện pháp phòng ngừa

Trong bối cảnh đề tài nghiên cứu có yếu tố AI/NLP và phát triển phần mềm MVP, nhóm cần cảnh giác các dấu hiệu phình phạm vi sau:

- **Tự ý mở rộng tính năng ngoài phạm vi (Out-of-Scope tại mục 2.4 của `02_tuyen_bo_pham_vi.md`):** Đề xuất phát triển thêm các hạng mục đã loại trừ khỏi MVP như mở rộng đa trường đại học, tích hợp SSO/bảng điểm nội bộ nhà trường, ứng dụng di động riêng (Native Mobile App), chatbot hỏi – đáp tạo sinh (LLM Chatbot), OCR chuyên sâu cho tài liệu scan/viết tay, hoặc chức năng thương mại hóa/thanh toán.
- **Chạy theo công nghệ hoặc hạ tầng vượt mức MVP:** Tự ý huấn luyện lại mô hình ngôn ngữ lớn từ đầu hoặc triển khai hạ tầng cloud phân tán chịu tải hàng chục nghìn người dùng khi phiên bản MVP chỉ cần mô hình Embedding phù hợp, Vector Search và môi trường demo ổn định.
- **Phát sinh công việc không có mã CR:** Xuất hiện các đầu việc hoặc tài liệu mới trong tiến độ nhưng không nằm trong WBS (`03_wbs_phan_ra_cong_viec.md`) và không được ghi nhận ở Nhật ký thay đổi.
- **Mâu thuẫn giữa các tài liệu phạm vi:** Nội dung mục tiêu (`01`), phạm vi (`02`), WBS (`03`) và RACI (`04`) không khớp nhau về chức năng, sản phẩm bàn giao hoặc người chịu trách nhiệm.

**Biện pháp phòng ngừa:** Họp rà soát tiến độ định kỳ theo tuần trên GitHub Projects; mọi ý tưởng hay nhưng không thiết yếu cho MVP sẽ được ghi nhận vào danh sách *"Định hướng mở rộng sau MVP"* thay vì đưa vào triển khai ngay.

### 4.4.8. Danh sách kiểm tra phạm vi trước khi bàn giao (Checklist)

- [ ] Toàn bộ sản phẩm bàn giao và tiêu chí nghiệm thu trong mục 1.8 của `01_tong_quan_va_muc_tieu.md` và mục 2.5–2.6 của `02_tuyen_bo_pham_vi.md` đã hoàn thành đầy đủ.
- [ ] Tất cả 34 gói công việc trong `03_wbs_phan_ra_cong_viec.md` đều có người chịu trách nhiệm cuối (**A**) và người thực hiện (**R**) khớp với ma trận RACI.
- [ ] Không có hạng mục nào được phát triển tự phát mà thiếu trong WBS hoặc chưa qua phê duyệt CR.
- [ ] Mọi yêu cầu thay đổi trong Nhật ký thay đổi đều đã có quyết định rõ ràng và được cập nhật đồng bộ vào các tệp liên quan.
- [ ] 100% thành viên trong `danhsachnhom.md` có ít nhất 1 commit hợp lệ gắn `[task01]` từ tài khoản GitHub cá nhân trên nhánh `nhom05-66httt2`.
- [ ] Tuân thủ đầy đủ quy tắc kho lưu trữ: không chứa tệp rác (`node_modules/`, `venv/`, `.env`, tệp tạm), toàn bộ tệp nằm trong `nhom05-66httt2/`.

---

## 4.5. Kết luận

Tài liệu phân công trách nhiệm (RACI) và kiểm soát phạm vi đã cụ thể hóa vai trò của từng thành viên Nhóm 05 – 66HTTT2 trên toàn bộ 34 gói công việc của WBS, bảo đảm mỗi nhiệm vụ đều có một đầu mối chịu trách nhiệm cuối cùng rõ ràng và duy trì sự cân bằng đóng góp giữa các thành viên. Cùng với quy trình quản lý yêu cầu thay đổi (Change Request) và các nguyên tắc kỷ luật trên GitHub, tài liệu này là cơ sở để nhóm kiểm soát chặt chẽ phạm vi phiên bản MVP, hạn chế rủi ro trễ tiến độ và đảm bảo chất lượng bàn giao đồ án.
