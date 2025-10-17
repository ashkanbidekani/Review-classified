def find_max(lst):
    max = lst[0]
    for i in lst:

        if lst[i] > max:
            max = lst[i]
    return max

lst = list(map(int,input("Enter a list number:\t\n").split()))
print(find_max(lst))