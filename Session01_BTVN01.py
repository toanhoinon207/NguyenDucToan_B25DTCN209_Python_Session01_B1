# Chương trình không crash vì: các biến name_patient, age, symptom đều đã được khai báo hợp lệ,
# Dữ liệu bị in sai vì: dùng nhầm biến khi print().

# Sửa code
print(' --- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN --- ')

name_patient = input('Nhập tên bệnh nhân: ')
age = int(input('Mời bạn nhập tuổi: '))
symptom = input('Mời bạn nhập triệu chứng bệnh: ')

print(' --- PHIẾU KHÁM BỆNH --- ')
print('Tên bệnh nhân:', name_patient)
print('Tuổi:', age)
print('Triệu chứng:', symptom)