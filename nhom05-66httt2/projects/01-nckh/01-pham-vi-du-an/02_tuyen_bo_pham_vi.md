# 2. TUYÊN BỐ PHẠM VI DỰ ÁN (PROJECT SCOPE STATEMENT)

## 2.1. Thông tin chung

- **Tên dự án:** Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên.
- **Nhóm thực hiện:** Nhóm 05 – Lớp 66HTTT2.
- **Nhóm trưởng (Project Manager):** Nguyễn Thanh Huyền.
- **Người phụ trách tài liệu:** Vũ Thu Thủy (Phụ trách phân tích yêu cầu – Business Analyst).
- **Giảng viên hướng dẫn:** Đỗ Oanh Cường.
- **Đối tượng sử dụng ban đầu:** Sinh viên Trường Đại học Thủy lợi và Quản trị viên hệ thống.
- **Phiên bản mục tiêu:** Phiên bản khả dụng tối thiểu (MVP – Minimum Viable Product).

---

## 2.2. Mục đích, mô tả phạm vi sản phẩm và căn cứ xác định

Dự án xây dựng một hệ thống hỗ trợ sinh viên quản lý, lưu trữ, tìm kiếm và khai thác tài liệu học tập một cách thông minh:
- Cho phép sinh viên tải lên, phân loại và quản lý tài liệu theo **môn học, chủ đề hoặc nội dung**.
- Ứng dụng công nghệ **xử lý ngôn ngữ tự nhiên (NLP)** và **tìm kiếm ngữ nghĩa (Semantic Search)** để tìm được tài liệu phù hợp dựa trên **ý nghĩa câu hỏi** thay vì chỉ dựa trên từ khóa chính xác.
- Tích hợp chức năng **gợi ý tài liệu** dựa trên môn học, chủ đề quan tâm và lịch sử tìm kiếm, giúp sinh viên tiếp cận nguồn học liệu phù hợp và tiết kiệm thời gian học tập.

Để tránh đề tài bị mở rộng quá mức (Scope Creep), tài liệu Tuyên bố phạm vi dự án xác lập ranh giới rõ ràng cho toàn bộ công việc và sản phẩm cần hoàn thành của Nhóm 05 – 66HTTT2 ở mức độ **MVP**, làm căn cứ thống nhất để:
- Phân định rạch ròi các hạng mục **nằm trong phạm vi (In-Scope)** — trọng tâm là **5 nhóm chức năng cốt lõi** — và **nằm ngoài phạm vi (Out-of-Scope)**.
- Làm cơ sở trực tiếp cho việc phân rã công việc (**WBS** ở tài liệu số 3), phân công trách nhiệm (**RACI** ở tài liệu số 4), lập kế hoạch tiến độ và nghiệm thu sản phẩm bàn giao.

---

## 2.3. Các hạng mục trong phạm vi dự án (In-Scope)

Dự án tập trung thực hiện hai khối công việc chính gồm **phạm vi nghiệp vụ hệ thống (5 nhóm chức năng cốt lõi)** và **phạm vi các hoạt động quản lý – kỹ thuật theo vòng đời dự án**.

### 2.3.1. Phạm vi chức năng hệ thống (Phiên bản MVP)

1. **Nhóm chức năng 1 – Quản lý người dùng (`WBS 4.1`):**
   - Đăng ký tài khoản mới, đăng nhập và xác thực phiên làm việc.
   - Xem và cập nhật thông tin cá nhân (họ tên, lớp, ngành học, môn học/chủ đề quan tâm).
   - Quản lý thông tin tài khoản sinh viên (trạng thái hoạt động, đổi mật khẩu) và phân quyền cơ bản giữa **Sinh viên** và **Quản trị viên**.

