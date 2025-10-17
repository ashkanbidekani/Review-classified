# def power(base,exp):
#     total = 1
#     while exp != 0:
#         total = total * base
#         exp -= 1
#     return total
# base = int(input("Enter the base number: \n\t"))
# exp = int(input("Enter the exp number: \n\t"))
# print(power(base,exp))

# def power(base, exp):
#     total = 1
#     if exp < 0:
#         exp = -exp
#         while exp != 0:
#             total *= base
#             exp -= 1
#         return 1 / total
#     else:
#         while exp != 0:
#             total *= base
#             exp -= 1
#         return total
#
# base = int(input("Enter the base number: \n\t"))
# exp = int(input("Enter the exp number: \n\t"))
# print(power(base,exp))