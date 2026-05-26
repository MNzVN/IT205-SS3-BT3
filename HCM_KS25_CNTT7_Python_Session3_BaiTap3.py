employee_number = 3
for i in range(employee_number):
    print(f'Nhập thông tin nhân viên {i+1}')
    employee_id = input("Mã nhân viên ")
    employee_fullname = input("Họ và tên nhân viên ")
    employee_department = input("Nhập phòng ban công tác ")
    if(employee_id.strip() == "" or employee_fullname.strip() == ""):
        print("\n[ERROR] Mã nhân viên hoặc Họ tên không hợp lệ!")
        print("Không thể tạo Hồ sơ Nhân sự.\n")
    else:
        print("\n========== HỒ SƠ NHÂN SỰ ĐIỆN TỬ ==========")
        print(f"Mã nhân viên : {employee_id}")
        print(f"Họ và tên    : {employee_fullname}")
        print(f"Phòng ban    : {employee_department}\n")
print("Đã hoàn tất onboarding cho 3 nhân sự.")