2. **Nhóm chức năng 2 – Quản lý tài liệu (`WBS 4.2`):**
   - Tải lên tài liệu học tập thuộc các định dạng phổ biến (`PDF`, `DOCX`, `PPTX` có lớp văn bản, tối đa 20 MB/tệp theo đặc tả MVP) kèm thông tin mô tả cơ bản.
   - Gắn nhãn và phân loại tài liệu theo **môn học**, **chủ đề** và **định dạng**.
   - Xem chi tiết/xem trước, tải xuống, cập nhật thông tin và xóa tài liệu thuộc quyền quản lý.

3. **Nhóm chức năng 3 – Tìm kiếm ngữ nghĩa (`WBS 4.3`):**
   - Tìm kiếm tài liệu theo **từ khóa** truyền thống (theo tiêu đề, mô tả, môn học, từ khóa).
   - Tìm kiếm bằng **câu hỏi tự nhiên** (Natural Language Query).
   - Biểu diễn văn bản bằng vector ngữ nghĩa (Embedding), so khớp tương đồng và xếp hạng tài liệu trả về theo mức độ liên quan về ngữ nghĩa.

4. **Nhóm chức năng 4 – Gợi ý tài liệu thông minh (`WBS 4.4`):**
   - Gợi ý tài liệu theo **môn học** sinh viên đang theo dõi hoặc đang xem.
   - Gợi ý tài liệu theo **chủ đề quan tâm** trong hồ sơ hoặc mức độ tương tác.
   - Gợi ý tài liệu dựa trên **lịch sử tìm kiếm** gần đây của sinh viên.

5. **Nhóm chức năng 5 – Quản trị hệ thống (`WBS 4.5`):**
   - Quản lý danh sách tài khoản người dùng (xem, kích hoạt, khóa hoặc phân quyền tài khoản).
   - Kiểm duyệt tài liệu do sinh viên tải lên (phê duyệt hoặc từ chối tài liệu trùng lặp, sai phân loại hoặc kém chất lượng).
   - Quản lý danh mục tài liệu (thêm, sửa, xóa danh mục môn học và chủ đề).

### 2.3.2. Phạm vi hoạt động dự án theo giai đoạn

Phạm vi công việc có 34 gói lá WBS (19 gói cấp 2, 15 gói cấp 3 thuộc GĐ4); 7 nhóm loại trừ tại mục 2.4 không đưa vào WBS.

- **Quản lý dự án (`WBS 1.0`):** Lập bộ hồ sơ khởi tạo và phạm vi (Tổng quan & Mục tiêu, Tuyên bố phạm vi, WBS, RACI & Kiểm soát phạm vi), theo dõi tiến độ trên GitHub Projects, quản lý rủi ro và tổng hợp báo cáo.
- **Nghiên cứu và phân tích yêu cầu (`WBS 2.0`):** Khảo sát nhu cầu sinh viên, nghiên cứu giải pháp NLP/Embedding/Semantic Search và phương pháp gợi ý tài liệu, đặc tả yêu cầu chức năng – phi chức năng cho MVP.
- **Thiết kế hệ thống và dữ liệu (`WBS 3.0`):** Thiết kế kiến trúc tổng thể, lược đồ CSDL quan hệ và cấu trúc lưu vector ngữ nghĩa, giao diện (Wireframe) và đặc tả API/luồng xử lý.
- **Phát triển MVP (`WBS 4.0`):** 15 gói cấp 3 thuộc 5 nhóm chức năng tại mục 2.3.1.
- **Kiểm thử và đánh giá (`WBS 5.0`):** Chuẩn bị bộ dữ liệu tài liệu mẫu (thuộc một số môn học CNTT/HTTT), kiểm thử chức năng cho 5 nhóm chức năng, đánh giá thử nghiệm chất lượng tìm kiếm ngữ nghĩa và gợi ý, khắc phục lỗi.
- **Đóng gói và bàn giao (`WBS 6.0`):** Đóng gói phiên bản MVP chạy ổn định trên môi trường demo, hoàn thiện tài liệu hướng dẫn sử dụng, báo cáo tổng kết và slide trình bày.

