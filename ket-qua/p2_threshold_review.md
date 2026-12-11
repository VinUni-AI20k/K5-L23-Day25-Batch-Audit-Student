# Ghi chú ngưỡng và bằng chứng sơ bộ · P2 · Nhóm 03128

**Thời điểm:** sau khi `audit_plan.md` đã được push. **Mục đích:** bàn giao cho P1 các điểm cần kiểm trong T3; đây **không phải** `diagnosis.json` hay kết luận lỗi cả lô. Không có box nào được mở để lập ghi chú này, nên chưa tốn lượt trong ngân sách 40.

## Cách lấy số

Chạy starter chưa bổ sung quy tắc của nhóm:

```sh
python src/batch_checks.py data --out local/p2_starter_batch_report.json --flags local/p2_starter_flags.csv
```

Các file `local/` chỉ ở máy Phong. Starter có ba quy tắc E2/E3/E6 cho từng box và **một** quy tắc `batch_rule_base`: so trung vị đáy theo class với mốc cố định, cờ khi lệch > 0,25 m trên ít nhất 5 box. Nó **chưa** so với mặt đất cục bộ hoặc năm lô còn lại như kế hoạch, và **chưa** kiểm L-SIZE/L-XY/L-YAW. Một box có thể mang nhiều cờ, nên 516 dòng cờ không có nghĩa 516 box sai.

## Các quan sát để chọn việc kiểm tiếp

| Lô | Số liệu starter | Cách hiểu thận trọng |
| --- | --- | --- |
| lo1 | Cyclist: trung vị đáy −1,183 m so mốc −1,56 m (`n=69`, lệch +0,377 m); Pedestrian `n=9`, lệch +0,32 m | Ứng viên kiểm L-Z. Cần so mặt đất LiDAR, các lô khác và box mở xem; Pedestrian ít mẫu. |
| lo2 | Không có cờ cả lô từ starter; 10 cờ E3 | Chưa có bằng chứng đủ để gọi `L-NONE`; starter chưa kiểm ba kiểu lỗi còn lại. |
| lo3 | Cờ L-Z chỉ do Pedestrian: −1,73 m so mốc −1,46 m (`n=7`, lệch −0,27 m). Car −1,719 m, Cyclist −1,546 m gần mốc tương ứng −1,74 và −1,56 m | **Cờ yếu**, dễ gây báo nhầm lỗi cả lô nếu suy từ class nhỏ. Chỉ giữ làm ứng viên; cần `ground_z`, lô đối chiếu và xem box nếu vẫn nghi. |
| lo4 | Cyclist: −1,139 m so mốc −1,56 m (`n=30`, lệch +0,421 m). Car có 48 cờ E3 trên 135 box; trung vị dài/rộng/cao 3,54/1,49/1,27 m | Có hai ứng viên khác nhau: L-Z ở Cyclist và L-SIZE ở Car. P1 cần báo riêng theo class, tránh ép một mã lỗi duy nhất cho toàn lô trước xác minh. |
| lo5 | Starter không gắn cờ cả lô nhưng có 61 cờ E2 | E2 từng box khá nhiều ngay ở một lô chưa có cờ L-Z; không dùng tỉ lệ E2 một mình để tuyên bố lô hỏng. |
| lo6 | Car: −1,23 m so mốc −1,74 m (`n=128`, lệch +0,51 m); Cyclist: −0,89 m so −1,56 m (`n=59`, lệch +0,67 m) | Ứng viên L-Z mạnh hơn về số lượng và nhiều class, nhưng vẫn cần kiểm mặt đất, lô đối chiếu và box mở xem. |

Trung vị Car của lo4 nằm dưới cận thấp Bảng 4.3 ở cả ba cạnh (3,8/1,7/1,4 m). Đây là lý do cụ thể để P1 bổ sung quy tắc L-SIZE. Không suy ra hệ số sửa từ các trung vị đã làm tròn; cần đo trên số gốc và kiểm rằng cùng phép co/giãn áp được cho nhiều box.

## Đề nghị P1 xuất trong `batch_report.json`

1. Với mỗi lô × class: `n` đủ điều kiện, trung vị đáy, trung vị `đáy − ground_z`, số box có ground hợp lệ, trung vị dài/rộng/cao, tỉ lệ trong Bảng 4.3, và trung vị đối chiếu của năm lô khác.
2. Với L-XY: véc-tơ lệch có dấu, số box đủ điểm LiDAR, số box bị loại vì điểm thưa. Với L-YAW: tử số/mẫu số cặp Cyclist–Car và ít nhất hai box cần camera xác nhận.
3. Mỗi cảnh báo cần `type`, `scope`/class, `n`, giá trị đo, mốc so và ngưỡng. Class chỉ có 5–9 box hoặc thiếu lô đối chiếu chỉ nên ghi là ứng viên cần xem, không tự chẩn đoán cả lô.

Task CVAT trên máy Phong đã có pre-label: `D25-03128-lo3` là task **53** (183 cuboid), `D25-03128-lo4` là task **54** (170 cuboid). Script tạo task báo không bỏ qua frame hoặc class nào. Chưa có audit thủ công và chưa có phép sửa cho hai lô này.
