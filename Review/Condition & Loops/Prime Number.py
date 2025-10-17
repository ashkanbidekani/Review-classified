num = 1
pn = num//2
if num < 2:
    print(num, "is not a prime number")
    exit()
while pn > 1:

    if num % pn == 0:
        print("it is not a prime number")
        break
    pn -= 1
else:
    print(num)
