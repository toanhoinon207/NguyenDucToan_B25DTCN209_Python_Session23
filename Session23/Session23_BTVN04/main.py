import utils.random_utils as random_tool

from colorama import init

from data.students import student_records

from utils.string_utils import (normalize_student_names)

from reports.report_generator import (display_student_scores, export_learning_report)

init(autoreset=True)

def main():
    while True:
        print("""
===== HỆ THỐNG TIỆN ÍCH HỌC TẬP RIKKEI ACADEMY =====
1. Xem danh sách sinh viên và điểm trung bình
2. Chuẩn hóa tên sinh viên
3. Sinh mã bài tập ngẫu nhiên
4. Xuất báo cáo học tập
5. Thoát chương trình
====================================================""")
        try:
            choice = int(input("Chọn chức năng (1-5): "))
            if choice == 1:
                display_student_scores(student_records)
            elif choice == 2:
                normalize_student_names(student_records)
            elif choice == 3:
                random_tool.generate_assignment_code()
            elif choice == 4:
                export_learning_report(student_records)
            elif choice == 5:
                print("Cảm ơn bạn đã sử dụng hệ thống!")
                break
            else:
                print("Chức năng không hợp lệ. Vui lòng chọn từ 1 đến 5.")
        except ValueError:
            print("Chức năng không hợp lệ. Vui lòng chọn từ 1 đến 5.")

if __name__ == "__main__":
    main()