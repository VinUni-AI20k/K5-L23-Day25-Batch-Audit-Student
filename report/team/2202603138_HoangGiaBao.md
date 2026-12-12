# Báo cáo cá nhân · Hoàng Gia Bảo · 2202603138 · P2

- **Nhóm / Lớp:** XBach · K5-L2A
- **Mã vai:** P2 — phụ trách script `src/batch_checks.py`, `scripts/fix_lot.py`, `ket-qua/batch_report.json`, `ket-qua/script_note.md`
- **Lô theo vòng:** Vòng 1 `lo3` · Vòng 2 `lo1`, `lo2` · Vòng 3 `lo6`

## Phần việc đã thực hiện

- Viết/chốt `src/batch_checks.py` với 3 luật box từ Day 24 (`E2` đáy lệch mặt đất, `E3` kích thước, `E6` ít điểm) và 4 luật cả lô theo `audit_plan.md`: `L-Z` (trung vị `base − ref` / `base − ground`), `L-SIZE` (tỉ lệ trong Bảng 4.3 + lệch Car > 10%), `L-XY` (`median_dx/dy/distance`), `L-YAW` (tỉ lệ Cyclist lệch > 135° so với Car gần nhất trong 8 m).
- Chạy script trên 6 lô, xuất `ket-qua/batch_report.json`, `ket-qua/flags.csv`; ghi đúng chỗ bắt được và báo nhầm trong `ket-qua/script_note.md`.
- Kiểm tra `scripts/fix_lot.py` (scale / `--keep-base` / `--drop` / `--dz` / `--dyaw`); lô 4 dùng scale `×1,15`, lô 2 dùng `--drop`.
- **T4 Vòng 2:** mở 10 box của `lo1` trong CVAT (4 box xóa, 1 `Truck` thêm, 4 box xác minh vật thật, 1 box nghi kiểm tra), xóa 4 box ma chắc chắn, thêm 1 `Truck` thật, giữ 13 box nghi thật; 8 box còn lại chỉ đối chiếu cụm điểm, không mở; không sửa `yaw` box nào. `lo2` duyệt bằng script, xóa 1 `Truck` sai do P4 QC phát hiện. Ghi `audit_log.csv`, `fix_log.csv`, `lo1_fixed.json`, `lo2_fixed.json`, `batch_report_sau_sua.json`.

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | P1 làm frame `s04f05`; tôi đọc lại: pre-label giữ 9, sửa 2, xóa 6, thêm 0, công sửa **2,8** so với Day 24 v1 **12,8** (tiết kiệm 74,5% so với vẽ mới 10 box đầu) | `prelabel_report.md`; `checks.py` bắt `E2` tại `p3,p8,p11,p13,p14`, `E3` tại `p13,p14`, `E7` tại `p15` | Không mở box thuộc 6 lô ở T1 nên không tốn lượt |
| Lô của tôi ở vòng 1 (`lo3`) | Không có lỗi hình học cả lô; `L-YAW 41%` là cao nhất 6 lô nhưng chưa đủ kết luận | `batch_report.json`: Car đáy−đất `+0,049 m`, Cyclist `+0,065 m`, Ped `+0,005 m`; `L-YAW 7/17 = 41,2%`; P3 mở 5 box thấy 1 ngược, 1 nhiễu, 1 đúng | P3 đã mở 5 box và ghi TK-01…03; tôi không mở thêm để giữ ngân sách |
| Lô của tôi ở vòng 2 (`lo1`) | Có 4 box ma chắc chắn và 1 `Truck` bị thiếu; 13 box còn nghi nên giữ lại, không xóa | `s01f29 p4` 0 điểm; `s01f29 p18` 203 điểm cách gốc 1,8 m; `s01f59 p40` 603 điểm cách 0,5 m; `s03f21 p1` 432 điểm cách 0,9 m — đều trên xe thu. `Truck` thêm có 1170 điểm, 6,07×2,57×2,61 m, không trùng box nào | QC còn 7/11 `E6` nặng trên bụi cây/tán cây; còn 8 box nghi chưa mở, ngân sách còn 11 lượt nhưng để dành cho vòng sau; không sửa `yaw` box nào |
| Lô của tôi ở vòng 2 (`lo2`) | Lô sạch, chỉ có 1 box `Truck` sai; giữ nguyên 144 box còn lại | P4 QC `s04f12 p12`: camera 07 chỉ có hàng rào tôn xanh, 148 điểm, `gdiff −1,03 m`; 8/8 box QC còn lại `OK` | Không mở thêm box nào (0 lượt); xóa bằng `fix_lot.py --drop` |
| Lô của tôi ở vòng 3 (`lo6`) | Vẫn còn lỗi cả lô `L-Z` sau sửa tay | `batch_report_sau_sua.json`: Car đáy−đất `+0,351 m` (trước sửa `+0,518 m`); QC 4/8 `E2` nặng `+0,43…+0,81 m` | Cần hạ `z` đồng bộ 82 box rồi chạy lại `batch_checks.py`; không mở thêm để giữ ngân sách (còn 11 lượt) |
| Một cảnh báo của script mà tôi cho là nhầm | `L-SIZE` Car ở các lô bình thường (`lo1, lo2, lo3, lo5, lo6`) | Tỉ lệ trong Bảng 4.3 chỉ `0,508–0,691` nhưng trung vị Car lệch < 10% so với `4,42×1,80×1,55 m`; `lo4` mới là 0/135 và lệch ~18–20% | Ghi `script_note.md`; không sửa cả lô theo cảnh báo này |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | `s01f29 p18` (Car, 203 điểm) | Nhìn cụm điểm tưởng là xe thật, nhưng tâm chỉ cách gốc LiDAR 1,8 m và đúng vị trí nắp ca-pô xe thu; đáy −0,32 m | Đã xóa cùng 3 box trên xe thu khác (`s01f29 p4`, `s01f59 p40`, `s03f21 p1`) |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: tôi đổi từ “xóa cả 17 box như file CVAT ban đầu” sang “chỉ xóa 4 box chắc chắn, giữ 13 box nghi” để tránh xóa nhầm vật thật; vẫn phân vân 9 box ít điểm (`s01f29 p6/p27/p29/p35`, `s01f59 p7/p23/p41`, `s03f21 p12/p27`) vì chưa đủ bằng chứng.

