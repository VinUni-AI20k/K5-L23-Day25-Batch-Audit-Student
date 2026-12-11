# Báo cáo cá nhân · Day 25 · P5 · Nguyễn Mạnh Đức

**MSSV:** 2202603153 (cũng là 2A202603153) · **Mã nhóm:** XBach · **Vai:** P5
**Phần việc:** nhắc giờ các mốc, điều phối đổi vòng, kiểm tra tên tệp bằng `labkit`, làm `present.pdf`. Máy tôi giữ task CVAT của lo6 (job 48), nơi P1 sửa lo6 ở vòng 2.

**Việc tôi đã làm:**

- Cài môi trường, mở gói 6 lô, chạy `check_setup.py --counts` lấy số box theo class cho kế hoạch.
- Điền `TEAM.md` (MSSV lấy từ Day 23). Phát hiện `labkit` chỉ nhận MSSV toàn chữ số nên MSSV dạng `2A…` làm mốc `lock` báo lỗi; nhóm tạm bỏ chữ `A`.
- Xuất bản sửa lo6 của P1 từ CVAT ra `lo6_fixed.json` (`quality_3d.py fetch-job`). Lần đầu lệnh dừng vì shape 25424 bị nghiêng (roll/pitch khác 0); tôi viết `src/fix_tilt.py` để dựng đứng box rồi xuất lại được 82 box.
- So `lo6_fixed.json` với pre-label: 31 box giữ nguyên, 39 sửa, 122 xóa, 12 thêm; ghi các dòng lo6 trong `audit_log.csv` (7 lượt mở của P1) và 6 dòng lo6 trong `fix_log.csv`.

**Dùng AI (Coach cho phép):** tôi dùng Claude (Claude Code) để cài môi trường, soạn nháp `TEAM.md`, viết `src/fix_tilt.py`, chạy script so lo6 trước/sau sửa, soạn nhật ký lo6 và nháp báo cáo này. Tôi không đưa ảnh camera hay ảnh CVAT cho AI; Claude chỉ đọc số liệu nhãn và số liệu do script tính trên máy. Tôi kiểm lại bằng `scripts/audit_report.py` (đếm lượt mở), `python -m labkit --checkpoint audit` (đúng cột CSV) và so mã hash để chắc `lo6_fixed.json` trên repo đúng là bản P1 sửa. Số lượt mở của P1 là do P1 xác nhận, không suy ra từ dữ liệu.

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Tôi không phụ trách bước này, dùng kết quả T1 của nhóm | Frame `s04f05` (`prelabel_report.md`): sửa pre-label tốn 2,8 công, vẽ mới tốn 11 công, tiết kiệm 74,5% | – |
| Lô của tôi ở vòng 1 (lo6) | `L-Z`: box cả lô nổi trên mặt đường | `batch_report.json` cảnh báo lo6 `L-Z`: đáy Car trung vị −1,23 m so với −1,74 m (n=128). Đáy box − mặt đất quanh box: Car +0,52 m (n=117), Cyclist +0,55 m (n=56); 5 lô còn lại chỉ +0,05…+0,14 (Car) và +0,03…+0,21 (Cyclist) | Mở box xem view bên để xác nhận (P1 làm ở vòng 2) |
| Lô của tôi ở vòng 2 (lo5) | Giữ kết luận của người đọc lô ở vòng 1 (P4): chưa thấy lỗi cả lô (`L-NONE`), giữ pre-label gốc, không sửa | Script: lo5 không bị cảnh báo; đáy − mặt đất Car +0,14 m, Cyclist +0,03 m; Car trung vị 4,12×1,74×1,50 m, 69% trong Bảng 4.3; Cyclist ngược hướng Car gần 3/23, ngang các lô khác. Tôi không mở box, đồng ý dựa trên số liệu script | – |
| Lô của tôi ở vòng 3 (lo4) | Giữ phép sửa (Car ×1,15 cả 3 chiều, giữ đáy) | Car trung vị 3,54×1,49×1,27 → 4,07×1,71×1,47 m; nằm đúng trong Bảng 4.3 0/135 → 61/135 (nới ±15%: 87/135 → 134/135); đáy − mặt đất +0,09 m không đổi; trung vị sau sửa nằm trong khoảng Car của 5 lô còn lại (3,99–4,39 × 1,72–1,83 × 1,49–1,56 m). Tôi mở 2 box: `s04f07` p6 (5 m, 4 331 điểm) hộp sau sửa 4,67×1,82 m **to hơn xe** (cụm điểm ~4,42×1,63 m); `s05f09` p1 (Car duy nhất vẫn ngoài Bảng 4.3 kể cả nới ±15%, 2,80×1,68×1,44 m) **đúng là ô tô bị che một phần**, nên kích thước nhỏ không phải do phép sửa | Hệ số 1,15 đúng ở mức cả lô nhưng có thể hơi lớn với một số xe gần như `s04f07` p6; nên xem thêm vài xe gần trước khi kết luận cần chỉnh riêng |
| Một cảnh báo của script mà tôi cho là nhầm | `L-Z` ở lo1 | `batch_rule_base` so đáy box với số tham chiếu tuyệt đối: Cyclist lo1 −1,18 m so với −1,56 m. Nhưng so với mặt đất quanh từng box thì Car chỉ +0,07 m, Cyclist +0,21 m, cùng mức các lô khác: mặt đường ở các frame đó không nằm ở −1,7 m | Quy tắc độ cao nên so với `ctx.ground_z` chứ không so với số tuyệt đối |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | lo6 shape 25424 (Bus P1 thêm ở `s03f57`, cách xe 36 m) | Box bị nghiêng (roll/pitch khác 0), trong khi file lô chỉ nhận hộp đứng, nên `fetch-job` từ chối xuất cả lô | Dựng đứng lại bằng `src/fix_tilt.py`, giữ nguyên tâm, kích thước, yaw |

