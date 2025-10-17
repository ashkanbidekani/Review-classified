
lst = [1, 2, 3]
# pivot = lst[0]
# i = 1
# while i < len(lst):
#     if lst[i] > pivot:
#         pivot = lst[i]
#     i += 1
# print(pivot)
# target = 0
# i = 0
# while i < len(lst):
#     j = i + 1
#     while j < len(lst):
#         if lst[i] > lst[j]:
#             target = lst[i]
#         j +=1
#     i +=1
# print(target)

for i in lst:
    if i > pivot:
        pivot = i

print(pivot)



