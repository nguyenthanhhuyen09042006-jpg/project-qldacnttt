# 1. CẤU HÌNH GITHUB PROJECT VÀ ISSUE TEMPLATE – NHÓM 05

## 1.1. Thông tin chung

- **Tên dự án:** Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên.
- **Nhóm thực hiện:** Nhóm 05 – Lớp 66HTTT2 (`nhom05-66httt2`).
- **Học phần:** Quản Lý Dự Án Công Nghệ Thông Tin (QLDACNTT).
- **Nhóm trưởng (Project Manager):** Nguyễn Thanh Huyền.
- **Giảng viên hướng dẫn:** Đỗ Oanh Cường.
- **Kho lưu trữ (Fork):** `https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt` (nhánh làm việc: `nhom05-66httt2`).
- **Tên GitHub Project:** `[QLDACNTT] nhom05-66httt2 - Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên`.
- **Khung thời gian kế hoạch:** `30/11/2026 – 02/01/2027` (`34 ngày`, ≈ `4,86 tuần`, đồng bộ với 34 gói WBS từ `#2` đến `#35`, quỹ giờ khả dụng `69,21 giờ/thành viên`, tổng nhóm `276,86 giờ`). *(Thay thế baseline sơ bộ ban đầu `30/11/2026 – 25/12/2026` / `26 ngày` / `52,5 giờ` sau khi gia hạn lịch hoàn thành các mốc cuối sang `02/01/2027` theo [04_ke_hoach_tien_do_va_dieu_phoi.md](./04_ke_hoach_tien_do_va_dieu_phoi.md) và bộ tài liệu `03-uoc-luong-nguon-luc/`)*.

---

## 1.2. Cấu trúc bảng quản lý (Board Columns) và trường dữ liệu (Custom Fields)

### 1.2.1. Các cột trạng thái trên Board (`Status`)

| Cột trạng thái | Ý nghĩa quản lý | Điều kiện chuyển trạng thái |
| :--- | :--- | :--- |
| **Todo** | Nhiệm vụ đã xác định từ WBS, gán người phụ trách và hạn hoàn thành, chờ đến lượt triển khai | Mặc định khi khởi tạo Issue từ cây WBS |
| **In Progress** | Thành viên đang trực tiếp thực hiện tài liệu, thiết kế, lập trình hoặc kiểm thử | Thành viên bắt đầu xử lý Issue và cập nhật tiến độ |
| **In Review** | Đã có đầu ra, đang chờ rà soát | Có commit và reviewer, chưa nghiệm thu |
| **Done** | Đã hoàn thành đầy đủ sản phẩm đầu ra, đẩy lên nhánh `nhom05-66httt2` và đạt Acceptance Criteria | Có commit tham chiếu `Refs #<số-issue>` và được rà soát chéo |

### 1.2.2. Các trường dữ liệu tùy chỉnh (Project Fields)

| Tên trường | Kiểu dữ liệu | Mục đích sử dụng |
| :--- | :--- | :--- |
| `Title` | Text (mặc định) | Tên nhiệm vụ theo chuẩn `[WBS x.y(.z)] <Tên gói công việc>` |
| `Assignees` | User (GitHub) | Gán trực tiếp tài khoản GitHub cá nhân của thành viên chịu trách nhiệm |
| `Status` | Single Select | Theo dõi tiến độ thẻ qua 4 trạng thái: `Todo`, `In Progress`, `In Review`, `Done` |
| `Phụ Trách` | Text / Single Select | Hiển thị rõ họ tên thành viên phụ trách chính theo ma trận RACI & cân bằng tải |
| `Start Date` | Date | Ngày bắt đầu dự kiến của gói công việc (`30/11/2026 – 01/01/2027`) |
| `Target Date` | Date | Hạn chót hoàn thành gói công việc (`01/12/2026 – 02/01/2027`) |
| `Estimate` | Number (giờ) | Giờ công kỳ vọng (`E`) sau ước lượng PERT 3 điểm và cân bằng tải (Task 03: 34 Issues = 170h, HID = 10h, tổng 180h cơ bản / 207h kể dự phòng) |

