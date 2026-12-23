# 03. BIỂU ĐỒ GANTT VÀ TỐI ƯU TIẾN ĐỘ

## 1. Mục tiêu

Biểu đồ Gantt thể hiện thời điểm bắt đầu, kết thúc dự kiến, thời lượng và sự chồng lấn giữa các hoạt động. File này sử dụng kết quả CPM tại File 02.

- Mốc thời gian 0: bắt đầu dự án.
- Đơn vị trục thời gian: ngày lịch.
- Lịch 7 ngày/tuần.
- Duration = E/4 theo quy ước 4 giờ hiệu quả/người/ngày.
- Thời gian hoàn thành sớm nhất của mạng CPM: 24,75 ngày.

## 2. Gantt theo mốc sớm ES–EF

Các mốc dưới đây là ngày tương đối tính từ thời điểm bắt đầu dự án. Để dễ theo dõi, bảng nhóm theo giai đoạn; những công việc cùng khoảng thời gian có thể triển khai song song.

| Mã | Hoạt động | ES | EF | Duration | Ngày lịch dự kiến (`30/11` = Ngày 0) | Ghi chú |
|---|---|---:|---:|---:| :---: |---|
| **1.1** | Tổng quan và mục tiêu | 0,00 | 1,00 | 1,00 | 30/11 – 01/12/2026 | **Găng** (Mở đầu) |
| 1.2 | Phạm vi, WBS, RACI | 1,00 | 2,50 | 1,50 | 01/12 – 02/12/2026 | Nhánh quản lý (`FF=0`) |
| 1.3 | Kế hoạch tiến độ, điều phối | 2,50 | 3,25 | 0,75 | 02/12 – 03/12/2026 | Có Float (`21,50`) |
| 1.4 | Quản lý rủi ro, báo cáo | 2,50 | 3,25 | 0,75 | 02/12 – 03/12/2026 | Có Float (`21,50`) |
| **2.1** | Khảo sát nhu cầu | 1,00 | 2,50 | 1,50 | 01/12 – 02/12/2026 | **Găng** |
| **2.2** | Nghiên cứu NLP/Embedding | 2,50 | 5,50 | 3,00 | 02/12 – 05/12/2026 | **Găng** |
| 2.3 | Nghiên cứu gợi ý | 2,50 | 4,50 | 2,00 | 02/12 – 04/12/2026 | Song song 2.2 (`TF=1,00`) |
| **2.4** | Đặc tả yêu cầu | 5,50 | 7,00 | 1,50 | 05/12 – 07/12/2026 | **Găng** |
| **3.1** | Kiến trúc tổng thể | 7,00 | 8,00 | 1,00 | 07/12 – 08/12/2026 | **Găng** |
| **3.2** | Thiết kế CSDL/vector | 8,00 | 9,25 | 1,25 | 08/12 – 09/12/2026 | **Găng** |
| 3.3 | UI/UX Wireframe | 7,00 | 7,75 | 0,75 | 07/12 – 08/12/2026 | Song song thiết kế (`TF=6,00`) |
| **3.4** | Thiết kế API | 9,25 | 10,50 | 1,25 | 09/12 – 10/12/2026 | **Găng** |
| 4.1.1 | Đăng ký, đăng nhập | 10,50 | 11,50 | 1,00 | 10/12 – 11/12/2026 | Có Float (`TF=3,25`, `FF=0`) |
| 4.1.2 | Quản lý hồ sơ cá nhân | 11,50 | 12,00 | 0,50 | 11/12 – 12/12/2026 | Có Float (`TF=3,25`) |
| 4.1.3 | Quản lý tài khoản sinh viên | 11,50 | 12,50 | 1,00 | 11/12 – 12/12/2026 | Có Float (`TF=4,25`) |
| **4.2.1** | Tải lên tài liệu | 10,50 | 11,75 | 1,25 | 10/12 – 12/12/2026 | **Găng** |
| 4.2.2 | Phân loại tài liệu | 11,75 | 12,50 | 0,75 | 12/12 – 12/12/2026 | Chờ 5.1 (`TF=3,25`, `FF=0`) |
| 4.2.3 | CRUD tài liệu | 11,75 | 13,25 | 1,50 | 12/12 – 13/12/2026 | Có Float (`TF=3,50`) |
| **4.3.1** | Tìm kiếm từ khóa | 11,75 | 12,75 | 1,00 | 12/12 – 13/12/2026 | **Găng** |
| **4.3.2** | Truy vấn tự nhiên | 12,75 | 14,25 | 1,50 | 13/12 – 14/12/2026 | **Găng** |
| **4.3.3** | Tìm kiếm ngữ nghĩa | 14,25 | 16,75 | 2,50 | 14/12 – 17/12/2026 | **Găng** |
| 4.4.1 | Gợi ý theo môn học | 12,50 | 13,25 | 0,75 | 12/12 – 13/12/2026 | Có Float (`TF=4,75`) |
| 4.4.2 | Gợi ý theo chủ đề | 12,50 | 13,25 | 0,75 | 12/12 – 13/12/2026 | Có Float (`TF=4,75`) |
| 4.4.3 | Gợi ý theo lịch sử | 14,25 | 15,75 | 1,50 | 14/12 – 16/12/2026 | Gần găng (`TF=1,00`) |
| 4.5.1 | Quản trị tài khoản | 11,50 | 12,25 | 0,75 | 11/12 – 12/12/2026 | Có Float (`TF=3,50`, `FF=0`) |
| 4.5.2 | Kiểm duyệt tài liệu | 12,25 | 13,00 | 0,75 | 12/12 – 13/12/2026 | Có Float (`TF=5,00`) |
| 4.5.3 | Quản lý danh mục | 12,50 | 13,50 | 1,00 | 12/12 – 13/12/2026 | Có Float (`TF=3,25`) |
| 5.1 | Thu thập và chuẩn hóa dữ liệu | 7,00 | 8,50 | 1,50 | 07/12 – 08/12/2026 | Song song thiết kế (`TF=6,50`) |
| **HID-02** | Tích hợp và sửa lỗi phát sinh | 16,75 | 18,00 | 1,25 | 17/12 – 18/12/2026 | **Găng** |
| **5.2** | Kiểm thử chức năng | 18,00 | 20,00 | 2,00 | 18/12 – 20/12/2026 | **Găng** |
| 5.3 | Đánh giá tìm kiếm/gợi ý | 18,00 | 19,50 | 1,50 | 18/12 – 19/12/2026 | Gần găng (`TF=0,50`) |
| **5.4** | Sửa lỗi, báo cáo kiểm thử | 20,00 | 21,00 | 1,00 | 20/12 – 21/12/2026 | **Găng** |
| **6.1** | Triển khai MVP | 21,00 | 22,50 | 1,50 | 21/12 – 22/12/2026 | **Găng** |
| **6.2** | Tài liệu kỹ thuật/hướng dẫn | 22,50 | 23,50 | 1,00 | 22/12 – 23/12/2026 | **Găng** |
| **6.3** | Báo cáo, slide, demo | 23,50 | 24,75 | 1,25 | 23/12 – 24/12/2026 | **Găng** |

