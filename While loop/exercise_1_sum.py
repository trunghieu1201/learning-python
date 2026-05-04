# 1. Viết chương trình dùng vòng lặp while để tính tổng các phần tử trong mảng.
# Mảng được nhập cố định ở đầu chương trình.

a = [9,8,7,6,5,67, 658, 213, 13, 546,65]
s = 0
i = 0
while i < len(a):
    s = s + a[i]
    i = i + 1
print ("Tong cac phan tu trong mang a = ", s)