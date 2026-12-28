# 1. TỔNG QUAN VÀ MỤC TIÊU DỰ ÁN

## 1.1. Thông tin chung

- **Tên dự án:** Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên.
- **Nhóm thực hiện:** Nhóm 05 – Lớp 66HTTT2.
- **Nhóm trưởng (Project Manager):** Nguyễn Thanh Huyền.
- **Người phụ trách tài liệu:** Nguyễn Thanh Huyền.
- **Giảng viên hướng dẫn:** Đỗ Oanh Cường.
- **Lĩnh vực:** Công nghệ thông tin, trí tuệ nhân tạo và quản lý dữ liệu.
- **Đối tượng hướng đến:** Sinh viên Trường Đại học Thủy lợi.
- **Tiến độ kế hoạch MVP:** 30/11/2026 – 02/01/2027 (34 ngày lịch, gồm hai đầu mốc).
- **Hoàn thiện BTL:** 28/12/2026 – 14/01/2027; thi 15/01/2027.
- **Loại dự án:** Nghiên cứu, phân tích, thiết kế và phát triển sản phẩm phần mềm phiên bản MVP.

## 1.2. Bối cảnh và lý do lựa chọn đề tài

Trong quá trình học tập, sinh viên thường xuyên có nhu cầu tìm kiếm và sử dụng tài liệu từ nhiều nguồn khác nhau như website, thư viện điện tử, Google Drive và các nền tảng chia sẻ tài liệu. Tuy nhiên, việc tìm kiếm, lưu trữ và quản lý tài liệu hiện nay vẫn còn tồn tại một số hạn chế:

- **Nguồn tài liệu phân tán:** Tài liệu được lưu trữ trên nhiều nền tảng khác nhau, gây khó khăn trong việc tìm kiếm và quản lý tập trung.
- **Mất nhiều thời gian tìm kiếm:** Sinh viên phải truy cập nhiều nguồn để tìm được tài liệu phù hợp với môn học và nhu cầu cá nhân.
- **Hạn chế của tìm kiếm truyền thống:** Các công cụ tìm kiếm thông thường chủ yếu dựa trên sự trùng khớp từ khóa, chưa thực sự hiểu được ý nghĩa của câu truy vấn.
- **Khó kiểm soát chất lượng tài liệu:** Có thể xuất hiện tài liệu trùng lặp, thiếu phân loại hoặc chưa được kiểm duyệt.
- **Thiếu khả năng gợi ý:** Sinh viên chưa có nhiều công cụ hỗ trợ đề xuất tài liệu liên quan đến môn học, chủ đề và nhu cầu học tập.

Xuất phát từ những vấn đề trên, nhóm lựa chọn đề tài nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên.

Dự án định hướng ứng dụng các phương pháp xử lý ngôn ngữ tự nhiên, biểu diễn dữ liệu và tìm kiếm dựa trên ngữ nghĩa nhằm nâng cao khả năng khai thác tài liệu học tập. Đồng thời, hệ thống hướng đến việc xây dựng một kho tài liệu tập trung, hỗ trợ sinh viên tiếp cận nguồn học liệu thuận tiện và hiệu quả hơn.

## 1.3. Mục tiêu tổng quát

Nghiên cứu, phân tích, thiết kế và phát triển một hệ thống hỗ trợ sinh viên quản lý, tìm kiếm và tiếp cận tài liệu học tập một cách nhanh chóng, thuận tiện và hiệu quả.

Hệ thống hướng đến việc kết hợp các chức năng quản lý tài liệu, tìm kiếm theo từ khóa, tìm kiếm ngữ nghĩa và gợi ý tài liệu thông minh. Qua đó, giúp sinh viên giảm thời gian tìm kiếm, nâng cao khả năng tiếp cận tài liệu phù hợp và hỗ trợ quá trình tự học, nghiên cứu.

## 1.4. Mục tiêu cụ thể

### 1.4.1. Mục tiêu về quản lý người dùng

