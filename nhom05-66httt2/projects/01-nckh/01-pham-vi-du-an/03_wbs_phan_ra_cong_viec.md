# 3. CẤU TRÚC PHÂN RÃ CÔNG VIỆC (WBS)

## 3.1. Thông tin chung

- **Tên dự án:** Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên.
- **Nhóm thực hiện:** Nhóm 05 – 66HTTT2.
- **Nhóm trưởng:** Nguyễn Thanh Huyền.
- **Người phụ trách tài liệu:** Trần Viết Hưng.
- **Giảng viên hướng dẫn:** Đỗ Oanh Cường.
- **Mục tiêu tài liệu:** Phân rã toàn bộ phạm vi công việc của dự án thành các gói công việc cụ thể, rõ ràng đầu ra và dễ kiểm soát tiến độ, đồng thời tập trung làm rõ 5 nhóm chức năng cốt lõi của hệ thống ở mức độ MVP.

## 3.2. Nguyên tắc phân rã công việc

Để tránh đề tài bị mở rộng quá mức và đảm bảo bám sát mục tiêu nghiên cứu, cấu trúc phân rã công việc (Work Breakdown Structure – WBS) được xây dựng theo các nguyên tắc sau:

- **Phân rã theo vòng đời thực hiện dự án kết hợp theo chức năng:** Kết hợp giữa các giai đoạn quản lý – nghiên cứu – thiết kế – phát triển – kiểm thử – bàn giao và 5 nhóm chức năng chính của hệ thống.
- **Định hướng theo sản phẩm bàn giao (Deliverable-oriented):** Mỗi gói công việc ở cấp chi tiết đều gắn với một kết quả đầu ra cụ thể (tài liệu, sơ đồ, module chức năng, dữ liệu hoặc báo cáo kiểm thử).
- **Quy tắc 100%:** Toàn bộ công việc cần thực hiện trong phạm vi dự án đều được phản ánh trong WBS, không bỏ sót và không đưa các hạng mục ngoài phạm vi.
- **Quy ước đánh mã WBS:** Sử dụng hệ thống mã phân cấp dạng số (`1.0`, `1.1`, `1.1.1`) để thuận tiện liên kết với ma trận RACI và kế hoạch tiến độ.

## 3.3. Sơ đồ phân cấp WBS tổng quan

