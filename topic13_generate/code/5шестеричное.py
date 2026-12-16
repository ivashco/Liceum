from itertools import product, islice
    

depth, start, stop = [int(d) for d in input().split()]
for task in islice(product("012345", repeat=depth), start - 1, stop - 1):
    print(''.join(task))
