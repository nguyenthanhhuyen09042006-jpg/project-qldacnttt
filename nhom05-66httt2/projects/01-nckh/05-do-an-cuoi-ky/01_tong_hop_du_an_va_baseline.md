# 01. TỔNG HỢP DỰ ÁN VÀ BASELINE – NHÓM 05 / CSE392

**Ngày rà soát:** 28/12/2026. **Issue:** [#36](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/issues/36). **Phiên bản:** 1.1 – bản hiệu chỉnh, chờ PM và review chéo trước khi khóa chính thức. Nhánh `nhom05-66httt2`.

## 1. Project Charter rút gọn (Ch. 1–4, 7)

**Đề tài:** Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên Trường Đại học Thủy lợi. **Bài toán:** Tài liệu phân tán, truy vấn từ khóa khó tìm đúng nội dung, thiếu kiểm duyệt và gợi ý phù hợp. MVP web tập trung tài liệu có lớp text, quản lý theo quyền, tìm kiếm từ khóa/ngữ nghĩa, gợi ý, kiểm duyệt.

**Ba mục tiêu SMART (kế hoạch đến 02/01/2027):**

1. 34/34 gói WBS có Issue, RACI, PERT và CPM đồng bộ; kiểm tra 3 Baseline, minh chứng commit.
2. MVP 5 nhóm chức năng; 40–60 tài liệu mẫu, 15–20 truy vấn ground truth; đo Recall@5, MRR, Precision@5, HitRate@5.
3. 30–40 ca kiểm thử bao phủ 5 module; không còn Critical/Major chưa xử lý tại nghiệm thu; đủ tài liệu hướng dẫn và demo.

| Thành viên | Vai trò | Trách nhiệm chính |
|---|---|---|
| Nguyễn Thanh Huyền | PM / Admin Dev | Tiến độ, phạm vi, điều phối, chất lượng, quản trị |
| Vũ Thu Thủy | BA / UI | Khảo sát, đặc tả, giao diện, hỗ trợ QA và hướng dẫn |
| Trần Viết Hưng | Technical Dev | Kiến trúc, API, NLP/Embedding, tìm kiếm |
| Bùi Đình Quang Khải | Data/QA | Dữ liệu, RACI, kiểm thử, đánh giá |

**Ràng buộc:** 4 người × 19h/tuần × Focus 0,75; 34 ngày lịch cho kế hoạch MVP 30/11/2026–02/01/2027. MVP ưu tiên công cụ miễn phí, PostgreSQL/FAISS, React/FastAPI; không thương mại hóa. Hồ sơ BTL bắt đầu 28/12/2026, khóa trước bảo vệ 24h (14/01/2027), thi 15/01/2027. Chỉ nhánh nhóm, không sửa mẫu gốc hoặc main. Các mục tiêu là kế hoạch; chưa tuyên bố MVP, test hoặc nghiệm thu đã hoàn thành.

## 2. Ba đường cơ sở kế thừa

### 2.1. Scope Baseline

- 6 giai đoạn; **34 gói lá In-Scope**, 19 gói cấp 2 và 15 cấp 3 ở 5 module GĐ4. 34 Issues #2–35; 2 hoạt động ẩn ngoài số đếm WBS (HID-01/02). 7 nhóm Out-of-Scope: đa trường, SSO/hệ thống nội bộ, native app, LLM chatbot, OCR chuyên sâu, thương mại hóa, cloud quy mô lớn.
- [Scope Statement](../01-pham-vi-du-an/02_tuyen_bo_pham_vi.md), [WBS](../01-pham-vi-du-an/03_wbs_phan_ra_cong_viec.md), [RACI](../01-pham-vi-du-an/04_raci_va_kiem_soat_pham_vi.md).
- Một A/gói và ít nhất một R; không suy tỷ lệ đóng góp thực tế từ số WBS.

### 2.2. Resource Baseline

O/M/P=119/180/241h, E=180h (170h 34 WBS + 10h HID). Quỹ giờ 19×34/7×0,75×4=276,8571429h. Dự phòng nỗ lực 15%=27h, Total 207h, còn 69,86h.

| Thành viên | Issues đầu mối | E WBS | HID | E tổng | Utilization | E + 15% | Utilization gồm dự phòng |
|---|---|---:|---:|---:|---:|---:|---:|
| Huyền | #2, #4, #5, #15, #16, #20, #26, #27, #28, #33, #35 | 41 | 3 | 44 | 63,57% | 50,60 | 73,11% |
| Thủy | #6, #8, #9, #12, #23, #24, #30, #34 | 41 | 2 | 43 | 62,13% | 49,45 | 71,44% |
| Hưng | #7, #10, #13, #14, #19, #22 | 41 | 3 | 44 | 63,57% | 50,60 | 73,11% |
| Khải | #3, #11, #17, #18, #21, #25, #29, #31, #32 | 47 | 2 | 49 | 70,79% | 56,35 | 81,41% |
| **Nhóm** | 34 | 170 | 10 | 180 | 65,02% | 207 | 74,77% |

Đầu mối E #30, #34 đề xuất Thủy (đã có trong assignee); giữ các đồng phụ trách. [PERT chi tiết](../03-uoc-luong-nguon-luc/02_bang_uoc_luong_pert_wbs.md), [cân bằng](../03-uoc-luong-nguon-luc/03_danh_gia_va_can_bang_nguon_luc.md).
Chuyển Hưng #37: BAC tính **180h × đơn giá Junior/Fresher 150–250k/h + hạ tầng/cloud + 10% dự phòng chi phí** theo đề; không dùng 207h rồi cộng lặp dự phòng. BAC chưa phê duyệt; Khải #40 dùng BAC và lịch sau khi được xác nhận.

### 2.3. Schedule Baseline

- Khởi đầu 30/11/2026, mục tiêu kết thúc 02/01/2027 (34 ngày lịch).
- CPM FS lag 0, D=E/4 ngày mô hình, 35 hoạt động; HID-01 5h định kỳ theo dõi riêng.
- Đường găng 21 hoạt động: 1.1 → 1.2 → 2.1 → 2.2 → 2.4 → 3.1 → 3.2 → 3.4 → 4.1.1 → 4.2.1 → 4.5.2 → 4.3.1 → 4.3.2 → 4.3.3 → 4.4.3 → HID-02 → 5.2 → 5.4 → 6.1 → 6.2 → 6.3.
- DCP = **29,50 ngày**; sigma đường găng = 0,790569 ngày; Z=(34−29,5)/0,790569=**5,69** (giả định độc lập, đường găng cố định).
- Lịch cân bằng tải theo slot 15 phút: **32,4375 ngày**, kết thúc dự kiến 01/01/2027; đệm 1,5625 ngày; 4h/ngày/người, 14,25h/tuần/người, tuần cuối tối đa 12h. Đây là mô hình, không phải lịch thực tế; dự phòng 27h được quản lý riêng, phải tính lại khi phát sinh trên găng.
- [FS](../04-lich-bieu-va-duong-gang/01_quan_he_phu_thuoc_va_thoi_luong.md) | [CPM](../04-lich-bieu-va-duong-gang/02_mang_cong_viec_va_duong_gang_cpm.md) | [Gantt](../04-lich-bieu-va-duong-gang/03_bieu_do_gantt_va_toi_uu_tien_do.md).

## 3. Nhật ký sửa lỗi Task 01–04

Nguồn: rà soát nội dung kho và GitHub Issues ngày 28/12/2026. Chưa có bản ghi nhận xét trực tiếp của GVHD để gán các lỗi cho giảng viên; không tạo nhận xét hoặc SHA giả. Mỗi dòng mô tả lỗi quan sát và commit khắc phục thực tế. 

| Mã | Vị trí | Trước sửa / nguyên nhân | Sau sửa | SHA thực |
|---|---|---|---|---|
| T01-01 | 01_tong_quan_va_muc_tieu.md | Thiếu SMART định lượng; phân biệt lưu/xem/tải và mốc BTL | Bổ sung 3 SMART, mục tiêu chưa phải kết quả | [79eb237](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/commit/79eb2375595209e82ed4e1ef1535fce6b8e2958e) |
| T01-02 | 02_tuyen_bo_pham_vi.md | Thiếu đếm WBS, ràng buộc và thống nhất stack | 34 gói lá, 7 loại trừ; 5 module, PostgreSQL/FAISS; chi phí quy đổi | [769b21d](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/commit/769b21d498fa3fc32298494a0f5282a03b794eda) |
| T01-03 | 03_wbs_phan_ra_cong_viec.md | Nhầm số cấp, 3 đường dẫn, tên Project, checklist | 19 cấp 2 + 15 cấp 3; sửa đường dẫn và thông tin | [49274b1](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/commit/49274b11144f91b8f4e0c874d42e18bafaa39a7f) |
| T01-04 | 04_raci_va_kiem_soat_pham_vi.md | RACI thiếu một số R so với assignee; 25% chưa chứng thực | Mỗi gói 1 A, ít nhất 1 R; cập nhật assignees, số đếm | [12f2d47](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/commit/12f2d475449d3b8ce99ab64da9f7dd41862e9e79) |
| T02 | 4 tệp Task 02 | Sai status, tên/ảnh, Estimate 232h, owner và mốc không khớp FS | 4 status, ánh xạ 34 Issue với E 170h, snapshot lịch sử và mốc cân bằng mới | [68269e8](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/commit/68269e83089dedf37187d9b1b28dfc98ff234ff6) |
| T03-01 | 01_co_cau_va_nang_luc_nguon_luc.md | Capacity 400h không khớp 19h/tuần đã xác nhận | 276,86h; 69,21h/người, Focus 0,75 | [5036083](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/commit/50360839b4a5d72a30a7afe78bdeaa5e60700452) |
| T03-02 | 02_bang_uoc_luong_pert_wbs.md | Tổng nhóm O/P sai và phân bổ không khớp assignee | 119/180/241; E 180; GĐ4 O/P 44/88, HID 6/14; phân bổ 44–43–44–49 | [ad1d6d7](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/commit/ad1d6d774407cb3b71d2fe811f50977e76401951) |
| T03-03 | 03_danh_gia_va_can_bang_nguon_luc.md | Capacity/Utilization và tải không khớp | 65,02% cơ bản; 74,77% gồm dự phòng; phân tải theo Issue | [df4544f](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/commit/df4544f63b38502c21e2b2f76fc3e3692f1a269f) |
| T03-04 | 04_checklist_kiem_tra_uoc_luong.md | Checklist dùng capacity cũ | Chuẩn hóa theo 276,86h và 44–43–44–49; chờ xác nhận thật | [f1566ed](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/commit/f1566edd5b5b4577a6d1bb8468c92e3413b84cf4) |
| T04-01 | 01_quan_he_phu_thuoc_va_thoi_luong.md | FS thiếu xác thực/duyệt trước tìm kiếm và đủ đầu vào tích hợp | Các quan hệ được bổ sung, 35 hoạt động, HID-01 tách | [20eac6e](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/commit/20eac6e860fcb5fb5e3bbc4f715fdce73ab54a91) |
| T04-02 | 02_mang_cong_viec_va_duong_gang_cpm.md | AON và bảng không đồng nhất; DCP 24,75d theo mạng thiếu | 29,50d, 21 hoạt động găng, Z=5,69 | [b7c5472](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/commit/b7c547288602f923648844e2179733da46a0e4ef) |
| T04-03 | 03_bieu_do_gantt_va_toi_uu_tien_do.md | Gantt làm tròn gây lệch, công việc trùng người | Lịch 32,4375 ngày, từng ngày/tuần, không trùng slot | [065b899](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/commit/065b899c61ac6e29174f63cc1f8384fb3d852b38) |
| T04-04 | 04_checklist_kiem_tra_lich_bieu.md | Checklist kết luận theo 24,75d cũ | Kiểm tra mô hình mới; phân biệt nghiệm thu thực tế | [1ec8858](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/commit/1ec88587efcc634702de4b040e0f794154239518) |

**Còn cần xác nhận:** (1) xin/đối chiếu góp ý GVHD thực tế và bổ sung từng dòng; (2) #12 thiếu wireframe admin; #15 prototype localStorage chưa chứng minh DB; #32 closed nhưng Todo, kiểm tra lại QA; #31 đã gán milestone GĐ5; (3) Estimate đã đồng bộ 34/34, tổng 170h; Start/Target Project đã ghi đối chiếu, còn FS/mốc kế hoạch mới cần PM duyệt; không gán ngày thực hiện lùi; (4) PM phê duyệt đầu mối E và 3 baseline; Hưng xác nhận BAC, Khải kiểm tra lịch; (5) kiểm tra thực tế Skill Matrix, giờ thực và QA.

**Cập nhật trực tiếp Project:** 30 ô Estimate sai đã sửa, 34/34 khớp E và tổng 170h; #31 đã gán milestone GĐ5; giữ ngày và trạng thái các Issue cũ. Bảng ánh xạ cập nhật tại [48b28e5](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/commit/48b28e5857ea2e0c837b3962fc8ebfaf9657c718).

## 4. Đối chiếu 5 thao tác bắt buộc GitHub Projects

| Thao tác | Minh chứng / trạng thái |
|---|---|
| 1. M_FINAL due trước 24h | M_FINAL, due 14/01/2027 |
| 2. Ba labels | final-project, risk:high, quality-gate |
| 3. 6–10 Issues BTL đủ fields | #36–45 (10 Issues), assignee, milestone, start/target |
| 4. Ít nhất 3 risk:high | #43–45 |
| 5. Workflow + evidence | #36 đã Todo → In Progress, commit Refs #36; In Review sau bàn giao thực, Done/Closes chỉ sau nghiệm thu; board_final.png/roadmap_final.png chụp khi kết thúc thật |

## 5. Cổng phê duyệt

- [ ] PM kiểm tra 3 baseline, xác nhận/duyệt đầu mối E.
- [ ] GVHD feedback được đối chiếu với nhật ký SHA.
- [ ] Kiểm tra chéo Task 01–04 và đồng bộ BAC/Project Fields.
- [ ] Issue #36 In Review → Done khi đạt điều kiện; không đóng khi còn thiếu bằng chứng.


**Truy vết commit:** Một số commit web được GitHub tự đặt tiêu đề mô tả, dù đã nhập Refs #36; toàn bộ SHA thật được dẫn tại Issue #36. Commit Task02 68269e8 có Refs #36 trực tiếp. Không sửa lịch sử Git để đổi tiêu đề commit.


## 6. Nhật ký ứng phó R01 – FINAL-08 / Issue #43 (29/12/2026)

**Risk Owner:** Nguyễn Thanh Huyền (PM). **Chiến lược:** Mitigate. **Ràng buộc:** 28–30/12/2026; liên kết [#43](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/issues/43), [#36](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/issues/36), [#37](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/issues/37). Kết quả dưới đây là kiểm tra tài liệu và dữ liệu Project có trợ lý AI hỗ trợ, không phải xác nhận nghiệm thu MVP hoặc phê duyệt của giảng viên.

### 6.1. Bảng trước/sau và minh chứng kiểm tra lại

| Hạng mục | Trước ứng phó | Kết quả kiểm tra ngày 29/12 | Minh chứng / kết luận |
|---|---|---|---|
| Scope / Estimate | 232h trên 34 Issue, 30 ô lệch E | Đọc trực tiếp Table: 34/34 mã WBS khớp từng E, tổng 170h; 19 lá cấp 2 + 15 lá cấp 3 | [48b28e5](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/commit/48b28e5857ea2e0c837b3962fc8ebfaf9657c718); PASS |
| PERT | Cần thống nhất tổng O/M/P và HID | Tái tính từng dòng: 36/36 E=(O+4M+P)/6 đúng; tổng 119/180/241h, E=170+5+5=180h, sigma tổng 3,73h | [ad1d6d7](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/commit/ad1d6d774407cb3b71d2fe811f50977e76401951); chuẩn hóa mô tả 34 gói lá tại [d77deed](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/commit/d77deedae1f8db889d57c62c178f105fa5e12b0a); PASS |
| Capacity | 400h (100h/người) | 19×34/7×0,75×4=276,857143h; 69,214286h/người. Cũ cao hơn 123,14h; nếu dùng 400h, utilization giả thấp 45% cơ bản / 51,75% gồm dự phòng | [5036083](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/commit/50360839b4a5d72a30a7afe78bdeaa5e60700452); PASS về tính toán |
| Cân bằng tải | Phân bổ 48–43–48–41; ngưỡng cũ 100h/người còn trong mục 3.6 Task03 trước sửa bổ sung | E=44–43–44–49h; +15%=50,60–49,45–50,60–56,35h; tổng 207h, còn 69,86h; utilization 65,02% / 74,77%. Ngưỡng kiểm soát đúng 69,214286h/người, không dùng 100h | [df4544f](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/commit/df4544f63b38502c21e2b2f76fc3e3692f1a269f); đã sửa ngưỡng trong tệp nguồn: [95a6d9a](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/commit/95a6d9add13b57ec7aa252b5cf0ccf5db052b8e4); còn chờ PM duyệt đầu mối #30/#34 |
| CPM | 24,75 ngày theo mạng FS thiếu | Forward/backward pass 35/35 hoạt động hợp lệ, 175h mạng + 5h HID-01 ngoài mạng; DCP=29,50d, 21 găng; variance 0,625 ngày², sigma=0,790569, Z=5,69 | [b7c5472](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/commit/b7c547288602f923648844e2179733da46a0e4ef); PASS mô hình |
| Gantt | Mốc Project cũ khác FS mới | Kiểm tra tổng giờ theo ngày của 175h mạng: không quá 4h/người/ngày; cộng HID-01 theo tuần, không quá 14,25h/người/tuần (tuần cuối 12h); model 32,4375 ngày, đệm 1,5625 ngày. HID-01 chưa có ngày/slot họp thực tế | [065b899](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/commit/065b899c61ac6e29174f63cc1f8384fb3d852b38); PASS kế hoạch, không phải giờ thực |
| BAC | Có nguy cơ lấy Capacity 276,86/400h hoặc 207h làm đầu vào dự toán | Dùng E=180h, không lấy capacity hoặc cộng lặp 27h. BAC=(180×r + C_hạ_tầng)×1,10; r thuộc khoảng 150.000–250.000 VND/h theo đề. Hưng #37 xác định r, C, PV và kiểm tra tổng PV=BAC | PENDING, chưa có tệp 02 hoặc BAC được duyệt |

**Kiểm tra số liệu BAC:** Tiền nhân công quy đổi trước dự phòng là 27–45 triệu VND theo khoảng đơn giá đề bài. Nếu lấy 207h thay 180h rồi cộng tiếp 10%, sai thêm 4,455–7,425 triệu VND (cùng đơn giá, cùng chi phí hạ tầng). Đây là phân tích độ nhạy, không phải BAC chính thức hoặc tiền đã chi.

### 6.2. Sai lệch lịch còn tồn tại và hành động kiểm soát

So sánh Start Date của kế nhiệm với Target Date của tiền nhiệm trong bảng Project trực tiếp (FS lag=0) thấy 15 cạnh có Start sớm hơn Target: #2→#3, #6→#7, #10→#11, #10→#13, #14→#15, #14→#17, #17→#18, #29→#18, #27→#20, #20→#21, #29→#30, #30→#32, #31→#32, #33→#34, #34→#35. Ví dụ #21 Start 14/12 nhưng #20 Target 20/12; #18 Start 12/12 nhưng #29 Target 27/12. Đây là **mốc kế hoạch cũ** chứ không chứng minh thứ tự thực hiện thực tế. Không ghi đè lịch sử hoặc đổi trạng thái để làm đẹp số liệu; #32 vẫn closed / Project Todo, chờ QA. Khải đối chiếu FS/Gantt và đề xuất lịch cập nhật theo CR, PM duyệt rồi mới đồng bộ các trường kế hoạch; ghi ngày hiệu lực và giữ snapshot cũ. Mốc BTL khác mốc MVP: 28/12/2026 đến khóa kho 14/01/2027, bảo vệ 15/01/2027.

### 6.3. Đánh giá rủi ro còn lại và bàn giao

| Risk | P | I | P×I | Trạng thái / cơ sở |
|---|---:|---:|---:|---|
| R01 trước Mitigate | 5 | 5 | 25 | Cao; số liệu tài liệu và Project mâu thuẫn |
| R01 sau kiểm tra (đề xuất) | 4 | 5 | 20 | Cao; số học đã đồng bộ nhưng còn 15 cạnh lịch sử lệch FS, đầu mối E và BAC chưa duyệt |
| Mục tiêu sau nghiệm thu | 2 | 5 | 10 | Chưa đạt; chỉ đánh giá lại khi có PM/QA và BAC/PV đã xác nhận |

P/I thang 1–5; mức cao đề xuất ≥15; giữ nhãn risk:high và Issue mở. Trigger: bất kỳ mã WBS/Estimate/E lệch; quỹ giờ sai; FS hoặc mốc găng thay đổi; dự báo tải vượt 69,214286h/người; PV tổng khác BAC; HSMT không khớp BAC. PM kiểm tra khi có thay đổi và trước các milestone.

- [x] Kiểm tra WBS–PERT–CPM–Project, công thức capacity và chi phí đầu vào; có bảng trước/sau và SHA thật.
- [ ] PM duyệt thay đổi lịch, 3 Baseline, đầu mối #30/#34 và phản biện GVHD trong #36.
- [ ] Hưng (#37) xác nhận BAC, PV, chuyển dòng R01 vào Risk Register (P=4, I=5, score=20 đề xuất, Mitigate, owner PM, link #43). Không tạo hoặc ghi đè tệp 02 của Hưng.
- [ ] Khải kiểm tra lịch/FS, #32 và đầu vào HSMT; PM đánh giá lại residual score và nghiệm thu #43.

**Điều kiện Done:** các cổng trên đạt, có review độc lập và link commit thật; dùng Refs #43 khi bàn giao, Closes #43 khi nghiệm thu. Tại thời điểm kiểm tra Project có đủ 10 thẻ FINAL-01..10, các mốc và assignee; 3 thẻ risk:high #43–45; #43 đã In Progress. Không chụp ảnh final thay cho minh chứng cuối kỳ.


## 7. Nhật ký khắc phục bổ sung, kiểm tra lại ngày 29/12/2026

Phạm vi: kế thừa Task 01–04, thao tác trên nhánh nhóm, không sửa main/template. Kết quả đối chiếu tài liệu có trợ lý AI hỗ trợ; không thay thế xác nhận của thành viên hoặc GVHD.

| Hạng mục | Trước sửa | Sau sửa | Commit SHA thật |
|---|---|---|---|
| Task 01 / WBS | Luồng thiếu In Review | 4 trạng thái, có review trước Done | [2af12e9](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/commit/2af12e9fa347594ec3fc21aa981b5116802dee67) |
| Task 01 / SRS | NFR chung chung | Mục tiêu trung bình tìm kiếm <500ms, gợi ý <100ms; quy định test | [0289267](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/commit/028926752913640d08e2a7ee58b51d446b462261) |
| Task 01 / Wireframe | Link giữ chỗ, 5 ảnh chưa render, thiếu admin | Liên kết repo; 3 admin low-fidelity, chờ xác nhận thiết kế gốc | [a9ee576](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/commit/a9ee576d9ddd8542144f6d3c85226920e4798777) |
| Task 02 / Cấu hình | 12 Priority lệch label, Boar và View 6 | Đồng bộ theo label, Board và BTL - Roadmap | [fc851f1](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/commit/fc851f1a07a7c2472286c404fa8ec911097e887b) |
| Task 02 / Bảng ánh xạ | 15 cạnh FS lệch kế hoạch; Issue status chưa nhất quán | Bảo toàn snapshot, bảng CR-FINAL-01 và trạng thái mới | [6711d55](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/commit/6711d55459ba123db914ebdf81c553c1a888c522) |
| Task 03 / 01 | 193h dư, Focus Factor có thể tính trùng họp | 69,86h, tách HID-01 | [7ccf40d](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/commit/7ccf40d106f2b116a288aea282c0339a4b660d1f) |
| Task 03 / 02 | 4.5.2 thiếu σ, tiêu đề WBS cấp 3 | σ=0,33 và 34 gói lá đến cấp 3 | [ec87d34](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/commit/ec87d340f8ee8bd7d1285020dce721c5d5a3e8c9) |
| Task 03 / 03 | Luồng thiếu In Review | Thêm review, theo dõi baseline và CR | [42bf3ea](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/commit/42bf3ea084bcc9edb194b029b5f1db5cd3206049) |
| Task 03 / 04 | 5 mục checklist dùng nội dung/số cũ | Sửa 15,23,25,27,29; 11/35 đạt đối chiếu tài liệu; 24 chưa xác nhận | [d3dfb86](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/commit/d3dfb8677b8198bb580b72adaa55227717af69e4) |
| Task 04 / 03 | HID-01 chưa có slot | 5h phân theo ngày, không đè slot; giữ CPM 29,50d, lịch 32,4375d | [40b10ed](https://github.com/nguyenthanhhuyen09042006-jpg/project-qldacnttt/commit/40b10ed251c16a09792a62bcd3bc475fce3b370a) |

**Issue và Project thực tế:** #5 cập nhật Depends on #3; #12 mở lại In Review (wireframe); #15 mở lại In Progress (prototype localStorage, RACI Huyền R, chưa có CSDL); #32 mở lại Todo (chưa có chứng cứ QA). Không xóa lịch sử hay hạ điều kiện hoàn thành. 34 WBS: 9 Done, 3 In Review, 4 In Progress, 18 Todo; 9 Closed, 25 Open. Tổng estimate 170h và PERT 180h; capacity 276,86h, 207h gồm dự phòng 15%, còn 69,86h. 12 Priority đồng bộ label hiện có, Boar → Board, View 6 → BTL - Roadmap.

**Phần phải xác nhận tiếp:** 15 cạnh FS lịch cũ lệch mạng theo CR-FINAL-01 (Task02 File 02), chưa tự gán lại kế hoạch khi không có actual/công việc còn lại. Khải đối chiếu, PM duyệt trước cập nhật ngày dự báo; Hưng xác nhận BAC=(180×r+C_hạ tầng)×1,10 và PV; Thủy/Hưng nghiệm thu wireframe, Huyền/Hưng kiểm tra tích hợp hồ sơ, Khải/Hưng báo cáo QA. Giữ #36/#43 In Review sau bàn giao (không Closes và không dùng ảnh final trước nghiệm thu). R01 còn cao (đề xuất P×I=4×5=20); mục tiêu 2×5=10 sau đủ chứng cứ.

Một số commit web bị gợi ý tự động ghi đè tiêu đề [final] trong lúc lưu; các SHA ở bảng là commit thực, không sửa lại lịch sử Git. Commit bản cập nhật nhật ký và bảng ánh xạ có [final], Refs #36/#43.
