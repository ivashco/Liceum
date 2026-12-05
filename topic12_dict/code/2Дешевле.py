n = int(input())
goods = {}
for _ in range(n):
    name = input()
    qtu = [int(i) for i in input().split(', ')]
    goods[name] = goods.get(name, []) + qtu
print(min(goods[input()]))