# Bài 1: Máy tính chỉ số khối cơ thể (BMI)Kiến thức vận dụng: input(), float(), round(), if-elif-else.
# Yêu cầu:Nhập vào tên, chiều cao (mét) và cân nặng (kg).
# Tính chỉ số BMI = Cân nặng/(Chiều cao)^2.Làm tròn BMI đến 2 chữ số thập phân.
# Dùng if-elif-else để xếp loại:
# BMI < 18.5: Gầy
# 18.5 <= BMI < 25: Bình thường
# 25 <= BMI < 30: Thừa cân
# BMI >= 30: Béo phì
# In kết quả bằng F-string kèm tên người dùng.
# Gợi ý: Để tính lũy thừa 2, bạn có thể dùng chieu_cao ** 2 hoặc chieu_cao * chieu_cao.


while True:
    name = input("Tên: ")
    if name.strip() != "" and name.replace(" ", "").isalpha():
        break
    else:
        print("Tên không hợp lệ. Vui lòng nhập lại bằng chữ cái!")
while True:
    try:
        height = float(input("Chiều cao: "))
        weight = float(input("Cân nặng: "))

        if height <= 0 or weight <= 0:
            print("Lỗi: Chiều cao và cân nặng phải lớn hơn 0!")
        elif height < 0.5 or height > 2.8:
            print("Chiều cao không thực tế (phải từ 0.5m đến 2.8m)")
        elif weight < 2 or weight > 600:
            print("Lỗi: Cân nặng không thực tế (phải từ 2kg đến 600kg)")
        else:
            break
    except ValueError:
        print("Lỗi: Vui lòng chỉ nhập con số, không nhập chữ cái hay kí tự đặc biệt!")

# Tính toán và làm tròn
BMI = weight/(height ** 2)

# Hiển thị kết quả dùng F-string định dạng 2 chữ số thập phân
if BMI < 18.5:
    print(f"Chỉ số BMI của {name} là: ", round(BMI, 2), ". Mức độ: Gầy")
elif 18.5 <= BMI < 25:
    print(f"Chỉ số BMI của {name} là: ", round(BMI, 2), ". Mức độ: Bình thường")
elif 25 <= BMI < 30:
    print(f"Chỉ số BMI của {name} là: ", round(BMI, 2), ". Mức độ: Thừa cân")
elif BMI >= 30:
    print(f"Chỉ số BMI của {name} là: ", round(BMI, 2), ". Mức độ: Béo phì")
