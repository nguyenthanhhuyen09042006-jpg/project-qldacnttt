
# 4. CHECKLIST KIỂM TRA ƯỚC LƯỢNG NGUỒN LỰC DỰ ÁN

## Thông tin chung

- **Tên dự án:** Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên.
- **Nhóm thực hiện:** Nhóm 05 – 66HTTT2 (`nhom05-66httt2`).
- **Học phần:** Quản Lý Dự Án Công Nghệ Thông Tin.
- **Nhóm trưởng:** Nguyễn Thanh Huyền.
- **Khung thời gian kế hoạch:** 30/11/2026 – 25/12/2026.
- **Tài liệu kiểm tra:** 
  - `01_co_cau_va_nang_luc_nguon_luc.md`
  - `02_bang_uoc_luong_pert_wbs.md`
  - `03_danh_gia_va_can_bang_nguon_luc.md`
  - `TH2_anh_xa_github_projects.md`
  - GitHub Projects và GitHub Issues của Nhóm 05.

**Quy ước:**
- `[x]`: Đã kiểm tra và có minh chứng.
- `[ ]`: Chưa hoàn thành hoặc cần kiểm tra, bổ sung minh chứng.
- Mỗi tiêu chí phải ghi rõ vị trí tài liệu, bảng hoặc Issue dùng để đối chiếu.

---

## NHÓM A — KIỂM TRA PHẠM VI VÀ ĐỘ BAO PHỦ ƯỚC LƯỢNG

### C01. Bao phủ 100% WBS cấp 3 và GitHub Issues

- [ ] 100% gói công việc WBS cấp 3 thuộc phạm vi dự án đều có dòng ước lượng nguồn lực.
- [ ] Các gói công việc có Issue tương ứng trên GitHub Projects.
- **Minh chứng / Vị trí đối chiếu:** File `02_bang_uoc_luong_pert_wbs.md`, bảng ước lượng PERT gồm 34 gói công việc; đối chiếu cây WBS và danh sách GitHub Issues từ #2 đến #35.

### C02. Tính đủ các công việc ẩn

- [ ] Đã tính đến thời gian họp nhóm và đồng bộ tiến độ.
- [ ] Đã tính đến thu thập, chuẩn hóa và làm sạch dữ liệu.
- [ ] Đã tính đến tích hợp hệ thống, kiểm thử và sửa lỗi.
- [ ] Đã tính đến viết báo cáo, hoàn thiện tài liệu và chuẩn bị slide bảo vệ.
- **Minh chứng / Vị trí đối chiếu:** File `02_bang_uoc_luong_pert_wbs.md`, các dòng HID-01, HID-02 và các gói công việc thuộc WBS 5.1–5.4, 6.1–6.3.

### C03. Không đưa công việc ngoài phạm vi vào ước lượng

- [ ] Các công việc được ước lượng đều thuộc phạm vi In-Scope đã xác định trong TH1.
- [ ] Không tự ý bổ sung các chức năng thuộc danh sách Out-of-Scope.
- **Minh chứng / Vị trí đối chiếu:** File `02_tuyen_bo_pham_vi.md`, danh sách In-Scope và Out-of-Scope; đối chiếu với File `03_wbs_phan_ra_cong_viec.md` và bảng PERT.

### C04. Phân loại đầy đủ nguồn lực

- [ ] Đã xác định nguồn lực nhân sự của cả 4 thành viên.
- [ ] Đã xác định nguồn lực hạ tầng, thiết bị và tài nguyên tính toán.
- [ ] Đã xác định phần mềm, công cụ và dữ liệu phục vụ dự án.
- [ ] Đã xác định ngân sách và khoản dự phòng rủi ro.
- **Minh chứng / Vị trí đối chiếu:** File `01_co_cau_va_nang_luc_nguon_luc.md`, mục RBS; File `02_bang_uoc_luong_pert_wbs.md`, mục dự toán nguồn lực.

---

## NHÓM B — KIỂM TRA PHƯƠNG PHÁP VÀ ĐỘ TIN CẬY SỐ LIỆU

### C05. Kiểm tra công thức PERT

- [x] Các gói công việc có đủ ba giá trị O, M, P.
- [x] Các giá trị thỏa mãn điều kiện O ≤ M ≤ P.
- [x] Giá trị kỳ vọng E được tính theo công thức E = (O + 4M + P) / 6.
- [x] Độ lệch chuẩn sigma được tính theo công thức sigma = (P - O) / 6.
- **Minh chứng / Vị trí đối chiếu:** File `02_bang_uoc_luong_pert_wbs.md`, bảng PERT 34 gói công việc và phần công thức tính toán.

