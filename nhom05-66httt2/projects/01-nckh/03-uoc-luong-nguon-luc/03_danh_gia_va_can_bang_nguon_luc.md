# 3. ĐÁNH GIÁ VÀ CÂN BẰNG NGUỒN LỰC DỰ ÁN

## 3.1. Thông tin chung

- **Tên dự án:** Nghiên cứu và phát triển hệ thống quản lý, tìm kiếm ngữ nghĩa và gợi ý tài liệu học tập thông minh cho sinh viên.
- **Nhóm thực hiện:** Nhóm 05 – 66HTTT2 (`nhom05-66httt2`).
- **Học phần:** Quản Lý Dự Án Công Nghệ Thông Tin (QLDACNTT).
- **Nhóm trưởng:** Nguyễn Thanh Huyền.
- **Người phụ trách tài liệu:** Nguyễn Thanh Huyền.
- **Giảng viên hướng dẫn:** Đỗ Oanh Cường.
- **Thời gian thực hiện dự án:** 30/11/2026 – 02/01/2027.
- **Thời lượng lập kế hoạch:** 34 ngày theo lịch.
- **Tổng số thành viên:** 04.
- **Thời gian khả dụng mỗi thành viên:** 19 giờ/tuần.
- **Focus Factor:** 0.75.
- **Quỹ giờ khả dụng mỗi thành viên:** Khoảng 69.21 giờ.
- **Tổng quỹ giờ khả dụng toàn nhóm:** Khoảng 276.86 giờ.

### Tài liệu đối chiếu

- `01_co_cau_va_nang_luc_nguon_luc.md`: Cơ cấu, kỹ năng và quỹ giờ khả dụng.
- `02_bang_uoc_luong_pert_wbs.md`: Bảng ước lượng PERT và dự toán nguồn lực.
- `TH2_anh_xa_github_projects.md`: Bảng ánh xạ WBS và GitHub Issues.
- `03_wbs_phan_ra_cong_viec.md`: Cấu trúc phân rã công việc WBS.
- `04_raci_va_kiem_soat_pham_vi.md`: Ma trận trách nhiệm RACI.

---

## 3.2. Đánh giá cân bằng tải và mức độ sử dụng nhân lực

### 3.2.1. Cơ sở tính toán

Việc đánh giá nguồn lực được thực hiện bằng cách so sánh nhu cầu nhân lực (Demand) với năng lực cung ứng (Capacity) của từng thành viên.

Các thông số được lấy từ tài liệu cơ cấu và năng lực nguồn lực:

- Thời gian thực hiện dự án: 34 ngày, tương đương khoảng 4.86 tuần.
- Số giờ khả dụng: 19 giờ/tuần/thành viên.
- Focus Factor: 0.75.
- Quỹ giờ khả dụng mỗi thành viên: khoảng 69.21 giờ.
- Tổng quỹ giờ khả dụng của nhóm: khoảng 276.86 giờ.

**Công thức tính:**

```text
Gross Hours = Weekly Available Hours × Project Duration (Weeks)

Available Hours = Gross Hours × Focus Factor

Utilization (%) = (Demand / Available Hours) × 100%
```

Trong đó:

- `Gross Hours`: Tổng giờ có thể dành cho dự án trước khi áp dụng Focus Factor.
- `Available Hours`: Quỹ giờ khả dụng sau khi áp dụng Focus Factor.
- `Demand`: Tổng giờ công kỳ vọng E được phân bổ cho thành viên.
- `Utilization (%)`: Tỷ lệ sử dụng nguồn lực.

Quỹ giờ khả dụng:

```text
Available Hours
= 19 × (34 / 7) × 0.75
≈ 69.21 giờ/người

Group Capacity
= 69.21 × 4
≈ 276.86 giờ
```

Trong bảng phân bổ, giờ công của mỗi gói WBS được tính cho người phụ trách chính. Thành viên hỗ trợ được ghi nhận vai trò phối hợp riêng, không cộng trùng toàn bộ giờ ước lượng của gói công việc vào tổng giờ công của người hỗ trợ.

### 3.2.2. Ngưỡng đánh giá mức độ sử dụng nguồn lực

