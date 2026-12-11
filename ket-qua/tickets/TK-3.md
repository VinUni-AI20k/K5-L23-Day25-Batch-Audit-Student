# TK-3 · Cyclist ở lo3 bị đảo hướng 180° (L-YAW) và lo1 lệch ngang toàn lô (L-XY)

- **Mã:** TK-3
- **Batch:** lo3
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** L-YAW
- **Hiện tượng:** Ở `lo3`, toàn bộ 38 box `Cyclist` bị quay ngược 180° (`8/9 = 88,9%` cặp `Cyclist`–`Car` song song cùng phía làn có chênh yaw `> 150°`, so với `36,8%–54,5%` ở các lô khác). Song song, ở `lo1`, toàn bộ 220 box bị lệch ngang `~(+0,40, -0,35) m` (`Cyclist |xy| = 0,321 m`).
- **Bằng chứng:** `batch_report.json` (`lo3: L-YAW`, `opp_parallel_share = 0.889`; `lo1: L-XY`, `med_xy_mag_cyclist = 0.321`), `audit_log.csv` dòng `P3` Vòng 2 (`s03f14/p17`, `s03f14/p25`, `s03f45/p3`, `s01f33/p6`) và `P2` Vòng 2 (`s01f29/p1`, `s03f21/p1`).
- **Ví dụ:** `lo3`: `s03f14/p17` (`pp_id=101`, lệch `177,1°` so với Car `p4`), `s03f45/p3` (`pp_id=957`, lệch `175,7°`); `lo1`: `s01f29/p1`, `s03f21/p1`
- **Tác động:** Ảnh hưởng 38 box `Cyclist` ở `lo3` (sai hoàn toàn hướng di chuyển `E1`) và 220 box ở `lo1` (lệch tâm `E7`, làm `18` box tụt xuống `< 5` điểm).
- **Đề nghị:** Chuẩn hóa quy ước góc yaw theo từng class và kiểm tra phép tịnh tiến `(x, y)` khi chuyển tọa độ xuất pre-label.
- **Đã làm:** Đã sửa `lo3` bằng `fix_lot.py --class Cyclist --dyaw 3.14159` (`opp_parallel` giảm `8/9 -> 1/9`, P1 xác minh `s05f12/p4`, `s05f24/p26`) và sửa `lo1` bằng `--dx -0.40 --dy 0.35` (tổng điểm trong box tăng `30.406 -> 45.734`, `E6` giảm `18 -> 5`, P3 xác minh `s04f15/p1`, `s05f39/p3`).