### C06. Cảnh báo các gói công việc có độ bất định cao

- [ ] Đã xác định các gói công việc có sigma lớn hoặc khoảng chênh lệch P - O lớn.
- [ ] Đã ghi nhận rủi ro tiến độ và phương án xử lý tương ứng.
- **Minh chứng / Vị trí đối chiếu:** File `02_bang_uoc_luong_pert_wbs.md`, cột sigma và phần phân tích rủi ro; ưu tiên rà soát WBS 2.2 có sigma = 1,33 giờ.

### C07. Có cơ sở ước lượng (Basis of Estimates)

- [ ] Các giá trị O, M, P có cơ sở giải thích cụ thể.
- [ ] Cơ sở ước lượng gắn với khối lượng công việc, độ phức tạp kỹ thuật và năng lực thành viên.
- [ ] Không sử dụng số liệu tùy ý mà không có giải thích.
- **Minh chứng / Vị trí đối chiếu:** File `02_bang_uoc_luong_pert_wbs.md`, mục cơ sở ước lượng và bảng PERT.

### C08. Kiểm tra Focus Factor và Contingency Reserve

- [x] Đã sử dụng Focus Factor = 0,75, nằm trong khoảng 0,70–0,80.
- [x] Đã tách riêng khoản dự phòng rủi ro 15%, nằm trong khoảng 10%–20%.
- [x] Đã phân biệt nhu cầu nguồn lực cơ sở và nhu cầu sau khi cộng dự phòng.
- **Minh chứng / Vị trí đối chiếu:** File `01_co_cau_va_nang_luc_nguon_luc.md`, mục quỹ giờ khả dụng; File `02_bang_uoc_luong_pert_wbs.md`, phần tổng hợp 180 giờ và dự phòng 27 giờ.

---

## NHÓM C — KIỂM TRA CAPACITY VÀ TÍNH KHẢ THI

### C09. Kiểm tra quỹ giờ khả dụng

- [ ] Đã xác nhận thời gian rảnh thực tế của từng thành viên.
- [ ] Đã trừ lịch học chính khóa, lịch thi và công việc cá nhân.
- [ ] Đã thống nhất quỹ giờ khả dụng trước khi phân công công việc.
- **Minh chứng / Vị trí đối chiếu:** File `01_co_cau_va_nang_luc_nguon_luc.md`, bảng Available Hours; cần bổ sung xác nhận lịch rảnh thực tế của Nguyễn Thanh Huyền, Vũ Thu Thủy, Trần Viết Hưng và Bùi Đình Quang Khải.

### C10. Kiểm tra cân bằng tải nguồn lực

- [x] Đã tính Utilization (%) cho từng thành viên.
- [x] Không có thành viên vượt quá 100% công suất khả dụng theo số liệu kế hoạch.
- [x] Đã so sánh mức sử dụng nguồn lực trước và sau cân bằng.
- [x] Chênh lệch Utilization giữa thành viên cao nhất và thấp nhất sau cân bằng không vượt quá 20 điểm phần trăm.
- **Minh chứng / Vị trí đối chiếu:** File `03_danh_gia_va_can_bang_nguon_luc.md`, bảng so sánh trước – sau cân bằng; mức sử dụng sau cân bằng lần lượt là Huyền 91,43%, Thủy 81,90%, Hưng 91,43%, Khải 78,10%.

### C11. Kiểm tra kỹ năng, Skill Gap và SPOF

- [ ] Đã xây dựng Skill Matrix cho các thành viên theo thang điểm 1–5.
- [ ] Đã xác định các kỹ năng còn thiếu hoặc chưa đáp ứng yêu cầu công việc.
- [ ] Đã nhận diện các vị trí có nguy cơ phụ thuộc vào một thành viên (SPOF).
- [ ] Đã đề xuất phương án đào tạo, hỗ trợ chéo hoặc người dự phòng.
- **Minh chứng / Vị trí đối chiếu:** File `01_co_cau_va_nang_luc_nguon_luc.md`, bảng Skill Matrix; File `03_danh_gia_va_can_bang_nguon_luc.md`, mục Skill Gap và SPOF. Cần xác nhận lại mức kỹ năng với từng thành viên.

