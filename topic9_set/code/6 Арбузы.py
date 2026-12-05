n = int(input())
seeds = set()
for i in range(n):
    if i == 0:
        seeds = set(input())
    else:
        # seeds = seeds.intersection(input())
        seeds = set(input()) & seeds
print(*seeds, sep=' ')    