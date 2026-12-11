# Pre-label có tiết kiệm công không · Nhóm T12

_(Phụ trách T1: `P2` · Lê Tuấn Khôi — điền lại số thực tế từ frame Day 24 của nhóm sau khi chạy `prelabel.py cost`)_

Frame Day 24 đã đo: `<sSSfII>` · bản CSV sau khi sửa: `local/t1_final.csv` · lệnh: `python scripts/prelabel.py cost local/t1_pre.csv local/t1_final.csv --frame <sSSfII>`

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
| --- | ---: | ---: | ---: | ---: | ---: |
| pre-label → bản bạn sửa | _(điền từ cost)_ | _(điền)_ | _(điền)_ | _(điền)_ | _(điền)_ |
| pre-label → Day 24 v1 | _(điền từ cost)_ | _(điền)_ | _(điền)_ | _(điền)_ | _(điền)_ |
| bản bạn sửa → Day 24 v1 | _(điền từ cost)_ | _(điền)_ | _(điền)_ | _(điền)_ | _(điền)_ |

Vẽ mới toàn bộ tốn `1 × số box`. Sửa pre-label tiết kiệm được: _(điền tỉ lệ % sau khi chạy lệnh cost trên frame Day 24)_.

Một lỗi `checks.py` bắt được: `E2` / `E3` (box lơ lửng hoặc kích thước ngoài Bảng 4.3) · Một lỗi nó bỏ sót: `E1` (ngược hướng đầu–đuôi Cyclist) và `E5` (vật bị che model không vẽ box).

## 3 box tôi tin

| Frame | box_id | Class | pp_score | Vì sao tin |
| --- | --- | --- | ---: | --- |
| `<sSSfII>` | `p1` | Car | `> 0.70` | Gần (< 15 m), cụm điểm dày, kích thước nằm gọn trong Bảng 4.3 |
| `<sSSfII>` | `p2` | Car | `> 0.65` | Đáy box sát mặt đường, hướng khớp làn xe trên ảnh camera |
| `<sSSfII>` | `p3` | Cyclist | `> 0.55` | Rõ cụm điểm người + xe ở tầm trung, không bị che |

## 3 box tôi không tin

| Frame | box_id | Class | pp_score | Vì sao không tin |
| --- | --- | --- | ---: | --- |
| `<sSSfII>` | `p8` | Car | `< 0.25` | Ở xa (> 30 m), rất ít điểm LiDAR, nghi box ma (`E6`) |
| `<sSSfII>` | `p9` | Cyclist | `< 0.30` | Cụm điểm đối xứng, dễ ngược hướng (`E1`) nếu chưa xem ảnh camera |
| `<sSSfII>` | `p10` | Pedestrian | `< 0.30` | Dễ nhầm cột/vật ven đường hoặc lệch cao độ trên vỉa hè |

Tôi tin model ở **Car tầm gần–trung (`< 25 m`) có `pp_score > 0.6` và không bị che** vì kích thước và tâm box bám sát cụm điểm LiDAR, chỉ cần chỉnh nhẹ thay vì vẽ lại từ đầu.
