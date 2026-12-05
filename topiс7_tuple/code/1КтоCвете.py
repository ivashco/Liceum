line1 = input()
line2 = input()
res = ''
for i in range(len(line1)):
    if line1[i] > line2[i]:
        res += line1[i]
    else:
        res += line2[i]
print(res)

