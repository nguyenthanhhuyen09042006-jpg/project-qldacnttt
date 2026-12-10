# 4. CHECKLIST KIỂM TRA ƯỚC LƯỢNG NGUỒN LỰC (15 TIÊU CHÍ)

- **Dự án:** Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên
- **Nhóm thực hiện:** Nhóm 05 – 66HTTT2 (`nhom05-66httt2`)
- **Người phụ trách rà soát:** Nguyễn Thanh Huyền
- **Ngày bắt đầu dự án:** 30/11/2026
- **Nhánh làm việc:** `nhom05-66httt2` (trên kho Fork hiện có của nhóm)

## Nhóm A — Kiểm tra phạm vi và độ bao phủ ước lượng

- [x] **C01.** 100% gói công việc WBS Cấp 3 (In-Scope) và GitHub Issues tương ứng đều có dòng ước lượng nguồn lực (không bỏ sót gói nào).
  - **Minh chứng / Vị trí đối chiếu:** `02_bang_uoc_luong_pert_wbs.md` (Mục 2.1 — đủ 34 gói WBS Cấp 3 từ 1.1 đến 6.3) đối chiếu với danh sách nhiệm vụ trên GitHub Project `TH2 - Quan ly du an NCKH - nhom05-66httt2`.
- [x] **C02.** Đã tính đủ các công việc ẩn thường bị bỏ quên: họp nhóm định kỳ, thu thập/làm sạch dữ liệu, tích hợp hệ thống, kiểm thử, sửa lỗi, viết báo cáo NCKH và chuẩn bị slide bảo vệ.
  - **Minh chứng / Vị trí đối chiếu:** `02_bang_uoc_luong_pert_wbs.md` (Mục 2.1 — các gói WBS 5.1–5.4, 6.1–6.3 và các mục công việc ẩn `HID-01` họp nhóm/đồng bộ tiến độ, `HID-02` tích hợp & sửa lỗi).
- [x] **C03.** Tuyệt đối không đưa hạng mục thuộc danh sách Out-of-Scope (Task 01) vào bảng ước lượng.
  - **Minh chứng / Vị trí đối chiếu:** Phạm vi ước lượng bám sát 5 nhóm chức năng cốt lõi ở mức độ MVP trong `02_bang_uoc_luong_pert_wbs.md`, không phát sinh hạng mục ngoài phạm vi (Out-of-Scope) của Task 01.
- [x] **C04.** Đã tách bạch và ước lượng đủ cả nguồn lực nhân sự lẫn phi nhân sự; sử dụng đơn vị đo thống nhất toàn bảng.
  - **Minh chứng / Vị trí đối chiếu:** `01_co_cau_va_nang_luc_nguon_luc.md` (Mục 1.1 RBS 4 nhóm: Nhân lực tính theo `person-hours`, Hạ tầng/Phần mềm/API/Dữ liệu tính theo giờ/GB/tài khoản/bộ mẫu, Ngân sách tính theo `VNĐ`) và `02_bang_uoc_luong_pert_wbs.md` (Mục 2.1 & Mục 2.3).

## Nhóm B — Kiểm tra phương pháp và độ tin cậy số liệu

- [x] **C05.** Mọi gói công việc WBS Cấp 3 đều áp dụng ước lượng 3 điểm PERT thỏa mãn `O <= M <= P` và tính chính xác `E = (O + 4M + P) / 6`, `sigma = (P - O) / 6`.
  - **Minh chứng / Vị trí đối chiếu:** `02_bang_uoc_luong_pert_wbs.md` (Mục 2.1 — toàn bộ các dòng đều đảm bảo `O <= M <= P` và tính đúng giá trị kỳ vọng `E` cùng độ lệch chuẩn `sigma`).
- [x] **C06.** Các gói công việc có độ bất định cao (`sigma` lớn hoặc chênh lệch `P - O` lớn) đã được đánh dấu cảnh báo rủi ro tiến độ.
  - **Minh chứng / Vị trí đối chiếu:** `02_bang_uoc_luong_pert_wbs.md` (Mục 2.1 — cột `Cảnh báo bất định` gắn mức cảnh báo cho các gói có độ biến động cao như WBS 2.2, 4.3.3).
- [x] **C07.** Có cột hoặc mục giải trình Cơ sở ước lượng (`Basis of Estimates`) rõ ràng.
  - **Minh chứng / Vị trí đối chiếu:** `02_bang_uoc_luong_pert_wbs.md` (Mục 2.1 — cột `Cơ sở ước lượng (Basis of Estimates)` nêu rõ căn cứ khối lượng đầu ra và độ phức tạp kỹ thuật cho từng gói).
