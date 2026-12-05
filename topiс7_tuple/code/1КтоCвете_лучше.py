line1 = input()
line2 = input()

for i in range(len(line1)):
    if line1[i] > line2[i]:
        print(line1[i], end='')
    else:
        print(line2[i], end='')
            

