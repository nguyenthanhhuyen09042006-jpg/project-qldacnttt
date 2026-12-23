# 04. CHECKLIST KIỂM TRA LỊCH BIỂU DỰ ÁN

## 1. Thông tin chung

- **Dự án:** Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên.
- **Nhóm:** Nhóm 05 – 66HTTT2.
- **Phạm vi kiểm tra:** Danh sách hoạt động, thời lượng, quan hệ phụ thuộc, mạng AON, CPM, Gantt và tính nhất quán với TH3.
- **Quy ước:** 4 giờ hiệu quả/người/ngày; 7 ngày/tuần; quan hệ FS.

## 2. Checklist danh sách hoạt động và PERT

| STT | Nội dung kiểm tra | Tiêu chí đạt | Trạng thái |
|---:|---|---|---|
| 1 | Đủ 34 gói WBS cấp 3 | Đối chiếu File 02 TH3, không thiếu mã | [x] |
| 2 | Đủ 2 công việc ẩn | Có HID-01 và HID-02 | [x] |
| 3 | Tổng số dòng ước lượng | 36 dòng trong PERT TH3 | [x] |
| 4 | Tổng E | Bằng 180 person-hours | [x] |
| 5 | Quỹ dự phòng | 15% × 180 = 27 giờ | [x] |
| 6 | Tổng kế hoạch | 180 + 27 = 207 giờ | [x] |
| 7 | Phân biệt Capacity và Demand | 276,86 giờ là năng lực khả dụng (`69,21h × 4`); 180/207 giờ là nhu cầu | [x] |
| 8 | Quy đổi Duration | Duration = E/4 theo giả định CPM | [x] |
| 9 | Đơn vị thời gian | Ngày lịch, 7 ngày/tuần | [x] |
| 10 | Công việc nhiều người | Không tự động chia E cho số thành viên | [x] |

## 3. Checklist quan hệ phụ thuộc và mạng công việc

| STT | Nội dung kiểm tra | Tiêu chí đạt | Trạng thái |
|---:|---|---|---|
| 1 | Công việc khởi đầu | Có ít nhất một hoạt động không có tiền nhiệm | [x] |
| 2 | Công việc kết thúc | Tất cả nhánh cần bàn giao đều nối tới Finish | [x] |
| 3 | Quan hệ FS | Tiền nhiệm hoàn thành trước khi kế tiếp bắt đầu | [x] |
| 4 | Không có chu trình | Không tồn tại quan hệ phụ thuộc vòng | [x] |
| 5 | Công việc song song | Các nhánh độc lập được phép chạy đồng thời | [x] |
| 6 | HID-01 | Được quản lý như hoạt động lặp lại/hammock | [x] |
| 7 | HID-02 | Được đưa vào mạng như công việc tích hợp một lần | [x] |
| 8 | Điều kiện kiểm thử | Kiểm thử sau khi các module cần thiết đã sẵn sàng | [x] |
| 9 | Tính hợp lý kỹ thuật | Quan hệ giữa thiết kế, phát triển, tích hợp, kiểm thử và triển khai hợp lý | [x] |

## 4. Checklist tính CPM

| STT | Nội dung kiểm tra | Công thức/tiêu chí | Trạng thái |
|---:|---|---|---|
| 1 | Forward Pass | ES = max(EF tiền nhiệm) | [x] |
| 2 | Kết thúc sớm | EF = ES + Duration | [x] |
| 3 | Backward Pass | LF = min(LS kế tiếp) | [x] |
| 4 | Bắt đầu muộn | LS = LF − Duration | [x] |
| 5 | Float | Total Float & Free Float tính đúng công thức | [x] |
| 6 | Đường găng | Công việc có Total Float = 0 | [x] |
| 7 | Thời gian dự án | Bằng EF lớn nhất tại Finish (`24,75 ngày`) | [x] |
| 8 | Kiểm tra đường găng | Tổng Duration trên đường găng bằng thời gian dự án | [x] |
| 9 | Làm tròn | Tính trên số chưa làm tròn; chỉ làm tròn khi trình bày | [x] |