| Utilization (%) | Trạng thái | Hướng xử lý |
| :---: | :--- | :--- |
| Dưới 60% | Dư tải (Under-utilized) | Xem xét nhận thêm công việc hỗ trợ hoặc rà soát phân bổ. |
| 60% – 85% | Tối ưu / An toàn (Optimal) | Có thể giữ nguyên phân công. |
| 86% – 100% | Cận biên (High Risk) | Theo dõi sát tiến độ, hạn chế giao thêm việc. |
| Trên 100% | Quá tải (Over-allocated) | Bắt buộc điều chỉnh nguồn lực hoặc tiến độ. |

### 3.2.3. Bảng đánh giá Demand trước cân bằng

Số liệu trước cân bằng được lấy từ phương án phân công ban đầu, trước khi điều chỉnh gói công việc 6.1 từ Bùi Đình Quang Khải sang Nguyễn Thanh Huyền.

| Thành viên | Available Hours | Demand trước cân bằng | Utilization trước cân bằng | Trạng thái |
| :--- | :---: | :---: | :---: | :--- |
| Nguyễn Thanh Huyền | 69.21 | 42 | 60.68% | Tối ưu |
| Vũ Thu Thủy | 69.21 | 43 | 62.13% | Tối ưu |
| Trần Viết Hưng | 69.21 | 48 | 69.35% | Tối ưu |
| Bùi Đình Quang Khải | 69.21 | 47 | 67.91% | Tối ưu |
| **Tổng** | **276.86** | **180** | **65.02%** | **Trong giới hạn** |

**Nhận xét:**

- Trần Viết Hưng có mức sử dụng nguồn lực cao nhất, khoảng 69.35%.
- Nguyễn Thanh Huyền có mức sử dụng khoảng 60.68%.
- Vũ Thu Thủy và Bùi Đình Quang Khải có mức sử dụng lần lượt khoảng 62.13% và 67.91%.
- Cả bốn thành viên đều nằm trong ngưỡng sử dụng nguồn lực an toàn.
- Tuy nhiên, nhóm vẫn xem xét điều chỉnh gói công việc 6.1 để trách nhiệm triển khai MVP phù hợp hơn với vai trò điều phối của nhóm trưởng và sự hỗ trợ kỹ thuật của Hưng.

---

## 3.3. Phương án cân bằng nguồn lực

### 3.3.1. Nguyên nhân cần điều chỉnh

Qua đối chiếu bảng phân công và bảng ước lượng PERT, nhóm nhận thấy gói công việc `6.1 – Đóng gói và triển khai phiên bản MVP` cần được điều chỉnh người phụ trách để thống nhất với kế hoạch triển khai và điều phối của nhóm.

Trong phương án trước, gói công việc này được tính cho Bùi Đình Quang Khải. Nhóm điều chỉnh người phụ trách chính sang Nguyễn Thanh Huyền, có Trần Viết Hưng hỗ trợ về kỹ thuật.

Việc điều chỉnh không làm thay đổi phạm vi, tiêu chí nghiệm thu hoặc tổng giờ công của gói công việc.

### 3.3.2. Nội dung điều chỉnh

| Mã WBS | Gói công việc | Người phụ trách trước điều chỉnh | Người phụ trách sau điều chỉnh | Giờ công E |
| :---: | :--- | :--- | :--- | :---: |
| 6.1 | Đóng gói và triển khai phiên bản MVP | Bùi Đình Quang Khải | Nguyễn Thanh Huyền (Trần Viết Hưng hỗ trợ) | 6 |

**Kỹ thuật cân bằng được áp dụng:** Resource Smoothing – điều chuyển trách nhiệm công việc để phân bổ tải phù hợp hơn với vai trò và kế hoạch thực hiện.

### 3.3.3. Bảng so sánh trước và sau cân bằng

| Thành viên | Demand trước | Demand sau | Utilization trước | Utilization sau | Thay đổi |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Nguyễn Thanh Huyền | 42 | 48 | 60.68% | 69.35% | +6 giờ |
| Vũ Thu Thủy | 43 | 43 | 62.13% | 62.13% | 0 giờ |
| Trần Viết Hưng | 48 | 48 | 69.35% | 69.35% | 0 giờ |
| Bùi Đình Quang Khải | 47 | 41 | 67.91% | 59.24% | -6 giờ |
| **Tổng** | **180** | **180** | **65.02%** | **65.02%** | **0 giờ** |