---

## 2.4. Các hạng mục nằm ngoài phạm vi dự án (Out-of-Scope)

Để đảm bảo hoàn thành đúng tiến độ và phù hợp với nguồn lực của nhóm ở giai đoạn MVP, các nội dung sau **không thuộc phạm vi thực hiện** trong giai đoạn này:

- **Mở rộng quy mô đa trường đại học:** Chưa hỗ trợ cấu hình riêng cho nhiều trường/cơ sở đào tạo khác ngoài phạm vi sinh viên Trường Đại học Thủy lợi.
- **Tích hợp hệ thống nội bộ nhà trường:** Chưa tích hợp đăng nhập một lần (SSO), đồng bộ thời khóa biểu hay bảng điểm từ hệ thống quản lý đào tạo của nhà trường.
- **Ứng dụng di động riêng biệt (Native Mobile App):** Chỉ phát triển giao diện web; chưa xây dựng ứng dụng riêng cho iOS và Android.
- **Chatbot hỏi – đáp tạo sinh phức tạp (Generative QA / LLM Chatbot):** Hệ thống chỉ tập trung tìm kiếm và xếp hạng/gợi ý tài liệu phù hợp, chưa xây dựng trợ lý ảo trò chuyện đa lượt hoặc tổng hợp, biên soạn lại nội dung thay cho sinh viên.
- **Xử lý OCR chuyên sâu cho tài liệu scan/ảnh viết tay:** Chưa hỗ trợ nhận dạng chữ viết tay hoặc xử lý các tệp ảnh/PDF scan chất lượng thấp không có lớp văn bản.
- **Chức năng thương mại hóa và thanh toán:** Không có tính năng mua bán tài liệu, ví điện tử, thanh toán trực tuyến hay tính phí tải tài liệu.
- **Triển khai hạ tầng đám mây chịu tải lớn:** Không cam kết vận hành trên hạ tầng cloud phân tán quy mô lớn hoặc đáp ứng hàng chục nghìn người dùng đồng thời ở phiên bản MVP.

---

## 2.5. Danh mục sản phẩm bàn giao (Deliverables)

| STT | Nhóm sản phẩm | Tên sản phẩm bàn giao | Mô tả ngắn gọn | Phụ trách chính |
| :-: | :--- | :--- | :--- | :--- |
| 1 | Quản lý dự án | `danhsachnhom.md` | Thông tin đề tài, thành viên, vai trò và phân công nhiệm vụ | Nguyễn Thanh Huyền |
| 2 | Quản lý dự án | `01_tong_quan_va_muc_tieu.md` | Tổng quan bối cảnh, mục tiêu dự án và định hướng công nghệ | Nguyễn Thanh Huyền |
| 3 | Quản lý dự án | `02_tuyen_bo_pham_vi.md` | Tuyên bố phạm vi, danh mục bàn giao, tiêu chí nghiệm thu, In/Out-of-Scope | Vũ Thu Thủy |
| 4 | Quản lý dự án | `03_wbs_phan_ra_cong_viec.md` | Cây phân rã công việc WBS 3 cấp và chi tiết các gói công việc | Trần Viết Hưng |
| 5 | Quản lý dự án | `04_raci_va_kiem_soat_pham_vi.md` | Ma trận RACI ánh xạ WBS và quy trình kiểm soát thay đổi phạm vi | Bùi Đình Quang Khải |
| 6 | Phân tích & Thiết kế | Bộ tài liệu phân tích và thiết kế hệ thống | Đặc tả yêu cầu (MVP), sơ đồ kiến trúc, lược đồ CSDL, wireframe, đặc tả API | Vũ Thu Thủy, Trần Viết Hưng |
| 7 | Phần mềm MVP | Hệ thống quản lý, tìm kiếm ngữ nghĩa & gợi ý tài liệu (MVP) | Mã nguồn Backend, Frontend, CSDL và module Embedding/Semantic Search, Gợi ý | Trần Viết Hưng, Nguyễn Thanh Huyền |
| 8 | Dữ liệu & Kiểm thử | Bộ dữ liệu mẫu và báo cáo kiểm thử | Tập tài liệu học tập mẫu, kịch bản kiểm thử (Test Case) và báo cáo đánh giá | Bùi Đình Quang Khải |
| 9 | Bàn giao cuối kỳ | Hồ sơ tổng kết và demo | Tài liệu hướng dẫn cài đặt/sử dụng, báo cáo tổng kết, slide và sản phẩm demo | Nguyễn Thanh Huyền |

