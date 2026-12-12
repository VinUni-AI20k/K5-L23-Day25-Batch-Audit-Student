# Ghi chú script · Nhóm XBach

1. **Quy tắc đo cả batch bắt được gì, với ngưỡng nào:**
   - **`batch_rule_base` (`L-Z` — ngưỡng `|median_base - ref| > 0,20 m` hoặc `|median(base - ground_z)| > 0,20 m` trên class `n >= 5`):**
     - Bắt rất rõ **`lo6`** trên cả 3 class: `Car` lệch `+0,510 m` (`base = -1,230 m`, `base - ground = +0,518 m`), `Cyclist` lệch `+0,670 m` (`-0,890 m`, `base - ground = +0,555 m`), `Pedestrian` lệch `+0,608 m` (`-0,852 m`, `base - ground = +0,873 m`).
     - Bắt thêm `Cyclist` hơi cao ở `lo1` (`-1,183 m`, `base - ground = +0,209 m`) và `lo4` (`-1,139 m`, `base - ground = +0,213 m`); `Pedestrian` ở `lo3` (`-1,730 m` so với ref `-1,46 m`, nhưng `base - ground = +0,005 m`) và `lo5` (`base - ground = +0,494 m`).
   - **`batch_rule_size` (`L-SIZE` — ngưỡng `table43_ratio < 0,85` hoặc trung vị `Car` lệch `> 10%` so với `4,42 × 1,80 × 1,55 m`):**
     - Bắt cực rõ **`lo4` ở `Car`**: `table43_ratio_car = 0,0` (0/135 box nằm trong Bảng 4.3), trung vị `(l, w, h) = (3,540; 1,486; 1,274) m`, nhỏ hơn chuẩn `17,4%–19,9%`.
     - Bắt thêm `Cyclist` ở `lo2` có `table43_ratio_cyclist = 0,533` (`h = 1,476 m` thấp hơn `~1,75 m` ở các lô khác) và `Pedestrian` ở `lo5` (`0,2`), `lo6` (`0,4`), `lo4` (`0,6`), `lo1` (`0,667`), `lo3` (`0,714`).
   - **`batch_rule_xy` (`L-XY` — ngưỡng `median_distance > 0,25 m` hoặc `|median_dx| > 0,20 m`, `|median_dy| > 0,20 m` trên class `n >= 5` có `>= 5` điểm LiDAR):**
     - Ghi nhận `lo2` có `median_dx_car = -0,461 m` (lớn hơn hẳn các lô khác) và `lo6` có `median_dx_car = -0,291 m`; `lo1` có `median_dx_car = -0,205 m`, `median_dy_cyclist = 0,226 m`.
   - **`batch_rule_yaw` (`L-YAW` — ngưỡng `> 25%` `Cyclist` lệch yaw `> 135°` so với `Car` gần nhất trong `8 m`, `n_compared >= 3`):**
     - Cảnh báo `lo3` (`41,2%` = 7/17 cặp), `lo6` (`37,0%` = 10/27 cặp) và `lo1` (`25,7%` = 9/35 cặp).

2. **Cảnh báo nhầm đã thấy (batch nào, vì sao):**
   - **`L-SIZE` ở `Car` trên `lo1, lo2, lo3, lo5, lo6`:** Cả 5 lô này đều có `table43_ratio_car` chỉ từ `0,508` đến `0,691` (chủ yếu do model hay vẽ `Car` hơi ngắn/hẹp hơn ngưỡng dưới `3,8 × 1,7 m`), nhưng độ lệch trung vị `Car` đều `< 10%`. Đây là đặc điểm chung của model trên toàn bộ dữ liệu chứ không phải lỗi co giãn cả lô (khác hẳn `lo4` có `0,0` và lệch gần `20%`).
   - **`L-XY` ở `Car` trên cả 6 lô (`lo1`–`lo6`):** `median_distance_car` ở tất cả 6 lô đều nằm trong khoảng `0,877–1,234 m` vì cảm biến LiDAR chỉ quét được 1 mặt bên của xe hướng về xe thu dữ liệu, khiến tâm cụm điểm `points_in` bị kéo lệch về phía mặt ngoài so với tâm hình học của box.
   - **`L-Z` ở `Pedestrian` của `lo3` (`n=7`):** Lệch so với `REF_BASE` (`-1,730` vs `-1,46 m`), nhưng `median_base_ground_pedestrian = +0,005 m` chứng tỏ box vẫn chạm đúng mặt đất tại khung hình đó (mặt đường thấp hơn tham chiếu chung).
   - **`L-YAW` ở `lo1, lo3, lo6`:** Mới chỉ là dấu hiệu tương đối so với `Car` lân cận; nếu đoạn đường có xe đạp đi ngược chiều hoặc đỗ ven đường thì script vẫn gắn cờ dù hướng box đúng.
   - **Sau khi chốt `lo1` (217 box) và `lo2` (144 box):** các chỉ số gần như không đổi — `lo1` `L-SIZE` Car `0,584`, `L-XY median_dx = −0,201 m`, `L-YAW 25,7%`; `lo2` `L-SIZE` Car `0,508`, `L-XY median_dx = −0,461 m`. Vì vậy các cờ này vẫn là cảnh báo nhầm toàn model, không phải lỗi cả lô; không sửa `yaw` của lo1 (không dùng `--dyaw`); chỉ `lo4` (`L-SIZE`, 0/135) và `lo6` (`L-Z`, +0,52…+0,87 m) là lỗi thật.

3. **Thứ script không bắt được và cách nhóm bù bằng cách mở box:**
   - **Hướng đầu/đuôi thật (`E1`) của `Car` và `Cyclist`:** Point cloud thưa không phân biệt rõ đầu–đuôi xe; ở Vòng 2 nhóm mở **2–3 box `Cyclist`** trên các lô bị cảnh báo `L-YAW` (`lo3`, `lo6`, `lo1`) và đối chiếu **ảnh camera** để xác nhận có ngược hướng thật hay không.
   - **Vật bị bỏ sót (`E5`) và box ma ở xa (`E6`):** Script chỉ kiểm tra box có sẵn và lọc `points_in < 5` (dễ trùng với vật ở xa hoặc bị che khuất); nhóm mở kết hợp ảnh camera khi kiểm tra ngẫu nhiên ở Vòng 2 và rút mẫu QC ở T6 để ghi nhận vào phiếu lỗi.
   - **Sai class (`E4`) và đánh dấu bị che (`E8`):** Script không đọc được ngữ nghĩa hình ảnh nên kiểm tra trực tiếp trên ảnh camera khi mở box trong ngân sách và lúc QC.