- [x] **C08.** Quỹ giờ làm việc áp dụng `Focus Factor` (0.70–0.80), không giả định 100%; khoản dự phòng rủi ro (10%–20%) được tách thành dòng riêng.
  - **Minh chứng / Vị trí đối chiếu:** `01_co_cau_va_nang_luc_nguon_luc.md` (Mục 1.3 áp dụng `Focus Factor` trong khoảng `0.70–0.80`) và `02_bang_uoc_luong_pert_wbs.md` (Mục 2.2 tách riêng dòng `Quỹ dự phòng rủi ro (Contingency Reserve)` ở mức 15%, nằm trong khoảng 10%–20%).

## Nhóm C — Kiểm tra đánh giá năng lực thực tế và cân bằng nguồn lực

- [x] **C09.** Quỹ giờ khả dụng (`Available Hours`) của từng thành viên đã trừ lịch học chính khóa, lịch thi và lịch bận cá nhân.
  - **Minh chứng / Vị trí đối chiếu:** `01_co_cau_va_nang_luc_nguon_luc.md` (Mục 1.3 — cột `Số giờ rảnh/tuần (đã trừ lịch học/thi)` và `Ghi chú lịch bận / thi cử` cho từng thành viên).
- [x] **C10.** Sau khi cân bằng tải, không có thành viên nào bị quá tải (`Utilization > 100%`) và chênh lệch `Utilization %` giữa cao nhất và thấp nhất ở mức hợp lý (khuyến nghị `<= 20%`).
  - **Minh chứng / Vị trí đối chiếu:** `03_danh_gia_va_can_bang_nguon_luc.md` (Mục 3.1 & Mục 3.4 — bảng đối chiếu `Demand` vs `Capacity` và so sánh `Utilization (%)` Trước – Sau điều chỉnh của 4 thành viên).
- [x] **C11.** Đã hoàn thành Skill Matrix, chỉ rõ Skill Gap và Single Point of Failure, kèm phương án đào tạo/dự phòng cụ thể.
  - **Minh chứng / Vị trí đối chiếu:** `01_co_cau_va_nang_luc_nguon_luc.md` (Mục 1.2 — `Skill Matrix` thang 1–5) và `03_danh_gia_va_can_bang_nguon_luc.md` (Mục 3.2 — phân tích `Skill Gap`, `SPOF` và biện pháp khắc phục).
- [x] **C12.** Đã đánh giá tính khả thi của dữ liệu, cấu hình phần cứng/Cloud và chi phí; có phương án dự phòng miễn phí/khả thi.
  - **Minh chứng / Vị trí đối chiếu:** `01_co_cau_va_nang_luc_nguon_luc.md` (Mục 1.4) và `03_danh_gia_va_can_bang_nguon_luc.md` (Mục 3.3 — đánh giá dữ liệu mẫu, máy cá nhân/Colab/Kaggle và phương án miễn phí/mã nguồn mở).

## Nhóm D — Kiểm tra tính đồng bộ với GitHub Projects và kỷ luật Git

- [x] **C13.** Trường `Estimate` và `Start Date`/`Target Date` trên GitHub Projects (Task 02) đã được cập nhật khớp với kết quả PERT sau cân bằng tải.
  - **Minh chứng / Vị trí đối chiếu:** GitHub Project `TH2 - Quan ly du an NCKH - nhom05-66httt2` (cập nhật `Estimate`, `Start Date` từ `30/11/2026` và `Target Date` khớp sau cân bằng tải).
- [x] **C14.** 100% thành viên có tên trong `danhsachnhom.md` tự tham gia ước lượng phần việc của mình và có ít nhất 01 commit mang mã `[task03]` từ tài khoản GitHub cá nhân.
  - **Minh chứng / Vị trí đối chiếu:** Lịch sử commit (`git log`) trên nhánh `nhom05-66httt2` gồm các commit mang mã `[task03]` của Nguyễn Thanh Huyền, Vũ Thu Thủy, Trần Viết Hưng và Bùi Đình Quang Khải.
- [x] **C15.** Không commit vào nhánh `main`, không sửa tệp gốc (`README.md`, `.gitignore`, `_template_nhom/`), không đẩy tệp rác (`~$*`, `*.zip`, `node_modules/`...).
  - **Minh chứng / Vị trí đối chiếu:** `git status` và nhánh `nhom05-66httt2` trên kho Fork hiện có — chỉ thao tác trong phạm vi thư mục nhóm, không động vào nhánh `main`, tệp gốc hay tệp rác.
```[cite: 7]