```text
0.0 DỰ ÁN: HỆ THỐNG QUẢN LÝ, TÌM KIẾM NGỮ NGHĨA VÀ GỢI Ý TÀI LIỆU HỌC TẬP THÔNG MINH
│
├── 1.0 Khởi tạo và Quản lý dự án
│   ├── 1.1 Xây dựng tổng quan và mục tiêu dự án
│   ├── 1.2 Xác định tuyên bố phạm vi, WBS và ma trận RACI
│   ├── 1.3 Lập kế hoạch tiến độ, theo dõi và điều phối nhóm
│   └── 1.4 Quản lý rủi ro và tổng hợp báo cáo dự án
│
├── 2.0 Nghiên cứu và Phân tích yêu cầu
│   ├── 2.1 Khảo sát nhu cầu quản lý và tìm kiếm tài liệu của sinh viên
│   ├── 2.2 Nghiên cứu kỹ thuật NLP, Embedding và Semantic Search
│   ├── 2.3 Nghiên cứu phương pháp gợi ý tài liệu học tập thông minh
│   └── 2.4 Phân tích, đặc tả yêu cầu chức năng và phi chức năng (MVP)
│
├── 3.0 Thiết kế hệ thống và Dữ liệu
│   ├── 3.1 Thiết kế kiến trúc tổng thể hệ thống
│   ├── 3.2 Thiết kế cơ sở dữ liệu và cấu trúc lưu trữ ngữ nghĩa
│   ├── 3.3 Thiết kế giao diện người dùng (UI/UX Wireframe)
│   └── 3.4 Thiết kế API và luồng xử lý tìm kiếm, gợi ý
│
├── 4.0 Phát triển hệ thống (5 nhóm chức năng cốt lõi)
│   ├── 4.1 Quản lý người dùng
│   │   ├── 4.1.1 Đăng ký và đăng nhập
│   │   ├── 4.1.2 Quản lý thông tin cá nhân
│   │   └── 4.1.3 Quản lý tài khoản sinh viên
│   ├── 4.2 Quản lý tài liệu
│   │   ├── 4.2.1 Tải lên tài liệu
│   │   ├── 4.2.2 Phân loại theo môn học, chủ đề
│   │   └── 4.2.3 Xem, tải xuống, cập nhật và xóa tài liệu
│   ├── 4.3 Tìm kiếm ngữ nghĩa
│   │   ├── 4.3.1 Tìm kiếm bằng từ khóa
│   │   ├── 4.3.2 Tìm kiếm bằng câu hỏi tự nhiên
│   │   └── 4.3.3 Tìm tài liệu theo mức độ liên quan về ngữ nghĩa
│   ├── 4.4 Gợi ý tài liệu thông minh
│   │   ├── 4.4.1 Gợi ý theo môn học
│   │   ├── 4.4.2 Gợi ý theo chủ đề quan tâm
│   │   └── 4.4.3 Gợi ý dựa trên lịch sử tìm kiếm
│   └── 4.5 Quản trị hệ thống
│       ├── 4.5.1 Quản lý tài khoản
│       ├── 4.5.2 Kiểm duyệt tài liệu
│       └── 4.5.3 Quản lý danh mục tài liệu
│
├── 5.0 Dữ liệu thử nghiệm, Kiểm thử và Đánh giá
│   ├── 5.1 Thu thập, chuẩn hóa và phân loại bộ tài liệu mẫu
│   ├── 5.2 Kiểm thử chức năng cho 5 nhóm chức năng hệ thống
│   ├── 5.3 Đánh giá hiệu quả tìm kiếm ngữ nghĩa và gợi ý tài liệu
│   └── 5.4 Khắc phục lỗi và lập báo cáo kiểm thử
│
└── 6.0 Triển khai MVP và Bàn giao
    ├── 6.1 Đóng gói và triển khai phiên bản MVP
    ├── 6.2 Hoàn thiện tài liệu kỹ thuật và hướng dẫn sử dụng
    └── 6.3 Chuẩn bị báo cáo tổng kết, slide và demo nghiệm thu
```

## 3.4. Chi tiết phân rã công việc theo giai đoạn

### 3.4.1. Giai đoạn 1.0 – Khởi tạo và Quản lý dự án

Giai đoạn này đảm bảo dự án được định hướng đúng mục tiêu, phân công rõ ràng giữa các thành viên và kiểm soát chặt chẽ phạm vi thực hiện.

- **1.1. Xây dựng tổng quan và mục tiêu dự án:** Xác định bối cảnh, lý do chọn đề tài, mục tiêu tổng quát, mục tiêu cụ thể và đối tượng sử dụng ban đầu (sinh viên Trường Đại học Thủy lợi).
- **1.2. Xác định tuyên bố phạm vi, WBS và ma trận RACI:** Hoàn thiện bộ tài liệu phạm vi dự án, phân rã công việc WBS, phân công vai trò trách nhiệm (RACI) và quy trình kiểm soát thay đổi phạm vi.
- **1.3. Lập kế hoạch tiến độ, theo dõi và điều phối nhóm:** Thiết lập bảng công việc trên GitHub Projects, phân chia mốc thời gian hoàn thành các tài liệu và theo dõi tiến độ định kỳ.
- **1.4. Quản lý rủi ro và tổng hợp báo cáo dự án:** Nhận diện sớm các rủi ro về kỹ thuật NLP, dữ liệu tài liệu và tiến độ; tổng hợp hồ sơ bàn giao cuối kỳ.

### 3.4.2. Giai đoạn 2.0 – Nghiên cứu và Phân tích yêu cầu

