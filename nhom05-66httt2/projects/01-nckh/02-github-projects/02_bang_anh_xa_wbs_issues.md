# 2. BẢNG ÁNH XẠ WBS CẤP 3 VÀO GITHUB ISSUES (TH2)

## 2.1. Thông tin đồng bộ

- **GitHub Project:** `TH2 - Quan ly du an NCKH - nhom05-66httt2`
- **Kho lưu trữ Issues:** `https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/issues`
- **Phạm vi ánh xạ:** 34 gói công việc chi tiết (`WBS 1.1` – `6.3`) ánh xạ **1-1** với 34 GitHub Issues thực tế từ **`#2` đến `#35`** *(lưu ý: `#1` trên repo là Pull Request khởi tạo nhánh nhóm)*.
- **Cập nhật sau cân bằng tải (Task 03):** Giá trị `Estimate` (giờ công kỳ vọng `E` theo PERT), `Phụ Trách` (sau điều chuyển `WBS 3.3`, `4.1.3`, `4.2.2`) và mốc `Start Date` / `Target Date` (`30/11/2026 – 25/12/2026`) được đồng bộ trực tiếp với [02_bang_uoc_luong_pert_wbs.md](../03-uoc-luong-nguon-luc/02_bang_uoc_luong_pert_wbs.md) và [03_danh_gia_va_can_bang_nguon_luc.md](../03-uoc-luong-nguon-luc/03_danh_gia_va_can_bang_nguon_luc.md).

---

## 2.2. Bảng ánh xạ chi tiết 34 Issues (`#2` – `#35`)