## 3. Biểu diễn Gantt theo Mermaid

Biểu đồ sau thể hiện thứ tự và khoảng thời gian tương đối theo ngày CPM. Các mốc được giữ dưới dạng số ngày trong bảng ES–EF ở trên; Mermaid Gantt dùng ngày lịch minh họa và có thể làm tròn theo ngày khi hiển thị.

```mermaid
gantt
    title Lịch biểu dự án Nhóm 05 – TH4 (Đỏ = Đường găng CPM)
    dateFormat YYYY-MM-DD
    axisFormat %d/%m
    section Khởi tạo và khảo sát
    1.1 Tổng quan mục tiêu       :crit, a1, 2026-11-30, 1d
    1.2 Phạm vi, WBS, RACI       :a12, after a1, 2d
    1.3 Tiến độ & 1.4 Rủi ro     :a13, after a12, 1d
    2.1 Khảo sát nhu cầu         :crit, a2, after a1, 2d
    2.2 Nghiên cứu NLP           :crit, a3, after a2, 3d
    2.3 Nghiên cứu gợi ý         :a4, after a2, 2d
    2.4 Đặc tả yêu cầu           :crit, a5, after a3, 2d
    section Thiết kế và dữ liệu mẫu
    3.1 Kiến trúc                :crit, b1, after a5, 1d
    3.3 UI/UX Wireframe          :b13, after a5, 1d
    5.1 Bộ tài liệu mẫu          :b51, after a5, 2d
    3.2 CSDL và vector           :crit, b2, after b1, 2d
    3.4 Thiết kế API             :crit, b3, after b2, 2d
    section Phát triển và tích hợp
    4.1.1-4.1.3 Người dùng       :c41, after b3, 2d
    4.2.1 Tải tài liệu           :crit, c1, after b3, 2d
    4.2.2-4.2.3 Phân loại & CRUD :c42, after c1, 2d
    4.3.1 Tìm từ khóa            :crit, c2, after c1, 1d
    4.3.2 Truy vấn tự nhiên      :crit, c3, after c2, 2d
    4.3.3 Tìm kiếm ngữ nghĩa     :crit, c4, after c3, 3d
    4.4.1-4.4.3 Gợi ý thông minh :c44, after c42, 3d
    4.5.1-4.5.3 Quản trị         :c45, after c41, 2d
    HID-02 Tích hợp              :crit, c5, after c4, 2d
    section Kiểm thử và bàn giao
    5.2 Kiểm thử chức năng       :crit, d1, after c5, 2d
    5.3 Đánh giá tìm kiếm/gợi ý  :d53, after c5, 2d
    5.4 Sửa lỗi và báo cáo test  :crit, d2, after d1, 1d
    6.1 Triển khai MVP           :crit, d3, after d2, 2d
    6.2 Tài liệu hướng dẫn       :crit, d4, after d3, 1d
    6.3 Báo cáo và demo          :crit, d5, after d4, 2d
    section Hoạt động xuyên suốt
    HID-01 Họp tuần & GitHub     :active, h1, 2026-11-30, 25d
```

