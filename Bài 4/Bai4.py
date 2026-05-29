raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "


def normalize_phone(phone):
    phone = phone.replace("-", "").strip()

    if phone.isdigit():
        return "******" + phone[-4:]

    return "Invalid Format"


def get_employee_list():
    employees = []

    employee_data = raw_data.split("|")

    for item in employee_data:
        parts = item.split(";")

        employee_id = parts[0].strip().upper()
        full_name = parts[1].strip().title()
        phone = normalize_phone(parts[2])
        department = parts[3].strip().upper()

        employees.append({
            "id": employee_id,
            "name": full_name,
            "phone": phone,
            "department": department
        })

    return employees


while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ").strip()

    if choice == "1":
        print("\nDỮ LIỆU GỐC:")
        print(raw_data)

    elif choice == "2":
        employees = get_employee_list()

        print("\n{:<12} {:<20} {:<18} {:<10}".format(
            "ID",
            "HỌ TÊN",
            "SỐ ĐIỆN THOẠI",
            "PHÒNG BAN"
        ))

        print("-" * 65)

        for employee in employees:
            print("{:<12} {:<20} {:<18} {:<10}".format(
                employee["id"],
                employee["name"],
                employee["phone"],
                employee["department"]
            ))

    elif choice == "3":
        search_id = input("Nhập mã nhân viên cần tìm: ")

        search_id = search_id.strip().upper()

        employees = get_employee_list()

        found = False

        for employee in employees:
            if employee["id"] == search_id:
                print("\nTHÔNG TIN NHÂN VIÊN")
                print(f"ID: {employee['id']}")
                print(f"Họ tên: {employee['name']}")
                print(f"Số điện thoại: {employee['phone']}")
                print(f"Phòng ban: {employee['department']}")

                found = True
                break

        if not found:
            print("Không tìm thấy nhân viên")

    elif choice == "4":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")