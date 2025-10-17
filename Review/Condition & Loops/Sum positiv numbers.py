lst = [1,2,3,4,5]
sum = 0
# for i in lst:
#     if i > 0:
#         sum += i
#     else:
#         continue
# print(sum)
lst = [1,2,3,4,-5]
sum = 0
i = 0

while i < len(lst):
    if lst[i] > 0:
        sum += lst[i]
    i +=1
print(sum)


