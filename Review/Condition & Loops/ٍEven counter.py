num = (input("Enter your numbers: \n \t")).split()
lst = []

for i in num:
    lst.append(int(i))

for i in lst:
    if i % 2 == 0:
        print(i)
        break
else:
    print("None")




# [1,3,5,7]
# [1,2,3,Functions]