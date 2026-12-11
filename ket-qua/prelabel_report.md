# Pre-label có tiết kiệm công không · Nhóm XBach

Frame Day 24 đã đo: `s04f05` · bản CSV sau khi sửa: `local/t1_final.csv` · lệnh: `python scripts/prelabel.py cost local/t1_pre.csv local/t1_final.csv --frame s04f05`

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa (0,3·xóa + 1·thêm + 0,5·sửa) |
|---|---:|---:|---:|---:|---:|
| pre-label → bản bạn sửa | 9 | 2 | 6 | 0 | 2,8 |
| pre-label → Day 24 v1 | 1 | 10 | 6 | 6 | 12,8 |
| bản bạn sửa → Day 24 v1 | 1 | 10 | 0 | 6 | 11,0 |

Vẽ mới toàn bộ tốn 1 × số box (`11` cho bản sửa, `17` cho Day 24 v1). Sửa pre-label tiết kiệm được: **74,5%** (`tiet_kiem = 0,745`, công sửa `2,8` so với `11`) khi so với bản sửa 10 box đầu; và **24,7%** (`tiet_kiem = 0,247`, công sửa `12,8` so với `17`) khi so với toàn bộ nhãn `day24_v1.csv` (`r2_L2_T.csv`).

Một lỗi `checks.py` bắt được: `E2` (đáy box lệch mặt đất tại `p3, p8, p11, p13, p14`), `E3` (sai kích thước tại `p13, p14`), `E7` (lệch tâm tại `p15` ở 0,5 m). · Một lỗi nó bỏ sót: lỗi hướng `E1` (yaw lệch/ngược hướng tại `p9` và `p11` phải sửa lại trong CVAT) và các box điểm tin cậy thấp / box ma ở xa (`p16`, `p17`).

## 3 box tôi tin

| Frame | box_id | Class | pp_score | Vì sao tin |
|---|---|---|---|---|
| s04f05 | p1 | Car | 0.925 | Độ tin cậy cao, kích thước 4,61×1,74×1,45 m hợp lý theo Bảng 4.3, giữ nguyên khi kiểm tra |
| s04f05 | p2 | Car | 0.922 | Độ tin cậy cao, kích thước 3,80×1,80×1,47 m và đáy box -1,73 m khớp mặt đất (-1,74 m), giữ nguyên |
| s04f05 | p4 | Car | 0.899 | Độ tin cậy cao, kích thước 4,45×1,89×1,55 m sát chuẩn Car (4,42×1,80×1,55 m), giữ nguyên |

## 3 box tôi không tin

| Frame | box_id | Class | pp_score | Vì sao không tin |
|---|---|---|---|---|
| s04f05 | p13 | Cyclist | 0.587 | `pp_score` thấp, đáy box -2,60 m bị chìm sâu dưới mặt đường (bị `checks.py` gắn `E2`, `E3`), đã xóa |
| s04f05 | p14 | Cyclist | 0.555 | `pp_score` thấp, đáy box -2,83 m lệch hẳn mặt đất (bị `checks.py` gắn `E2`, `E3`), đã xóa |
| s04f05 | p15 | Car | 0.553 | `pp_score` thấp, tâm ở khoảng cách 0,5 m trùng xe thu dữ liệu (box ma, bị `checks.py` gắn `E7`), đã xóa |

Tôi tin model ở class **Car** khoảng cách gần–trung bình (< 30 m) khi `pp_score` > 0,85 vì kích thước và vị trí khá sát chuẩn (chỉ thỉnh thoảng cần chỉnh lại hướng yaw như `p9`, `p11`); không tin ở các box có `pp_score` < 0,60, đặc biệt là **Cyclist** hoặc box sát gốc tọa độ (< 1 m) vì dễ sinh box ma hoặc sai độ cao đáy box.
