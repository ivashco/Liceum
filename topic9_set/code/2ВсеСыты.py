n = int(input())
cats = set()
for i in range(n):
    cats.add(input())
n = int(input())
for i in range(n):
    cats.discard(input())
print(*cats)
