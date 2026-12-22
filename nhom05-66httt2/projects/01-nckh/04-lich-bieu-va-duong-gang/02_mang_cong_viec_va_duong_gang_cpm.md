# 02. MẠNG CÔNG VIỆC VÀ ĐƯỜNG GĂNG CPM

## 1. Mục tiêu và quy ước

Áp dụng CPM (Critical Path Method) để xác định thời gian hoàn thành sớm nhất, các công việc có độ dự trữ bằng 0 và đường găng của dự án Nhóm 05.

- Đơn vị thời lượng: ngày lịch.
- Lịch: 7 ngày/tuần.
- Năng suất quy ước: 4 giờ làm việc hiệu quả/người/ngày.
- Duration = E / 4.
- Quan hệ phụ thuộc: Finish-to-Start (FS).
- Mốc bắt đầu dự án: thời điểm 0.
- Không cộng dự phòng 27 giờ vào Duration cơ sở; dự phòng được quản lý riêng.

HID-01 là công việc họp và đồng bộ lặp lại trong toàn dự án nên theo dõi dạng hammock trên Gantt, không đưa vào mạng CPM tuần tự. HID-02 là hoạt động tích hợp một lần nên được đưa vào mạng CPM.

## 2. Sơ đồ mạng AON

```mermaid
flowchart TD
    S([START]) --> A["1.1 Tổng quan, mục tiêu"]
    A --> B["2.1 Khảo sát nhu cầu"]
    A --> C["1.2 Phạm vi, WBS, RACI"]
    B --> D["2.2 Nghiên cứu NLP/Embedding"]
    B --> E["2.3 Nghiên cứu gợi ý"]
    B --> F["2.4 Đặc tả yêu cầu"]
    D --> F
    E --> F
    F --> G["3.1 Kiến trúc"]
    F --> H["3.3 Wireframe"]
    G --> I["3.2 CSDL/vector"]
    I --> J["3.4 Thiết kế API"]
    G --> J
    I --> K["4.2.1 Tải tài liệu"]
    J --> K
    H --> L["4.1.1 Đăng nhập"]
    I --> L
    J --> L
    K --> M["4.3.1 Tìm từ khóa"]
    M --> N["4.3.2 Truy vấn tự nhiên"]
    D --> N
    J --> N
    N --> O["4.3.3 Tìm kiếm ngữ nghĩa"]
    K --> P["4.2.3 Quản lý tài liệu"]
    L --> P
    L --> Q["4.1.2 Hồ sơ cá nhân"]
    L --> R["4.1.3 Tài khoản sinh viên"]
    L --> T["4.5.1 Quản trị tài khoản"]
    K --> U["4.5.2 Kiểm duyệt"]
    T --> U
    O --> V["HID-02 Tích hợp hệ thống"]
    P --> V
    Q --> V
    R --> V
    O --> W["5.3 Đánh giá tìm kiếm/gợi ý"]
    V --> X["5.2 Kiểm thử chức năng"]
    V --> W
    X --> Y["5.4 Sửa lỗi, báo cáo test"]
    W --> Y
    Y --> Z["6.1 Triển khai MVP"]
    Z --> AA["6.2 Tài liệu hướng dẫn"]
    AA --> AB["6.3 Báo cáo, demo"]
    AB --> FNS([FINISH])
```

Sơ đồ trên là sơ đồ khái quát các nhánh chính. Bảng tiền nhiệm và bảng CPM ở dưới là căn cứ tính toán đầy đủ; các công việc không thể hiện riêng trong sơ đồ rút gọn vẫn được tính trong bảng.

## 3. Công thức CPM

### Forward Pass – tính sớm

\[
ES_i = \max(EF_j) \quad \text{với mọi công việc tiền nhiệm } j
\]

\[
EF_i = ES_i + Duration_i
\]

Nếu không có công việc tiền nhiệm thì ES = 0.

### Backward Pass – tính muộn

\[
LF_i = \min(LS_k) \quad \text{với mọi công việc kế tiếp } k
\]

\[
LS_i = LF_i - Duration_i
\]

Với hoạt động cuối cùng, LF bằng thời điểm hoàn thành dự án.

### Độ dự trữ

\[
Float_i = LS_i - ES_i = LF_i - EF_i
\]

Công việc có Float = 0 là công việc găng trong mạng đã lập.

## 4. Bảng tính CPM

Các giá trị được tính từ E trong bảng PERT TH3, quy đổi Duration = E/4. Số liệu hiển thị đến 2 chữ số thập phân; phép tính được thực hiện trên giá trị chưa làm tròn.