**Đánh giá sau cân bằng:**

- Nguyễn Thanh Huyền tiếp nhận thêm 6 giờ công để phụ trách chính công việc triển khai MVP.
- Bùi Đình Quang Khải giảm 6 giờ công, tập trung hơn vào dữ liệu, thuật toán gợi ý và kiểm thử.
- Vũ Thu Thủy và Trần Viết Hưng giữ nguyên khối lượng công việc cơ bản.
- Tổng nhu cầu nhân lực không thay đổi, vẫn là 180 giờ.
- Không có thành viên nào vượt quá ngưỡng sử dụng nguồn lực 85%.

Chênh lệch tải sau cân bằng:

```text
Utilization cao nhất = 69.35%

Utilization thấp nhất = 59.24%

Chênh lệch = 69.35% - 59.24%

           = 10.11 điểm phần trăm
```

Mức chênh lệch 10.11 điểm phần trăm nhỏ hơn ngưỡng khuyến nghị 20 điểm phần trăm. Vì vậy, phương án phân bổ sau cân bằng được đánh giá là tương đối đồng đều và phù hợp với năng lực của các thành viên.

---

## 3.4. Đánh giá năng lực và khoảng trống kỹ năng (Skill Gap Analysis)

### 3.4.1. Đánh giá kỹ năng hiện tại

Căn cứ vào Skill Matrix trong tài liệu `01_co_cau_va_nang_luc_nguon_luc.md`, nhóm xác định các kỹ năng mạnh và kỹ năng cần bổ sung như sau:

| Thành viên | Kỹ năng nổi bật | Kỹ năng cần cải thiện |
| :--- | :--- | :--- |
| Nguyễn Thanh Huyền | Quản lý dự án, GitHub Projects, phân tích nghiệp vụ | Backend, NLP/Embedding, UI/UX |
| Vũ Thu Thủy | Phân tích nghiệp vụ, UI/UX Wireframe | Backend, NLP/Embedding |
| Trần Viết Hưng | Backend FastAPI, ReactJS, NLP/Embedding | Kiểm thử và đánh giá chất lượng |
| Bùi Đình Quang Khải | Dữ liệu, thuật toán gợi ý, kiểm thử, cơ sở dữ liệu | Backend, NLP/Embedding chuyên sâu |

### 3.4.2. Xác định Skill Gap

| Kỹ năng | Yêu cầu tối thiểu | Thành viên phụ trách chính | Năng lực hiện tại | Đánh giá |
| :--- | :---: | :--- | :---: | :--- |
| Backend API (FastAPI) | 3 | Trần Viết Hưng | 5 | Đáp ứng |
| NLP, Embedding và Semantic Search | 3 | Trần Viết Hưng | 4 | Đáp ứng |
| Phân tích nghiệp vụ | 3 | Vũ Thu Thủy | 5 | Đáp ứng |
| UI/UX Wireframe | 3 | Vũ Thu Thủy | 4 | Đáp ứng |
| Thuật toán gợi ý và chuẩn hóa dữ liệu | 3 | Bùi Đình Quang Khải | 4 | Đáp ứng |
| Kiểm thử và đánh giá chất lượng | 3 | Bùi Đình Quang Khải | 5 | Đáp ứng |
| Quản lý dự án và GitHub Projects | 3 | Nguyễn Thanh Huyền | 5 | Đáp ứng |

**Các khoảng trống kỹ năng cần lưu ý:**

- Nguyễn Thanh Huyền có mức kỹ năng Backend là 2 và NLP/Embedding là 1, thấp hơn mức yêu cầu tối thiểu.
- Vũ Thu Thủy có mức kỹ năng Backend là 1 và NLP/Embedding là 2, cần được hỗ trợ khi tham gia các công việc kỹ thuật.
- Trần Viết Hưng là thành viên có năng lực nổi bật nhất về Backend và NLP/Embedding, do đó nhóm cần tránh phụ thuộc hoàn toàn vào một người.

### 3.4.3. Điểm nghẽn đơn điểm (Single Point of Failure – SPOF)

