# Báo cáo cá nhân · Ngọ Đức Trinh · 2202603088 · P3

Nhóm XBach. Lô vòng 2 của tôi: lo3 (mở box). Tôi dùng Claude (AI) để chạy script, đếm điểm LiDAR trong box, ghi log và soạn văn bản. Trên CVAT (task #47) Claude chọn và xem các box; tôi tự xem hướng của 3 xe đạp trên màn hình lớn và báo kết quả cho Claude. Lo3 làm lại từ đầu trên task mới; số lượt mở chỉ tính ở lần làm này.

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Tôi không có số liệu T1 riêng của mình | | Người làm T1 điền số |
| Lô của tôi ở vòng 1 (lo4) | Nghi lỗi kích thước cả lô (L-SIZE) ở class Car; chưa kết luận chắc vì chưa mở box nào của lo4 | Chỉ đọc số script, không mở box: Car 135 box, trung vị 3,54 × 1,49 × 1,27 m, so với lo3 là 4,02 × 1,74 × 1,50 m (nhỏ hơn khoảng 12–15% cả ba chiều); `batch_checks.py` gắn E3 (kích thước) 49 box, E2 (độ cao đáy) 52 box, E6 9 box; cờ L-Z của lo4 chỉ do Cyclist (độ cao đáy −1,14 m so với mức tham chiếu −1,56 m), còn Car −1,70 m và Pedestrian −1,57 m (n = 5) gần mức tham chiếu nên tôi nghi L-Z là cảnh báo nhầm, giống lo3 | Người vòng 2 của lo4 mở vài Car ở nhiều khoảng cách để xác nhận kích thước nhỏ cả class rồi sửa bằng `fix_lot.py` (scale), đo lại trước/sau |
| Lô của tôi ở vòng 2 (lo3) | Không có lỗi cả lô; có vài lỗi lẻ: 1 xe đạp ngược hướng, 2 box ma, 1 cụm nhiễu | độ cao đáy so với mặt đất Car 0,05 m, Cyclist 0,06 m, Pedestrian 0,00 m; chỉ 1/3 xe đạp được kiểm tra ngược hướng; box s03f45 p18 chỉ 3 điểm, s01f33 p8 nằm trên xe thu (audit_log.csv, TK-01 đến TK-03) | Mở các box còn nghi (3 Car ít điểm, 6 box tại xe thu) nếu còn lượt; vòng 3 xác minh |
| Lô của tôi ở vòng 3 | Chưa làm: lo1, lo2 | | Xác minh khi có file sửa của người vòng 2 |
| Một cảnh báo của script mà tôi cho là nhầm | Cờ L-Z của lo3 | script gắn L-Z vì so với mức tham chiếu README (pedestrian n = 7 lệch 0,27 m), nhưng so với mặt đất thì độ lệch gần 0 (Car 0,05 m, Cyclist 0,06 m, Pedestrian 0,00 m); lo6 mới lệch 0,52–0,87 m | Đo thêm so với mặt đất trong `batch_checks.py` thay vì chỉ so với mức tham chiếu |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | s01f33 p23 (xe đạp) | script báo ngược hướng 154°; xem trên màn hình lớn thấy ngược thật (box này cùng lúc là box duy nhất ngược trong 3 box đã mở) | Sửa hướng nếu cần (chưa sửa; lỗi lẻ ghi vào TK-01) |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: chưa điền; chờ đáp án của Coach ở T7.

## Exit ticket

**1. Lỗi cả lô khác lỗi một box thế nào?** Lỗi cả lô lặp lại trên cả một class và đo được bằng trung vị; lỗi một box chỉ ở box đó. Ví dụ L-YAW ở lo3: script gắn 7/17 xe đạp (41%) lệch hướng trên 135° so với Car gần nhất, nhưng tôi mở 3 box thì chỉ 1 ngược (s01f33 p23), 1 là nhiễu, 1 đúng (s03f14 p25). Chưa đủ 2/3 nên không kết luận cả lô, chỉ ghi lỗi lẻ E1 vào TK-01. Tỉ lệ ngược hướng của các lô khác: lo1 26%, lo4 20%, lo5 13%, lo6 37% (lo3 41%); và 10/17 xe đạp lo3 không lệch, nên không phải cả class bị ngược. Số đo để người khác kiểm: `batch_checks.py` ctx.neighbors bán kính 8 m.

**2. Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác?** Tôi chưa làm phép sửa nào ở lo3 vì không có lỗi cả lô, nên tôi không có chỉ số trước/sau của lo3. Cách tôi sẽ làm khi sửa: đo lại trung vị độ cao đáy so với mặt đất trước và sau, rồi mở ít nhất 2 box khác chưa từng mở để xác minh, ghi vào `audit_log.csv`.

**3. Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC.** Dưới 8 box thì lệnh rút mẫu lấy hết box của lô đó và bù từ lô khác cho đủ 60. Nhóm xem hết, chọn Hold, ghi `qc_shortfall` trong `diagnosis.json` (ví dụ "Còn 7 box trong bán kính 50 m sau sửa") và giữ Hold đến lúc nộp (theo `lab-25.md`).

## Sử dụng AI

Claude chạy script, đếm điểm trong box, ghi `audit_log.csv`, ba phiếu lỗi, báo cáo lỗi model và bản nháp báo cáo này. Claude cũng nhìn ảnh chụp màn hình CVAT (có điểm LiDAR và ảnh camera) khi chọn box; tôi sẽ hỏi Coach xem cách dùng AI này có được phép không. Trước khi nộp tôi tự mở lại s01f33 p8, s03f45 p18 và s03f45 p3 bằng mắt.
