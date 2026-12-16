n = int(input())
diary = {}
for _ in range(n):
    sub, grade = input().split(': ')
    diary[sub] = diary.get(sub, []) + [int(grade)]
print(diary)