| Kỹ năng / Công việc | Thành viên nòng cốt | Rủi ro | Biện pháp dự phòng |
| :--- | :--- | :--- | :--- |
| Backend FastAPI | Trần Viết Hưng | Nếu Hưng không thể thực hiện, tiến độ phát triển API có thể bị ảnh hưởng. | Hưng hướng dẫn Huyền và Khải các thao tác cơ bản, chuẩn hóa tài liệu API và quy trình chạy dự án. |
| NLP, Embedding và Semantic Search | Trần Viết Hưng | Kiến thức kỹ thuật tập trung ở một thành viên, có thể gây chậm tiến độ tìm kiếm ngữ nghĩa. | Thủy và Khải phối hợp nghiên cứu tài liệu, Hưng chia sẻ cách sử dụng model và kiểm tra kết quả. |
| Thuật toán gợi ý và dữ liệu | Bùi Đình Quang Khải | Công việc chuẩn hóa dữ liệu và xây dựng quy tắc gợi ý phụ thuộc nhiều vào Khải. | Thủy hỗ trợ chuẩn hóa tiêu chí phân loại, Hưng hỗ trợ tích hợp dữ liệu vào hệ thống. |
| Điều phối và quản lý dự án | Nguyễn Thanh Huyền | Công việc theo dõi và tổng hợp tiến độ tập trung ở nhóm trưởng. | Thủy hỗ trợ cập nhật GitHub Projects và tổng hợp tình trạng công việc khi cần. |

### 3.4.4. Kế hoạch đào tạo chéo và hỗ trợ

| Nội dung | Người hướng dẫn | Người được hỗ trợ | Kết quả mong đợi |
| :--- | :--- | :--- | :--- |
| Hướng dẫn cấu trúc Backend và cách sử dụng API | Trần Viết Hưng | Nguyễn Thanh Huyền, Bùi Đình Quang Khải | Có thể chạy thử, kiểm tra API và xử lý lỗi cơ bản. |
| Giới thiệu Embedding và tìm kiếm ngữ nghĩa | Trần Viết Hưng | Vũ Thu Thủy, Bùi Đình Quang Khải | Hiểu quy trình tạo vector và đánh giá kết quả tìm kiếm. |
| Chuẩn hóa dữ liệu và quy tắc phân loại | Bùi Đình Quang Khải | Vũ Thu Thủy | Có thể hỗ trợ kiểm tra metadata và nhãn tài liệu. |
| Quản lý tiến độ và GitHub Projects | Nguyễn Thanh Huyền | Vũ Thu Thủy | Có thể cập nhật trạng thái và hỗ trợ điều phối khi cần. |

---

## 3.5. Đánh giá tính khả thi của nguồn lực phi nhân sự

### 3.5.1. Đánh giá hạ tầng và phần cứng

| Hạng mục | Nguồn lực hiện có | Đánh giá khả thi | Phương án dự phòng |
| :--- | :--- | :--- | :--- |
| Máy tính cá nhân | 04 máy tính cá nhân của thành viên; cấu hình cụ thể cần xác nhận | Dự kiến đáp ứng phát triển và chạy thử MVP ở quy mô nhỏ sau khi kiểm tra cấu hình thực tế. | Giảm quy mô dữ liệu hoặc chạy từng module riêng lẻ. |
| GPU và tài nguyên tính toán | Google Colab/Kaggle Free Tier | Có thể sử dụng để thử nghiệm Embedding khi CPU xử lý chậm. | Chạy model nhỏ hơn hoặc sử dụng CPU trên máy cá nhân. |
| Môi trường phát triển | VS Code, Git, GitHub, Draw.io | Đáp ứng nhu cầu lập trình, quản lý mã nguồn và thiết kế. | Sử dụng công cụ miễn phí tương đương nếu gặp sự cố. |

**Kết luận:** Hạ tầng hiện có dự kiến đáp ứng yêu cầu phát triển MVP. Nhóm không đặt mục tiêu huấn luyện mô hình AI quy mô lớn nên chưa cần đầu tư GPU chuyên dụng.

### 3.5.2. Đánh giá tính khả thi của dữ liệu

