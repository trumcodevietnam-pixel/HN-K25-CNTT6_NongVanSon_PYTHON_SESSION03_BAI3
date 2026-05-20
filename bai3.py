# PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP
# Dữ liệu đầu vào (Input): Nhập qua bàn phím ở mỗi lượt lặp (lặp lại 3 lần):
# employee_id: Mã nhân viên (Kiểu chuỗi - str).
#   full_name: Họ và tên nhân viên (Kiểu chuỗi - str).
# department: Phòng ban công tác (Kiểu chuỗi - str).
# Dữ liệu đầu ra (Output): Trường hợp hợp lệ: In ra Phiếu Hồ sơ Điện tử định dạng rõ ràng, đẹp mắt.
# Trường hợp không hợp lệ: In ra chuỗi thông báo cảnh báo hủy bỏ tạo hồ sơ.
# Đề xuất giải pháp xử lý 
# Phương thức .strip() sẽ loại bỏ toàn bộ các ký tự khoảng trắng dư thừa ở đầu và cuối chuỗi.
# Nếu người dùng nhập toàn khoảng trắng (ví dụ: "   "), sau khi .strip() chuỗi sẽ trở thành chuỗi rỗng "".
# Điều kiện kiểm tra hợp lệ: if not employee_id.strip() or not full_name.strip(): -> Nếu một trong hai trường bị rỗng sau khi xóa
# khoảng trắng thì kích hoạt cảnh báo lỗi và dùng lệnh continue để lập tức bỏ qua việc in phiếu, chuyển sang nhân sự kế tiếp.
print(" KIOSK NHẬP LIỆU NHÂN SỰ SỐ - TECHCORP ")
for order in range(1, 4):
    print(f"ĐANG TIẾP NHẬN NHÂN SỰ THỨ {order}/3")
    employee_id = input("Nhập mã nhân viên: ")
    full_name = input("Nhập họ và tên: ")
    department = input("Nhập phòng ban công tác: ")
    if not employee_id.strip() or not full_name.strip():
        print("\nCẢNH BÁO Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.")
        continue  
    clean_id = employee_id.strip()
    clean_name = full_name.strip()
    clean_dept = department.strip() if department.strip() else "Chưa phân phối"
    print("PHIẾU HỒ SƠ NHÂN VIÊN ĐIỆN TỬ ")
    print(f" Mã số nhân viên: {clean_id}")
    print(f" Họ và tên: {clean_name}")
    print(f" Phòng ban: {clean_dept}")
    print(f" Trạng thái: Onboarding Thành Công ")
print(" ĐÃ HOÀN TẤT TIẾP NHẬN HỒ SƠ CHO 3 NHÂN SỰ")
