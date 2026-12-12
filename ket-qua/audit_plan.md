# Kế hoạch kiểm định · Nhóm XBach

## 1. Giả thuyết (≥ 3, mỗi giả thuyết có cách bác bỏ)

- **H1 (`L-Z` — Sai độ cao đáy box):** Một hoặc nhiều lô trong `lo1`–`lo6` bị lệch độ cao hệ thống. **Bác bỏ nếu:** trung vị đáy box (`z - h/2`) của mọi class có `n >= 5` lệch ≤ `0,20 m` so với độ cao tham chiếu trong README (`Car: -1,74 m`, `Truck: -1,65 m`, `Bus: -1,73 m`, `Cyclist: -1,56 m`, `Pedestrian: -1,46 m`) và trung vị `|base - ground_z| <= 0,20 m`.
- **H2 (`L-SIZE` — Sai kích thước cả lô):** Một hoặc nhiều lô bị co giãn kích thước hệ thống ở một hoặc nhiều class. **Bác bỏ nếu:** tỉ lệ box nằm trong Bảng 4.3 đạt ≥ `85%` ở mỗi class có `n >= 5`, và trung vị `(l, w, h)` của `Car` không lệch quá `10%` so với kích thước điển hình (`4,42 × 1,80 × 1,55 m`).
- **H3 (`L-XY` — Lệch vị trí trên mặt bằng):** Một hoặc nhiều lô bị dịch tâm box theo trục ngang `(x, y)` so với cụm điểm LiDAR của vật thể. **Bác bỏ nếu:** trên các box có ≥ 5 điểm LiDAR bên trong (`ctx.points_in`), trung vị độ lệch ngang `hypot(dx, dy) <= 0,25 m` và độ dịch có hướng `|median(dx)| <= 0,20 m`, `|median(dy)| <= 0,20 m`.
- **H4 (`L-YAW` — Ngược hướng cả lô):** Một hoặc nhiều lô bị xoay ngược hướng (`yaw` lệch ~180°) trên một class (ví dụ `Cyclist` ngược chiều so với dòng xe `Car` lân cận). **Bác bỏ nếu:** tỉ lệ `Cyclist` có `|Δyaw| > 135°` so với `Car` gần nhất trong `8 m` nhỏ hơn `25%`, hoặc khi mở xem camera thấy đầu/đuôi khớp với hướng box.

## 2. Thống kê sẽ tính (script)

| Chỉ số | Theo class | So với | Ngưỡng cảnh báo |
|---|---|---|---|
| Trung vị đáy box (`z - h/2`) và `base - ground_z` | Car, Truck, Bus, Cyclist, Pedestrian | Đáy tham chiếu README & `ctx.ground_z` | `\|median - ref\| > 0,20 m` hoặc `\|median(base - ground_z)\| > 0,20 m` |
| Trung vị `(l, w, h)` và tỉ lệ box trong Bảng 4.3 | Từng class (`n >= 5`) | Bảng 4.3 & Car điển hình (`4,42×1,80×1,55 m`) | Tỉ lệ trong Bảng 4.3 `< 85%` hoặc lệch Car điển hình `> 10%` |
| Độ lệch ngang tâm box so với tâm điểm `points_in` | Car, Truck, Bus, Cyclist | Tâm cụm điểm LiDAR bên trong box (`≥ 5 điểm`) | `median(hypot(dx, dy)) > 0,25 m` hoặc `\|median(dx)\|, \|median(dy)\| > 0,20 m` |
| Tỉ lệ `Cyclist` lệch yaw `> 135°` so với `Car` gần nhất | Cyclist | `Car` trong bán kính `8 m` (`ctx.neighbors`) | Tỉ lệ `> 25%` (dấu hiệu nghi ngờ, cần xem camera) |
| Tỉ lệ box bị cảnh báo theo mã `E2`, `E3`, `E6` | Từng class (`n >= 5`) | Luật từng box Day 24 (`rule_base`, `rule_size`, `rule_points`) | Tỉ lệ cờ `E2` hoặc `E3` `> 30%` |