**Lưu ý:** Biểu đồ Mermaid là hình minh họa theo ngày nguyên để dễ đọc; bảng ES–EF ở mục 2 mới là dữ liệu CPM chính xác có phần lẻ 0,25/0,50/0,75 ngày. Khi cần biểu đồ chính xác tuyệt đối, nhập bảng ES–EF vào Excel/Project và dùng trục thời gian theo ngày tương đối.

## 4. Công việc lặp lại và dự phòng

- HID-01 – Họp nhóm định kỳ và đồng bộ GitHub Projects: 5 person-hours, phân bố xuyên suốt dự án. Trên Gantt thể hiện bằng một thanh hammock từ đầu đến cuối dự án; không cộng thành một hoạt động nối tiếp.
- Dự phòng TH3: 27 person-hours, bằng 15% × 180 giờ. Đây là quỹ dự phòng nguồn lực, không phải một công việc có quan hệ FS trong mạng CPM.
- Khung thời gian dự án là 34 ngày lịch; thời gian hoàn thành sớm nhất theo CPM hiện tại là 24,75 ngày. Khoảng chênh 9,25 ngày là khoảng đệm lịch theo mô hình, không đồng nhất với 27 giờ dự phòng.

## 5. Phương án tối ưu tiến độ

1. **Bảo vệ đường găng:** Ưu tiên nhân lực và xử lý vướng mắc cho các công việc có Float = 0, đặc biệt 2.2, 2.4, 3.1–3.4, 4.2.1, 4.3.1–4.3.3, HID-02, 5.2, 5.4 và 6.1–6.3.
2. **Tận dụng công việc song song:** Thực hiện 2.3 song song với 2.2; 3.3 song song với 3.1/3.2; 5.1 song song với thiết kế và phát triển khi đủ đầu vào.
3. **Theo dõi công việc gần găng:** 5.3 có Float 0,50 ngày; 2.3 và 4.4.3 có Float 1 ngày. Không để các công việc này chậm vượt Float.
4. **Giảm thời gian chờ tích hợp:** Thống nhất API, schema và quy ước dữ liệu sớm; tích hợp liên tục thay vì đợi tất cả module mới ghép.
5. **Không cắt kiểm thử để rút ngắn lịch:** Có thể chuẩn bị Test Case trong lúc phát triển, nhưng kiểm thử nghiệm thu phải dựa trên phiên bản đã tích hợp.
6. **Cập nhật Gantt định kỳ:** Ghi nhận Actual Start, Actual Finish, Remaining Duration và thay đổi tiền nhiệm trên GitHub Projects.

