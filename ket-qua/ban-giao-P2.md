# Bàn giao P2 · Quang · Day25

## Phân công hiện hành

Nguồn: https://nhom-1-day-25-batch-audit.kh-ng-gian-l-0136.chatgpt.site/ (bản cập nhật đã đọc ngày 11/12/2026).

- P2: lập và push kế hoạch T2, theo dõi tiêu chí audit; vòng 1 đọc lo3, vòng 2 soi/sửa lo1 và lo2, vòng 3 xác minh lo6. Hỗ trợ mẫu QC theo phân chia của P4, viết báo cáo cá nhân và tự nộp URL fork trên LMS.
- P5 nhận T1 đo công sửa, điều phối vòng và báo cáo. P2 không cần tạo task s04f25 để hoàn thành phần việc riêng.
- P1 chạy T3 sau khi kế hoạch đã push; P3 tổng hợp nhật ký audit/fix và phiếu lỗi; P4 tổ chức QC/chốt quyết định.

## T2 · Đầu ra để P1 tiếp nhận

`ket-qua/audit_plan.md` gồm 4 giả thuyết với ngưỡng và cách bác bỏ, chỉ số theo class, đối chiếu giữa lô, cách chọn mẫu seed `01`, điều kiện sửa/hoàn tác và ngân sách 40 lượt (24 vòng 2 + 12 vòng 3 + 4 dự phòng).

Đã kiểm đủ sáu lô, 36 frame và 1.092 box. Trước kế hoạch chỉ đọc danh sách frame/số lượng theo class; không chạy phân tích sâu Day25. Checkpoint plan và công cụ setup/counts đạt. Vòng 3 được dành 2 box mới để xác minh; mở lại box cũ phải tính thêm lượt và dùng dự phòng.

P2 thực hiện commit/push T2 vào fork nhóm; đối chiếu lịch sử GitHub để biết commit đã lên và thời điểm thực tế. Không coi thời gian viết tệp là bằng chứng push.

P1 nhận kế hoạch và gửi lại `batch_report.json`, `flags.csv`, `script_note.md` sau khi chạy đủ sáu lô. Hiện chưa có các đầu ra T3 này ở máy hoặc origin/main khi kiểm tra. Chưa tạo kết luận lỗi thay cho báo cáo đó.

## T4 · Các bước của P2

1. Vòng 1, lo3: nhận báo cáo T3, đọc n/class/frame và evidence; ghi giả thuyết nào được ủng hộ hoặc bác bỏ. Thiếu số/đối chiếu thì ghi chưa đủ bằng chứng.
2. Vòng 2, lo1 và lo2: dùng task gốc trên máy đang giữ từng lô; không tạo task trùng. Chọn mẫu theo kế hoạch sau T3, mỗi lần mở ghi một dòng cho P3. Nếu có đủ bằng chứng cùng kiểu lỗi thì đề xuất phép sửa có tham số, ghi log và chuyển JSON sửa cho P1/P3 để chạy lại.
3. Vòng 3, lo6: chờ P1 bàn giao phiên bản cuối, xem ít nhất hai box khác với mẫu đã dùng để sửa; so chỉ số trước/sau. Gửi kết quả cho P3, nêu rõ giữ hay hoàn tác/chưa đủ bằng chứng.
4. T6: kiểm mẫu P4 giao trên đúng phiên bản cuối, giữ nguyên lot_sha256; ghi reviewer P2 và lỗi/mức thực tế. T6 không tính vào 40 lượt audit.

Hiện chưa có lượt soi/sửa/QC nào được thực hiện trong phiên chuẩn bị, chưa có phán quyết Release/Hold/Rework cuối.

## Cần Quang thao tác trực tiếp

- Bật CVAT và ngồi máy giữ task lo1/lo2/lo6 khi tới lượt; kiểm vật/box thực tế bằng point cloud và camera có sẵn. Gửi ID box, mã lỗi hoặc OK, dấu hiệu và tham số sửa cho P3. Cờ script chưa phải lỗi đã xác nhận.
- Sau T7 ghi điều mình bỏ sót/giữ/đổi từ bằng chứng thật để hoàn thiện báo cáo cá nhân.
- Sau khi P1 push tag submit-d25, tự đăng nhập LMS và nộp URL fork public của nhóm.

Không có yêu cầu Quang tiếp tục T1 hay xác nhận frame s04f25 cho phần việc mới.

## Lệnh PowerShell trên máy này

Chạy từ thư mục repo:

```powershell
.\local\run_lab.ps1 check_setup.py --data data --counts
.\local\run_lab.ps1 -m labkit --checkpoint plan
```

`local/run_lab.ps1` dùng Python bundled và phụ thuộc trong `local/python_deps`. Dữ liệu, mật khẩu và bản nháp trong local/data không đưa lên GitHub.

## Bộ T1 để P5 tiếp nhận nếu dùng

`local/t1_candidate/` có `t1_pp.json`, `t1_pre.csv`, `day24_candidate.csv`, `s04f25.pcd`, `provenance.json`, `pointcloud_source.json`, `cost_candidate.json` và bản nháp `prelabel_report_handoff_P5.md`. PCD 58.505 điểm, XYZ đã kiểm giữ nguyên từ BIN sequence_04 frame index 25 (đếm từ 0). Snapshot tham chiếu là K2 vòng 2 Day24, ghi đúng nguồn; chưa có lần sửa 10 box ở T1.

Các tệp này chỉ có trên máy hiện tại và được Git bỏ qua; P5 nhận trực tiếp qua kênh chia sẻ dữ liệu của nhóm. Chưa gửi tin nhắn hoặc tải dữ liệu cho thành viên khác từ phiên này.
