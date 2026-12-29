# 4. CHECKLIST KIỂM TRA ƯỚC LƯỢNG NGUỒN LỰC

## 4.1. Thông tin chung

- **Dự án:** Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên.
- **Nhóm:** Nhóm 05 – 66HTTT2.
- **Thời gian:** 30/11/2026 – 02/01/2027.
- **Tài liệu kiểm tra:** File 01 – Cơ cấu và năng lực nguồn lực; File 02 – Bảng ước lượng PERT; File 03 – Đánh giá và cân bằng nguồn lực.
- **Mục đích:** Kiểm tra tính đầy đủ, hợp lý, nhất quán và khả năng kiểm chứng của ước lượng nguồn lực.

> **Quy tắc sử dụng:** Các ô `[x]` là kết quả đối chiếu tính toán/tài liệu ngày 29/12/2026, không thay thế nghiệm thu PM/QA. Giữ `[ ]` với tiêu chí chưa có minh chứng. Không đánh dấu hoàn thành chỉ vì nội dung đã được ghi trong tài liệu. Có thể ghi đường dẫn Issue, PR, biên bản họp hoặc bằng chứng tương ứng ở cột Ghi chú.

## 4.2. Checklist cấu trúc phân rã nguồn lực (RBS)

| STT | Tiêu chí kiểm tra | Trạng thái | Bằng chứng / ghi chú |
|---:|---|:---:|---|
| 1 | RBS đã bao quát nhân lực, thiết bị, phần mềm, dữ liệu, ngân sách và dự phòng | [ ] | |
| 2 | Mỗi nhóm nguồn lực có mô tả, đơn vị đo và mục đích sử dụng | [ ] | |
| 3 | Vai trò 4 thành viên được mô tả rõ ràng và thống nhất với phân công WBS | [ ] | |
| 4 | Thiết bị đã được kiểm kê; cấu hình chưa xác nhận được ghi rõ trạng thái chờ | [ ] | |
| 5 | Phần mềm, framework và dịch vụ có nêu mục đích, trạng thái dự kiến/đang dùng | [ ] | |
| 6 | Nguồn dữ liệu dự kiến có tiêu chí về định dạng, quy mô và quyền sử dụng | [ ] | |

## 4.3. Checklist Skill Matrix, Skill Gap và SPOF

| STT | Tiêu chí kiểm tra | Trạng thái | Bằng chứng / ghi chú |
|---:|---|:---:|---|
| 7 | Skill Matrix có thang điểm 1–5 và mô tả rõ từng mức | [ ] | |
| 8 | Điểm kỹ năng đã được từng thành viên rà soát/xác nhận hoặc ghi rõ là đánh giá dự kiến | [ ] | |
| 9 | Mức kỹ năng yêu cầu được xác định cho từng nhóm kỹ năng trọng yếu | [ ] | |
| 10 | Skill Gap được xác định bằng cách so sánh năng lực hiện có với mức yêu cầu | [ ] | |
| 11 | Có biện pháp cụ thể để xử lý từng Skill Gap quan trọng | [ ] | |
| 12 | SPOF được phân biệt rõ với Skill Gap và chỉ ra các gói công việc phụ thuộc một người | [ ] | |
| 13 | Các gói có SPOF cao có người dự phòng, kế hoạch Pair Work và tài liệu chuyển giao | [ ] | |
| 14 | Khả năng Backup được kiểm tra bằng thực hành, không chỉ chỉ định tên người | [ ] | |

## 4.4. Checklist ước lượng PERT và WBS

| STT | Tiêu chí kiểm tra | Trạng thái | Bằng chứng / ghi chú |
|---:|---|:---:|---|
| 15 | Bảng PERT bao phủ 34 gói lá WBS (19 cấp 2 + 15 cấp 3) và HID-01/02 | [x] | Đối chiếu File 02: 36 dòng |
| 16 | Mỗi dòng có O, M, P và thỏa mãn O ≤ M ≤ P | [x] | Đối chiếu số liệu File 02 |
| 17 | Công thức E = (O + 4M + P)/6 được áp dụng nhất quán | [x] | 36 dòng E khớp |
| 18 | Độ lệch chuẩn σ = (P − O)/6 và độ bất định được tính đúng | [x] | Bổ sung σ 4.5.2 = 0,33 |
| 19 | Basis of Estimates giải thích được cơ sở của các ước lượng quan trọng | [ ] | |
| 20 | Thời gian nghiên cứu, học kỹ năng, Pair Work và chuyển giao được tính trong WBS liên quan, không bị bỏ sót hoặc tính trùng | [ ] | |
| 21 | Tổng E của 34 WBS = 170h; HID = 10h; tổng = 180h; thay đổi phải được phê duyệt | [x] | File 02 |

## 4.5. Checklist Capacity, cân bằng và dự toán

