#Главная ветка
#6.1
s1 = "Hello, World"
print(s1[0])
print(s1[-1])
print(s1[s1.index("W"):])

#6.2
s2 = input()
if len(s2) % 2 == 0:
    print(s2.upper())
else:
    print(s2.lower())

#6.3
s3 = input()
alphabet = "aeiou"
count1 = 0
count2 = 0
for i in range(len(s3)):
    if s3[i] in alphabet.upper():
        count1 += 1
    elif s3[i] in alphabet:
        count2 += 1
print(f"Количество заглавных: {count1}, Количество строчных: {count2}")


#6.4
spisok = ""
s4 = input()
for i in range(len(s4)):
    if i == 0 or s4[i] != s4[i-1]:
        spisok += s4[i]
print(spisok)


#6.5
word1 = input().lower()
word2 = input().lower()
count_l = 0
letters = ""
if len(word1) == len(word2):
    for i in range(len(word1)):
       for j in range(len(word2)):
           if word1[i] == word2[j] and str(j) not in letters:
                letters += str(j)
                count_l += 1
                break
if count_l == len(word1):
    print(True)
else:
    print(False)