Giai đoạn này tập trung làm rõ bài toán thực tế của sinh viên và cơ sở lý thuyết để lựa chọn giải pháp phù hợp với năng lực nhóm.

- **2.1. Khảo sát nhu cầu quản lý và tìm kiếm tài liệu của sinh viên:** Tổng hợp các khó khăn khi tài liệu bị phân tán, thiếu phân loại và tìm kiếm từ khóa truyền thống kém hiệu quả.
- **2.2. Nghiên cứu kỹ thuật NLP, Embedding và Semantic Search:** Tìm hiểu các mô hình biểu diễn ngữ nghĩa văn bản (Embedding), cơ chế so khớp tương đồng ngữ nghĩa cho câu hỏi tiếng Việt.
- **2.3. Nghiên cứu phương pháp gợi ý tài liệu học tập thông minh:** Tìm hiểu các phương pháp gợi ý theo nội dung (môn học, chủ đề quan tâm) và theo hành vi người dùng (lịch sử tìm kiếm).
- **2.4. Phân tích, đặc tả yêu cầu chức năng và phi chức năng (MVP):** Chốt danh sách yêu cầu cho 5 nhóm chức năng, phân quyền giữa Sinh viên và Quản trị viên, cùng các yêu cầu về hiệu năng và tính dễ sử dụng.

### 3.4.3. Giai đoạn 3.0 – Thiết kế hệ thống và Dữ liệu

Giai đoạn này chuyển hóa các yêu cầu đã phân tích thành bản thiết kế kỹ thuật trước khi lập trình.

- **3.1. Thiết kế kiến trúc tổng thể hệ thống:** Xây dựng sơ đồ kiến trúc kết nối giữa giao diện (ReactJS), dịch vụ xử lý (FastAPI), cơ sở dữ liệu và thành phần xử lý ngữ nghĩa bằng công cụ Draw.io.
- **3.2. Thiết kế cơ sở dữ liệu và cấu trúc lưu trữ ngữ nghĩa:** Thiết kế lược đồ cơ sở dữ liệu quan hệ (PostgreSQL hoặc MySQL) cho người dùng, tài liệu, danh mục, lịch sử tìm kiếm và cấu trúc lưu vector embedding.
- **3.3. Thiết kế giao diện người dùng (UI/UX Wireframe):** Thiết kế giao diện thân thiện cho các màn hình đăng nhập, quản lý tài liệu, tìm kiếm ngữ nghĩa, gợi ý tài liệu và trang quản trị.
- **3.4. Thiết kế API và luồng xử lý tìm kiếm, gợi ý:** Đặc tả các endpoint RESTful API, luồng trích xuất nội dung – tạo embedding khi tải tài liệu và luồng truy vấn ngữ nghĩa.

### 3.4.4. Giai đoạn 4.0 – Phát triển hệ thống (5 nhóm chức năng cốt lõi)

Đây là giai đoạn trọng tâm nhằm hiện thực hóa phiên bản MVP với 5 nhóm chức năng đã đề xuất:

#### 4.1. Nhóm chức năng 1: Quản lý người dùng

- **4.1.1. Đăng ký và đăng nhập:** Xây dựng chức năng tạo tài khoản mới, đăng nhập, xác thực phiên làm việc và phân quyền cơ bản (Sinh viên / Quản trị viên).
- **4.1.2. Quản lý thông tin cá nhân:** Cho phép người dùng xem và cập nhật hồ sơ cá nhân (họ tên, lớp, ngành học, chủ đề hoặc môn học quan tâm).
- **4.1.3. Quản lý tài khoản sinh viên:** Lưu trữ thông tin tài khoản sinh viên, trạng thái hoạt động và hỗ trợ thao tác đổi mật khẩu hoặc cập nhật thông tin tài khoản.

#### 4.2. Nhóm chức năng 2: Quản lý tài liệu

