list_employee = []
next_id = 101  

while True:
    print("===================================")
    print(" QUẢN LÝ NHÂN SỰ - STAFF MANAGER ")
    print("===================================")
    print("1. Thêm nhân viên mới")
    print("2. Danh sách nhân viên")
    print("3. Tìm kiếm nhân viên (theo mã)")
    print("4. Xoá nhân viên khỏi hệ thống")
    print("5. Thoát chương trình")
    print("===================================")
    choice = int(input("Mời bạn nhập lựa chọn: "))

    match choice:
        case 1:
            name_employee = input("Nhập tên nhân viên: ").strip()
            if name_employee == "":
                print("Tên nhân viên không được để trống!")
                continue

            salary_employee = input("Nhập lương nhân viên: ")
            if not salary_employee.isdigit() or int(salary_employee) < 0:
                print("Mức lương không hợp lệ - Vui lòng nhập lại")
                continue

            list_employee.append({
                "id": next_id,
                "name": name_employee,
                "salary": int(salary_employee)
            })
            next_id += 1
            print("Thêm nhân viên thành công!")

        case 2:
            if not list_employee:
                print("Chưa có dữ liệu nhân sự!")
            else:
                print("ID   | TÊN NHÂN VIÊN   | MỨC LƯƠNG")
                for emp in list_employee:
                    print(f"{emp['id']} | {emp['name']} | {emp['salary']}")

        case 3:
            search_id = input("Nhập ID nhân viên cần tìm kiếm: ")
            if not search_id.isdigit():
                print("ID không hợp lệ!")
                continue
            search_id = int(search_id)
            found = False
            for emp in list_employee:
                if emp["id"] == search_id:
                    print(f"ID: {emp['id']} | Tên: {emp['name']} | Lương: {emp['salary']}")
                    found = True
                    break
            if not found:
                print("Không tìm thấy nhân viên!")

        case 4:
            delete_id = input("Nhập ID nhân viên cần xoá: ")
            if not delete_id.isdigit():
                print("ID không hợp lệ!")
                continue
            delete_id = int(delete_id)
            for emp in list_employee:
                if emp["id"] == delete_id:
                    list_employee.remove(emp)
                    print("Xoá nhân viên thành công!")
                    break
            else:
                print("Không tìm thấy nhân viên!")

        case 5:
            print("Thoát chương trình!")
            break

        case _:
            print("Lựa chọn không hợp lệ! Vui lòng nhập lại.")