Một điều tôi còn phân vân: lo6 được sửa tay trong CVAT, còn 82/192 box và đáy Car vẫn cao hơn mặt đất +0,35 m (Cyclist +0,20 m). Tôi có chạy thử một phép sửa cả lô `fix_lot.py --dz -0.44` (không dùng làm bản nộp): giữ đủ 192 box, đáy Car về +0,08 m, Cyclist +0,11 m. Tôi chưa biết cách nào có công sửa thấp hơn so với nhãn chuẩn; sẽ đối chiếu khi Coach công bố đáp án.

## Exit ticket

1. Lỗi một box là một box lệch, ví dụ một box E2 có đáy cách mặt đất hơn 0,3 m. Lỗi cả lô là cùng một độ lệch lặp trên cả class, ở mọi frame, và lệch rõ so với các lô khác của cùng model. Ví dụ `L-Z` ở lo6: trung vị (đáy box − mặt đất quanh box) của Car là +0,52 m (n=117) và Cyclist +0,55 m (n=56), trong khi lo1–lo5 chỉ +0,05…+0,14 m (Car). Người khác xác minh bằng cách tính lại trung vị này theo từng lô với `ctx.ground_z` trong `src/batch_checks.py`.
2. Giữ phép sửa khi chỉ số trở về khoảng của các lô khác và box chưa mở trước đó cũng đúng; hoàn tác khi chỉ số xấu đi hoặc box xác minh sai. Ở lo4 (vòng 3 của tôi), sau phép nhân Car ×1,15 cả 3 chiều, giữ đáy: Car nằm đúng trong Bảng 4.3 từ 0/135 lên 61/135 (nới ±15%: 87 → 134/135), trung vị 3,54×1,49×1,27 → 4,07×1,71×1,47 m, nằm trong khoảng Car của 5 lô còn lại, và đáy − mặt đất giữ +0,09 m. Để xác minh, tôi mở 2 box chưa ai mở: `s04f07` p6 hộp to hơn xe (lỗi lẻ, hệ số có thể hơi lớn với xe gần), `s05f09` p1 là ô tô bị che nên nhỏ không phải do phép sửa; ghi `pass=3` trong `audit_log.csv`. Ngược lại, lo6 sau khi sửa tay vẫn còn đáy Car − mặt đất +0,35 m (lô khác ≤ +0,14 m) và chạy lại `batch_checks.py --fixed` vẫn báo `L-Z`, tức chỉ số chưa về khoảng các lô khác. Bản thử nghiệm để ở `local/`, chỉ thay tệp trong `ket-qua/` khi tốt hơn.
3. Chọn **Hold** cho lô đó và giữ Hold đến lúc nộp, vì chưa đủ 8 box để QC chứng minh lô tốt. Lệnh `qc_sample.py draw` lấy hết 7 box và bù từ lô khác cho đủ 60. Ghi `qc_shortfall` trong `diagnosis.json`, ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`, kèm `root_cause` (bắt buộc với Hold), và ghi lý do trong `decision.md`.
