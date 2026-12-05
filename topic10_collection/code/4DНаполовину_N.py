n = int(input())
box = []
for i in range(n):
    box.append(input())
for i in range(n - 1, -1, -1):
    print(i + 1, ':', sep='', end=' ')
    layer = []
    for apple in box[i].split():
        layer.append(int(apple))
    layer.sort()
    print(*layer) 