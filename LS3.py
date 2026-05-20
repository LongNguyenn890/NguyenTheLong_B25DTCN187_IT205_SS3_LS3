# Dữ liệu đầu vào: employee_id(str), name(str), department(str)
# Dữ liệu đầu ra: phiếu hồ sơ điện tử của 3 nhân viên

for employee_number in range(1,4):
    print(f'--- Nhâp thông tin nhân viên sô {employee_number} ---')
    employee_id = input('Nhập Mã nhân viên: ')
    name = input('Nhập Họ và tên: ')
    department = input('Nhập Phòng ban: ')

    if employee_id.strip() == '' or name.strip() == '':
        print('[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.')
    else:
        print('--- Phiếu Hồ sơ điện tử ---')
        print(f'Mã nhân viên {employee_id}')
        print(f'Họ và tên: {name}')
        print(f'Phòng Ban: {department}')
        print('---------------------------')