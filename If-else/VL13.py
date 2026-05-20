# VL13 - Kiểm tra số hoàn hảo
# Số hoàn hảo (số hoàn thiện) là một số nguyên dương mà tổng các ước nguyên dương của nó (không bao gồm ước lớn nhất)
# bằng chính nó.
# Ví dụ: 6 = 1+2+3 là một số hoàn hảo.
# Nhiệm vụ của bạn là viết chương trình kiểm tra 1 số nguyên nhập từ bàn phím có phải số hoàn hảo hay không!
# Link: https://luyencode.net/problem/vl13

# Phân tích trước khi làm:
# Tất cả các bài toán liên quan đến ước số, số nguyên tố, phân tích thừa số... đều là những "bãi mìn" về Time Complexity
# (Độ phức tạp thời gian).
# Trên các nền tảng như HackerRank, LeetCode, luôn có một mục gọi là Constraints (Giới hạn dữ liệu). Đây chính là "bảo bối"
# để bạn quyết định có nên dùng cách 2 hay không. Máy tính thường chạy được khoảng 10^8 phép tính trong 1 giây.
# Nếu N <= 10^4: Cả hai cách đều chạy vèo vèo. Bạn viết cách 1 cho nhanh cũng được nếu đang vội.
# Nếu 10^5 <= N <= 10^14: Cách 1 chính thức "đột tử" (TLE). Cách 2 là bắt buộc và là vị cứu tinh của bạn.
# Nếu N > 10^14: Lúc này ngay cả cách 2 sqrt(n) cũng bắt đầu đuối (căn của $10^{14}$ là $10^7$ phép tính, mấp mé giới hạn 1 giây).
# Bạn sẽ phải dùng các thuật toán nâng cao hơn như Phân tích thừa số nguyên tố bằng thuật toán Pollard's rho.

# => Tóm lại quy tắc nằm lòng:
# Duyệt đến n (O(n)): Chỉ dùng khi làm bài tập cơ bản ở trường hoặc khi đề bài đảm bảo N rất nhỏ.
# Duyệt đến căn bậc hai của n: sqrt{n} O(sqrt{n}): Là chuẩn mực quốc dân cho mọi bài toán kiểm tra số nguyên tố/ước số đơn lẻ.

n = int(input())

if n < 2:
    print("NO")
else:
    n = abs(n)
    i = 2
    S = 1
    while i*i <= n:
        if n % i == 0:
            S+= i
            if i != n//i:
                S += n//i
        i += 1

    if S == n:
        print("YES")
    else:
        print("NO")







































# n = int(input())
# if n <= 2:
#     print("NO")
# else:
#     # n = abs(n)
#     i = 2
#     S = 1
#     while i * i <= n:
#         if n % i == 0:
#             S = S + i
#             if i != n // i:
#                 S = S + n // i
#         i = i + 1
#     if S == n:
#         print("YES")
#     else:
#         print("NO")
