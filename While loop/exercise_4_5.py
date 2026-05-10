# 4-5. Viết chương trình dùng vòng lặp while để tìm số lớn nhất/bé nhất trong mảng. Mảng
# được nhập cố định ở đầu chương trình.

a = [9,8,7,6,5,67, 658, 213, 13, 546,66]
N = len(a)
i = 0
min_number = a[0]
max_number = a[0]
while i < N:
    if min_number - a[i] > 0:
        min_number = a[i]
    if max_number - a[i] < 0:
        max_number = a[i]
    i += 1
print("min = ", min_number)
print("max = ", max_number)