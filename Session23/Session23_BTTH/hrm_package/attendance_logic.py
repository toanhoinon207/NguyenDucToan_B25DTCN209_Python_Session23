def find_employee(list, employee_id):
    for employee in list:
        if employee["id"] == employee_id:
            return employee
    return None

def clock_in(list):
    employee_id = input("Nhập mã nhân viên: ").strip().upper()
    if find_employee(list, employee_id):
        print("Lỗi: Mã nhân viên đã tồn tại!")
        return
    employee_name = input("Nhập tên nhân viên: ").strip()
    clock_in = input("Nhập giờ vào (HH:MM): ").strip()
    list.append(
        {
            "id": employee_id,
            "name": employee_name,
            "times": (clock_in, None)
        }
    )
    print(f"Thành công: Đã ghi nhận {employee_id} chấm công vào lúc {clock_in}!")

def clock_out(list):
    employee_id = input("Nhập mã nhân viên: ").strip()
    employee = find_employee(list, employee_id)
    if employee is None:
        print("Không tìm thấy nhân viên!")
        return
    clock_out = input("Nhập giờ ra (HH:MM): ").strip()
    clock_in, _ = employee["times"]
    employee["times"] = (clock_in, clock_out)
    print(f"Thành công: Đã ghi nhận giờ ra cho nhân viên {employee_id}!")