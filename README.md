## Habit CLI
CLI tool quản lý habit cơ bản - bài G14.2 trong roadmap Python tự học

## Tính năng
- Xem danh sách habit (bảng rich kèm streak + lịch sử check-in)
- Thêm / xoá habit
- CHECK-IN hôm nay (chặn tick trùng ngày)
- Streak tự tính từ lịch sử (không lưu - derived value)
- Lưu JSON, mở lại không mất dữ liệu

## Cách chạy
python habit_tracker.py

## Yêu cầu
Python 3.x, questionary, rich

## Learning transparency
Khái niệm mới - AI hỗ trợ nhiều (lần đầu):
- Module datetime: date.today(), isoformat()/fromisoformat(), timedelta - AI giải thích từ đầu, code tự gõ qua nhiều vòng sửa đổi.
- Set comprehension {date.fromisoformat(s) for s in history} + check in với set (O(1)) - AI giải thích khi tự làm bị kẹt type mismatch
- rich.table (Table/add_column/add_row) - AI đưa pattern tổng quát, tự ráp vào habit_list
- Nguyên tắc derived value không lưu (streak tính từ history, không lưu vào JSON) - AI phản biện khi mình định lưu streak
- Reference semantics (sửa dict được chọn = sửa thẳng phần tử trong list) - AI giải thích khi mình loop tìm lại thừa

Mới nhưng tự làm được (đáng ghi nhận):
- Rule streak tự thiết kế: "tính từ hôm qua nếu hôm nay chưa tick, từ hôm nay nếu đã tick" - tự đề xuất, tự phát hiện streak-ngày vs count-tháng là 2 metric khác nhau
- Cấu trúc calc_streak 2 phần (check today riêng, loop quá khứ riêng) - tự chọn design này thay vì bản gộp; bản rút gọn while day in history_set là nhờ Claude Chat chỉ (while condition thay while True + break)