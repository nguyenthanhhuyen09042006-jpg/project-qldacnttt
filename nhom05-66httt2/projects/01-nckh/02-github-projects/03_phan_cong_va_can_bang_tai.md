# 3. PHÂN CÔNG TRÁCH NHIỆM VÀ CÂN BẰNG TẢI TRÊN GITHUB PROJECTS

## 3.1. Phân công danh sách GitHub Issues theo thành viên (sau cân bằng tải)

Khung thời gian thực hiện dự án từ **30/11/2026 đến 25/12/2026** (`26 ngày` ≈ `3,7 tuần`), với quỹ giờ khả dụng thực tế của mỗi thành viên là **`52,5 giờ`** (`70,0 giờ thô × Focus Factor 0.75`, tổng toàn nhóm = **`210,0 giờ`**).

| Thành viên | Vai trò chính | Danh sách Issues phụ trách (`#2` – `#35`) | Số Issues | Giờ Issues (`E`) | Công việc ẩn (`HID-01/02`) | Tổng `Demand` (`giờ`) | `Utilization %` |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Nguyễn Thanh Huyền** | PM / Admin Dev | `#2`, `#3`, `#4`, `#5`, `#16` *(chuyển từ Thủy)*, `#26`, `#27`, `#28`, `#34`, `#35` | 10 | `39,0` | `+3,0` | **`42,0`** | **`80,0%`** |
| **Vũ Thu Thủy** | BA / UI Wireframe | `#6`, `#7`, `#8`, `#9`, `#12` *(chuyển từ Hưng)*, `#14`, `#15` | 7 | `41,0` | `+2,0` | **`43,0`** | **`81,9%`** |
| **Trần Viết Hưng** | Technical Dev | `#10`, `#11`, `#13`, `#17`, `#19`, `#20`, `#21`, `#22` | 8 | `45,0` | `+3,0` | **`48,0`** | **`91,4%`** |
| **Bùi Đình Quang Khải** | Data & Testing | `#18` *(chuyển từ Hưng)*, `#23`, `#24`, `#25`, `#29`, `#30`, `#31`, `#32`, `#33` | 9 | `45,0` | `+2,0` | **`47,0`** | **`89,5%`** |
| **Tổng toàn nhóm** | **04 thành viên** | **Đủ 34 Issues (`#2` – `#35`)** | **34** | **`170,0`** | **`+10,0`** | **`180,0`** | **Max `91,4%` – Min `80,0%`** |

---

## 3.2. Các bước điều chuyển cân bằng tải (Resource Leveling)

Khi đối chiếu khối lượng ước lượng PERT với quỹ giờ khả dụng `52,5 giờ/người`, phân công sơ bộ ban đầu khiến **Trần Viết Hưng** bị quá tải (`54,0 giờ` = **`102,9% > 100%`**) và độ chênh lệch tải giữa cao nhất – thấp nhất lên tới **`30,5%`**. Nhóm đã thực hiện **03 điều chuyển** trên GitHub Project:

| STT | Issue | Mã WBS | Công việc điều chuyển | Chuyển từ | Chuyển sang | Giờ công | Lý do & Căn cứ RACI |
| :---: | :---: | :---: | :--- | :--- | :--- | :---: | :--- |
| **1** | **#12** | `WBS 3.3` | Thiết kế giao diện người dùng (UI/UX Wireframe) | Trần Viết Hưng | **Vũ Thu Thủy** | `3,0` | Thủy là `R` trong RACI và có kỹ năng Wireframe (`4/5`), giúp tách khỏi thẻ thiết kế API `#13` của Hưng |
| **2** | **#18** | `WBS 4.2.2` | Phân loại theo môn học, chủ đề | Trần Viết Hưng | **Bùi Đình Quang Khải** | `3,0` | Khải là `R` dữ liệu/phân loại trong RACI, phù hợp chuẩn hóa metadata cho bộ mẫu `#29` |
| **3** | **#16** | `WBS 4.1.3` | Quản lý tài khoản sinh viên | Vũ Thu Thủy | **Nguyễn Thanh Huyền** | `4,0` | Cân bằng lại tải cho Thủy sau khi nhận `#12`, đồng thời liên thông trực tiếp với module quản trị `#26–#28` của Huyền |

### So sánh trước và sau cân bằng tải

| Thành viên | `Demand` trước cân bằng | `Utilization %` trước | Điều chỉnh trên GitHub Project | `Demand` sau cân bằng | `Utilization %` sau | Trạng thái |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Nguyễn Thanh Huyền** | `38,0 giờ` | `72,4%` | `+4,0 giờ` (`#16`) | **`42,0 giờ`** | **`80,0%`** | Tối ưu |
| **Vũ Thu Thủy** | `44,0 giờ` | `83,8%` | `+3,0h` (`#12`) / `-4,0h` (`#16`) | **`43,0 giờ`** | **`81,9%`** | Tối ưu |
| **Trần Viết Hưng** | `54,0 giờ` | **`102,9%` (Quá tải)** | `-6,0 giờ` (`#12`, `#18`) | **`48,0 giờ`** | **`91,4%`** | An toàn (`<= 100%`) |
| **Bùi Đình Quang Khải** | `44,0 giờ` | `83,8%` | `+3,0 giờ` (`#18`) | **`47,0 giờ`** | **`89,5%`** | An toàn (`<= 100%`) |
| **Độ chênh lệch tải (Max – Min)** | — | **`30,5%`** | — | — | **`11,4%` (`<= 20%`)** | **Đạt chuẩn cân bằng** |

