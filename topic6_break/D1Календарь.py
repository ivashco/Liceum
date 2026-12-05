n = int(input())
for i in range(1, n + 1):
    if i % 7 == 0:
        print(i, end="\n")
    elif i == n:
        print(i, end="\n")
        break
    else:
        print(i, end="\t")