---

## 2.6. Tiêu chí nghiệm thu cho từng sản phẩm (Acceptance Criteria)

Mỗi sản phẩm bàn giao chỉ được coi là hoàn thành và đạt yêu cầu nghiệm thu khi đáp ứng đầy đủ các tiêu chí tương ứng dưới đây:

| Nhóm sản phẩm | Tiêu chí nghiệm thu (Acceptance Criteria) |
| :--- | :--- |
| **Bộ tài liệu Quản lý dự án** (`danhsachnhom.md`, `01`–`04`) | - Đúng cấu trúc thư mục và quy chuẩn đặt tên của học phần.<br>- Nội dung các tài liệu thống nhất 100% về tên đề tài, 5 nhóm chức năng, mã WBS và phân công nhân sự.<br>- Tất cả thành viên đều có commit hợp lệ trên nhánh `nhom05-66httt2`. |
| **Tài liệu Phân tích & Thiết kế** | - Mô tả đầy đủ yêu cầu chức năng và phi chức năng cho cả 5 module.<br>- Sơ đồ kiến trúc, thiết kế CSDL và đặc tả API thể hiện rõ luồng lưu trữ văn bản và vector ngữ nghĩa. |
| **Module Quản lý người dùng & Quản trị hệ thống** | - Sinh viên đăng ký, đăng nhập, cập nhật thông tin cá nhân và đổi mật khẩu thành công.<br>- Quản trị viên thực hiện được việc khóa/mở tài khoản, thêm/sửa/xóa danh mục và duyệt/từ chối tài liệu.<br>- Phân quyền chặt chẽ: sinh viên không truy cập được các chức năng quản trị. |
| **Module Quản lý tài liệu** | - Tải lên, phân loại theo môn học/chủ đề, xem chi tiết, tải xuống, sửa thông tin và xóa tài liệu hoạt động đúng luồng.<br>- Chỉ tài liệu đã qua kiểm duyệt (hoặc trạng thái hợp lệ) mới hiển thị công khai cho sinh viên khác tìm kiếm. |
| **Module Tìm kiếm ngữ nghĩa** | - Hoạt động cả hai chế độ: tìm theo từ khóa và tìm bằng câu hỏi tự nhiên.<br>- Với bộ câu hỏi thử nghiệm trên dữ liệu mẫu, tìm kiếm ngữ nghĩa trả về được tài liệu liên quan ngay cả khi câu hỏi không trùng chính xác từng từ khóa với tiêu đề tài liệu.<br>- Kết quả được sắp xếp theo mức độ liên quan và có thời gian phản hồi hợp lý ở môi trường demo. |
| **Module Gợi ý tài liệu thông minh** | - Hiển thị danh sách gợi ý phù hợp dựa trên môn học đang xem, chủ đề quan tâm đã chọn và lịch sử tìm kiếm gần đây của người dùng.<br>- Không gợi ý trùng lặp chính tài liệu đang mở và không hiển thị tài liệu chưa được duyệt. |
| **Bộ dữ liệu mẫu & Báo cáo kiểm thử** | - Có tập tài liệu mẫu được gắn nhãn môn học/chủ đề rõ ràng.<br>- Có bộ Test Case bao phủ cả 5 nhóm chức năng; các lỗi nghiêm trọng (Critical/Major) phải được xử lý trước khi demo.<br>- Có bảng đánh giá so sánh kết quả giữa tìm kiếm từ khóa và tìm kiếm ngữ nghĩa. |
| **Bàn giao & Demo MVP** | - Có hướng dẫn cài đặt và khởi chạy rõ ràng để chạy lại được trên máy khác.<br>- Kịch bản demo trình diễn thông suốt các luồng chính từ đăng nhập, tải/duyệt tài liệu đến tìm kiếm ngữ nghĩa và gợi ý. |

