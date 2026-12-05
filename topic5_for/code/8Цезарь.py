word = input()
i = 1
for char in word:
    if i < len(word):
        print(*(char * i), sep="-", end=";\n")
    else:
        print(*(char * i), sep="-", end=".\n")
    i += 1
