from itertools import permutations


names = input().split()
for order in permutations(names):
    print(', '.join(order))