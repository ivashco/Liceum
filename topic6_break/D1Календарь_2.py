days = int(input())
for i in range(1, days + 1, 7):
    if i + 6 <= days:
        print(*range(i, i + 7), sep="\t")
    else:
        print(*range(i, days + 1), sep="\t")
