line = input()
i = 0
comands = []
while line != '':
    name1, name2, b1, b2, b3 = line.split()
    res = (int(b1) + int(b2) + int(b3), -i, name1 + ' ' + name2)
    comands.append(res)
    i += 1
    line = input()
comands.sort(reverse=True)
for i in range(5):
    print(comands[i][2])
total = comands[4][0]
priz = 0
for i in range(5, len(comands)):
    if comands[i][0] == total:
        priz += 1
print(priz)