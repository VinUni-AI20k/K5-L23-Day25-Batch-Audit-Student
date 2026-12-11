# Báo cáo cá nhân Day25 · P2

Họ tên/MSSV: Ngô Thị Minh Quang · 2A202603146 (đối chiếu TEAM Day24). Nhóm 01. Bản tiến độ, chưa phải xác nhận hoàn tất lab.

## Công việc và bằng chứng

Theo bảng phân công nhóm, P2 phụ trách kế hoạch T2 và theo dõi tiêu chí audit; T1 thuộc P5 theo phân công mới; vòng 1 lo3, vòng 2 lo1/lo2, vòng 3 lo6.

Đã chuẩn bị kế hoạch T2 trong `ket-qua/audit_plan.md` từ thống kê 6 lô, 36 frame, 1.092 box. Kế hoạch chia 24 lượt vòng 2, 12 lượt vòng 3 và 4 dự phòng; 0 lượt T1 thuộc Day25 đã mở trong phiên chuẩn bị. Checkpoint plan đã đạt cấu trúc; P2 chịu trách nhiệm push kế hoạch và bàn giao P1 trước khi chạy T3. Bằng chứng commit xem mục T2 trong ban-giao-P2.md.

Hỗ trợ chuẩn bị T1 cho P5: đã tách frame s04f25 và tạo PCD đúng frame từ dữ liệu Day24; bộ đầu vào, nguồn và phép đo thử nằm ở `local/t1_candidate/`. Chưa có lần kiểm 10 box thực tế, không nhận phần này là T1 hoàn thành của P2.

Chưa soi/sửa/xác minh T4, chưa có cảnh báo đã xác nhận hoặc quyết định đã đổi. CVAT local chưa truy cập được lúc chuẩn bị. Không tạo nhật ký opened=Y hay kết quả QC khi chưa kiểm.

## Phiếu cá nhân

| Phần | Kết luận hiện có | Bằng chứng | Việc tiếp theo |
|---|---|---|---|
| T1 · hỗ trợ P5 | Đã bàn giao bộ ứng viên trong local | Nguồn/hash và PCD đã kiểm tọa độ | P5 tiếp tục xử lý T1 theo phân công |
| Vòng 1 · lo3 | Chưa phân tích | Chưa nhận batch_report từ P1 | Đọc evidence/n/class và so lô đối chiếu |
| Vòng 2 · lo1, lo2 | Chưa soi/sửa | 0 lượt mở trong phiên chuẩn bị | Soi theo kế hoạch, ghi audit/fix cùng P3 |
| Vòng 3 · lo6 | Chưa xác minh | Chưa có bản cuối từ P1 | Kiểm mẫu độc lập sau sửa |
| Cờ script bị nhầm | Chưa có trường hợp kiểm thực tế | Chưa xác nhận | Ghi ID/cờ/số đo và dấu hiệu phản chứng |
| Box định giữ nhưng phải sửa | Chưa có trường hợp kiểm thực tế | Chưa xác nhận | Ghi sau kiểm CVAT, không suy từ score |

Sau T7: chưa có đáp án Coach để ghi điều bỏ sót hoặc thay đổi quyết định.

## Exit ticket · Phần kiến thức chuẩn bị

1. Lỗi một box là lỗi cục bộ; lỗi cả lô là cùng kiểu sai lặp trên nhiều box/class/frame. Ví dụ tiêu chí dự kiến L-Z: độ lệch đáy trung vị >0,30 m với ≥20 box/class trên ≥3 frame, ≥60% sai cùng dấu và khác đối chiếu ≥0,20 m. Đây là ngưỡng kế hoạch, chưa phải số đo chứng minh lo nào hỏng; bổ sung số đo thực tế sau T4.
2. Giữ phép sửa khi chỉ số mục tiêu tốt lên và người khác kiểm trên box/frame khác không thấy lỗi mới; hoàn tác khi tệ hơn. Chưa có chỉ số trước/sau sửa T4 để nêu; sau thực hành cần bổ sung số thật, phép sửa và box xác minh. Không dùng công so tệp T1 thay cho bằng chứng sửa cả lô.
3. Nếu lô cuối chỉ có 7 box đủ QC thì xem hết 7, chọn Hold và ghi `qc_shortfall` vào mục lô trong `diagnosis.json`, nêu số thực tế trong `decision.md`; chọn `root_cause` theo bằng chứng. Các lô còn lại bù đủ tổng 60 nếu có thể, giữ Hold đến lúc nộp.

AI hỗ trợ đọc phân công, đếm nhãn, so tệp ứng viên và soạn kế hoạch. Các bước kiểm lại do người thực hiện được ghi ở kế hoạch; chưa coi chúng đã hoàn tất. Không gửi ảnh/point cloud lên Site hoặc đưa vào báo cáo public.
