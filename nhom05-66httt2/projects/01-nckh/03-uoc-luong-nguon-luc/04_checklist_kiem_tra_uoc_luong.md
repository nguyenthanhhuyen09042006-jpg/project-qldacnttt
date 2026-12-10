# 4. CHECKLIST KIỂM TRA ƯỚC LƯỢNG NGUỒN LỰC (15 TIÊU CHÍ)

- **Dự án:** Hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên
- **Nhóm:** Nhóm 05 – 66HTTT2 (`nhom05-66httt2`)

## Nhóm A — Kiểm tra phạm vi và độ bao phủ ước lượng
- [ ] **C01.** 100% gói công việc WBS Cấp 3 (In-Scope) và GitHub Issues tương ứng đều có dòng ước lượng nguồn lực (không bỏ sót gói nào). — *Minh chứng:* `02_bang_uoc_luong_pert_wbs.md` (Mục 2.1) & GitHub Project.
- [ ] **C02.** Đã tính đủ các công việc ẩn thường bị bỏ quên: họp nhóm định kỳ, thu thập/làm sạch dữ liệu, tích hợp hệ thống, kiểm thử, sửa lỗi, viết báo cáo NCKH và chuẩn bị slide bảo vệ. — *Minh chứng:* `02_bang_uoc_luong_pert_wbs.md` (các mã WBS 5.x, 6.x và `HID-01`, `HID-02`).
- [ ] **C03.** Tuyệt đối không đưa hạng mục thuộc danh sách Out-of-Scope (Task 01) vào bảng ước lượng. — *Minh chứng:* Đối chiếu phạm vi MVP trong `02_bang_uoc_luong_pert_wbs.md`.
- [ ] **C04.** Đã tách bạch và ước lượng đủ cả nguồn lực nhân sự lẫn phi nhân sự; sử dụng đơn vị đo thống nhất toàn bảng. — *Minh chứng:* `01_co_cau_va_nang_luc_nguon_luc.md` (Mục 1.1) & `02_bang_uoc_luong_pert_wbs.md` (Mục 2.3).

## Nhóm B — Kiểm tra phương pháp và độ tin cậy số liệu
- [ ] **C05.** Mọi gói công việc WBS Cấp 3 đều áp dụng ước lượng 3 điểm PERT thỏa mãn `O <= M <= P` và tính chính xác `E = (O + 4M + P) / 6`, `sigma = (P - O) / 6`. — *Minh chứng:* `02_bang_uoc_luong_pert_wbs.md` (Mục 2.1).
- [ ] **C06.** Các gói công việc có độ bất định cao (`sigma` lớn hoặc chênh lệch `P - O` lớn) đã được đánh dấu cảnh báo rủi ro tiến độ. — *Minh chứng:* Cột cảnh báo bất định trong `02_bang_uoc_luong_pert_wbs.md` (Mục 2.1).
- [ ] **C07.** Có cột hoặc mục giải trình Cơ sở ước lượng (`Basis of Estimates`) rõ ràng. — *Minh chứng:* Cột `Cơ sở ước lượng` trong `02_bang_uoc_luong_pert_wbs.md` (Mục 2.1).
- [ ] **C08.** Quỹ giờ làm việc áp dụng `Focus Factor` (0.70–0.80), không giả định 100%; khoản dự phòng rủi ro (10%–20%) được tách thành dòng riêng. — *Minh chứng:* `01_co_cau_va_nang_luc_nguon_luc.md` (Mục 1.3) & `02_bang_uoc_luong_pert_wbs.md` (Mục 2.2).

## Nhóm C — Kiểm tra đánh giá năng lực thực tế và cân bằng nguồn lực
- [ ] **C09.** Quỹ giờ khả dụng (`Available Hours`) của từng thành viên đã trừ lịch học chính khóa, lịch thi và lịch bận cá nhân. — *Minh chứng:* `01_co_cau_va_nang_luc_nguon_luc.md` (Mục 1.3).
- [ ] **C10.** Sau khi cân bằng tải, không có thành viên nào bị quá tải (`Utilization > 100%`) và chênh lệch `Utilization %` giữa cao nhất và thấp nhất ở mức hợp lý (khuyến nghị `<= 20%`). — *Minh chứng:* `03_danh_gia_va_can_bang_nguon_luc.md` (Mục 3.4).
- [ ] **C11.** Đã hoàn thành Skill Matrix, chỉ rõ Skill Gap và Single Point of Failure, kèm phương án đào tạo/dự phòng cụ thể. — *Minh chứng:* `01_co_cau_va_nang_luc_nguon_luc.md` (Mục 1.2) & `03_danh_gia_va_can_bang_nguon_luc.md` (Mục 3.2).
- [ ] **C12.** Đã đánh giá tính khả thi của dữ liệu, cấu hình phần cứng/Cloud và chi phí; có phương án dự phòng miễn phí/khả thi. — *Minh chứng:* `01_co_cau_va_nang_luc_nguon_luc.md` (Mục 1.4) & `03_danh_gia_va_can_bang_nguon_luc.md` (Mục 3.3).

## Nhóm D — Kiểm tra tính đồng bộ với GitHub Projects và kỷ luật Git
- [ ] **C13.** Trường `Estimate` và `Start Date`/`Target Date` trên GitHub Projects (Task 02) đã được cập nhật khớp với kết quả PERT sau cân bằng tải. — *Minh chứng:* Bảng GitHub Project `TH2 - Quan ly du an NCKH - nhom05-66httt2`.
- [ ] **C14.** 100% thành viên có tên trong `danhsachnhom.md` tự tham gia ước lượng phần việc của mình và có ít nhất 01 commit mang mã `[task03]` từ tài khoản GitHub cá nhân. — *Minh chứng:* Lịch sử commit trên nhánh `nhom05-66httt2` (`git log`).
- [ ] **C15.** Không commit vào nhánh `main`, không sửa tệp gốc (`README.md`, `.gitignore`, `_template_nhom/`), không đẩy tệp rác (`~$*`, `*.zip`, `node_modules/`...). — *Minh chứng:* Kiểm tra `git status` và nhánh `nhom05-66httt2`.