- **4.2.1. Tải lên tài liệu:** Hỗ trợ sinh viên tải lên tài liệu học tập (PDF, DOCX, PPTX...) kèm thông tin mô tả cơ bản và lưu trữ có tổ chức.
- **4.2.2. Phân loại theo môn học, chủ đề:** Gắn nhãn và phân loại tài liệu theo môn học, chủ đề và định dạng giúp sắp xếp kho học liệu khoa học.
- **4.2.3. Xem, tải xuống, cập nhật và xóa tài liệu:** Cung cấp chức năng xem chi tiết/xem trước tài liệu, tải xuống phục vụ học tập, chỉnh sửa thông tin hoặc xóa tài liệu do người dùng quản lý.

#### 4.3. Nhóm chức năng 3: Tìm kiếm ngữ nghĩa

- **4.3.1. Tìm kiếm bằng từ khóa:** Hỗ trợ tìm kiếm truyền thống dựa trên tiêu đề, mô tả, môn học và từ khóa xuất hiện trong tài liệu.
- **4.3.2. Tìm kiếm bằng câu hỏi tự nhiên:** Cho phép sinh viên nhập câu hỏi hoặc mô tả nhu cầu bằng ngôn ngữ tự nhiên để hệ thống phân tích ý nghĩa truy vấn.
- **4.3.3. Tìm tài liệu theo mức độ liên quan về ngữ nghĩa:** Chuyển đổi truy vấn và nội dung tài liệu sang vector ngữ nghĩa, tính độ tương đồng và xếp hạng kết quả phù hợp nhất ngay cả khi từ khóa không trùng khớp hoàn toàn.

#### 4.4. Nhóm chức năng 4: Gợi ý tài liệu thông minh

- **4.4.1. Gợi ý theo môn học:** Đề xuất các tài liệu thuộc cùng môn học sinh viên đang theo dõi hoặc đang xem.
- **4.4.2. Gợi ý theo chủ đề quan tâm:** Gợi ý danh sách tài liệu phù hợp dựa trên các chủ đề mà sinh viên đã chọn hoặc tương tác thường xuyên.
- **4.4.3. Gợi ý dựa trên lịch sử tìm kiếm:** Phân tích lịch sử truy vấn gần đây của sinh viên để đề xuất thêm những tài liệu có nội dung liên quan.

#### 4.5. Nhóm chức năng 5: Quản trị hệ thống

- **4.5.1. Quản lý tài khoản:** Cho phép quản trị viên xem danh sách tài khoản, kích hoạt, khóa hoặc phân quyền tài khoản trong hệ thống.
- **4.5.2. Kiểm duyệt tài liệu:** Hỗ trợ quản trị viên xem xét, phê duyệt hoặc từ chối các tài liệu do sinh viên tải lên nhằm hạn chế tài liệu trùng lặp hoặc kém chất lượng.
- **4.5.3. Quản lý danh mục tài liệu:** Thêm, sửa, xóa và chuẩn hóa danh mục môn học, chủ đề phục vụ việc phân loại thống nhất trên toàn hệ thống.

### 3.4.5. Giai đoạn 5.0 – Dữ liệu thử nghiệm, Kiểm thử và Đánh giá

Giai đoạn này đảm bảo hệ thống hoạt động ổn định và các chức năng thông minh mang lại kết quả thực tế đạt yêu cầu.

- **5.1. Thu thập, chuẩn hóa và phân loại bộ tài liệu mẫu:** Chuẩn bị tập tài liệu học tập mẫu cho một số môn học CNTT/HTTT để phục vụ thử nghiệm tìm kiếm và gợi ý.
- **5.2. Kiểm thử chức năng cho 5 nhóm chức năng hệ thống:** Viết kịch bản kiểm thử (Test Case) và kiểm tra toàn bộ luồng nghiệp vụ của Sinh viên và Quản trị viên.
- **5.3. Đánh giá hiệu quả tìm kiếm ngữ nghĩa và gợi ý tài liệu:** So sánh kết quả giữa tìm kiếm từ khóa và tìm kiếm ngữ nghĩa trên các câu hỏi tự nhiên; kiểm tra mức độ phù hợp của danh sách gợi ý.
- **5.4. Khắc phục lỗi và lập báo cáo kiểm thử:** Ghi nhận lỗi, phối hợp sửa lỗi và hoàn thiện báo cáo đánh giá chất lượng sản phẩm MVP.

