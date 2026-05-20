for i in range(0, 3, 1):
    print("--- BẮT ĐẦU TẠO HỒ SƠ NHÂN VIÊN ---")
    staff_id = input("Nhập mã nhân viên: ").strip()
    if staff_id == "":
        print("[CẢNH BÁO] Dữ Liệu tên hoặc mã không hợp lệ! Huỷ bỏ tạo hồ sơ cho nhân viên này.")
    else:
        staff_name = input("Nhập tên nhân viên: ").strip()
        if staff_name == "" :
            print("[CẢNH BÁO] Dữ Liệu tên hoặc mã không hợp lệ! Huỷ bỏ tạo hồ sơ cho nhân viên này.")
        else :
            departments = input("Nhập tên phòng ban: ")
print("Đã thêm thành công nhân viên")


