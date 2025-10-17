def factor(n):
    fact = 1
    for i in range(n, 1, -1):
        fact *= i
    return fact
n = int(input("Enter a number: \n\t"))
print(factor(n))
