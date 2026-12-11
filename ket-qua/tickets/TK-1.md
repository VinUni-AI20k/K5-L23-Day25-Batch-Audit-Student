# TK-1 · Lô lo6 lơ lửng toàn lô ~+0,45 m trên mặt đất (L-Z)

- **Mã:** TK-1
- **Batch:** lo6
- **Mức:** nang
- **Trạng thái:** mở
- **Kiểu:** L-Z
- **Hiện tượng:** Toàn bộ 192 box thuộc cả 3 class trong `lo6` đều bị nâng cao ~0,45 m so với mặt đất (`Car` trung vị đáy lệch mặt đất `+0,518 m` trên `117` box, `Cyclist` `+0,555 m` trên `56` box, `Pedestrian` `+0,873 m` trên `5` box).
- **Bằng chứng:** `batch_report.json` (`lo6: L-Z`, `consistent_z_car = 0.821`), `audit_log.csv` dòng `P1` Vòng 2 (`s02f34/p24`, `s03f57/p39`, `s05f41/p3`, `s01f43/p2` đều lơ lửng trên view bên CVAT).
- **Ví dụ:** `s02f34/p24` (Car), `s03f57/p39` (Car), `s05f41/p3` (Cyclist)
- **Tác động:** Ảnh hưởng toàn bộ 192 box (Car, Cyclist, Pedestrian); nếu Release bản gốc sẽ gây sai lệch cao độ nghiêm trọng (`E2`) cho toàn bộ lô.
- **Đề nghị:** Kiểm tra lại tham số bù cao độ LiDAR (`z_offset`) trong pipeline xuất pre-label cho lô `lo6`.
- **Đã làm:** Đã sửa toàn lô bằng `fix_lot.py --dz -0.45` ra `ket-qua/lo6_fixed.json` (`Car med_dz` giảm từ `+0,518 m` xuống `+0,068 m`, `E2` giảm `80 -> 35`, tổng điểm trong box đạt cực đại `45.884`); P2 đã xác minh Vòng 3 trên `s01f56/p3` và `s04f47/p1`.