| Issue | Mã WBS | Tiêu đề Issue thực tế trên GitHub | Giai đoạn | Phụ trách (sau cân bằng) | Start Date | Target Date | Estimate (`giờ`) | Phụ thuộc (`Depends on`) | Trạng thái |
| :---: | :---: | :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **#2** | `1.1` | `[WBS 1.1] Xây dựng tổng quan và mục tiêu dự án` | 1.0 | Nguyễn Thanh Huyền | 30/11/2026 | 01/12/2026 | `4,0` | — | `Done` |
| **#3** | `1.2` | `[WBS 1.2] Hoàn thiện bộ tài liệu phạm vi, WBS và RACI` | 1.0 | Nguyễn Thanh Huyền *(phối hợp 4 TV)* | 01/12/2026 | 02/12/2026 | `6,0` | `#2` | `Done` |
| **#4** | `1.3` | `[WBS 1.3] Lập kế hoạch tiến độ, theo dõi và điều phối nhóm` | 1.0 | Nguyễn Thanh Huyền | 02/12/2026 | 03/12/2026 | `3,0` | `#3` | `Done` |
| **#5** | `1.4` | `[WBS 1.4] Quản lý rủi ro và tổng hợp báo cáo dự án` | 1.0 | Nguyễn Thanh Huyền | 02/12/2026 | 03/12/2026 | `3,0` | `#3` | `In Progress` |
| **#6** | `2.1` | `[WBS 2.1] Khảo sát nhu cầu quản lý và tìm kiếm tài liệu của sinh viên` | 2.0 | Vũ Thu Thủy | 03/12/2026 | 04/12/2026 | `6,0` | `#2`, `#3` | `Done` |
| **#7** | `2.2` | `[WBS 2.2] Nghiên cứu kỹ thuật NLP, Embedding và Semantic Search` | 2.0 | Vũ Thu Thủy / **Trần Viết Hưng** *(đang phụ trách trên GitHub Project)* | 05/12/2026 | 07/12/2026 | `12,0` | `#6` | `Done` |
| **#8** | `2.3` | `[WBS 2.3] Nghiên cứu phương pháp gợi ý tài liệu học tập thông minh` | 2.0 | Vũ Thu Thủy *(Khải hỗ trợ)* | 06/12/2026 | 07/12/2026 | `8,0` | `#6` | `Done` |
| **#9** | `2.4` | `[WBS 2.4] Phân tích, đặc tả yêu cầu chức năng và phi chức năng (MVP)` | 2.0 | Vũ Thu Thủy | 07/12/2026 | 08/12/2026 | `6,0` | `#7`, `#8` | `In Progress` |
| **#10** | `3.1` | `[WBS 3.1] Thiết kế kiến trúc tổng thể hệ thống` | 3.0 | Trần Viết Hưng | 09/12/2026 | 11/12/2026 | `4,0` | `#9` | `Done` |
| **#11** | `3.2` | `[WBS 3.2] Thiết kế cơ sở dữ liệu và cấu trúc lưu trữ ngữ nghĩa` | 3.0 | Trần Viết Hưng *(Khải hỗ trợ)* | 08/12/2026 | 09/12/2026 | `5,0` | `#10` | `Todo` |
| **#12** | `3.3` | `[WBS 3.3] Thiết kế giao diện người dùng (UI/UX Wireframe)` | 3.0 | **Vũ Thu Thủy** *(chuyển từ Hưng)* | 09/12/2026 | 10/12/2026 | `3,0` | `#9` | `Todo` |
| **#13** | `3.4` | `[WBS 3.4] Thiết kế API và luồng xử lý tìm kiếm, gợi ý` | 3.0 | Trần Viết Hưng | 10/12/2026 | 12/12/2026 | `5,0` | `#10`, `#11` | `In Progress` |
| **#14** | `4.1.1` | `[WBS 4.1.1] Đăng ký và đăng nhập` | 4.0 | Vũ Thu Thủy / **Trần Viết Hưng** *(trên GitHub Project)* | 13/12/2026 | 15/12/2026 | `4,0` | `#11`, `#12`, `#13` | `Todo` |
| **#15** | `4.1.2` | `[WBS 4.1.2] Quản lý thông tin cá nhân` | 4.0 | Vũ Thu Thủy | 10/12/2026 | 11/12/2026 | `2,0` | `#14` | `Todo` |
| **#16** | `4.1.3` | `[WBS 4.1.3] Quản lý tài khoản sinh viên` | 4.0 | **Nguyễn Thanh Huyền** *(chuyển từ Thủy)* | 11/12/2026 | 12/12/2026 | `4,0` | `#14`, `#15` | `Todo` |
| **#17** | `4.2.1` | `[WBS 4.2.1] Tải lên tài liệu` | 4.0 | Trần Viết Hưng | 12/12/2026 | 13/12/2026 | `5,0` | `#11`, `#13`, `#14` | `Todo` |
| **#18** | `4.2.2` | `[WBS 4.2.2] Phân loại theo môn học, chủ đề` | 4.0 | **Bùi Đình Quang Khải** *(chuyển từ Hưng)* | 12/12/2026 | 13/12/2026 | `3,0` | `#17` | `Todo` |
| **#19** | `4.2.3` | `[WBS 4.2.3] Xem, tải xuống, cập nhật và xóa tài liệu` | 4.0 | Trần Viết Hưng | 18/12/2026 | 19/12/2026 | `6,0` | `#17`, `#18` | `Todo` |
| **#20** | `4.3.1` | `[WBS 4.3.1] Tìm kiếm bằng từ khóa` | 4.0 | Trần Viết Hưng | 14/12/2026 | 15/12/2026 | `4,0` | `#18`, `#19` | `Todo` |
| **#21** | `4.3.2` | `[WBS 4.3.2] Tìm kiếm bằng câu hỏi tự nhiên` | 4.0 | Trần Viết Hưng | 14/12/2026 | 15/12/2026 | `6,0` | `#7`, `#13`, `#17` | `Todo` |
| **#22** | `4.3.3` | `[WBS 4.3.3] Tìm tài liệu theo mức độ liên quan về ngữ nghĩa` | 4.0 | Trần Viết Hưng | 20/12/2026 | 21/12/2026 | `10,0` | `#21` | `Todo` |
| **#23** | `4.4.1` | `[WBS 4.4.1] Gợi ý theo môn học` | 4.0 | Bùi Đình Quang Khải | 16/12/2026 | 17/12/2026 | `3,0` | `#8`, `#18` | `Todo` |
| **#24** | `4.4.2` | `[WBS 4.4.2] Gợi ý theo chủ đề quan tâm` | 4.0 | Bùi Đình Quang Khải | 16/12/2026 | 17/12/2026 | `3,0` | `#8`, `#15`, `#18` | `Todo` |
| **#25** | `4.4.3` | `[WBS 4.4.3] Gợi ý dựa trên lịch sử tìm kiếm` | 4.0 | Bùi Đình Quang Khải | 17/12/2026 | 18/12/2026 | `6,0` | `#20`, `#22` | `Todo` |
| **#26** | `4.5.1` | `[WBS 4.5.1] Phát triển chức năng quản lý tài khoản` | 4.0 | Nguyễn Thanh Huyền | 18/12/2026 | 19/12/2026 | `3,0` | `#16` | `Todo` |
| **#27** | `4.5.2` | `[WBS 4.5.2] Phát triển chức năng quản lý vai trò và quyền truy cập` | 4.0 | Nguyễn Thanh Huyền | 18/12/2026 | 19/12/2026 | `3,0` | `#14`, `#26` | `Todo` |
| **#28** | `4.5.3` | `[WBS 4.5.3] Phát triển chức năng quản lý danh mục tài liệu` | 4.0 | Nguyễn Thanh Huyền | 19/12/2026 | 20/12/2026 | `4,0` | `#18`, `#27` | `Todo` |
| **#29** | `5.1` | `[WBS 5.1] Thu thập, chuẩn hóa và phân loại bộ tài liệu mẫu` | 5.0 | Bùi Đình Quang Khải | 20/12/2026 | 21/12/2026 | `6,0` | `#18`, `#28` | `Todo` |
| **#30** | `5.2` | `[WBS 5.2] Kiểm thử chức năng cho 5 nhóm chức năng hệ thống` | 5.0 | Bùi Đình Quang Khải | 21/12/2026 | 22/12/2026 | `8,0` | `#19`, `#22`, `#25`, `#28`, `#29` | `Todo` |
| **#31** | `5.3` | `[WBS 5.3] Đánh giá hiệu quả tìm kiếm ngữ nghĩa và gợi ý tài liệu` | 5.0 | Bùi Đình Quang Khải | 22/12/2026 | 23/12/2026 | `6,0` | `#22`, `#25`, `#29` | `Todo` |
| **#32** | `5.4` | `[WBS 5.4] Khắc phục lỗi và lập báo cáo kiểm thử` | 5.0 | Bùi Đình Quang Khải & Trần Viết Hưng | 28/12/2026 | 29/12/2026 | `4,0` | `#30`, `#31` | `Todo` |
| **#33** | `6.1` | `[WBS 6.1] Hoàn thiện tài liệu và hướng dẫn sử dụng hệ thống` | 6.0 | Nguyễn Thanh Huyền & Trần Viết Hưng | 30/12/2026 | 01/01/2027 | `6,0` | `#32` | `Todo` |
| **#34** | `6.2` | `[WBS 6.2] Triển khai, kiểm tra và hoàn thiện sản phẩm bàn giao` | 6.0 | Nguyễn Thanh Huyền & Trần Viết Hưng | 30/12/2026 | 02/01/2027 | `4,0` | `#33` | `Todo` |
| **#35** | `6.3` | `[WBS 6.3] Nghiệm thu và tổng kết dự án` | 6.0 | Nguyễn Thanh Huyền & Trần Viết Hưng *(cả 4 TV)* | 01/01/2027 | 02/01/2027 | `5,0` | `#34` | `Todo` |