### 3.4.6. Giai đoạn 6.0 – Triển khai MVP và Bàn giao

- **6.1. Đóng gói và triển khai phiên bản MVP:** Cấu hình môi trường chạy ổn định cho Frontend, Backend và cơ sở dữ liệu để sẵn sàng trình diễn.
- **6.2. Hoàn thiện tài liệu kỹ thuật và hướng dẫn sử dụng:** Bổ sung hướng dẫn cài đặt, khởi chạy mã nguồn và hướng dẫn sử dụng cho người dùng.
- **6.3. Chuẩn bị báo cáo tổng kết, slide và demo nghiệm thu:** Tổng hợp toàn bộ hồ sơ quản lý dự án, chuẩn bị kịch bản demo 5 nhóm chức năng và thuyết trình bảo vệ đề tài.

## 3.5. Bảng tổng hợp phân công gói công việc (WBS Summary)

| Mã WBS | Gói công việc | Sản phẩm đầu ra (Deliverable) | Phụ trách chính |
| :---: | :--- | :--- | :--- |
| **1.0** | Khởi tạo và Quản lý dự án | Hồ sơ khởi tạo, kế hoạch và báo cáo tổng hợp | Nguyễn Thanh Huyền |
| **2.0** | Nghiên cứu và Phân tích yêu cầu | Tài liệu phân tích yêu cầu và giải pháp NLP/gợi ý | Vũ Thu Thủy |
| **3.0** | Thiết kế hệ thống và Dữ liệu | Kiến trúc hệ thống, lược đồ CSDL, wireframe, thiết kế API | Trần Viết Hưng |
| **4.1** | Nhóm chức năng: Quản lý người dùng | Module đăng ký, đăng nhập, quản lý hồ sơ và tài khoản | Trần Viết Hưng |
| **4.2** | Nhóm chức năng: Quản lý tài liệu | Module tải lên, phân loại, xem, tải xuống, sửa, xóa tài liệu | Trần Viết Hưng |
| **4.3** | Nhóm chức năng: Tìm kiếm ngữ nghĩa | Module tìm kiếm từ khóa, câu hỏi tự nhiên và xếp hạng ngữ nghĩa | Trần Viết Hưng |
| **4.4** | Nhóm chức năng: Gợi ý tài liệu thông minh | Module gợi ý theo môn học, chủ đề quan tâm và lịch sử tìm kiếm | Trần Viết Hưng |
| **4.5** | Nhóm chức năng: Quản trị hệ thống | Module quản lý tài khoản, kiểm duyệt tài liệu và danh mục | Nguyễn Thanh Huyền |
| **5.0** | Dữ liệu thử nghiệm, Kiểm thử và Đánh giá | Bộ dữ liệu mẫu, test case và báo cáo kiểm thử đánh giá | Bùi Đình Quang Khải |
| **6.0** | Triển khai MVP và Bàn giao | Phiên bản MVP hoàn chỉnh, tài liệu hướng dẫn và slide demo | Nguyễn Thanh Huyền |

## 3.6. Kết luận

Cấu trúc phân rã công việc (WBS) đã chia nhỏ dự án thành 6 giai đoạn rõ ràng với trọng tâm là 5 nhóm chức năng cốt lõi gồm: Quản lý người dùng, Quản lý tài liệu, Tìm kiếm ngữ nghĩa, Gợi ý tài liệu thông minh và Quản trị hệ thống. Việc phân rã chi tiết đến từng gói công việc giúp Nhóm 05 – 66HTTT2 kiểm soát tốt phạm vi đề tài, tránh dàn trải và làm cơ sở trực tiếp để xây dựng ma trận trách nhiệm RACI cũng như lập kế hoạch tiến độ triển khai tiếp theo .
