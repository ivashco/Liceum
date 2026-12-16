from itertools import product


item1 = input().split()
item2 = input().split()
item3 = input().split()
for prod in product(item1, item2, item3):
    print(', '.join(prod))