---

## 1.3. Các chế độ xem (Views) và ảnh minh họa

GitHub Project được cấu hình **03 chế độ xem** phục vụ theo dõi toàn diện:

1. **Table View (`./images/table_view.png.png`):** Hiển thị dạng bảng toàn bộ 34 Issues (`#2`–`#35`) kèm `Phụ Trách`, `Status`, `Start Date`, `Target Date`, `Estimate`.
2. **Board View (`./images/board_view.png.png`):** Bảng Kanban theo 4 cột `Todo` / `In Progress` / `In Review` / `Done` để theo dõi luồng công việc hằng ngày.
3. **Roadmap View (`./images/roadmap_view.png.png`):** Biểu đồ dòng thời gian (`30/11/2026 – 02/01/2027`) giúp phát hiện sớm chồng chéo lịch và điểm nghẽn phụ thuộc.

> **Ghi chú:** Các tệp ảnh trong thư mục `images/` (`table_view.png.png`, `board_view.png.png`, `roadmap_view.png.png`, `issue_review_sample.png`) là ảnh TH2 lịch sử; cần ảnh mới cho workflow BTL.

---

## 1.4. ISSUE TEMPLATE – NHÓM 05

Mọi Issue (`#2`–`#35`) thuộc đề tài NCKH đều được khởi tạo theo cấu trúc chuẩn sau:

```markdown
# ISSUE TEMPLATE – NHÓM 05

## 1. Mã WBS
- WBS ID: WBS-x.y.z
- Giai đoạn: ...

## 2. Mô tả công việc
Mô tả chi tiết nội dung công việc cần thực hiện, mục tiêu và phạm vi thực hiện.

## 3. Sản phẩm đầu ra (Deliverable)
- ...
- ...

## 4. Công việc phụ thuộc (Dependencies)
- Depends on #... (nếu có)
- Nếu không có, ghi: Không có.

## 5. Tiêu chí nghiệm thu (Acceptance Criteria)
- [ ] Hoàn thành đầy đủ nội dung công việc theo yêu cầu.
- [ ] Sản phẩm đầu ra được lưu đúng thư mục trong repository.
- [ ] Kết quả được kiểm tra và xác nhận bởi người có trách nhiệm.
```


## 1.5. Workflow BTL

> **Rà soát BTL #36 (28/12/2026):** Baseline MVP 30/11/2026–02/01/2027 (34 ngày lịch); BTL 28/12/2026–14/01/2027; thi 15/01/2027. Kế hoạch hiệu chỉnh chờ PM xác nhận, không phải kết quả thực tế.
Milestone M_FINAL; Issues #36–45; labels final-project, risk:high, quality-gate; 3 risk #43–45. BTL - Table, BTL - Board, BTL - Roadmap. Todo → In Progress → In Review → Done theo minh chứng, commit Refs #36; Closes chỉ sau nghiệm thu.


## Rà soát bổ sung ngày 29/12/2026 (Refs #36 #43)

- Đã đổi tên khung nhìn Boar → Board và View 6 → BTL - Roadmap, giữ nguyên lọc final-project trên BTL Roadmap.
- Chuẩn hóa trường Priority theo label hiện có của từng Issue, bảo toàn các label và assignee. Không suy diễn mức ưu tiên từ việc nằm trên đường găng.
- 10 thay đổi High → Medium: #2, #15, #18, #23, #24, #29, #30, #31, #32, #34; 2 thay đổi Medium → High: #8, #22.
- Sử dụng Assignees để hiển thị người thực hiện; đầu mối E chi tiết tại bảng ánh xạ WBS–Issue và PERT (không giả định có trường Phụ Trách riêng).
- Project có đủ 10 Issue cuối kỳ #36–45, M_FINAL, Start/Target và assignee, 3 risk:high. #36/#43 chuyển In Review → In Progress khi sửa bổ sung, quay lại In Review sau bàn giao thực; các nhãn và milestone được giữ nguyên.
- Chưa dùng Closes #36/#43 hoặc ảnh final để giả lập hoàn thành; cần review, duyệt baseline và BAC, rồi mới Done.
