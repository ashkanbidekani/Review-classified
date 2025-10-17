txt = input("Enter your txt! \n \t")
# lst = ["a", "e", "i", "u", "o","A","E","I","U","O"]
vowels = "aeiou"
count = 0
# for i in txt:
#     if i in lst:
#         count += 1
# print(count)

for i in txt.lower():
    if i in vowels:
        count +=1
print(count)
print("He")
print( 10 + "d")