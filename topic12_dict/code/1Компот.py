line = input()
compote = {}
while line != '':
    ingr, val = line.split()
    compote[ingr] = compote.get(ingr, 0) + int(val)
    line = input()
print(compote)
