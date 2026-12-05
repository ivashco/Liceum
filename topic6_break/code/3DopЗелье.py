ALPHABET = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
VOWELS = set("aeiouAEIOU")

s = input()
letters = ''
for c in s:
    if c in ALPHABET:
        letters += c
potion0 = ''
first = True
for c in letters:
    if first:   
        potion0 += c
        previous = c
        first = False
    else:
        if c > previous:
            potion0 += c
        previous = c
potion1 = ''
for c in potion0:
    if c in VOWELS:
        potion1 += c
    potion1 += c
potion2 = '' 
first = True
for c in potion1:
    if first:
        potion2 += c
        previous = c
        first = False
    else:
        if previous in VOWELS and c not in VOWELS:
            potion2 += c
        potion2 += c
        previous = c
if len(potion2) == 33:
    print(potion2)
else:
    count = 0
    res = ''
    for c in potion2:
        res += c
        count += 1
        if count == 7:
            print(res)
            count = 0
            res = ''
    if len(res) != 0:
        print(res)

