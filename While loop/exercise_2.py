# 2.Viết chương trình dùng vòng lặp while để đếm số lượng số chẵn/le trong mảng.
# Mảng được nhập cố định ở đầu chương trình.

a = [9,8,7,6,5,67, 658, 213, 13, 546,66]
n = len(a)
i = 0
so_chan = 0
so_le = 0
while i < n:
    if a[i] % 2 == 0:
        so_chan += 1
    else:
        so_le +=1
    i  = i+1
print("So luong so chan trong mang a la: ", so_chan)
print("So luong so le trong mang a la: ", so_le)
