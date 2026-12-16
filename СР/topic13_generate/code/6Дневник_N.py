from collections import defaultdict


n = int(input())
diary = defaultdict(list)
for _ in range(n):
    sub, grade = input().split(': ')
    diary[sub].append(int(grade))
print(diary)