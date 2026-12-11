# TK-4 · Box ma (E6) với pp_score < 0,25 xuất hiện rải rác ở lo5, lo6, lo1

- **Mã:** TK-4
- **Batch:** lo5
- **Mức:** chinh
- **Trạng thái:** mở
- **Kiểu:** E6
- **Hiện tượng:** Model PointPillars sinh nhiều box thừa/box ma có độ tin cậy thấp (`pp_score < 0,25`) và rất ít điểm LiDAR (`< 5` điểm): `lo5` có `10` box `< 5` điểm và `15` box `score < 0,25`; `lo6` có `8` box `< 5` điểm và `16` box `score < 0,25`; `lo1` (sau sửa) vẫn còn `5` box `< 5` điểm.
- **Bằng chứng:** `flags.csv` (mã `E6` từ `rule_points`), `audit_log.csv` dòng `P1` Vòng 2 (`lo5 s02f33/p2`: `Car`, `score = 0.22`, chỉ `1` điểm LiDAR), kèm thống kê phân bố score trên 6 lô.
- **Ví dụ:** `lo5`: `s02f33/p2` (`pp_id=166`, `score=0.22`, `1` điểm, `18,0 m`), `s04f58/p12` (`pp_id=289`, `score=0.19`, `1` điểm); `lo6`: `s04f47/p14` (`pp_id=818`, `score=0.10`, `0` điểm)
- **Tác động:** Gây nhiễu cho người kiểm tra và làm tăng công xóa (`0,3`/box) ở nhiều lô, nhưng mang tính rải rác theo điểm yếu chung của model chứ không làm hỏng cả lô.
- **Đề nghị:** Đội model tăng ngưỡng lọc `min_score` (ví dụ `>= 0.25` hoặc kết hợp lọc số điểm tối thiểu trong box theo khoảng cách) trước khi xuất pre-label.
- **Đã làm:** Giữ nguyên `lo5` (`L-NONE`) và không xóa tay hàng loạt để tránh xóa nhầm vật thật bị che; ghi nhận lỗi lẻ của model vào báo cáo T5.