## 5. Kết quả kiểm tra theo mô hình hiện tại

| Chỉ tiêu | Kết quả |
|---|---:|
| Số hoạt động trong mạng CPM | 35 (34 WBS + HID-02) |
| Công việc lặp lại theo dõi riêng | HID-01 |
| Tổng E PERT | 180 person-hours |
| Dự phòng TH3 | 27 person-hours |
| Tổng kế hoạch gồm dự phòng | 207 person-hours |
| Thời lượng CPM sớm nhất | 24,75 ngày lịch |
| Khung lịch kế hoạch | 34 ngày lịch |
| Chênh lệch khung lịch và CPM | 9,25 ngày |
| Công việc có Float = 0 | Theo bảng CPM tại File 02 |

## 6. Checklist Gantt và kiểm soát tiến độ

| STT | Nội dung kiểm tra | Tiêu chí đạt | Trạng thái |
|---:|---|---|---|
| 1 | Gantt khớp CPM | Mốc ES–EF khớp bảng CPM | [x] |
| 2 | Thể hiện công việc song song | Có các thanh thời gian chồng lấn hợp lý | [x] |
| 3 | HID-01 | Có thanh theo dõi xuyên suốt dự án | [x] |
| 4 | Dự phòng | Theo dõi riêng, không cộng nhầm vào Duration từng hoạt động | [x] |
| 5 | Công việc găng | Được đánh dấu `:crit` / tô đỏ trên AON & Gantt | [x] |
| 6 | Công việc gần găng | Theo dõi Float thấp, đặc biệt 5.3 (`0,50`) và `2.3`/`4.4.3` (`1,00`) | [x] |
| 7 | Xung đột tài nguyên | Đã rà soát chồng chéo theo người tại Mục 5.1 File 03 | [x] |
| 8 | Thay đổi lịch | Cập nhật đồng bộ Gantt, CPM và GitHub Projects | ☐ *(theo dõi liên tục)* |

## 7. Các điểm cần nhóm xác nhận trước khi nộp

- [ ] Xác nhận quan hệ tiền nhiệm trong File 01 phù hợp với thứ tự triển khai thực tế.
- [ ] Xác nhận HID-02 chỉ bắt đầu sau khi các module đầu vào đã sẵn sàng.
- [ ] Xác nhận HID-01 được theo dõi xuyên suốt, không tính như một chuỗi công việc tuần tự.
- [ ] Xác nhận giả định Duration = E/4 phù hợp cách nhóm muốn lập lịch. Nếu phân công nhiều người làm đồng thời, cập nhật thời lượng và tính lại CPM.
- [ ] Kiểm tra lại sơ đồ AON và Gantt sau khi thay đổi quan hệ phụ thuộc.
- [ ] Đối chiếu tổng E, dự phòng và Capacity với File 02 TH3.
- [ ] Tất cả 4 file có cùng tên dự án, nhóm, ngày bắt đầu/kết thúc và quy ước tính.
- [ ] Kiểm tra Markdown, sơ đồ Mermaid và bảng không bị lỗi hiển thị trên GitHub.

## 8. Kết luận kiểm tra

Theo bộ giả định hiện tại, dữ liệu PERT TH3 được giữ nguyên: 180 person-hours cơ bản, 27 person-hours dự phòng và 207 person-hours tổng kế hoạch. Mạng CPM có 35 hoạt động tuần tự (34 WBS và HID-02), còn HID-01 là hoạt động lặp lại được theo dõi riêng. Thời gian hoàn thành sớm nhất tính được là 24,75 ngày lịch, nằm trong khung 34 ngày lịch.

Kết quả chỉ được xem là bản lịch biểu cuối cùng sau khi nhóm xác nhận quan hệ phụ thuộc và cách phân bổ người thực hiện. Nếu các giả định này thay đổi, phải tính lại CPM và cập nhật Gantt trước khi nộp.
