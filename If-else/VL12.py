# VL12 - Liệt kê các ước số
# Viết chương trình liệt kê các ước nguyên dương của số nguyên n nhập từ bàn phím theo thứ tự giảm dần.
# Link: https://luyencode.net/problem/vl12

n = abs(int(input()))
S = []

if n == 0:
    print("INF")

for i in range(1, n+1):
    if n % i == 0:
        S.append(i)
S.sort(reverse=True)
print(*S)