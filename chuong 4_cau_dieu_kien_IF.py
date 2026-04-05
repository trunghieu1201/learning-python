# while True:
#     try:
#         diem = float(input("Nhap diem cua ban: "))
#         if diem <= 5:
#             print("Muc diem cua ban: Trung binh")
#             break
#         elif diem < 8:
#             print("Muc diem cua ban: Kha")
#             break
#         else:
#             print("Muc diem cua ban: Gioi")
#             break
#     except:
#         print("Du lieu khong hop le. Vui long nhap so diem trong khoang tu 0 den 10!")


# Bai tap: viet chuong trinh kiem tra 1 so nhap tu ban phim la so chan hay le

while True:
    try:
         n = int(input("Input n = "))
         if n%2 == 0:
             print(f"{n} la so chan")
         elif n%2 != 0:
             print(f"{n} la so le")
         break
    except:
        print('Gia tri khong hop le! Vui long nhap lai!')