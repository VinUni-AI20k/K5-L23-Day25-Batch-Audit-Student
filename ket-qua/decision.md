# Quyết định QC và Phát hành · Nhóm XBach

- **Người chấm QC:** P4 (Đặng Hoàng Gia)
- **Seed rút mẫu:** `random.seed("XBach")` (lệnh `python scripts/qc_sample.py draw data --group XBach --fixed ket-qua --out ket-qua/qc.csv`)
- **Tệp đầu vào kiểm tra:** `lo1_fixed.json` (`217` box), `lo2_fixed.json` (`144` box), `lo4_fixed.json` (`170` box), `lo6_fixed.json` (`82` box), và pre-label gốc `data/{lo3,lo5}/prelabel.json` (tổng 60 box trong bán kính ≤ 50 m).
- **Ghi chú mẫu:** mẫu ban đầu rút trên pre-label. Sau khi P2 chốt `lo1`/`lo2`, hai box đã lấy mẫu bị xóa (`lo1 s01f29 p18`, `lo2 s04f12 p12`) nên được loại; bù lại 2 box `lo1` do P2 xác minh sau sửa (`pp_id 518`, `615`). Tổng vẫn đúng 60 box, mỗi lô ≥ 8.

## 1. Bảng tổng hợp QC 60 box và quyết định 6 lô

Chạy kiểm tra bằng `python scripts/qc_sample.py summary ket-qua/qc.csv --data data --fixed ket-qua`:

| Lô | Tệp cuối | Chẩn đoán lô | n QC | Nặng | Chính | Tỉ lệ lỗi chính | Lỗi lặp nhiều nhất | `batch_report_sau_sua.json` | Phán quyết | Nguyên nhân gốc |
|---|---|---|---:|---:|---:|---:|---|---|---|---|
| **lo1** | `lo1_fixed.json` (217 box) | `L-NONE` | 11 | 7 | 0 | 63,6% | `E6` 7/11 | Car đáy−đất `+0,068 m`; `L-SIZE 0,584` / `L-XY` / `L-YAW 25,7%` là cảnh báo nhầm toàn model | **Rework** | `model` |
| **lo2** | `lo2_fixed.json` (144 box) | `L-NONE` | 8 | 0 | 0 | 0,0% | – | `Car 4,39×1,83×1,56 m`; `Cyclist 1,48 m` trong ±15% | **Release** | – |
| **lo3** | *(prelabel gốc)* | `L-NONE` | 10 | 7 | 0 | 70,0% | `E6` 7/10 | Không sửa; đáy−đất Car `+0,049 m` | **Rework** | `model` |
| **lo4** | `lo4_fixed.json` (170 box) | `L-SIZE` (Car) | 11 | 6 | 0 | 54,5% | `E6` 6/11 | Car `4,07×1,71×1,47 m` (61/135 Bảng 4.3; 134/135 nới ±15%) | **Rework** | `model` |
| **lo5** | *(prelabel gốc)* | `L-NONE` | 12 | 6 | 0 | 50,0% | `E6` 4/12 (+ 2 `E1`) | Không sửa; Car `4,12×1,74×1,50 m`, đáy−đất `+0,143 m` | **Rework** | `model` |
| **lo6** | `lo6_fixed.json` (82 box) | `L-Z` | 8 | 5 | 0 | 62,5% | `E2` 4/8 (+ 1 `E6`) | **Vẫn cờ `L-Z`**: Car đáy−đất `+0,351 m` | **Rework** | `quy trình` |

## 2. Phân tích bằng chứng theo từng lô

- **lo1 — Rework (`model`), tệp `lo1_fixed.json`:** P2 mở 10 box trong CVAT (4 box xóa, 1 `Truck` thêm, 4 box xác minh vật thật, 1 box nghi kiểm tra); 8 box còn lại chỉ đối chiếu cụm điểm nên ghi `opened=N`. Bốn box bị xóa là box ma chắc chắn: `s01f29 p4` 0 điểm; `s01f29 p18`, `s01f59 p40`, `s03f21 p1` nằm trên nóc xe thu (203/603/432 điểm, cách gốc LiDAR ≤ 1,8 m). Một `Truck` thật 1170 điểm được thêm ở `s01f29` (6,07×2,57×2,61 m, trong Bảng 4.3, không trùng box nào). 13 box còn nghi được giữ lại để tránh xóa nhầm vật thật. QC 11 box vẫn gặp 7/11 (63,6%) `E6` nặng trên bụi cây/tán cây, nên lô còn hỏng cục bộ và giữ **Rework**; các cờ `L-SIZE`, `L-XY`, `L-YAW` không phải lỗi cả lô nên không sửa `yaw` của bất kỳ box nào, kể cả 9 Cyclist bị gắn cờ `L-YAW` lệch > 135° (xem `script_note.md`).
- **lo2 — Release, tệp `lo2_fixed.json`:** Là lô duy nhất được gán nhãn thủ công (không có `pp_id`). P2 duyệt bằng script, không mở thêm box nào (0 lượt). T4 chỉ xóa đúng 1 box `Truck` sai tại `s04f12 p12` mà P4 QC phát hiện (camera 07 chỉ có hàng rào tôn xanh, 148 điểm, `gdiff = −1,03 m`). 144 box còn lại giữ nguyên. QC 8/8 box đều `OK`; các xe tải nhẹ/van rộng `2,36–2,37 m` và người đi bộ ở `46,2 m` (3 điểm) đều là vật thật trong ngưỡng nới ±15%. Đủ điều kiện **Release**.
- **lo3, lo5 — Rework (`model`):** Không có lỗi hình học cả lô khi đo (lo3: Car `+0,049 m`, Cyclist `+0,065 m`, Ped `+0,005 m`; lo5: Car `+0,143 m`) và các box mở ở Vòng 2–3 xác nhận hướng/độ cao đúng. Tuy nhiên mẫu QC vẫn gặp dày đặc box ma `E6` từ pre-label model: lo3 7/10 (70,0%), lo5 4/12 (33,3%) + 2/12 `E1`. Phải lọc box ma và sửa các box ngược hướng.
- **lo4 (`lo4_fixed.json`) — Rework (`model`):** Phép `fix_lot.py --class Car --scale-l 1.15 --scale-w 1.15 --scale-h 1.15 --keep-base` đưa Car từ `3,54×1,49×1,27 m` (0/135 Bảng 4.3) về `4,07×1,71×1,47 m` (61/135 Bảng 4.3; 134/135 nới ±15%). 3/3 Car thật và 2/2 Cyclist thật trong QC đều `OK`, nhưng 6/11 (54,5%) box ma `E6` từ pre-label vẫn còn.
- **lo6 (`lo6_fixed.json`) — Rework (`quy trình`):** Nhóm sửa tay CVAT (192 → 82 box) đã xóa 122 box ma và thêm 12 box sót `E5`, nhưng chỉ hạ `dz` cho ~30 box nên `batch_report_sau_sua.json` vẫn bật `L-Z` (Car `+0,351 m`). QC 8 box gặp 4/8 `E2` nặng (`+0,43…+0,81 m`) và 1 `E6` sót (`s04f47 p8`). Cần hạ `z` đồng bộ rồi QC lại.