| Tiêu chí | Kế hoạch | Đánh giá | Biện pháp kiểm soát |
| :--- | :--- | :--- | :--- |
| Quy mô dữ liệu | 40–60 tài liệu mẫu | Phù hợp với phạm vi MVP. | Thu thập theo từng đợt, ưu tiên tài liệu cần thiết. |
| Định dạng | PDF, DOCX, PPTX có lớp văn bản | Có thể xử lý bằng các thư viện trích xuất văn bản phù hợp. | Loại bỏ tệp scan không có lớp text. |
| Dung lượng | Dưới 1 GB | Phù hợp với thiết bị cá nhân. | Kiểm tra dung lượng và loại bỏ tệp trùng lặp. |
| Chất lượng dữ liệu | Có nhãn môn học và chủ đề | Cần kiểm tra tính nhất quán của metadata. | Khải phụ trách chuẩn hóa, Thủy hỗ trợ rà soát. |
| Tính hợp lệ của nguồn | Tài liệu học tập có nguồn chia sẻ phù hợp | Cần kiểm tra quyền sử dụng trước khi đưa vào tập mẫu. | Ưu tiên học liệu mở và tài liệu được phép chia sẻ. |

**Kết luận:** Quy mô dữ liệu dự kiến phù hợp với thời gian và năng lực nhóm. Tuy nhiên, nhóm cần kiểm tra nguồn gốc và quyền sử dụng của từng tài liệu trước khi đưa vào hệ thống.

### 3.5.3. Đánh giá tính khả thi về ngân sách

| Hạng mục | Chi phí dự kiến | Đánh giá |
| :--- | :---: | :--- |
| Máy tính cá nhân | 0 VNĐ | Sử dụng thiết bị sẵn có. |
| Công cụ quản lý và lập trình | 0 VNĐ | Sử dụng công cụ miễn phí. |
| Framework và thư viện mã nguồn mở | 0 VNĐ | Không phát sinh chi phí bản quyền. |
| GPU Cloud miễn phí | 0 VNĐ | Sử dụng trong giới hạn miễn phí. |
| Dữ liệu mẫu | 0 VNĐ | Thu thập từ nguồn phù hợp và được phép sử dụng. |
| Chi phí nhân công quy đổi giả định | 11.280.000 VNĐ | Phục vụ thực hành lập dự toán, không phải tiền mặt thực chi. |
| Quỹ dự phòng quy đổi | 1.692.000 VNĐ | Tương ứng 15% chi phí nhân công giả định. |

**Kết luận:** Dự án có tính khả thi về tài chính đối với nhóm sinh viên. Ngân sách tiền mặt trực tiếp dự kiến là 0 VNĐ; các khoản nhân công và dự phòng được sử dụng để quy đổi giá trị nguồn lực phục vụ lập kế hoạch.

---

## 3.6. Tổng hợp tính khả thi sau cân bằng

### 3.6.1. So sánh Demand và Capacity

| Chỉ tiêu | Giá trị |
| :--- | :---: |
| Tổng quỹ giờ khả dụng của nhóm | 276.86 giờ |
| Tổng nhu cầu cơ bản (Base Demand) | 180 giờ |
| Quỹ dự phòng rủi ro 15% | 27 giờ |
| Tổng nhu cầu gồm dự phòng (Total Demand) | 207 giờ |
| Năng lực còn lại sau khi tính dự phòng | 69.86 giờ |

Tổng nhu cầu có dự phòng:

```text
Total Demand = 180 + 27 = 207 giờ

Capacity còn lại = 276.86 - 207

                 = 69.86 giờ
```

### 3.6.2. Đánh giá kết quả

- Tổng nhu cầu cơ bản 180 giờ thấp hơn tổng quỹ giờ khả dụng 276.86 giờ.
- Sau khi bổ sung quỹ dự phòng 27 giờ, tổng nhu cầu dự kiến là 207 giờ.
- Nhóm còn khoảng 69.86 giờ năng lực khả dụng sau khi tính cả dự phòng.
- Không có thành viên nào bị phân công vượt quá quỹ giờ khả dụng cá nhân.
- Mức sử dụng năng lực của nhóm đạt khoảng 65.02% đối với nỗ lực cơ bản và 74.77% khi tính cả dự phòng.
- Chênh lệch mức sử dụng nguồn lực giữa thành viên cao nhất và thấp nhất sau cân bằng là 10.11 điểm phần trăm.

