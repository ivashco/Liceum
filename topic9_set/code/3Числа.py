n = int(input())
digits = set()
for n in range(n):
    number = input()
    for s in number:
        digits.add(int(s))
print(*digits, sep=', ')