- Xây dựng chức năng đăng ký và đăng nhập hệ thống.
- Hỗ trợ quản lý và cập nhật thông tin tài khoản.
- Phân quyền sử dụng giữa sinh viên và quản trị viên.
- Đảm bảo người dùng có thể truy cập các chức năng phù hợp với quyền hạn được cấp.

### 1.4.2. Mục tiêu về quản lý tài liệu

- Xây dựng kho lưu trữ tài liệu học tập tập trung.
- Hỗ trợ tải lên, cập nhật và quản lý thông tin tài liệu.
- Cho phép phân loại tài liệu theo môn học, chủ đề và định dạng.
- Hỗ trợ sinh viên xem và tải xuống tài liệu.
- Hỗ trợ quản trị viên kiểm tra và quản lý nội dung tài liệu.

### 1.4.3. Mục tiêu về tìm kiếm ngữ nghĩa

- Xây dựng chức năng tìm kiếm tài liệu theo từ khóa.
- Nghiên cứu phương pháp phân tích ý nghĩa của câu truy vấn.
- Thử nghiệm phương pháp biểu diễn văn bản bằng Embedding.
- Nghiên cứu phương pháp tìm kiếm dựa trên mức độ tương đồng ngữ nghĩa giữa truy vấn và nội dung tài liệu.
- Đánh giá khả năng tìm kiếm tài liệu phù hợp ngay cả khi từ khóa truy vấn không trùng khớp hoàn toàn với nội dung tài liệu.

### 1.4.4. Mục tiêu về gợi ý tài liệu thông minh

- Nghiên cứu phương pháp đề xuất tài liệu dựa trên nội dung và chủ đề học tập.
- Gợi ý các tài liệu có nội dung liên quan đến tài liệu sinh viên đang quan tâm.
- Hỗ trợ sinh viên khám phá thêm những tài liệu phù hợp với nhu cầu học tập.
- Thử nghiệm và đánh giá mức độ phù hợp của kết quả gợi ý.

### 1.4.5. Mục tiêu về quản trị và vận hành hệ thống

- Xây dựng giao diện thân thiện, dễ sử dụng.
- Hỗ trợ quản trị viên quản lý tài khoản người dùng.
- Quản lý danh mục và nội dung tài liệu.
- Hỗ trợ kiểm duyệt và xử lý tài liệu không phù hợp.
- Kiểm thử các chức năng, phát hiện và khắc phục lỗi.
- Hoàn thiện tài liệu hướng dẫn và báo cáo kết quả triển khai.

### 1.4.6. Ba mục tiêu SMART (kế hoạch, chưa xác nhận đã đạt)

| Mục tiêu | Chỉ số nghiệm thu | Hạn kế hoạch |
| --- | --- | --- |
| Hồ sơ quản lý dự án | 34/34 gói WBS có Issue, RACI, PERT và CPM; thống nhất 3 Baseline | 02/01/2027 |
| MVP tìm kiếm và gợi ý | 5 module; 40–60 tài liệu mẫu, 15–20 truy vấn có ground truth; đo Recall@5, MRR, Precision@5, HitRate@5 | 02/01/2027 |
| Kiểm thử và bàn giao | 30–40 ca kiểm thử bao phủ 5 module; không còn lỗi Critical/Major chưa xử lý khi nghiệm thu; có báo cáo và demo | 02/01/2027 |

Các chỉ tiêu là mục tiêu dự kiến, không phải kết quả đã kiểm thử. Đối chiếu GitHub Issues, commit và báo cáo QA trước nghiệm thu.

## 1.5. Đối tượng sử dụng và nhu cầu

Dự án hướng đến hai nhóm người dùng chính:

| Đối tượng | Vai trò và nhu cầu |
|---|---|
| Sinh viên | Đăng nhập, tìm kiếm, xem, tải xuống và tiếp cận tài liệu học tập phù hợp với nhu cầu. |
| Quản trị viên | Quản lý tài khoản, tài liệu, danh mục, kiểm duyệt nội dung và theo dõi hoạt động của hệ thống. |

**Phạm vi người dùng ban đầu:** Sinh viên Trường Đại học Thủy lợi và quản trị viên được phân quyền quản lý hệ thống.

