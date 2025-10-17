def count_vowels(txt):
    list_of_vowels = ["a", "e", "i", "o", "u"]
    count = 0
    for i in txt.lower():
        for j in list_of_vowels:
            if i == j:
                count += 1
    return count

txt = input("Enter a word: \n\t")
print(count_vowels(txt))