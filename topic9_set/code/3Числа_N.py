n = int(input())
digits = set()
for n in range(n):
    # digits = digits.union(input())
    digits.update(input())
print(*digits, sep=', ')

