# Quyết định QC và Phát hành · Nhóm XBach

- **Người chấm QC:** P4 (Đặng Hoàng Gia)
- **Seed rút mẫu:** `random.seed("XBach")` (lệnh `python scripts/qc_sample.py draw data --group XBach --fixed ket-qua --out ket-qua/qc.csv`)
- **Tệp đầu vào kiểm tra:** `lo4_fixed.json` (`170` box), `lo6_fixed.json` (`82` box), và pre-label gốc `data/{lo1,lo2,lo3,lo5}/prelabel.json` (tổng 60 box trong bán kính ≤ 50 m; giữ nguyên toàn bộ `lot_sha256`).

## 1. Bảng tổng hợp QC 60 box và quyết định 6 lô

Chạy kiểm tra bằng `python scripts/qc_sample.py summary ket-qua/qc.csv --data data --fixed ket-qua`:

| Lô | Tệp cuối | Chẩn đoán lô | n QC | Nặng | Chính | Tỉ lệ lỗi chính | Lỗi lặp nhiều nhất | `batch_report_sau_sua.json` | Phán quyết | Nguyên nhân gốc |
|---|---|---|---:|---:|---:|---:|---|---|---|---|
| **lo1** | *(prelabel gốc)* | `L-NONE` | 10 | 8 | 0 | 80,0% | `E6` 8/10 | Không sửa; đáy−đất Car +0,068 m | **Rework** | `model` |
| **lo2** | *(prelabel gốc)* | `L-NONE` | 9 | 1 | 0 | 11,1% | `E6` 1/9 | Đạt ổn định (`Car 4,39×1,83×1,56 m`) | **Release** | – |
| **lo3** | *(prelabel gốc)* | `L-NONE` | 10 | 7 | 0 | 70,0% | `E6` 7/10 | Không sửa; đáy−đất Car +0,049 m | **Rework** | `model` |
| **lo4** | `lo4_fixed.json` | `L-SIZE` (Car) | 11 | 6 | 0 | 54,5% | `E6` 6/11 | Car `4,07×1,71×1,47 m` (61/135 Bảng 4.3; 134/135 nới ±15%) | **Rework** | `model` |
| **lo5** | *(prelabel gốc)* | `L-NONE` | 12 | 6 | 0 | 50,0% | `E6` 4/12 (+ 2 `E1`) | Không sửa; Car `4,12×1,74×1,50 m`, đáy−đất +0,143 m | **Rework** | `model` |
| **lo6** | `lo6_fixed.json` | `L-Z` | 8 | 5 | 0 | 62,5% | `E2` 4/8 (+ 1 `E6`) | **Vẫn cờ `L-Z`**: Car đáy−đất `+0,351 m` | **Rework** | `quy trình` |

## 2. Phân tích bằng chứng theo từng lô

- **lo2 — Release (`1/9 = 11,1% E6` ≤ 30%):** Là lô duy nhất được gán nhãn thủ công (không có `pp_id`). Trong 9 box QC, 8 box khớp đúng vật thể và mặt đất trên camera (`Pedestrian`, `Cyclist`, `Bus`, `Car`); chỉ có 1 lỗi nặng `E6` là `s04f12 p12` (`Truck` khoanh nhầm hàng rào tôn xanh công trường). Các xe tải nhẹ/van rộng `2,36–2,37 m` (`s04f12 p19`, `s05f28 p25`) và người đi bộ ở `46,2 m` (`s05f28 p23`, 3 điểm nên script báo nhầm `E6`) đều là vật thể thật và nằm trong ngưỡng nới `±15%`. Đủ điều kiện **Release**.
- **lo1, lo3, lo5 — Rework (`model`):** Dù không bị lệch hình học cả lô ở Vòng 1–3 (`lo1` `p9`/`p40` đều `OK` xác nhận không bị dịch ngang `L-XY`; `lo3` mở 7 box xác nhận không lỗi cả lô; `lo5` đáy−đất ổn định nhưng còn 2 lỗi hướng `E1` nặng ở `s04f13 p17` và `s04f58 p9`), việc không lọc box ma trước khi QC khiến mẫu ngẫu nhiên gặp dày đặc `E6` trên cây cối, bụi rậm, cột biển báo, xe đạp đỗ vỉa hè và nóc xe thu (`lo1` 8/10 = 80,0%; `lo3` 7/10 = 70,0%; `lo5` 4/12 = 33,3% + 2/12 `E1`). Phải rà soát xóa sạch box ma `E6` và sửa các box ngược hướng `E1`.
- **lo4 (`lo4_fixed.json`) — Rework (`model`):** Phép sửa `fix_lot.py --class Car --scale-l 1.15 --scale-w 1.15 --scale-h 1.15 --keep-base` đã khắc phục triệt để lỗi co kích thước `L-SIZE` của `Car`: toàn bộ 3/3 `Car` thật và 2/2 `Cyclist` thật trong 11 box QC đều đạt `OK` (riêng `s03f52 p3` bị script báo nhầm `E6` do xe `p15` phía sau che phần dưới còn 5 điểm trong box + 39 điểm nóc). Tuy nhiên phép scale giữ nguyên 170 box nên 6/11 box QC (`54,5% > 30%`) vẫn là box ma `E6` từ pre-label (`s02f06 p25/p28`, `s02f27 p1`, `s03f52 p23`, `s04f07 p18/p26`). Cần giữ kết quả scale `×1,15` và lọc bỏ các box ma `E6`.
- **lo6 (`lo6_fixed.json`) — Rework (`quy trình`):** Nhóm sửa tay trực tiếp trên CVAT (192 → 82 box) đã xóa được phần lớn box ma (122 box) và thêm đúng 12 box sót `E5` (các box `s01f56 p20`, `s04f47 p10`, `s04f47 p11` đều `OK`), nhưng chỉ hạ `dz` cho ~30 box khiến nửa lô còn lại vẫn nổi cao trên mặt đường (`batch_report_sau_sua.json` vẫn bật cờ `L-Z`, trung vị đáy−đất `Car +0,351 m`). QC 8 box bắt gặp 4/8 (`50,0%`) `E2` nặng (`s01f43 p1` nổi `+0,81 m` ngang đầu gối; `s01f56 p6/p11/p14` nổi `+0,43…+0,49 m`) và 1/8 `E6` nặng sót xóa (`s04f47 p8`, 2 điểm, `+1,08 m`). Cần chạy `fix_lot.py --dz` đồng bộ cho các box chưa hạ z hoặc hoàn thiện sửa z toàn lô rồi chạy lại `batch_checks.py` trước khi QC lại.