| Mã | Duration (ngày) | ES | EF | LS | LF | Float |
|---|---:|---:|---:|---:|---:|---:|
| 1.1 | 1,00 | 0,00 | 1,00 | 0,00 | 1,00 | 0,00 |
| 1.2 | 1,50 | 1,00 | 2,50 | 22,50 | 24,00 | 21,50 |
| 1.3 | 0,75 | 2,50 | 3,25 | 24,00 | 24,75 | 21,50 |
| 1.4 | 0,75 | 2,50 | 3,25 | 24,00 | 24,75 | 21,50 |
| 2.1 | 1,50 | 1,00 | 2,50 | 1,00 | 2,50 | 0,00 |
| 2.2 | 3,00 | 2,50 | 5,50 | 2,50 | 5,50 | 0,00 |
| 2.3 | 2,00 | 2,50 | 4,50 | 3,50 | 5,50 | 1,00 |
| 2.4 | 1,50 | 5,50 | 7,00 | 5,50 | 7,00 | 0,00 |
| 3.1 | 1,00 | 7,00 | 8,00 | 7,00 | 8,00 | 0,00 |
| 3.2 | 1,25 | 8,00 | 9,25 | 8,00 | 9,25 | 0,00 |
| 3.3 | 0,75 | 7,00 | 7,75 | 13,00 | 13,75 | 6,00 |
| 3.4 | 1,25 | 9,25 | 10,50 | 9,25 | 10,50 | 0,00 |
| 4.1.1 | 1,00 | 10,50 | 11,50 | 13,75 | 14,75 | 3,25 |
| 4.1.2 | 0,50 | 11,50 | 12,00 | 14,75 | 15,25 | 3,25 |
| 4.1.3 | 1,00 | 11,50 | 12,50 | 15,75 | 16,75 | 4,25 |
| 4.2.1 | 1,25 | 10,50 | 11,75 | 10,50 | 11,75 | 0,00 |
| 4.2.2 | 0,75 | 11,75 | 12,50 | 15,00 | 15,75 | 3,25 |
| 4.2.3 | 1,50 | 11,75 | 13,25 | 15,25 | 16,75 | 3,50 |
| 4.3.1 | 1,00 | 11,75 | 12,75 | 11,75 | 12,75 | 0,00 |
| 4.3.2 | 1,50 | 12,75 | 14,25 | 12,75 | 14,25 | 0,00 |
| 4.3.3 | 2,50 | 14,25 | 16,75 | 14,25 | 16,75 | 0,00 |
| 4.4.1 | 0,75 | 12,50 | 13,25 | 17,25 | 18,00 | 4,75 |
| 4.4.2 | 0,75 | 12,50 | 13,25 | 17,25 | 18,00 | 4,75 |
| 4.4.3 | 1,50 | 14,25 | 15,75 | 15,25 | 16,75 | 1,00 |
| 4.5.1 | 0,75 | 11,50 | 12,25 | 15,00 | 15,75 | 3,50 |
| 4.5.2 | 0,75 | 12,25 | 13,00 | 17,25 | 18,00 | 5,00 |
| 4.5.3 | 1,00 | 12,50 | 13,50 | 15,75 | 16,75 | 3,25 |
| 5.1 | 1,50 | 7,00 | 8,50 | 13,50 | 15,00 | 6,50 |
| HID-02 | 1,25 | 16,75 | 18,00 | 16,75 | 18,00 | 0,00 |
| 5.2 | 2,00 | 18,00 | 20,00 | 18,00 | 20,00 | 0,00 |
| 5.3 | 1,50 | 18,00 | 19,50 | 18,50 | 20,00 | 0,50 |
| 5.4 | 1,00 | 20,00 | 21,00 | 20,00 | 21,00 | 0,00 |
| 6.1 | 1,50 | 21,00 | 22,50 | 21,00 | 22,50 | 0,00 |
| 6.2 | 1,00 | 22,50 | 23,50 | 22,50 | 23,50 | 0,00 |
| 6.3 | 1,25 | 23,50 | 24,75 | 23,50 | 24,75 | 0,00 |

## 5. Đường găng và thời gian dự án

Một đường găng của mạng CPM theo quan hệ tiền nhiệm đã chọn là:

**1.1 → 2.1 → 2.2 → 2.4 → 3.1 → 3.2 → 3.4 → 4.2.1 → 4.3.1 → 4.3.2 → 4.3.3 → HID-02 → 5.2 → 5.4 → 6.1 → 6.2 → 6.3**

Tổng thời lượng:

\[
1 + 1,5 + 3 + 1,5 + 1 + 1,25 + 1,25 + 1,25 + 1 + 1,5 + 2,5 + 1,25 + 2 + 1 + 1,5 + 1 + 1,25
= 24,75\text{ ngày}
\]

- **Thời gian hoàn thành sớm nhất theo mạng CPM:** 24,75 ngày lịch.
- **Các công việc trên đường găng:** Float = 0.
- **Công việc gần găng:** 5.3 có Float = 0,50 ngày; 2.3 và 4.4.3 có Float = 1 ngày.
- **HID-01:** theo dõi xuyên suốt, không tính vào đường găng tuần tự.

## 6. Đối chiếu với khung thời gian 34 ngày

Mạng CPM cho kết quả 24,75 ngày theo giả định 4 giờ hiệu quả/ngày và lịch 7 ngày/tuần. So với khung kế hoạch 34 ngày lịch, phần chênh lệch là:

\[
34 - 24,75 = 9,25\text{ ngày}
\]

Đây là khoảng thời gian còn lại trong khung lịch dự án theo mô hình hiện tại, không được nhầm với quỹ dự phòng 27 person-hours của TH3. Hai đại lượng khác đơn vị và khác ý nghĩa.

## 7. Giới hạn và điều kiện sử dụng kết quả

Kết quả CPM phụ thuộc vào quan hệ tiền nhiệm và giả định quy đổi Duration = E/4. PERT đo nỗ lực nhân công; CPM đo thời lượng lịch. Với hoạt động có nhiều thành viên cùng thực hiện, phân công chồng lấn hoặc người phụ trách bận công việc khác, lịch thực tế có thể thay đổi. Trước khi nộp, nhóm cần rà soát quan hệ FS, lịch sẵn sàng của từng thành viên và cập nhật lại mạng nếu có thay đổi.
