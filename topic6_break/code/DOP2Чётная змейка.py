n1 = int(input())
n2 = int(input())
cols = int(input())
if n1 % 2 != 0:
    n1 += 1
if n2 % 2 != 0:
    n2 -= 1
i = n1
while i <= n2:
    if i + 4 * cols <= n2:
        print(*range(i, i + cols * 2, 2), sep=("\t"))
        print(*range(i + 4 * cols - 2, i + cols * 2 - 1, -2), sep=("\t"))
        i = i + 4 * cols
    elif i + cols * 2 > n2:
        print(*range(i, n2 + 1, 2), sep=("\t"))
        break
    else:
        print(*range(i, i + cols * 2, 2), sep=("\t"))
        col = (n2 - i - cols * 2 + 1) / 2
        print('\t' * int(cols - col), end='')
        print(*range(n2, i + cols * 2 - 1, -2), sep=("\t"))
        break
