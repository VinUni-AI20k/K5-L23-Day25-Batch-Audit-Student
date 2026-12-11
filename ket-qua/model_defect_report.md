# Báo cáo lỗi model · Nhóm T12

_(Tổng hợp: `P2` · Lê Tuấn Khôi, từ `batch_report.json`, `flags.csv`, `audit_log.csv` và `fix_log.csv`)_

## 1. Tóm tắt

Trong 6 lô pre-label PointPillars (1.092 box gốc, 1.060 box trong bán kính 50 m), nhóm phát hiện **4 lô mắc lỗi cả lô** gồm: `lo1` (`L-XY` toàn lô, đã sửa `dx = -0.40 m, dy = +0.35 m`), `lo3` (`L-YAW` ở `Cyclist`, đã sửa `dyaw = 3.14159 rad`), `lo4` (`L-SIZE` ở `Car`, đã sửa `scale = 1.1765` kèm `--keep-base`), và `lo6` (`L-Z` toàn lô, đã sửa `dz = -0.45 m`). Hai lô `lo2` và `lo5` không có lỗi cả lô (`L-NONE`). Sau sửa, `batch_report_sau_sua.json` còn `0` lô bị cảnh báo (tổng cờ box giảm từ `516` xuống `395`), các lỗi còn lại chủ yếu là lỗi lẻ tự nhiên của model như box ma (`E6`) ở `score < 0.25` và thiếu/lệch nhẹ kích thước ở khoảng cách xa `30–50 m`.

## 2. Lỗi theo class × khoảng cách × batch

Số liệu là `số box có ít nhất 1 cờ (E2/E3/E6) / tổng box` trên pre-label gốc trong bán kính 50 m (`ket-qua/flags.csv`):

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Nguồn số |
| --- | --- | ---: | ---: | ---: | --- |
| lo1 | Car | 10/29 | 22/55 | 24/57 | `flags.csv` |
| lo1 | Cyclist | 7/9 | 23/35 | 8/25 | `flags.csv` |
| lo1 | Pedestrian | 0/1 | 2/3 | 4/5 | `flags.csv` |
| lo2 | Car | 1/17 | 3/17 | 4/27 | `flags.csv` |
| lo2 | Cyclist | 0/3 | 5/16 | 4/11 | `flags.csv` |
| lo2 | Pedestrian | 1/3 | 0/5 | 1/5 | `flags.csv` |
| lo2 | Truck | 0/3 | 1/3 | 0/2 | `flags.csv` |
| lo2 | Bus | 0/0 | 0/0 | 1/2 | `flags.csv` |
| lo3 | Car | 4/31 | 6/43 | 23/64 | `flags.csv` |
| lo3 | Cyclist | 4/9 | 5/15 | 6/14 | `flags.csv` |
| lo3 | Pedestrian | 0/0 | 1/3 | 2/4 | `flags.csv` |
| lo4 | Car | 17/28 | 24/51 | 24/56 | `flags.csv` |
| lo4 | Cyclist | 3/4 | 10/16 | 1/10 | `flags.csv` |
| lo4 | Pedestrian | 0/0 | 0/2 | 2/3 | `flags.csv` |
| lo5 | Car | 8/29 | 17/36 | 16/58 | `flags.csv` |
| lo5 | Cyclist | 3/4 | 9/24 | 6/21 | `flags.csv` |
| lo5 | Pedestrian | 2/2 | 3/6 | 2/2 | `flags.csv` |
| lo6 | Car | 29/32 | 32/51 | 32/45 | `flags.csv` |
| lo6 | Cyclist | 9/9 | 25/31 | 6/19 | `flags.csv` |
| lo6 | Pedestrian | 0/0 | 2/3 | 2/2 | `flags.csv` |

Nhận xét theo khoảng cách: ở các lô sạch (`lo2`, `lo5`) và các lô đã sửa, tỉ lệ cờ tăng rõ ở dải **`30–50 m`** (điểm LiDAR thưa nên tăng `E6` và sai ước lượng chiều dài `E3`); ngược lại ở `lo6` (`L-Z`) và `lo4` (`L-SIZE`), cờ phủ đều từ `< 15 m` đến `30–50 m`, khẳng định đây là lỗi hệ thống cả lô chứ không phải suy giảm theo khoảng cách.

## 3. Nguyên nhân gốc

