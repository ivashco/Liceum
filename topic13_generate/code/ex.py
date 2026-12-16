from itertools import product, islice


n, start, stop = [int(x) for x in input().split()]
for number in islice(product('012345', repeat=n), start - 1, stop - 1):
    print(*number, sep='')