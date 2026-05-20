# Duyệt mảng có cùng số lượng cột

a = [[1,2,3], [4,5,6]]
ROW = len(a)
COL = len(a[0])

for i in range (0, ROW):
    for j in range (0, COL):
        print("Hang ", i+1, "Cot ", j+1,": ", a[i][j])


# iterate over the 2D array with different column
a = [[1,2,3], [4,5,6], [7,8]]

ROW = len(a)

for i in range (0, ROW):
    COL = len(a[i])
    for j in range (0, COL):
        print("Hang ", i+1, "Cot ", j+1, ": ", a[i][j])