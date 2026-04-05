# CHƯƠNG 2: Hiển thị kết quả trên Python

# name = "Lap trinh vien Python"
# age = 20
#
# print(name)
# print(age)
# print ("xin chao, toi la lap trinh vien Python. Toi", 20, "tuoi")
# print(12.5)
# print("toi la lap trinh vien, toi", age, "tuoi")

# Nhập dữ liệu
# so_thu_nhat = input("Nhập số thứ nhất: ")
# so_thu_hai = input("Nhập số thứ hai: ")
#
# # Ép kiểu từ Chuỗi sang Số thực để tính toán
# tong = float(so_thu_nhat) + float(so_thu_hai)
#
# # Xuất kết quả
# print("Tổng của hai số là:", tong)

print("xin chao", end=" " )
print("Toi la Python")

# Dùng end="" để chỉ định kí tự kết thúc, còn nếu muốn in nhiều thông tin trên cùng 1 dòng mà không bị tự động xuôngs
# dòng thì dùng dấu khoảng trắng trong end=" "

diem_so = 8.10

# Hiển thị mặc định
print("Điểm gốc:", diem_so)

# Hiển thị làm tròn 2 chữ số thập phân
# print("Điểm làm tròn:", round(diem_so, 2)) => Hàm round thực sự tính toán và trả về 1 số thực
# print("Diem lam tron la %.2f" %diem_so) => %.2f chỉ là định dạng chuỗi, nó biến 1 số thành dạng chuỗi rồi in ra
# => sự khác biệt ở chỗ: nếu số thập phân là số 0, ví dụ 8.10 thì hàm round sẽ in ra 8.1 còn %.2f sẽ in ra cả 8.10
