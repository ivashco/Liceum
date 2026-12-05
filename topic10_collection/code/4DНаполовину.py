n = int(input())
box = []
for i in range(n):
    apples = input().split()
    layer = []
    for apple in apples:
        layer.append(int(apple))
    layer.sort()
    for i in range(len(layer)):
        layer[i] = str(layer[i])
    box.append(' '.join(layer))       
for i in range(n-1, -1, -1):
    print(f"{i + 1}: {box[i]}")