## 1.6. Phạm vi nghiên cứu và định hướng chức năng

Trong giai đoạn đầu, dự án tập trung nghiên cứu, phân tích và xây dựng phiên bản MVP với 5 nhóm chức năng cốt lõi:

### 1.6.1. Quản lý người dùng

- Đăng ký và đăng nhập.
- Quản lý thông tin cá nhân.
- Phân quyền người dùng.
- Quản lý tài khoản sinh viên.

### 1.6.2. Quản lý tài liệu

- Tải lên và cập nhật tài liệu.
- Phân loại tài liệu theo danh mục.
- Xem và tải xuống tài liệu.
- Quản lý trạng thái và thông tin tài liệu.

### 1.6.3. Tìm kiếm ngữ nghĩa

- Tìm kiếm tài liệu theo từ khóa.
- Tìm kiếm bằng câu truy vấn tự nhiên.
- Phân tích và so sánh mức độ tương đồng ngữ nghĩa.
- Trả về các tài liệu có nội dung phù hợp với nhu cầu tìm kiếm.

### 1.6.4. Gợi ý tài liệu thông minh

- Gợi ý tài liệu theo môn học và chủ đề.
- Đề xuất tài liệu có nội dung liên quan.
- Hỗ trợ sinh viên khám phá tài liệu phù hợp.

### 1.6.5. Quản trị hệ thống

- Quản lý tài khoản người dùng.
- Quản lý danh mục tài liệu.
- Kiểm duyệt và quản lý nội dung tài liệu.
- Theo dõi và xử lý các vấn đề phát sinh trong hệ thống.

Ngoài việc phát triển các nhóm chức năng trên, dự án còn tập trung vào những hoạt động:

1. Nghiên cứu các phương pháp quản lý và lưu trữ tài liệu học tập.
2. Tìm hiểu các phương pháp tìm kiếm theo từ khóa và tìm kiếm ngữ nghĩa.
3. Nghiên cứu phương pháp gợi ý tài liệu dựa trên nội dung và nhu cầu người dùng.
4. Phân tích yêu cầu, thiết kế kiến trúc và cơ sở dữ liệu.
5. Xây dựng, kiểm thử và đánh giá phiên bản MVP.

**Giới hạn phạm vi:** Dự án tập trung xây dựng phiên bản MVP phục vụ mục đích nghiên cứu và kiểm chứng các chức năng cốt lõi. Các tính năng nâng cao, khả năng mở rộng cho nhiều trường đại học và triển khai trên quy mô lớn chưa thuộc phạm vi ưu tiên của giai đoạn đầu.

## 1.7. Công nghệ và định hướng triển khai

Ở giai đoạn đầu, nhóm chưa cố định công nghệ triển khai mà sẽ tiến hành nghiên cứu, so sánh và lựa chọn dựa trên yêu cầu chức năng, khả năng tích hợp, mức độ phù hợp và năng lực thực hiện của các thành viên.

Các công nghệ và công cụ định hướng cho phiên bản MVP (được cụ thể hóa dần từ giai đoạn khởi tạo đến thiết kế tại `docs/wbs_2.2`, `docs/wbs_3.1` và `03_wbs_phan_ra_cong_viec.md`):

