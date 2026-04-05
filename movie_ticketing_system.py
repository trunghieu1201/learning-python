# Bài 2: Hệ thống bán vé xem phim (Nested If)
# Kiến thức vận dụng: Lệnh if lồng nhau, toán tử so sánh.
#
# Yêu cầu:
#
# Nhập tuổi của khách hàng.
#
# Nếu tuổi từ 13 trở lên:
#
# Hỏi tiếp khách hàng có thẻ học sinh/sinh viên không (nhập 1 là Có, 0 là Không).
#
# Nếu có thẻ: Giá vé là 50.000 VNĐ.
#
# Nếu không có thẻ: Giá vé là 80.000 VNĐ.
#
# Nếu tuổi dưới 13: Giá vé là 30.000 VNĐ.
#
# In ra số tiền khách phải trả.


# while True:
#     try:
#         age = int(input("Tuổi khách hàng: "))
#         student_card = ""
#         if age >= 13:
#             print("Có thẻ học sinh/sinh viên không? Nhập 1 là Có, 0 là Không:", end = " ")
#             student_card = int(input())
#             if student_card == 1:
#                 print("Giá vé là 50.000 VNĐ")
#             elif student_card == 0:
#                 print("Giá vé là 80.000 VNĐ")
#
#         else:
#             print("Giá vé là 30.000 VNĐ")
#     except:
#         print("Giá trị tuổi không hợp lệ. Vui lòng nhập số nguyên!")


while True:
    try:
        age = int(input("Nhập tuổi khách hàng: "))
        if age < 0 or age > 120:
            print("Lỗi: Tuổi không hợp lệ (0-120).")
        else:
            break
    except ValueError:
        print("Lỗi: Vui lòng nhập một số nguyên!")

gia_ve = 0

# Bắt đầu xử lý logic rẽ nhánh
if age < 2:
    print("Thông báo: Trẻ em dưới 2 tuổi không nên vào phòng chiếu (ồn ào/ảnh hưởng thính giác).")
    # Bạn có thể dùng 'exit()' để dừng chương trình ở đây nếu muốn
elif age < 13:
    gia_ve = 30000
    print(f"Khách hàng {age} tuổi: Vé Trẻ em.")

elif 13 <= age <= 25:
    check_the = input("Có thẻ HS/SV không? (1: Có, 0: Không): ")
    if check_the == "1":
        gia_ve = 50000
        print("Loại vé: HS/SV (Giảm giá).")
    else:
        gia_ve = 80000
        print("Loại vé: Người trẻ.")

elif age <= 60:
    gia_ve = 80000
    print("Loại vé: Người lớn.")

else:
    gia_ve = 40000
    print("Loại vé: Người cao tuổi (Giảm 50%).")

# Xuất kết quả cuối cùng
if gia_ve > 0:
    print("-" * 30)
    print(f"TỔNG TIỀN: {gia_ve:,} VNĐ")