> **Ghi chú đồng bộ tổng giờ công & giao diện GitHub Projects thực tế:**
> - Tổng `Estimate` theo PERT (cột `Estimate` trong bảng trên) của **34 Issues (`#2`–`#35`)** = **`170,0 giờ`** + `10,0 giờ` công việc ẩn (`HID-01`, `HID-02`) = **`180,0 giờ` (`Base Demand`)**, khớp hoàn toàn với hồ sơ Task 03.
> - **Đối chiếu với giao diện GitHub Projects thực tế (lọc `assignee:tviethung786-del` ngày 13/12/2026):**
>   - Trên web GitHub Projects, các ngày thực hiện được giãn tới **`02/01/2027`** (khớp hạn hoàn thành tại [04_ke_hoach_tien_do_va_dieu_phoi.md](./04_ke_hoach_tien_do_va_dieu_phoi.md)), và trường `Estimate` trên giao diện web đang tạm nhập theo thời lượng lịch (`12`, `16`, `24`, `32`) thay vì giá trị PERT (`E`) — cần chuẩn hóa lại trên web theo bảng PERT ở trên khi rà soát `C13`.
>   - `#10` (`WBS 3.1`) đã làm xong tài liệu `wbs_3.1_thiet_ke_kien_truc_tong_the_he_thong.md`; cần đẩy lên nhánh `nhom05-66httt2` và chuyển thẻ trên web từ `In Progress` sang `Done`.
>   - Theo ảnh chụp ngày `13/12/2026`: `#7` đã là `Done`, `#13` đang `In Progress`, `#32` là `Todo` và năm của `Target Date` đã sửa thành `2026`.
>   - Lưu ý nhỏ về tiêu đề trên GitHub: ở `#27` tiêu đề Issue ghi `[WBS 4.5.2] Phát triển chức năng quản lý vai trò và quyền truy cập` (gắn với kiểm duyệt & phân quyền quản trị ở mục `4.5.2` của WBS), còn `#33` và `#34` đang đặt tên hoán đổi nhẹ giữa đóng gói triển khai và tài liệu hướng dẫn so với văn bản WBS; nhóm giữ nguyên số hiệu `#2`–`#35` để liên kết `Refs #<số-issue>` chính xác trên GitHub.