| Batch | Nguyên nhân (nhãn / model / cảm biến / quy trình) | Bằng chứng |
| --- | --- | --- |
| lo1 | `quy trình` | Toàn bộ 3 class lệch ngang đồng nhất ~`(+0.40, -0.35) m`; dịch ngược làm điểm trong box tăng `30.406 -> 45.734` và `E6` giảm `18 -> 5` — dấu hiệu sai lệch offset trục khi xuất/chuyển hệ tọa độ. |
| lo2 | — (`L-NONE`) | Không có lỗi cả lô; điểm lệch ngang Car (`du = -0.408 m`) là tự che khuất LiDAR bình thường. |
| lo3 | `quy trình` | Riêng class `Cyclist` bị đảo 180° (`8/9 = 88.9%` cặp song song ngược hướng, giảm còn `1/9` sau `dyaw = 3.14159`), trong khi `Car` đúng hướng — dấu hiệu nhầm quy ước góc yaw theo class trong khâu hậu xử lý. |
| lo4 | `quy trình` | 135/135 `Car` bị thu nhỏ đều ~0,85 lần cả 3 chiều (`3.54 × 1.49 × 1.27 m`) trong khi đáy vẫn sát đất và `Cyclist`/`Pedestrian` bình thường — dấu hiệu áp nhầm hệ số scale cho `Car`. |
| lo5 | `model` *(lỗi lẻ, lô `L-NONE`)* | Không có lỗi cả lô; còn 10 box `< 5` điểm và 15 box `score < 0.25` (box ma `E6` rải rác như `s02f33/p2`), đặc trưng ngưỡng lọc score thấp của PointPillars. |
| lo6 | `quy trình` | Toàn bộ 3 class lơ lửng đồng đều ~`+0.45 m` (`Car med_dz = +0.518 m`, `Cyclist +0.555 m`, `Pedestrian +0.873 m`); hạ `--dz -0.45` đưa cả 3 class về sát mặt đất — dấu hiệu sai bù chiều cao cảm biến/mặt đất khi xuất pre-label. |

## 4. So với Day 24

- **Điểm yếu ở Day 24 lặp lại ở đây:**
  1. **Box ma (`E6`) và vật ở xa `30–50 m`:** Ở Day 24, nhóm hay gặp khó khi phân biệt cụm điểm thưa ở xa với vật thật bị che; ở Day 25, PointPillars tiếp tục sinh nhiều box có `score < 0.25` và `< 5` điểm ở dải `15–50 m` (như `lo5`, `lo6`, `lo1`).
  2. **Ước lượng hướng `Cyclist` (`E1`) và kích thước `Car` bị che (`E3`):** Ở Day 24, người gán dễ xoay ngược `Cyclist` nếu chỉ nhìn LiDAR mà quên xem ảnh camera, và dễ vẽ thiếu chiều dài `Car` khi chỉ thấy một mặt xe. Model PointPillars cũng thể hiện đúng hai điểm yếu này (tỉ lệ `Car` ngoài Bảng 4.3 tự nhiên ở các lô sạch vẫn khoảng `31%–49%` do dự đoán hơi ngắn ở xe bị che).
- **Khác biệt:** Lỗi người gán ở Day 24 mang tính ngẫu nhiên từng box, còn ở Day 25 xuất hiện 4 lỗi đồng loạt trên cả class/cả lô (`lo1`, `lo3`, `lo4`, `lo6`) làm hỏng hàng trăm box cùng lúc nhưng sửa rất nhanh bằng một phép biến đổi chung.

## 5. Chưa xem

- **Box ngoài bán kính 50 m** (ví dụ `21` box `Car` ở `lo2` và `1` box ở `lo1`): nằm ngoài phạm vi chấm của bài lab nên không đưa vào script và QC.
- **Class cỡ mẫu rất nhỏ:** `Bus` (`n = 2`), `Truck` (`n = 8`) ở `lo2` và `Pedestrian` ở `lo3`–`lo6` (`n = 5..10`) chưa đủ cỡ mẫu để khẳng định xu hướng lỗi theo khoảng cách.
- **Lỗi thiếu box (`E5`) và đánh dấu che khuất (`E8`) trên toàn bộ 36 frame:** chỉ kiểm tra ở các box được mở trong ngân sách 36/40 lượt và mẫu QC 60 box, chưa rà soát hết mọi vật bị model bỏ sót trên toàn bộ 36 frame.
