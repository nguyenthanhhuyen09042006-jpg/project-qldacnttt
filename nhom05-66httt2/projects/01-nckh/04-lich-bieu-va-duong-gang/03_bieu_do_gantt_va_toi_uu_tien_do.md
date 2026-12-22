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

| Mã | Hoạt động | Bắt đầu sớm ES | Kết thúc sớm EF | Duration | Ghi chú |
|---|---|---:|---:|---:|---|
| 1.1 | Tổng quan và mục tiêu | 0,00 | 1,00 | 1,00 | Mở đầu |
| 1.2 | Phạm vi, WBS, RACI | 1,00 | 2,50 | 1,50 | Nhánh quản lý |
| 1.3 | Kế hoạch tiến độ, điều phối | 2,50 | 3,25 | 0,75 | Có Float |
| 1.4 | Quản lý rủi ro, báo cáo | 2,50 | 3,25 | 0,75 | Có Float |
| 2.1 | Khảo sát nhu cầu | 1,00 | 2,50 | 1,50 | Mở nhánh phân tích |
| 2.2 | Nghiên cứu NLP/Embedding | 2,50 | 5,50 | 3,00 | Găng |
| 2.3 | Nghiên cứu gợi ý | 2,50 | 4,50 | 2,00 | Song song 2.2 |
| 2.4 | Đặc tả yêu cầu | 5,50 | 7,00 | 1,50 | Găng |
| 3.1 | Kiến trúc tổng thể | 7,00 | 8,00 | 1,00 | Găng |
| 3.2 | Thiết kế CSDL/vector | 8,00 | 9,25 | 1,25 | Găng |
| 3.3 | UI/UX Wireframe | 7,00 | 7,75 | 0,75 | Song song thiết kế |
| 3.4 | Thiết kế API | 9,25 | 10,50 | 1,25 | Găng |
| 4.1.1 | Đăng ký, đăng nhập | 10,50 | 11,50 | 1,00 | Có Float |
| 4.1.2 | Quản lý hồ sơ cá nhân | 11,50 | 12,00 | 0,50 | Có Float |
| 4.1.3 | Quản lý tài khoản sinh viên | 11,50 | 12,50 | 1,00 | Có Float |
| 4.2.1 | Tải lên tài liệu | 10,50 | 11,75 | 1,25 | Găng |
| 4.2.2 | Phân loại tài liệu | 11,75 | 12,50 | 0,75 | Chờ 5.1 |
| 4.2.3 | CRUD tài liệu | 11,75 | 13,25 | 1,50 | Có Float |
| 4.3.1 | Tìm kiếm từ khóa | 11,75 | 12,75 | 1,00 | Găng |
| 4.3.2 | Truy vấn tự nhiên | 12,75 | 14,25 | 1,50 | Găng |
| 4.3.3 | Tìm kiếm ngữ nghĩa | 14,25 | 16,75 | 2,50 | Găng |
| 4.4.1 | Gợi ý theo môn học | 12,50 | 13,25 | 0,75 | Có Float |
| 4.4.2 | Gợi ý theo chủ đề | 12,50 | 13,25 | 0,75 | Có Float |
| 4.4.3 | Gợi ý theo lịch sử | 14,25 | 15,75 | 1,50 | Gần găng |
| 4.5.1 | Quản trị tài khoản | 11,50 | 12,25 | 0,75 | Có Float |
| 4.5.2 | Kiểm duyệt tài liệu | 12,25 | 13,00 | 0,75 | Có Float |
| 4.5.3 | Quản lý danh mục | 12,50 | 13,50 | 1,00 | Có Float |
| 5.1 | Thu thập và chuẩn hóa dữ liệu | 7,00 | 8,50 | 1,50 | Song song thiết kế/phát triển |
| HID-02 | Tích hợp và sửa lỗi phát sinh | 16,75 | 18,00 | 1,25 | Găng |
| 5.2 | Kiểm thử chức năng | 18,00 | 20,00 | 2,00 | Găng |
| 5.3 | Đánh giá tìm kiếm/gợi ý | 18,00 | 19,50 | 1,50 | Float 0,50 |
| 5.4 | Sửa lỗi, báo cáo kiểm thử | 20,00 | 21,00 | 1,00 | Găng |
| 6.1 | Triển khai MVP | 21,00 | 22,50 | 1,50 | Găng |
| 6.2 | Tài liệu kỹ thuật/hướng dẫn | 22,50 | 23,50 | 1,00 | Găng |
| 6.3 | Báo cáo, slide, demo | 23,50 | 24,75 | 1,25 | Găng |

## 3. Biểu diễn Gantt theo Mermaid

Biểu đồ sau thể hiện thứ tự và khoảng thời gian tương đối theo ngày CPM. Các mốc được giữ dưới dạng số ngày trong bảng ES–EF ở trên; Mermaid Gantt dùng ngày lịch minh họa và có thể làm tròn theo ngày khi hiển thị.

```mermaid
gantt
    title Lịch biểu dự án Nhóm 05 – TH4 (mốc tương đối)
    dateFormat YYYY-MM-DD
    axisFormat %d/%m
    section Khởi tạo và khảo sát
    1.1 Tổng quan mục tiêu       :a1, 2026-11-30, 1d
    2.1 Khảo sát nhu cầu         :a2, after a1, 2d
    2.2 Nghiên cứu NLP           :a3, after a2, 3d
    2.3 Nghiên cứu gợi ý          :a4, after a2, 2d
    2.4 Đặc tả yêu cầu            :a5, after a3, 2d
    section Thiết kế
    3.1 Kiến trúc                 :b1, after a5, 1d
    3.2 CSDL và vector            :b2, after b1, 2d
    3.4 Thiết kế API              :b3, after b2, 2d
    section Phát triển và tích hợp
    4.2.1 Tải tài liệu            :c1, after b3, 2d
    4.3.1 Tìm từ khóa              :c2, after c1, 1d
    4.3.2 Truy vấn tự nhiên        :c3, after c2, 2d
    4.3.3 Tìm kiếm ngữ nghĩa       :c4, after c3, 3d
    HID-02 Tích hợp                :c5, after c4, 2d
    section Kiểm thử và bàn giao
    5.2 Kiểm thử chức năng         :d1, after c5, 2d
    5.4 Sửa lỗi và báo cáo test    :d2, after d1, 1d
    6.1 Triển khai MVP             :d3, after d2, 2d
    6.2 Tài liệu hướng dẫn         :d4, after d3, 1d
    6.3 Báo cáo và demo            :d5, after d4, 2d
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

## 6. Kết luận

Gantt cho thấy nhiều nhánh công việc được triển khai song song. Theo mô hình CPM, dự án có thời gian hoàn thành sớm nhất 24,75 ngày lịch, nằm trong khung 34 ngày lịch dự kiến. Nhóm cần bảo vệ đường găng, theo dõi các công việc gần găng và cập nhật biểu đồ khi có thay đổi về nguồn lực hoặc quan hệ phụ thuộc.
