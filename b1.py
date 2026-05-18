# ====================================================================
# (1) PHÂN TÍCH LỖI:
# - Chương trình không lỗi cú pháp nên không bị crash.
# - Lỗi logic do truyền sai tên biến ở các dòng print() cuối bài:
#   + In tên lại truyền biến 'symptom' (triệu chứng)
#   + In tuổi lại truyền biến 'name_patient' (tên)
#   + In triệu chứng lại truyền biến 'age' (tuổi)
# ====================================================================

# (2) SỬA LỖI VÀ CHẠY CHƯƠNG TRÌNH:

# Nhập dữ liệu
print(' --- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN --- ')
name_patient = input('Nhập tên bệnh nhân: ')
age = int(input('Mời bạn nhập tuổi: '))
symptom = input('Mời bạn nhập triệu chứng bệnh: ')

# In kết quả (Đã sửa lại đúng biến)
print(' --- PHIẾU KHÁM BỆNH --- ')
print('Tên bệnh nhân:', name_patient)  # Sửa từ symptom thành name_patient
print('Tuổi:', age)                  # Sửa từ name_patient thành age
print('Triệu chứng:', symptom)        # Sửa từ age thành symptom
