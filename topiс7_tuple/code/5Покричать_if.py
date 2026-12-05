line = input()
k = 0
while line.lower() != 'помогло':
    if k == 0:
        print(line.upper())
    elif k == 1:
        print(line.lower())
    elif k == 2:
        print(line.capitalize())
    elif k == 3:
        print(line.title())
    else:
        print(line.swapcase())
    k = (k + 1) % 5
    line = input()