| STT | Tiêu chí kiểm tra | Trạng thái | Bằng chứng / ghi chú |
|---:|---|:---:|---|
| 22 | Capacity 276,86 giờ được phân biệt rõ với Demand 180 giờ | [x] | File 01–02 |
| 23 | Focus Factor 0,75 (giả định mô hình), Available Hours 69,21 giờ/người | [x] | 19 × 34/7 × 0,75; không tính trùng HID-01 |
| 24 | Phân bổ mô hình sau cân bằng Huyền 44h, Thủy 43h, Hưng 44h, Khải 49h khớp 180h | [x] | 44+43+44+49=180; chưa là giờ thực tế |
| 25 | Phương án điều chuyển đầu mối E của WBS 5.2 (#30) và 6.2 (#34) cho Thủy thống nhất File 02/03 | [ ] | Chờ PM và thành viên xác nhận, giữ assignee hiện tại |
| 26 | Dự phòng 15% = 27 giờ; tổng kế hoạch = 207 giờ | [x] | 180 × 15%=27; 180+27=207 |
| 27 | Năng lực còn lại = 69,86 giờ; utilization cơ bản 65,02%, gồm dự phòng 74,77% | [x] | 276,86−207=69,86; 180/276,857 và 207/276,857 |
| 28 | Chi phí nhân công quy đổi, dự phòng và chi phí tiền mặt được phân biệt rõ | [ ] | |
| 29 | Dự toán quy đổi TH3 12.926.000 VNĐ và mục tiêu chi tiền mặt 0 VNĐ khớp File 02 | [x] | 11.240.000 + 1.686.000; BAC BTL tính riêng theo #37 |

## 4.6. Checklist quản lý, theo dõi và tính nhất quán

| STT | Tiêu chí kiểm tra | Trạng thái | Bằng chứng / ghi chú |
|---:|---|:---:|---|
| 30 | Có người chịu trách nhiệm cập nhật giờ kế hoạch và giờ thực tế | [ ] | |
| 31 | Có lịch rà soát tiến độ, Skill Gap, SPOF và phương án Backup | [ ] | |
| 32 | Có ngưỡng cảnh báo khi WBS vượt ước lượng hoặc thành viên gần hết Capacity | [ ] | |
| 33 | Các thay đổi về PERT, phân công, dự phòng và ngân sách được cập nhật đồng bộ cả 4 file | [ ] | |
| 34 | Tài liệu đã được kiểm tra lỗi chính tả, định dạng Markdown, bảng và đường dẫn | [ ] | |
| 35 | Có bằng chứng commit/push đúng nhánh `nhom05-66httt2` và người phụ trách đã rà soát | [ ] | |

## 4.7. Bảng tổng hợp kết quả kiểm tra

| Nhóm tiêu chí | Số tiêu chí | Đã kiểm tra đạt | Chưa đạt / cần bổ sung |
|---|---:|---:|---:|
| RBS và nguồn lực | 6 | Chưa tổng hợp | Chưa tổng hợp |
| Skill Matrix, Skill Gap, SPOF | 8 | Chưa tổng hợp | Chưa tổng hợp |
| PERT và WBS | 7 | 5 | 2 |
| Capacity, cân bằng và dự toán | 8 | 6 | 2 |
| Quản lý và tính nhất quán | 6 | Chưa tổng hợp | Chưa tổng hợp |
| **Tổng** | **35** | **11 đạt đối chiếu tài liệu** | **24 chưa xác nhận** |

**Cách tổng hợp:** Sau khi nhóm kiểm tra từng dòng, cập nhật số lượng đạt/chưa đạt và ghi đường dẫn bằng chứng. Không tự động coi tất cả tiêu chí là đạt.

## 4.8. Các vấn đề cần xác nhận trước khi nghiệm thu

1. Bốn thành viên xác nhận điểm Skill Matrix; nếu chưa xác nhận, giữ nhãn “đánh giá dự kiến”.
2. Kiểm kê cấu hình máy tính của Thủy, Hưng và Khải; không tự điền cấu hình chưa có bằng chứng.
3. Kiểm tra các hoạt động Pair Work/Upskilling đã được thực hiện và ghi nhận giờ thực tế.
4. Kiểm tra Khải có thể thực hiện lại các bước Backup Backend/NLP cơ bản theo hướng dẫn hay chưa.
5. Đối chiếu tổng E 180 giờ, dự phòng 27 giờ, tổng kế hoạch 207 giờ và phân bổ nhân sự 44–43–44–49.
6. Kiểm tra quyền sử dụng của bộ tài liệu mẫu trước khi đưa vào hệ thống.
7. Rà soát toàn bộ 4 file sau khi chỉnh sửa để bảo đảm không còn dùng 26 ngày, 400 giờ hoặc 27,45 giờ/tuần làm baseline; thống nhất 34 ngày, 276,86 giờ, 19 giờ/tuần.

## 4.9. Kết luận kiểm tra

Rà soát #36 đã tính 34 WBS + 2 HID, O/M/P=119/180/241. Ô xác nhận thực tế giữ chưa đánh dấu nếu chưa có minh chứng. PM/đồng đội kiểm tra trước nghiệm thu.

Checklist này là công cụ kiểm tra chất lượng hồ sơ ước lượng nguồn lực. Trạng thái hoàn thành chỉ được cập nhật sau khi có người kiểm tra và bằng chứng phù hợp. Nhóm cần đặc biệt xác nhận Skill Matrix, khả năng Backup, cơ sở ước lượng thời gian đào tạo/chuyển giao, cấu hình thiết bị và tính nhất quán giữa 4 file.

**Người kiểm tra:** ................................................  
**Ngày kiểm tra:** ....../....../2026  
**Kết quả:** ☐ Đạt  ☐ Đạt có điều kiện  ☐ Cần chỉnh sửa  
**Ý kiến:** ........................................................................
