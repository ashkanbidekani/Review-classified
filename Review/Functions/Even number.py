# def is_even(n):
#     if n ==0:
#         return f"the {n} is not even and also odd"
#     elif n % 2 == 0:
#         return f"the {n} is even"
#     else:
#         return f"the {n} is not even"
#
# n = int(input("Enter a number to check: \n\t"))
# print(is_even(n))
def is_even(n):
    return n % 2 == 0

n = int(input("Enter a number to check: \n\t"))
if is_even(n):
    print(f"{n} is even")
elif n == 0:
    print("0 is neither even nor odd")
else:
    print(f"{n} is odd")