## Exit ticket

**1. Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh.**
Lỗi cả lô lặp trên cả một class và sửa được bằng một phép chung; lỗi một box chỉ nằm ở box đó. Ví dụ `L-Z` ở `lo6`: trước sửa `median_base_ground` là Car `+0,518 m` (n=117), Cyclist `+0,555 m` (n=56), Pedestrian `+0,873 m` — cả 3 class đều nổi, không thể là ngẫu nhiên. Ngược lại `lo1` có Car `+0,068 m`, Cyclist `+0,209 m` nên chỉ là cảnh báo nhầm. Người khác kiểm bằng `batch_rule_base` trong `src/batch_checks.py` và `batch_report.json`.

**2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**
Giữ khi chỉ số cả lô về ngưỡng và ít nhất 2 box khác chưa mở đều đạt; hoàn tác nếu chỉ số xấu đi. Ví dụ `lo4`: trước sửa Car trung vị `3,54×1,49×1,27 m`, 0/135 box trong Bảng 4.3; sau `fix_lot.py --class Car --scale-* 1.15 --keep-base` là `4,07×1,71×1,47 m`, 61/135 box trong Bảng 4.3 và 134/135 trong ngưỡng nới ±15%; 3 Car thật `s02f27 p9`, `s03f52 p42`, `s05f09 p19` đều `OK` trong QC.

**3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**
Chọn **Hold**, xem hết 7 box, rút bù từ lô khác cho đủ 60, và ghi `qc_shortfall` trong `ket-qua/diagnosis.json` (ví dụ “Còn 7 box trong bán kính 50 m sau sửa”), giữ Hold đến lúc nộp. Lý do: dưới 8 box thì chưa đủ mẫu để kết luận Release/Rework theo rubric.

## Sử dụng AI

Tôi dùng AI để đọc file export CVAT, đối chiếu pre-label, đếm điểm LiDAR trong box, tính `base − ground`, dựng bảng audit/fix và soạn bản nháp báo cáo. Các kết luận xóa/giữ box đều dựa trên số đo in trong `local/lo1_change_review.csv` và được đối chiếu với `qc.csv`; tôi tự kiểm lại các con số trước khi chốt.
