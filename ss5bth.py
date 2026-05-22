# Nhập số lượng nhân viên
staff_number = int(input('Nhập số lượng nhân viên: '))

for i in range(staff_number):

    # Nhập thông tin nhân viên
    staff_name = input('Nhập tên nhân viên: ')
    work_days = int(input('Nhập số ngày làm: '))

    # 4.3 Kiểm tra dữ liệu hợp lệ
    if work_days < 0 or work_days > 22:
        print('Dữ liệu không hợp lệ')
        continue

    # 4.4 Nhân viên nghỉ toàn bộ tháng
    if work_days == 0:
        print(f'{staff_name}: Nghỉ toàn bộ tháng')
        continue

    # 4.5 Hiển thị số ngày làm bằng dấu *
    print(f'{staff_name}: ', end='')

    for j in range(work_days):   # nested loop bắt buộc
        print('*', end='')

    print()  # xuống dòng

    # 4.6 Thống kê mức độ làm việc
    if work_days >= 18:
        print('→ Làm việc chăm chỉ')
    elif work_days < 10:
        print('→ Làm việc ít')
    else:
        print('→ Làm việc bình thường')

    print()  # dòng trống giữa các nhân viên