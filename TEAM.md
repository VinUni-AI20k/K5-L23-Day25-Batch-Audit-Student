# TEAM · Day 25

- Mã nhóm: XBach
- Lớp: K5-L23

Mỗi người có một mã vai `P1` … `P5`; dùng đúng mã này trong mọi nhật ký. T4 có 3 vòng, sau mỗi vòng lô chuyển sang người kế tiếp, nên mỗi lô qua 3 người. `lo1` … `lo6` trong bảng là 6 lô; số lô trong ô là lô bạn phụ trách ở vòng đó.

## Thành viên

Mỗi người một dòng. Giữ nguyên cột MSSV vì `labkit` đối chiếu cột này với tên tệp báo cáo cá nhân.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 2202603105 | Giang Nguyễn Xuân Bách (Lead) | P1 | Phụ trách hướng dẫn: kế hoạch (`audit_plan.md`), mã lỗi, luật quyết định, nguyên nhân gốc; giữ máy chung đủ 6 lô; điều phối và phản biện |
| 2202603138 | Hoàng Gia Bảo | P2 | Phụ trách script: `src/batch_checks.py`, `scripts/fix_lot.py`, xuất `batch_report.json`, viết `script_note.md` |
| 2202603088 | Ngọ Đức Trinh | P3 | Phụ trách nhật ký: `audit_log.csv`, `fix_log.csv`, giữ ngân sách `opened=Y` ≤ 40, `model_defect_report.md`, ít nhất 3 phiếu `tickets/TK-*.md` |
| 2202603065 | Đặng Hoàng Gia | P4 | Phụ trách QC: rút mẫu và tổng hợp `qc.csv` (≥ 60 box, ≥ 8 box/lô), viết `decision.md`, `diagnosis.json` |
| 2202603153 | Nguyễn Mạnh Đức | P5 | Thành viên thứ 5: nhắc giờ các mốc, điều phối đổi vòng, kiểm tra tên tệp qua `labkit`, làm `present.pdf` (5 slide) |

## Chia vòng


**Nhóm 5 người** (nhóm XBach dùng bảng này)

| Vòng | P1 | P2 | P3 | P4 | P5 |
| --- | --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3 | lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3 | lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3 | lo4 |

| Vai trò | Thành viên |
| --- | --- |
| Phụ trách hướng dẫn: kế hoạch, mã lỗi, luật quyết định, nguyên nhân gốc | P1 · Giang Nguyễn Xuân Bách |
| Phụ trách script: `batch_checks.py`, `fix_lot.py` | P2 · Hoàng Gia Bảo |
| Phụ trách nhật ký: nhật ký mở box và sửa, ngân sách, báo cáo lỗi model, phiếu lỗi | P3 · Ngọ Đức Trinh |
| Phụ trách QC: QC ≥ 60 box, `qc.csv`, `decision.md` | P4 · Đặng Hoàng Gia |
| Thành viên thứ 5: nhắc giờ, đổi vòng, tên tệp, slide | P5 · Nguyễn Mạnh Đức |

Làm lô nào thì ngồi máy giữ task của lô đó; máy chung giữ đủ 6 lô (xem [RULES](RULES.md)). Mỗi người ghi một quyết định mình đã đổi sau khi mở box, đưa vào slide 4.
