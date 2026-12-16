from itertools import product


line = input()
for word in product(line, repeat=len(line)):
    print(''.join(word))
