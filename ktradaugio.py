staff_list = []
next_id = 101

while True:
    print("\nHỆ THỐNG QUẢN LÝ NHÂN SỰ")
    print("1. Thêm nhân viên mới")
    print("2. Hiển thị danh sách nhân viên")
    print("3. Tìm kiếm nhân viên theo ID")
    print("4. Xóa nhân viên")
    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        while True:
            name = input("Nhập tên nhân viên: ").strip()
            if name != "":
                break
            print("Tên nhân viên không được để trống!")
        while True:
            salary_input = input("Nhập mức lương: ").strip()
            if salary_input == "":
                print("Mức lương không được để trống!")
                continue
            try:
                salary = float(salary_input)
                if salary > 0:
                    break
                else:
                    print("Mức lương phải là số dương!")
            except:
                print("Vui lòng nhập số hợp lệ!")
        employee = {
            "id": next_id,
            "name": name,
            "salary": salary
        }
        staff_list.append(employee)
        print("Thêm nhân viên thành công! ID:", next_id)
        next_id += 1
        
    elif choice == "2":
        if len(staff_list) == 0:
            print("Chưa có dữ liệu nhân sự!")
        else:
            print("\n{:<10}{:<25}{:<15}".format("ID", "Tên", "Lương"))
            for employee in staff_list:
                print("{:<10}{:<25}{:<15}".format(
                    employee["id"],
                    employee["name"],
                    employee["salary"]
                ))
    elif choice == "3":
        try:
            search_id = int(input("Nhập ID cần tìm: "))
            found = False
            for employee in staff_list:
                if employee["id"] == search_id:
                    print(employee)
                    found = True
                    break
            if found == False:
                print("Không tìm thấy nhân viên có ID", search_id)
        except:
            print("ID không hợp lệ!")
            