| Thành phần | Công nghệ / công cụ định hướng | Mục đích sử dụng |
|---|---|---|
| Frontend | `ReactJS + Vite`, `react-router-dom`, `fetch`, `Bootstrap`, `iframe` | Xây dựng giao diện người dùng và xem trước PDF. |
| Backend | `Python (>= 3.10)`, `FastAPI`, `SQLAlchemy 2.x`, `Pydantic v2`, `PyJWT`, `bcrypt` | Xây dựng API, xác thực và xử lý nghiệp vụ hệ thống. |
| Cơ sở dữ liệu & Tìm từ khóa | `PostgreSQL` (`psycopg2-binary`), `PostgreSQL Full-Text Search + unaccent` | Lưu trữ thông tin người dùng, tài liệu, danh mục và tìm kiếm từ khóa (không dùng `rank-bm25` trong MVP). |
| Xử lý ngôn ngữ & Embedding | `Python`, `Sentence-BERT` (`paraphrase-multilingual-MiniLM-L12-v2`) | Trích xuất văn bản (`80–100 token`, `overlap 10–20 token` theo giới hạn tokenizer) và tạo vector ngữ nghĩa. |
| Tìm kiếm ngữ nghĩa | `FAISS` + Cosine Similarity | Tìm kiếm tài liệu dựa trên mức độ tương đồng ngữ nghĩa. |
| Kiểm thử | `pytest` và `Postman` | Kiểm thử API, chức năng và đánh giá chất lượng. |
| Quản lý mã nguồn | `GitHub` | Lưu trữ mã nguồn và phối hợp làm việc nhóm. |
| Thiết kế hệ thống | `Draw.io` | Xây dựng sơ đồ kiến trúc và mô hình hệ thống. |

*Lưu ý: Ngoài các công cụ quản lý/thiết kế (`GitHub`, `Draw.io`), các công nghệ lập trình nêu trên là **định hướng thiết kế thống nhất cho MVP**, hiện chưa phải sản phẩm đã triển khai mã nguồn thực tế trong repository.*

## 1.8. Kết quả và sản phẩm dự kiến

Sau khi hoàn thành dự án, nhóm kỳ vọng đạt được các sản phẩm và kết quả sau:

### 1.8.1. Sản phẩm quản lý dự án

- Tài liệu tổng quan và mục tiêu dự án.
- Tài liệu tuyên bố phạm vi dự án.
- Cấu trúc phân rã công việc WBS.
- Ma trận phân công trách nhiệm RACI.
- Kế hoạch tiến độ và tài liệu theo dõi, kiểm soát dự án.

### 1.8.2. Sản phẩm phân tích và thiết kế

- Tài liệu phân tích yêu cầu hệ thống.
- Mô hình kiến trúc hệ thống.
- Sơ đồ chức năng và các sơ đồ thiết kế cần thiết.
- Mô hình cơ sở dữ liệu.
- Thiết kế giao diện và các luồng xử lý chính.

### 1.8.3. Sản phẩm phần mềm

- Phiên bản MVP của hệ thống quản lý tài liệu học tập.
- Chức năng quản lý người dùng và phân quyền.
- Chức năng quản lý và phân loại tài liệu.
- Chức năng tìm kiếm theo từ khóa và thử nghiệm tìm kiếm ngữ nghĩa.
- Chức năng gợi ý tài liệu cơ bản.
- Chức năng quản trị và kiểm duyệt tài liệu.

### 1.8.4. Sản phẩm kiểm thử và bàn giao

- Bộ dữ liệu mẫu phục vụ kiểm thử.
- Tài liệu và kết quả kiểm thử chức năng.
- Báo cáo đánh giá kết quả tìm kiếm và gợi ý tài liệu.
- Tài liệu hướng dẫn sử dụng.
- Báo cáo tổng kết, slide trình bày và sản phẩm demo.

## 1.9. Lợi ích dự kiến

### 1.9.1. Đối với sinh viên

- Giảm thời gian tìm kiếm tài liệu học tập.
- Tiếp cận nguồn tài liệu tập trung và có tổ chức.
- Tìm được tài liệu phù hợp hơn thông qua tìm kiếm ngữ nghĩa.
- Khám phá thêm các tài liệu liên quan thông qua chức năng gợi ý.
- Hỗ trợ quá trình tự học và nghiên cứu.

### 1.9.2. Đối với công tác quản lý tài liệu

- Tập trung hóa nguồn tài liệu học tập.
- Hạn chế tình trạng tài liệu phân tán trên nhiều nền tảng.
- Nâng cao khả năng phân loại và quản lý dữ liệu.
- Hỗ trợ kiểm duyệt và kiểm soát nội dung tài liệu.

### 1.9.3. Đối với nhóm thực hiện

