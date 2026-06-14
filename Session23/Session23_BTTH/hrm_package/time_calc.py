from datetime import datetime

def evaluate_flex_time(list):
    standard_time = datetime.strptime("10:00", "%H:%M" )
    for employee in list:
        clock_in, clock_out = employee["times"]
        if clock_out is None:
            print(f"{employee['id']} - Chưa đánh giá (đang làm việc)")
            continue
        in_hours = datetime.strptime(clock_in, "%H:%M")
        out_hours = datetime.strptime(clock_out, "%H:%M")
        if in_hours > standard_time:
            print(f"{employee['id']} - Vi phạm: Đến muộn quá 90 phút.")
            continue
        working_hours = (out_hours - in_hours).total_seconds() / 3600
        if working_hours < 9:
            print(f"{employee['id']} - Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ.")
        else:
            print(f"{employee['id']} - Hợp lệ: Hoàn thành ca làm việc.")