---

## 3.3. Quy tắc vận hành và đồng bộ tiến độ trên GitHub Projects

1. **Liên kết Commit với Issue:** Khi thực hiện xong hoặc cập nhật phần việc thuộc Issue nào, thành viên đính kèm mã tham chiếu `Refs #<số-issue>` trong thông điệp commit (ví dụ: `docs(nhom05-66httt2): [task02] hoan thien WBS 1.1 Refs #2`).
2. **Cập nhật trạng thái thẻ đúng thực tế:**
   - Kéo thẻ từ `Todo` sang `In Progress` ngay khi bắt đầu thực hiện.
   - Chỉ chuyển thẻ sang `Done` khi sản phẩm đầu ra đã được đẩy lên nhánh `nhom05-66httt2` và thỏa mãn đầy đủ `Acceptance Criteria` trong Issue.
3. **Kiểm soát phụ thuộc (`Depends on`):** Các Issue thuộc Giai đoạn `3.0` (`#10–#13`) chỉ bắt đầu triển khai đầy đủ sau khi đặc tả `#9` được chốt; các Issue kiểm thử `#30–#32` thực hiện khi các module `#14–#28` và bộ mẫu `#29` hoàn tất.
4. **Đồng bộ liên tài liệu:** Mọi thay đổi về người phụ trách, hạn `Target Date` hoặc `Estimate` trên GitHub Projects phải được phản ánh đồng thời vào [02_bang_anh_xa_wbs_issues.md](./02_bang_anh_xa_wbs_issues.md) và hồ sơ Task 03 (`03-uoc-luong-nguon-luc/`).

---

## 3.4. Đối chiếu phân công thực tế trên GitHub Projects (`assignee:tviethung786-del`)

Theo ảnh chụp bảng `Table` trên GitHub Projects ngày `13/12/2026` (lọc theo tài khoản `tviethung786-del`), danh sách **10 Issues** mà Trần Viết Hưng đang tham gia phụ trách/phối hợp gồm:

| STT | Issue | Mã WBS | Assignees trên GitHub | Start Date – Target Date | Estimate (web) | Priority | Tài liệu / Trạng thái đồng bộ |
| :-: | :---: | :---: | :--- | :---: | :---: | :---: | :--- |
| 1 | **#7** | `2.2` | `tviethung786-del` | `05/12/2026 – 07/12/2026` | `12` | High | Đã tạo & commit `docs/wbs_2.2_nghien_cuu_nlp_embedding_va_semantic_search.md` |
| 2 | **#10** | `3.1` | `tviethung786-del` | `09/12/2026 – 11/12/2026` | `24` | High | Chưa có tệp tài liệu (`Todo` trên GitHub Project) |
| 3 | **#13** | `3.4` | `tviethung786-del` | `10/12/2026 – 12/12/2026` | `24` | High | Chưa có tệp tài liệu (`Todo` trên GitHub Project) |
| 4 | **#14** | `4.1.1` | `tviethung786-del` | `13/12/2026 – 15/12/2026` | `24` | High | Bắt đầu từ `13/12` (hạn `15/12`, chưa đến hạn nộp) |
| 5 | **#19** | `4.2.3` | `tviethung786-del` | `18/12/2026 – 19/12/2026` | `16` | Medium | Chờ triển khai theo lịch |
| 6 | **#22** | `4.3.3` | `tviethung786-del` | `20/12/2026 – 21/12/2026` | `16` | Medium | Chờ triển khai theo lịch |
| 7 | **#32** | `5.4` | `qkhai2512`, `tviethung786-del` | `28/12/2026 – 29/12/2025` *(cần sửa năm `2026`)* | `24` | High | Đang đặt `Done` trên web (cần rà soát lại đúng tiến độ) |
| 8 | **#33** | `6.1` | `nguyenthanhhuyen09042006-jpg`, `tviethung786-del` | `30/12/2026 – 01/01/2027` | `24` | High | Đồng phụ trách giai đoạn bàn giao |
| 9 | **#34** | `6.2` | `nguyenthanhhuyen09042006-jpg`, `tviethung786-del` | `30/12/2026 – 02/01/2027` | `32` | High | Đồng phụ trách giai đoạn bàn giao |
| 10 | **#35** | `6.3` | `nguyenthanhhuyen09042006-jpg`, `tviethung786-del` | `01/01/2027 – 02/01/2027` | `24` | High | Tham gia nghiệm thu toàn nhóm |

> **Lưu ý đồng bộ:** Trên bảng web GitHub Projects, `#7` và `#14` hiện đang gán cho `tviethung786-del` (khác với phân bổ ban đầu cho Thủy trong bảng PERT mục `3.1`), và cột `Estimate` trên web đang nhập theo số giờ khoảng lịch (`12–32`). Nhóm cần thống nhất cập nhật lại trường `Estimate` trên web theo giá trị `E` của Task 03 và điều chỉnh lại `Assignees` nếu giữ nguyên phương án cân bằng tải `80,0%–91,4%`.
