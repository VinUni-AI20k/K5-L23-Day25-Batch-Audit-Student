# Báo cáo lỗi model · Nhóm XBach

Phạm vi: lo3 (lô vòng 2 của P3) và lo1 (P2 bổ sung ở mục 6). Các lô khác do người giữ lô viết.

## 1. Tóm tắt

Lo3 không có lỗi cả lô. Script gắn cờ L-Z nhưng độ cao đáy so với mặt đất đúng (Car 0,05 m, Cyclist 0,06 m, Pedestrian 0,00 m; lo6 lệch 0,52–0,87 m), nên cờ này là báo nhầm. Dấu hiệu L-YAW (7/17 xe đạp lệch hướng, 41%, cao nhất 6 lô; lo6 37%, lo1 26%, lo4 20%, lo5 13%) chỉ xác nhận ở 1 trong 3 box đã mở, và 10/17 xe đạp lo3 không lệch, nên không đủ kết luận cả lô. Lỗi lẻ đã xác nhận trên CVAT (5 box mở): 1 xe đạp ngược hướng, 1 cụm nhiễu, 2 box Car ma (3 điểm; đặt trên xe thu); còn nhiều box nghi là box ma chưa mở. Chưa sửa lô; ghi vào phiếu lỗi.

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

Nguồn: `ket-qua/prelabel_report.md` (frame T1 `s04f05` của Day 24, do người làm T1 điền).

- Pre-label (model) so với nhãn Day 24 v1 của nhóm: giữ 1, sửa 10, xóa 6, thêm 6 box, công sửa 12,8 (so với 2,8 khi chỉ sửa pre-label). Nghĩa là nhãn Day 24 và đầu ra của model khác nhau nhiều; lỗi lô 3 lại là lỗi của model, không phải lỗi người gán.
- Cùng kiểu lỗi giữa frame T1 và lo3: box ma đặt đúng vị trí xe thu (T1: p15 cách xe 0,5 m; lo3: s01f33 p8, TK-03), box ngược hướng (T1: p9 và p11; lo3: s01f33 p23, TK-01), và box ma ở xa ít điểm (T1: p16, p17; lo3: s03f45 p18, TK-02).
- Khác: ở T1 `checks.py` bỏ sót lỗi hướng và box ma ở xa; ở lo3 script đo cả lô cũng không thấy lỗi hướng cả lô, chỉ thấy tỉ lệ 41% mà cần xem tay.
- Giới hạn: đây là một frame Day 24 và một lô, nên chỉ so được kiểu lỗi chứ chưa so được tần suất.

## 5. Chưa xem

- Lo3: chỉ mở 5 trong 183 box; chưa mở box Pedestrian nào.
- 3 Car ít điểm và 6 box ở vị trí xe thu chưa mở nên chưa kết luận là box ma.
- 6 xe đạp bị gắn cờ hướng còn lại chưa mở.
- Chưa sửa lô nên chưa có xác minh sau sửa.

## 6. Bổ sung lo1 (P2, 10 box mở ở Vòng 2)

Lo1 có 137 box Car sau sửa (141 trước sửa), 69 Cyclist, 9 Pedestrian. Bảng dưới đếm box lỗi **đã xác nhận trong 10 box P2 mở trên CVAT** và 8 box chỉ đối chiếu cụm điểm (ghi rõ ở cột nguồn); khoảng cách là `hypot(x, y)` tới gốc LiDAR.

| Batch | Class / mã | < 15 m | 15–30 m | 30–50 m | Nguồn số |
|---|---|---:|---:|---:|---|
| lo1 | Car `E6` nặng, đã xóa | 3 (`p18` 1,8 m; `s01f59 p40` 0,5 m; `s03f21 p1` 0,9 m) | 1 (`s01f29 p4` 28,9 m) | 0 | audit_log.csv |
| lo1 | Car `E6` chính, nghi ma, giữ lại (8 box chỉ đối chiếu điểm, 1 box mở CVAT) | 0 | 4 (`p27` 18,7; `s01f59 p23` 18,3; `s01f59 p41` 20,7; `s03f21 p12` 29,1) | 5 (`p6` 42,2; `p29` 48,0; `p35` 34,5; `s01f59 p7` 34,8; `s03f21 p27` 41,7) | audit_log.csv |
| lo1 | Truck `E5` thiếu box, đã thêm | 0 | 1 (`s01f29`, 17,6 m, 1170 điểm) | 0 | audit_log.csv |
| lo1 | Cyclist / Pedestrian đã xác nhận | 0 | 0 | 0 | audit_log.csv |
| lo1 | tổng box Car / Cyclist / Pedestrian | 26 / 9 / 1 | 54 / 35 / 3 | 57 / 25 / 5 | `lo1_fixed.json` |

Đối chiếu hai điểm yếu Day 24 (`ket-qua/prelabel_report.md`, frame `s04f05`):

1. **Box ma đặt trên xe thu:** Day 24 có `p15` cách gốc 0,5 m; lo1 lặp lại ở 4 box (`s01f29 p4/p18`, `s01f59 p40`, `s03f21 p1`) — đúng kiểu lỗi model, không phải lỗi người gán.
2. **Box ít điểm ở xa / độ tin cậy thấp:** Day 24 có `p16, p17`; lo1 có 9 box Car 6–75 điểm ở 18–48 m (`E6` chính). Model vẫn sinh box ở nơi không có vật và `score` không đáng tin.
3. **Khác Day 24:** lo1 còn thiếu hẳn một `Truck` thật 1170 điểm (`E5`) — lỗi bỏ sót vật lớn, chưa thấy ở frame T1.

**Chưa xem:** 8 box `E6` chính của lo1 mới chỉ đối chiếu số đo (điểm, đáy−đất, khoảng cách), chưa mở lại trên camera; trong 13 box giữ lại, 4 box đã xác nhận là vật thật và 9 box còn nghi. Không sửa `yaw` của 9 Cyclist bị gắn cờ `L-YAW` lệch > 135° vì đây là cảnh báo nhầm toàn model.
