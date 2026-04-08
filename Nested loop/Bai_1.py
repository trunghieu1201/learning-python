# 1. Viết chương trình tính tổng các phần tử trong mảng 2 chiều. Mảng được nhập
# cố định ở đầu chương trình.

a = [[1,2,3], [4,5,6]]
row = len(a)
col = len(a[0])
S = 0
for i in range(row):
    for j in range(col):
        S = S + a[i][j]
print("Tong cac phan tu trong mang 2 chieu la: ", S)