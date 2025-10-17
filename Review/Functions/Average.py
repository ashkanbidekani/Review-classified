
def average(grades):
    sum = 0
    num = 0
    for i in grades:
        num += 1
    for i in grades:
        sum += i
    return sum/num
grades = list(map(int,input("enter grades:\n\t").split()))
print(average(grades))