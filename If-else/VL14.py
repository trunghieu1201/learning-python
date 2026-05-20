# VL14 - Tìm ước chung lớn nhất của 2 số
# Cho 2 số nguyên và, viết chương trình tìm ước chung lớn nhất của a và b
# Link: https://luyencode.net/problem/vl14

# Ý tưởng của Thuật toán Euclid:
# Euclid đã phát hiện ra một tính chất toán học cực kỳ vi diệu: Ước chung lớn nhất của hai số không thay đổi nếu bạn lấy
# số lớn chia lấy dư cho số nhỏ.Thay vì phải đi tìm tất cả các ước, chúng ta chỉ cần liên tục lấy số lớn chia lấy dư cho
# số nhỏ cho đến khi số dư bằng 0. Số chia cuối cùng chính là UCLN.

# Ví dụ trực quan: Tìm UCLN của 48 và 18
# Nếu làm theo cách thông thường, bạn phải liệt kê ước của 48, ước của 18 rồi tìm số lớn nhất chung.
# Còn Euclid sẽ làm như sau:
# Lấy 48 mod(18) = 12 => Bài toán biến thành tìm UCLN(18, 12)
# Lấy 18 mod(12) = 6 => Bài toán biến thành tìm UCLN (12, 6)
# Lấy 12 mod 6 = 0 => Số dư đã bằng 0!
# Kết luận: Số chia cuối cùng là 6 chính là UCLN. Chỉ mất đúng 3 bước tính toán thay vì phải duyệt qua hàng chục số!

# [ Bắt đầu ]
#             │
#             ▼
#       [ Nhập vào a, b ]
#             │
#     ┌───────▼───────┐
#     │   Kiểm tra    │
#  ┌──┤    b == 0?    │
#  │  └───────┬───────┘
#  │          │
#  │ (Sai)    │ (Đúng)
#  │          ▼
#  │   [ Gán r = a % b ]   [ UCLN chính là a ]
#  │          │                    │
#  │          ▼                    ▼
#  │     [ Gán a = b ]        [ Kết thúc ]
#  │          │
#  │          ▼
#  │     [ Gán b = r ]
#  │          │
#  └──────────┘

# cách 1:
a,b = map(int, input().split(" "))
a = abs(a)
b = abs(b)
if b == 0:
    print(a)
else:
    r = a%b
    while r != 0:
        a = b
        b = r
        r = a%b
    print(b)

# Cách 2:
# a,b = map(int, input().split(" "))
#
# while b != 0:
#     a,b = b, a%b
# print(a)