- Vận dụng kiến thức về quản lý dự án công nghệ thông tin.
- Rèn luyện kỹ năng phân tích yêu cầu và thiết kế hệ thống.
- Nghiên cứu và ứng dụng các kỹ thuật tìm kiếm thông minh.
- Nâng cao kỹ năng lập trình, kiểm thử và quản lý mã nguồn.
- Phát triển kỹ năng làm việc nhóm, phân công và phối hợp công việc.

## 1.10. Vai trò và trách nhiệm của nhóm trưởng

Nguyễn Thanh Huyền đảm nhiệm vai trò Project Manager (PM), chịu trách nhiệm điều phối và theo dõi toàn bộ quá trình thực hiện dự án.

Các nhiệm vụ chính bao gồm:

- **Xác định định hướng:** Theo dõi mục tiêu, phạm vi và các kết quả cần đạt được của dự án.
- **Lập kế hoạch:** Xây dựng và theo dõi kế hoạch tiến độ thực hiện.
- **Phân công công việc:** Phối hợp với các thành viên để phân chia nhiệm vụ và trách nhiệm cụ thể.
- **Điều phối nhóm:** Theo dõi tiến độ, tổ chức trao đổi và hỗ trợ giải quyết khó khăn phát sinh.
- **Kiểm soát phạm vi:** Theo dõi các thay đổi, hạn chế công việc phát sinh ngoài phạm vi đã thống nhất.
- **Kiểm soát chất lượng:** Kiểm tra tính đầy đủ, logic và thống nhất giữa các tài liệu dự án.
- **Báo cáo và bàn giao:** Tổng hợp kết quả, theo dõi sản phẩm bàn giao và chuẩn bị nội dung báo cáo cuối kỳ.

Nhóm trưởng chịu trách nhiệm điều phối chung, không thay thế trách nhiệm thực hiện và hoàn thành công việc của từng thành viên theo phân công.

## 1.11. Định hướng triển khai dự án

Dự án dự kiến được triển khai theo các giai đoạn chính:

1. **Khởi tạo và quản lý dự án:** Xác định mục tiêu, phạm vi, thành viên, kế hoạch và phương thức phối hợp.
2. **Nghiên cứu và phân tích yêu cầu:** Khảo sát nhu cầu, nghiên cứu công nghệ và xác định các yêu cầu hệ thống.
3. **Thiết kế hệ thống và dữ liệu:** Xây dựng kiến trúc, thiết kế cơ sở dữ liệu, giao diện và các API cần thiết.
4. **Phát triển các chức năng cốt lõi:** Xây dựng 5 nhóm chức năng theo phạm vi đã xác định.
5. **Kiểm thử và đánh giá:** Chuẩn bị dữ liệu mẫu, kiểm thử chức năng, đánh giá kết quả tìm kiếm và gợi ý, khắc phục lỗi.
6. **Hoàn thiện và bàn giao MVP:** Đóng gói sản phẩm, hoàn thiện tài liệu hướng dẫn, báo cáo và chuẩn bị demo.

Các giai đoạn trên là cơ sở định hướng để nhóm xây dựng WBS, kế hoạch tiến độ và phân công trách nhiệm cho từng thành viên.

## 1.12. Kết luận

Dự án “Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên” được xây dựng nhằm giải quyết những khó khăn trong quá trình tìm kiếm, lưu trữ và khai thác tài liệu học tập.

Thông qua việc kết hợp quản lý tài liệu, tìm kiếm ngữ nghĩa và gợi ý thông minh, dự án hướng đến xây dựng một nền tảng hỗ trợ sinh viên tiếp cận học liệu thuận tiện, nhanh chóng và phù hợp hơn với nhu cầu học tập.

Trong quá trình thực hiện, nhóm sẽ triển khai theo từng giai đoạn từ khởi tạo, phân tích yêu cầu, thiết kế, phát triển, kiểm thử đến bàn giao phiên bản MVP. Các công việc sẽ được quản lý thông qua phạm vi dự án, WBS, RACI và kế hoạch tiến độ nhằm đảm bảo sự thống nhất, khả năng phối hợp và hoàn thành các mục tiêu đã đề ra.
