from collections import Counter


n = int(input())
list_toys = []
for _ in range(n):
    place, toys = input().split(': ')
    list_toys.extend(toys.split(', '))
counter = Counter(list_toys)
alpha_sort = sorted(counter, reverse=True)
res = sorted(alpha_sort, key=counter.get, reverse=True)
print(*[f'{toy} -> {counter[toy]}' for toy in res], sep='\n')