**Nhận định:** Kế hoạch nguồn lực có tính khả thi về mặt năng lực nhân sự. Nhóm có phần năng lực còn lại để xử lý các điều chỉnh và rủi ro phát sinh trong quá trình thực hiện. Tuy nhiên, phần năng lực còn lại không được xem là khối lượng công việc đã cam kết; nhóm cần tiếp tục theo dõi tiến độ và kiểm soát phạm vi để sử dụng nguồn lực hợp lý.

---

## 3.7. Kế hoạch cập nhật GitHub Projects sau cân bằng

Sau khi thống nhất phương án cân bằng nguồn lực, nhóm thực hiện cập nhật dữ liệu trên GitHub Projects của TH2 để bảo đảm tính đồng bộ giữa tài liệu và công cụ quản lý.

Các nội dung cần cập nhật:

1. Kiểm tra trường `Estimate` của các Issue theo giá trị E trong bảng PERT.
2. Kiểm tra `Assignees` của các Issue theo người phụ trách sau cân bằng.
3. Điều chỉnh người phụ trách Issue WBS 6.1 thành Nguyễn Thanh Huyền, có Trần Viết Hưng hỗ trợ, nếu nhóm thống nhất phương án này.
4. Kiểm tra `Start Date` và `Target Date` theo kế hoạch tiến độ đã thống nhất.
5. Ghi chú trên Issue khi có thay đổi người phụ trách hoặc kế hoạch thực hiện.
6. Kiểm tra lại tổng giờ công và mức phân bổ của từng thành viên sau khi cập nhật.

**Lưu ý về thời hạn:** Thời gian thực hiện dự án được thống nhất là 30/11/2026 – 02/01/2027. Nhóm cần kiểm tra để các mốc Start Date và Target Date trên GitHub Issues phù hợp với khung thời gian này.

### Bảng theo dõi cập nhật

| Nội dung | Trạng thái | Minh chứng cần có |
| :--- | :--- | :--- |
| Cập nhật Estimate theo PERT | Cần thực hiện/đối chiếu | Ảnh chụp trường Estimate trên Project |
| Cập nhật Assignees sau cân bằng | Cần thực hiện/đối chiếu | Issue thể hiện người phụ trách |
| Cập nhật Start Date và Target Date | Cần thực hiện/đối chiếu | Ngày bắt đầu và ngày kết thúc trên Issue |
| Ghi nhận thay đổi phân công | Cần thực hiện/đối chiếu | Bình luận hoặc lịch sử cập nhật Issue |
| Kiểm tra tổng tải thành viên | Cần thực hiện/đối chiếu | Bảng Demand và Utilization sau cập nhật |

---

## 3.8. Kết luận

Qua quá trình đánh giá và cân bằng nguồn lực, nhóm đã đối chiếu nhu cầu nhân lực với quỹ giờ khả dụng của từng thành viên, xác định các điểm cần điều chỉnh và xây dựng phương án phân công phù hợp.

Sau điều chỉnh, tổng nhu cầu cơ bản của dự án là 180 giờ, trong khi tổng quỹ giờ khả dụng của nhóm là khoảng 276.86 giờ. Khi tính thêm quỹ dự phòng rủi ro 15%, tổng nhu cầu dự kiến đạt 207 giờ, vẫn nằm trong giới hạn năng lực của nhóm.

Tỷ lệ sử dụng nguồn lực của các thành viên sau cân bằng lần lượt là:

- Nguyễn Thanh Huyền: 69.35%.
- Vũ Thu Thủy: 62.13%.
- Trần Viết Hưng: 69.35%.
- Bùi Đình Quang Khải: 59.24%.

Không có thành viên nào bị quá tải và chênh lệch tải giữa các thành viên là khoảng 10.11 điểm phần trăm, nằm trong ngưỡng khuyến nghị.

Bên cạnh đó, nhóm đã xác định các khoảng trống kỹ năng và điểm nghẽn đơn điểm, đặc biệt ở Backend FastAPI và NLP/Embedding. Nhóm đưa ra phương án đào tạo chéo, phối hợp theo cặp và bố trí thành viên hỗ trợ để hạn chế phụ thuộc vào một cá nhân.

Nhìn chung, phương án nguồn lực có tính khả thi trong phạm vi MVP. Nhóm cần duy trì tiến độ, kiểm soát phạm vi, theo dõi quỹ dự phòng và cập nhật thường xuyên dữ liệu trên GitHub Projects để bảo đảm kế hoạch được thực hiện hiệu quả.