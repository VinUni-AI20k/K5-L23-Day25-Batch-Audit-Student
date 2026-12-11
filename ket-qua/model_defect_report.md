# Báo cáo lỗi model · Nhóm XBach

Phạm vi: lo3 (lô vòng 2 của P3). Các lô khác do người giữ lô viết.

## 1. Tóm tắt

Lo3 không có lỗi cả lô. Script gắn cờ L-Z nhưng độ cao đáy so với mặt đất đúng (Car 0,05 m, Cyclist 0,06 m, Pedestrian 0,00 m; lo6 lệch 0,52–0,87 m), nên cờ này là báo nhầm. Dấu hiệu L-YAW (7/17 xe đạp lệch hướng) chỉ xác nhận ở 1 trong 3 box đã mở nên không đủ kết luận cả lô. Lỗi lẻ đã xác nhận trên CVAT (5 box mở): 1 xe đạp ngược hướng, 1 cụm nhiễu, 2 box Car ma (3 điểm; đặt trên xe thu); còn nhiều box nghi là box ma chưa mở. Chưa sửa lô; ghi vào phiếu lỗi.

## 2. Lỗi theo class × khoảng cách × batch

Số trong ô là box lo3 đã xác nhận lỗi bằng mắt trên CVAT (5 box mở); tổng box tính theo tâm.

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Nguồn số |
|---|---|---:|---:|---:|---|
| lo3 | Cyclist (lỗi đã xác nhận) | 0 | 2 (p23 ngược, p3 nhiễu) | 0 | audit_log.csv |
| lo3 | Car (lỗi đã xác nhận, E6) | 1 (p8 tại xe thu) | 0 | 1 (p18, 3 điểm, 33 m) | audit_log.csv |
| lo3 | Pedestrian (lỗi đã xác nhận) | 0 | 0 | 0 | chưa mở |
| lo3 | tổng box Car | 31 | 43 | 64 | prelabel.json |
| lo3 | tổng box Cyclist | 9 | 15 | 14 | prelabel.json |
| lo3 | tổng box Pedestrian | 0 | 3 | 4 | prelabel.json |

Nghi ngờ do script đo, chưa mở: 3 Car dưới 5 điểm (p6, s05f24 p17, p31), 6 box còn lại tại vị trí xe thu.

## 3. Nguyên nhân gốc

| Batch | Nguyên nhân (nhãn / model / cảm biến / quy trình) | Bằng chứng |
|---|---|---|
| lo3 | Model: Cyclist đi ngược chiều với xe gần nhất bị gán hướng sai ở một số box | TK-01; 1/3 box đã mở |
| lo3 | Model: sinh box ở nơi không có vật (cụm nhiễu, vị trí xe thu); score không đáng tin (3 điểm vẫn có score 0,90) | TK-02, TK-03; 4 box xác nhận (p3, p18, p8 và p23 cho hướng), phần còn lại do script đo |
| lo3 | Quy trình: cờ L-Z của script so với mức tham chiếu README chứ không so với mặt đất nên báo nhầm | batch_report.json; base−ground ≈ 0 |

## 4. So với Day 24

Chưa so sánh. Số liệu Day 24 của nhóm không nằm trong repo này nên không viết số hay nhận xét. Cần người giữ dữ liệu Day 24 điền mục này.

## 5. Chưa xem

- Lo3: chỉ mở 5 trong 183 box; chưa mở box Pedestrian nào.
- 3 Car ít điểm và 6 box ở vị trí xe thu chưa mở nên chưa kết luận là box ma.
- 6 xe đạp bị gắn cờ hướng còn lại chưa mở.
- Chưa sửa lô nên chưa có xác minh sau sửa.
