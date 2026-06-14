from tabulate import tabulate

def display_records(list):
    if not list:
        print("Danh sách chấm công đang trống!")
        return
    table_employee = []
    for employee in list:
        clock_in, clock_out = employee["times"]
        if clock_out is None:
            clock_out = "[Đang làm việc]"
        table_employee.append([
            employee["id"],
            employee["name"],
            clock_in,
            clock_out
        ])
    print("\n--- BẢNG CHẤM CÔNG ---")
    print(tabulate(table_employee, headers=["Mã NV", "Tên Nhân Viên", "Giờ Vào", "Giờ Ra"], tablefmt="grid"))