### C12. Kiểm tra tính khả thi của dữ liệu, hạ tầng và ngân sách

- [ ] Đã xác định nguồn dữ liệu phục vụ nghiên cứu và thử nghiệm.
- [ ] Đã đánh giá khả năng đáp ứng của máy tính và tài nguyên tính toán.
- [ ] Đã có phương án sử dụng công cụ hoặc nền tảng miễn phí khi cần thiết.
- [ ] Đã dự toán chi phí và xác định khoản dự phòng.
- **Minh chứng / Vị trí đối chiếu:** File `01_co_cau_va_nang_luc_nguon_luc.md`, mục nguồn lực phi nhân sự; File `02_bang_uoc_luong_pert_wbs.md`, mục dự toán ngân sách và chi phí dự phòng.

---

## NHÓM D — KIỂM TRA GITHUB PROJECTS VÀ KỶ LUẬT GIT

### C13. Đồng bộ Estimate và thời gian trên GitHub Projects

- [ ] Đã cập nhật Estimate của các Issue theo giá trị E trong bảng PERT.
- [ ] Đã cập nhật Start Date và Target Date phù hợp với kế hoạch sau cân bằng tải.
- [ ] Đã kiểm tra Assignee trên GitHub Projects khớp với phân công trong tài liệu.
- [ ] Các thay đổi phân công hoặc kế hoạch đã có ghi chú giải thích trên Issue khi cần thiết.
- **Minh chứng / Vị trí đối chiếu:** GitHub Projects của Nhóm 05, các Issue #2–#35; đối chiếu File `02_bang_uoc_luong_pert_wbs.md` và File `03_danh_gia_va_can_bang_nguon_luc.md`.

### C14. Kiểm tra sự tham gia và commit của các thành viên

- [ ] Nguyễn Thanh Huyền đã có ít nhất 01 commit `[task03]` bằng tài khoản GitHub cá nhân.
- [ ] Vũ Thu Thủy đã có ít nhất 01 commit `[task03]` bằng tài khoản GitHub cá nhân.
- [ ] Trần Viết Hưng đã có ít nhất 01 commit `[task03]` bằng tài khoản GitHub cá nhân.
- [ ] Bùi Đình Quang Khải đã có ít nhất 01 commit `[task03]` bằng tài khoản GitHub cá nhân.
- **Minh chứng / Vị trí đối chiếu:** Lịch sử Commits trên nhánh `nhom05-66httt2`; đối chiếu tên tác giả, thông điệp commit và phần việc của từng thành viên.

### C15. Kiểm tra quy định về nhánh và tệp nộp bài

- [x] Các thay đổi TH3 được thực hiện trên nhánh `nhom05-66httt2`, không commit trực tiếp vào `main`.
- [ ] Không chỉnh sửa các tệp gốc không thuộc phạm vi bài thực hành.
- [ ] Không đưa tệp rác, tệp tạm, thư mục `node_modules/` hoặc tệp không liên quan lên kho GitHub.
- **Minh chứng / Vị trí đối chiếu:** Lịch sử commit trên GitHub; lệnh `git status`; kiểm tra cấu trúc thư mục `03-uoc-luong-nguon-luc/`.

---

## TỔNG HỢP KẾT QUẢ TỰ KIỂM TRA

| Nhóm tiêu chí | Số tiêu chí | Trạng thái |
|---|---:|---|
| Nhóm A – Phạm vi và độ bao phủ | 4 | Cần rà soát minh chứng |
| Nhóm B – Phương pháp và độ tin cậy | 4 | Đã kiểm tra một phần |
| Nhóm C – Capacity và tính khả thi | 4 | Cần xác nhận thực tế |
| Nhóm D – GitHub Projects và Git | 3 | Cần kiểm tra trên GitHub |
| **Tổng cộng** | **15** | **Chưa kết luận hoàn thành** |

## KẾT LUẬN

Checklist C01–C15 được sử dụng để rà soát tính đầy đủ, chính xác và nhất quán của hồ sơ ước lượng nguồn lực dự án Nhóm 05.

Nhóm chỉ xác nhận hoàn thành một tiêu chí khi đã kiểm tra và có minh chứng cụ thể. Các mục còn để trống cần được bổ sung hoặc xác nhận trước khi nộp bài TH3.

**Người tổng hợp:** Nguyễn Thanh Huyền – Project Manager  
**Nhóm:** Nhóm 05 – 66HTTT2
