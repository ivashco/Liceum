n = int(input())
goods = {}
for _ in range(n):
    name = input()
    qtu = [int(i) for i in input().split(', ')]
    goods.setdefault(name, []).extend(qtu)
    # goods.get(name, []) + gtu
print(min(goods[input()]))
