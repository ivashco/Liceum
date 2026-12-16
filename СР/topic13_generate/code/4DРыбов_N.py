from collections import defaultdict

n = int(input())
dict_toys = defaultdict(int)
for _ in range(n):
    place, toys = input().split(": ")
    for toy in toys:
        dict_toys[toy] += 1
res = sorted([(toy, k) for toy, k in dict_toys.items()], reverse=True)
for toy, k in res:
    print(toy, '->', k)