### 5.1. Kiểm tra xung đột tài nguyên cá nhân (Resource-Constrained Check)

Trong bảng `ES–EF` lý thuyết ở mục 2, một số công việc không găng của **cùng một thành viên** rơi vào cùng khoảng ngày (`11,75 – 13,25`):

| Thành viên | Công việc chồng chéo theo `ES–EF` | Tổng giờ nếu làm cùng lúc | Giải pháp xếp lịch nối tiếp theo `Float` (vẫn đạt `4h/ngày`) |
| :--- | :--- | :---: | :--- |
| **Trần Viết Hưng** | `4.3.1` (găng, `11,75–12,75`) và `4.2.3` (`11,75–13,25`) | `10h` trong `1,5` ngày | Ưu tiên xong `4.3.1` & `4.3.2` đúng mốc găng, dời `4.2.3` (`TF=3,50 ngày`) sang ngày `14,25–15,75` hoặc làm xen kẽ `16,75` trước `HID-02` |
| **Bùi Đình Quang Khải** | `4.2.2` (`11,75–12,50`), `4.4.1` (`12,50–13,25`), `4.4.2` (`12,50–13,25`) | `9h` trong `1,5` ngày | Xếp nối tiếp `4.2.2` $\rightarrow$ `4.4.1` $\rightarrow$ `4.4.2` (`TF=4,75 ngày`, kết thúc `14,00`, vẫn trước `4.4.3` và `HID-02`) |
| **Nguyễn Thanh Huyền** | `4.1.3` (`11,50–12,50`), `4.5.1` (`11,50–12,25`), `4.5.2` (`12,25–13,00`) | `10h` trong `1,5` ngày | Xếp nối tiếp `4.5.1` $\rightarrow$ `4.5.2` $\rightarrow$ `4.5.3` $\rightarrow$ `4.1.3` (tận dụng `TF=3,25–5,00 ngày`, hoàn thành trước `15,00`, không ảnh hưởng đường găng) |

Như vậy, ngay cả khi **xếp nối tiếp toàn bộ các công việc bị trùng của cùng một người** để giữ đúng định mức `4 giờ/ngày/người`, đường găng `24,75 ngày` vẫn **không bị kéo dài** và nằm trọn trong khung `34 ngày` (`30/11/2026 – 02/01/2027`).

## 6. Kết luận

Gantt cho thấy nhiều nhánh công việc được triển khai song song. Theo mô hình CPM, dự án có thời gian hoàn thành sớm nhất 24,75 ngày lịch, nằm trong khung 34 ngày lịch dự kiến. Nhóm cần bảo vệ đường găng, theo dõi các công việc gần găng và cập nhật biểu đồ khi có thay đổi về nguồn lực hoặc quan hệ phụ thuộc.
