n = 9

# for i in range (1,n+1):
#     for j in range (1,n+1):
#         print(i*j,end=" ")
#     print("")

i = 1
width = len(str(n * n))
while i < n + 1:
    j = 1
    while j < n+1:
        # print(i * j, end=" ")
        print(f"{i * j:>{width}}", end=" ")
        j += 1

    print(" ")
    i += 1


# پیدا کردن طول بزرگترین عدد برای فرمت‌بندی

# width = len(str(n * n))
# for i in range(1, n+1):
#     for j in range(1, n+1):
#         print(f"{i*j:>{width}}", end=" ")  # راست‌چین با عرض ثابت
#     print("")  # پایان هر سطر