---

## 2.7. Giả định (Assumptions) và Ràng buộc (Constraints)

### 2.7.1. Các giả định (Assumptions)
- **Về dữ liệu học tập:** Nhóm có thể thu thập đủ tập tài liệu mẫu (giáo trình, slide, đề cương thuộc một số môn học CNTT/HTTT) ở định dạng có trích xuất được văn bản (`PDF`, `DOCX`, `PPTX`).
- **Về mô hình & công cụ NLP:** Các mô hình Embedding mã nguồn mở hỗ trợ tiếng Việt/đa ngôn ngữ có thể tích hợp và chạy thử nghiệm ổn định trên phần cứng cá nhân của thành viên hoặc môi trường miễn phí.
- **Về nhân sự và phối hợp:** Cả 4 thành viên trong nhóm duy trì kết nối, tham gia trao đổi định kỳ, hoàn thành đúng phần việc trên GitHub theo lịch trình đã thống nhất.
- **Về môi trường demo:** Khi báo cáo nghiệm thu, thiết bị trình diễn có kết nối Internet ổn định (nếu cần tải model hoặc truy cập kho mã nguồn/dịch vụ liên quan).

### 2.7.2. Các ràng buộc (Constraints)
- **Ràng buộc thời gian:** Mốc kế hoạch MVP 30/11/2026–02/01/2027 (34 ngày lịch); hoàn thiện hồ sơ BTL 28/12/2026–14/01/2027; thi 15/01/2027.
- **Ràng buộc nhân lực:** Đội ngũ gồm 04 sinh viên kiêm nhiệm nhiều vai trò (PM, BA, Dev, Data/QA) và đồng thời học các môn học khác nên khối lượng tính năng phải giới hạn ở mức MVP.
- **Ràng buộc chi phí & hạ tầng:** Dự án không có ngân sách thương mại; chi phí BAC là chi phí quy đổi, không phải tiền thực chi; ưu tiên sử dụng các công cụ, thư viện mã nguồn mở và gói miễn phí (ReactJS, Python/FastAPI, PostgreSQL, FAISS, GitHub, Draw.io...). Lưu ý các lựa chọn công nghệ hiện là định hướng ban đầu và sẽ được nhóm đánh giá, chốt chính thức ở giai đoạn thiết kế.
- **Ràng buộc kỹ thuật & quy chuẩn nộp bài:** Toàn bộ tài liệu và mã nguồn phải tuân thủ đúng cấu trúc thư mục `nhom05-66httt2/`, làm việc trên nhánh riêng `nhom05-66httt2`, không chỉnh sửa tệp gốc của kho lưu trữ và không đẩy tệp rác/tệp dung lượng lớn trái quy định.

---

## 2.8. Nguyên tắc kiểm soát phạm vi

Mọi đề xuất bổ sung, cắt giảm hoặc điều chỉnh chức năng so với tài liệu này đều phải tuân theo quy trình kiểm soát thay đổi phạm vi được mô tả chi tiết trong [04_raci_va_kiem_soat_pham_vi.md](./04_raci_va_kiem_soat_pham_vi.md). Các thay đổi chỉ được áp dụng sau khi đánh giá tác động về tiến độ, nhân lực và được Nhóm trưởng (PM) cùng các thành viên liên quan thống nhất phê duyệt   
