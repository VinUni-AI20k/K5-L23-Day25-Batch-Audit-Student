# TK-2 · Toàn bộ Car ở lo4 bị thu nhỏ ~0,85 lần (L-SIZE)

- **Mã:** TK-2
- **Batch:** lo4
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** L-SIZE
- **Hiện tượng:** 135/135 box `Car` (`100%`) trong `lo4` nằm ngoài Bảng 4.3 với kích thước trung vị `3,54 × 1,49 × 1,27 m` (nhỏ hơn ~15% so với `4,05 × 1,73 × 1,49 m` ở các lô khác), `48/135` dính cờ `E3`.
- **Bằng chứng:** `batch_report.json` (`lo4: L-SIZE`, `out43_share_car = 1.0`, `e3_share_car = 0.356`), `audit_log.csv` dòng `P3` Vòng 2 (`s05f09/p1`, `s03f52/p21`, `s04f27/p9`, `s02f06/p1` đều nhỏ hơn cụm điểm thân xe trong khi đáy box vẫn sát mặt đất).
- **Ví dụ:** `s05f09/p1` (`pp_id=949`, `2,43 × 1,46 × 1,25 m`), `s03f52/p21` (`pp_id=1`, `3,19 × 1,34 × 1,28 m`), `s04f27/p9` (`pp_id=416`)
- **Tác động:** Ảnh hưởng toàn bộ 135 box `Car` của `lo4`; nếu Release bản gốc sẽ làm mất >55% điểm LiDAR của thân xe (`17.763` so với `40.984` điểm sau sửa).
- **Đề nghị:** Rà soát hệ số co giãn kích thước theo class (`Car`) trong khâu hậu xử lý/xuất pre-label.
- **Đã làm:** Đã sửa bằng `fix_lot.py --class Car --scale-l 1.1765 --scale-w 1.1765 --scale-h 1.1765 --keep-base` ra `ket-qua/lo4_fixed.json` (`in_4_3` tăng `0/135 -> 87/135`, `E3` giảm `48 -> 1`, `med_base` giữ nguyên `-1,699 m`); P1 đã xác minh Vòng 3 trên `s02f27/p3` và `s04f07/p1`.
