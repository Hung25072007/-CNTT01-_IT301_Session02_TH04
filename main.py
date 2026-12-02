from doanh_so import (
    make_staff,
    format_staff,
    add_sales,
    remove_staff,
    ranking,
    best_and_worst,
    count_kpi,
    average_sales
)

def show_staff(staff):
    for index, item in enumerate(staff, 1):
        print(f"{index}. {format_staff(item)}")

def view_menu(staff):
    while True:
        print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")
        choice = input("Chọn cách xem: ").strip()

        if choice == "1":
            show_staff(staff)
            break
        elif choice == "2":
            show_staff(ranking(staff))
            break
        else:
            print("Lựa chọn không hợp lệ.")

def update_menu(staff):
    while True:
        print("1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc")
        choice = input("Chọn thao tác: ").strip()

        if choice == "1":
            code = input("Mã nhân viên: ")
            amount = input("Doanh số đơn mới (triệu): ")

            try:
                item = add_sales(staff, code, amount)
                print(f"Đã cập nhật: {format_staff(item)}")
            except ValueError as error:
                print(f"Lỗi: {error}")
            break

        elif choice == "2":
            code = input("Mã nhân viên: ")

            try:
                item = remove_staff(staff, code)
                print(f"Đã xóa: {format_staff(item)}")
            except ValueError as error:
                print(f"Lỗi: {error}")
            break

        else:
            print("Lựa chọn không hợp lệ.")

def show_best_and_worst(staff):
    best, worst = best_and_worst(staff)

    print(f"Cao nhất: {format_staff(best)}")
    print(f"Thấp nhất: {format_staff(worst)}")

def statistics_menu(staff):
    while True:
        print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
        choice = input("Chọn thống kê: ").strip()

        if choice == "1":
            threshold = input("Ngưỡng KPI (triệu): ")

            try:
                count = count_kpi(staff, threshold)
                print(
                    f"Đạt KPI {int(threshold.strip())} triệu: "
                    f"{count}/{len(staff)} nhân viên."
                )
            except ValueError as error:
                print(f"Lỗi: {error}")
            break

        elif choice == "2":
            average = average_sales(staff)
            average_text = f"{average:.1f}".replace(".", ",")
            print(f"Doanh số trung bình: {average_text} triệu")
            break

        else:
            print("Lựa chọn không hợp lệ.")

def main():
    staff = make_staff()

    while True:
        print("\n===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
        print("1. Xem bảng doanh số")
        print("2. Cập nhật nhân viên")
        print("3. Cao nhất và thấp nhất")
        print("4. Thống kê")
        print("5. Thoát")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice in ("1", "3", "4") and not staff:
            print("Chưa có nhân viên nào.")

        elif choice == "1":
            view_menu(staff)

        elif choice == "2":
            update_menu(staff)

        elif choice == "3":
            show_best_and_worst(staff)

        elif choice == "4":
            statistics_menu(staff)

        elif choice == "5":
            print("Đã chốt bảng doanh số. Tạm biệt!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, "
                "vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
