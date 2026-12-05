n = int(input())
tales = {}
for _ in range(n):
    theme, tale = input().split('\t')
    tales[theme] = tale
m = int(input())
for _ in range(m):
    print(tales.get(input(), 'Нет данных.'))