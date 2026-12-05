
n1 = int(input())
n2 = int(input())
cols = int(input())

if n1 % 2 != 0:
    n1 += 1
if n2 % 2 != 0:
    n2 -= 1

n1 //= 2
n2 //= 2

i = n1
w = len(str(n2 * 2))

while i <= n2:
    if i + cols <= n2:
        print(*range(i * 2, (i + cols) * 2, 2), sep='  ')
    else:
        print(*range(i * 2, n2 * 2 + 1, 2), sep='  ')
        break
    i += cols
    if i + cols <= n2:
        print(*range((i + cols) * 2 - 2, i * 2 - 1, -2), sep='  ')
    else:
        zer = i + cols - n2 - 1
        print(' ' * (zer * (w + 2)), end='')
        print(*range(n2 * 2, i * 2 - 1, -2), sep='  ')
    i += cols
