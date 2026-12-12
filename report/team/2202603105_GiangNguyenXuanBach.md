# Báo cáo cá nhân · Day 25

- **MSSV:** 2202603105
- **Họ và tên:** Giang Nguyễn Xuân Bách
- **Mã vai:** P1 (Lead — Phụ trách hướng dẫn, kế hoạch `audit_plan.md`, giữ máy chung 6 lô, điều phối)
- **Nhóm / Lớp:** XBach · K5-L2A

## Phần việc đã thực hiện

- Hoàn thành T1 đo mốc đối chiếu trên frame `s04f05` (Day 24) và lập báo cáo [prelabel_report.md](../../ket-qua/prelabel_report.md).
- Lập kế hoạch kiểm định và phân bổ ngân sách 40 lượt soi trong [audit_plan.md](../../ket-qua/audit_plan.md).
- Tham gia hoàn thiện và chạy kiểm tra `src/batch_checks.py` trên cả 6 lô, ghi nhận kết quả và cảnh báo nhầm trong [script_note.md](../../ket-qua/script_note.md).
- Thực hiện T4 Vòng 1 (`lo1, lo2`) và Vòng 2 (`lo6`): xác nhận lỗi cả lô `L-Z` trên `lo6`, chạy `scripts/fix_lot.py` với `--dz -0.53` tạo `ket-qua/lo6_fixed.json`, kiểm tra lại bằng `batch_report_sau_sua.json`, và ghi nhật ký vào [audit_log.csv](../../ket-qua/audit_log.csv), [fix_log.csv](../../ket-qua/fix_log.csv).

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Sửa pre-label tiết kiệm **74,5%** công (2,8 vs 11) trên 10 box đầu và **24,7%** (12,8 vs 17) so với `day24_v1.csv` | Box `Car` gần–trung bình (`pp_score > 0,85`) có kích thước/vị trí sát chuẩn; box `pp_score < 0,60` hoặc sát gốc tọa độ (`p13, p14, p15`) hay bị `E2, E3, E7` | Không mở box thuộc 6 lô ở T1 (giữ `0/40` lượt ngân sách) |
| Lô của tôi ở vòng 1 (`lo1, lo2`) | `lo1` có dấu hiệu `L-Z` ở `Cyclist` và `L-YAW` (`25,7%`); `lo2` có `Car` lệch `median_dx = -0,461 m` và `Cyclist` thấp | `lo1`: `median_base_cyclist = -1,183 m` (`base - ground = +0,209 m`); `lo2`: `table43_ratio_cyclist = 0,533` (`h = 1,476 m`) | Chuyển `P2` mở box kiểm tra thực tế trên CVAT ở Vòng 2 |
| Lô của tôi ở vòng 2 (`lo6`) | Xác nhận lỗi cả lô **`L-Z`** (bay cao) và 2 lỗi lẻ **`E6`** (box ma) | Shape 9, 10 (`Car`) đáy box bay cao hơn mặt đất `~0,5 m` (khớp `base_ground = +0,518 m` Car, `+0,555 m` Cyclist); shape 13 khoanh khoảng không, shape 28 khoanh bụi cỏ | Đã chạy `fix_lot.py --dz -0.53` xuất `lo6_fixed.json` (`base_ground` về `-0,012 m` / `+0,025 m`); chuyển `P2` xác minh 2 box khác ở Vòng 3 |
| Lô của tôi ở vòng 3 (`lo5`) | *(Chờ xác minh sau khi hoàn thành Vòng 2 của `lo5`)* | `batch_report.json` cho thấy `lo5` sạch ở `Car`/`Cyclist`, chỉ có `Pedestrian` (`n=10`) cao (`base_ground = +0,494 m`) | Mở 2 box khác của `lo5` ở Vòng 3 để xác minh và ghi `audit_log.csv` |
| Một cảnh báo của script mà tôi cho là nhầm | `L-XY` và `L-SIZE` trên `Car` ở các lô bình thường (`lo1, lo2, lo3, lo5, lo6`) | `median_distance_car = 0,877–1,234 m` ở cả 6 lô (do LiDAR chỉ quét 1 mặt xe); `table43_ratio_car = 0,508–0,691` (lỗi chung model, khác hẳn `lo4 = 0,0`) | Ghi vào `script_note.md` và báo cáo lỗi model T5, không sửa cả lô nhầm |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | Shape 9 / 10 (`Car`, `lo6`) | Nhìn từ trên xuống (BEV) tâm box khớp cụm điểm, nhưng chuyển sang góc nhìn bên (side view) thấy đáy box lơ lửng cao hơn mặt đường `~0,5 m` (`E2`) | Ghi nhận lỗi `L-Z` để sửa cả lô bằng `--dz -0.53` |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: *(Sẽ cập nhật sau khi Coach công bố đáp án ở T7).*

## Exit ticket

1. **Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.**
   - Lỗi một box (lỗi lẻ `E1`–`E8`) chỉ xảy ra rải rác trên từng đối tượng đơn lẻ (ví dụ shape 13 và 28 ở `lo6` là box ma `E6`), không sửa được bằng một phép biến đổi chung. Ngược lại, lỗi cả lô (`L-*`) lặp lại có hệ thống trên đa số box của cả class hoặc cả lô và sửa được bằng một phép dịch, xoay hoặc co giãn chung.
   - Ví dụ mã **`L-Z`** ở `lo6`: trước khi sửa, `batch_report.json` ghi nhận `median_base_car = -1,230 m` (`median_base_ground_car = +0,518 m`, `n=117`) và `median_base_cyclist = -0,890 m` (`median_base_ground_cyclist = +0,555 m`, `n=56`), đều vượt ngưỡng `0,20 m` và khớp khi mở shape 9, 10 trên CVAT.

2. **Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.**
   - Giữ phép sửa khi chỉ số thống kê của cả lô quay về trong ngưỡng cho phép và khi mở xác minh thực tế trên **ít nhất 2 box khác** (chưa từng mở ở Vòng 2) đều đạt; hoàn tác nếu chỉ số sau sửa xấu đi hoặc box xác minh bị lệch tệ hơn.
   - Ví dụ phép sửa `lo6` bằng `fix_lot.py --dz -0.53`: `median_base_ground_car` giảm từ **`+0,518 m`** xuống **`-0,012 m`** và `median_base_ground_cyclist` giảm từ **`+0,555 m`** xuống **`+0,025 m`**; sau đó ở Vòng 3 mở 2 box khác chưa từng mở ở Vòng 2 trong CVAT để xác nhận đáy box chạm đúng mặt đường.

3. **Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?**
   - Nhóm chọn quyết định **`Hold`** (giữ đến lúc nộp), xem hết cả 7 box này và rút bù từ lô khác cho đủ 60 box QC; đồng thời ghi trường `qc_shortfall` trong `ket-qua/diagnosis.json` (ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`) kèm `root_cause` và giải thích lý do trong `ket-qua/decision.md`.