## 3. Ngân sách 40 lần mở box

*(T1 chỉ mở frame `s04f05` của Day 24, không mở box thuộc 6 lô nên `T1 đã mở = 0`.)*

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
|---|---:|---:|---:|---:|---:|
| lo1 (220 box) | 0 | 4 | 2 | 1 | 7 |
| lo2 (155 box, 5 class) | 0 | 4 | 2 | 1 | 7 |
| lo3 (183 box) | 0 | 4 | 2 | 1 | 7 |
| lo4 (170 box) | 0 | 3 | 2 | 1 | 6 |
| lo5 (182 box) | 0 | 4 | 2 | 1 | 7 |
| lo6 (188 box) | 0 | 3 | 2 | 1 | 6 |
| **Cộng** | **0** | **22** | **12** | **6** | **40** |

Cách rút box: Mỗi lô bị script cảnh báo: mở tối đa **3 box bị gắn cờ nặng nhất** (ưu tiên box có điểm `pp_score` trung bình–cao hoặc lệch rõ nhất) ở Vòng 2 để xác nhận lỗi + **1–2 box ngẫu nhiên** (theo seed tên lô) để tránh thiên lệch; sau khi sửa, ở Vòng 3 mở lại **2 box khác** chưa từng mở để xác minh phép sửa. Với lô script không cảnh báo: mở **3 box ngẫu nhiên** (có seed) ở Vòng 2 và **2 box** ở Vòng 3 để tránh bỏ sót.

## 4. Khi nào dừng, khi nào kết luận

- Script cảnh báo một batch: mở tối đa **3 box**, xem góc nhìn bên (side view) và ảnh camera để xác nhận trước khi sửa cả batch. Nếu ≥ 2/3 box mở ra khớp cùng một kiểu lệch có hệ thống thì dừng mở thêm, tiến hành sửa cả lô bằng `fix_lot.py` rồi dành lượt cho Vòng 3 xác minh trên **2 box khác**.
- Coi batch không có lỗi hàng loạt khi: không có quy tắc `batch_rule_*` nào vượt ngưỡng cảnh báo trên class có `n >= 5` VÀ khi mở ngẫu nhiên 3–5 box không thấy lỗi lặp cùng kiểu trên đa số box.
- Kết luận là lỗi hàng loạt khi: chỉ số cả lô vượt ngưỡng trên một class có `n >= 5` (lệch rõ so với các lô còn lại và Bảng 4.3 / mặt đất) VÀ được xác nhận bởi ít nhất **2/3 box** mở kiểm tra thực tế trên point cloud / camera; sau khi sửa, chỉ số sau sửa quay về trong ngưỡng và ≥ 2 box xác minh ở Vòng 3 đều đạt.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

- thay đổi 21:55 (P3 ghi bổ sung): lo3 mở 5 box (dùng 1 lượt dự phòng, vượt mức "tối đa 3 box" ở mục 4): 3 xe đạp để kiểm tra L-YAW (TK-01) và 2 Car nghi box ma (s01f33 p8, s03f45 p18; TK-02, TK-03). Còn 2 lượt cho P4 verify vòng 3.
- thay đổi (P2 ghi bổ sung): lo1 mở **10 box** trong CVAT (kế hoạch 7 box): 4 box xóa là box ma chắc chắn, 1 `Truck` thật được thêm, 4 box xác minh là vật thật và 1 box nghi được mở kiểm tra. 8 box còn lại chỉ đối chiếu cụm điểm nên ghi `opened=N` (không mở CVAT). Không sửa `yaw` cho bất kỳ box nào, kể cả 9 Cyclist bị gắn cờ `L-YAW` lệch > 135° (cảnh báo nhầm toàn model). lo2 **không mở thêm box nào** (0 lượt), chỉ xóa 1 box sai bằng `fix_lot.py --drop` sau QC của P4. Tổng `opened=Y` thực tế là **29/40**, còn 11 lượt dự phòng.
