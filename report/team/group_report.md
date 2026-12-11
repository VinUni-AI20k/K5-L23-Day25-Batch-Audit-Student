# Báo cáo nhóm Day 25 · Nhóm T12

- **Thành viên:** Nguyễn Viết Quang (`P1`), Lê Tuấn Khôi (`P2`), Nguyễn Trường Giang (`P3`)
- **Ngân sách mở box:** `36 / 40` lượt (`6` lượt/lô: 4 Vòng 2 + 2 Vòng 3; mỗi thành viên `12` lượt; dư `4` lượt dự phòng) — xem [ket-qua/audit_log.csv](../../ket-qua/audit_log.csv).

## 1. Tóm tắt kết quả 6 lô

| Lô | Chẩn đoán | Phạm vi | Phép sửa đã áp dụng | Tệp cuối | QC (`seed="T12"`) | Quyết định |
| --- | --- | --- | --- | --- | --- | --- |
| `lo1` | `L-XY` | Toàn lô (`220` box) | `--dx -0.40 --dy 0.35` (`P2` sửa, `P3` xác minh) | `lo1_fixed.json` | 12 box · 0 lỗi chính/nặng | **Release** |
| `lo2` | `L-NONE` | — | Giữ nguyên (`P2` soi, `P3` xác minh) | *(bản gốc)* | 11 box · 0 lỗi chính/nặng | **Release** |
| `lo3` | `L-YAW` | `Cyclist` (`38` box) | `--class Cyclist --dyaw 3.14159` (`P3` sửa, `P1` xác minh) | `lo3_fixed.json` | 9 box · 0 lỗi chính/nặng | **Release** |
| `lo4` | `L-SIZE` | `Car` (`135` box) | `--class Car --scale-l/w/h 1.1765 --keep-base` (`P3` sửa, `P1` xác minh) | `lo4_fixed.json` | 11 box · 0 lỗi chính/nặng | **Release** |
| `lo5` | `L-NONE` | — | Giữ nguyên (`P1` soi, `P2` xác minh; 1 `E6` lẻ ghi `TK-4`) | *(bản gốc)* | 9 box · 0 lỗi chính/nặng | **Release** |
| `lo6` | `L-Z` | Toàn lô (`192` box) | `--dz -0.45` (`P1` sửa, `P2` xác minh) | `lo6_fixed.json` | 8 box · 0 lỗi chính/nặng | **Release** |

## 2. Dẫn tới bằng chứng

- Kế hoạch & ngân sách (`P3`): [ket-qua/audit_plan.md](../../ket-qua/audit_plan.md)
- Script & báo cáo trước/sau sửa (`P1`): [src/batch_checks.py](../../src/batch_checks.py), [ket-qua/batch_report.json](../../ket-qua/batch_report.json), [ket-qua/batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json), [ket-qua/script_note.md](../../ket-qua/script_note.md)
- Nhật ký mở box, sửa lô, T1 & lỗi model (`P2`): [ket-qua/prelabel_report.md](../../ket-qua/prelabel_report.md), [ket-qua/audit_log.csv](../../ket-qua/audit_log.csv), [ket-qua/fix_log.csv](../../ket-qua/fix_log.csv), [ket-qua/model_defect_report.md](../../ket-qua/model_defect_report.md), [ket-qua/tickets/TK-1.md](../../ket-qua/tickets/TK-1.md)–[TK-4.md](../../ket-qua/tickets/TK-4.md)
- QC & quyết định (`P3`): [ket-qua/qc.csv](../../ket-qua/qc.csv), [ket-qua/decision.md](../../ket-qua/decision.md), [ket-qua/diagnosis.json](../../ket-qua/diagnosis.json)
