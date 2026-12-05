words = input().split()
width = 0
for word in words:
    if len(word) > width:
        width = len(word)
for word in words:
    if len(word) % 2 == width % 2:
        print(word.center(width, "_"))
    else:
        print(word.center(width - 2, "_"), end="_")
        print('_')
    # print(word.center(width, "_")) if len(word) % 2 == width % 2 else print(word.center(width - 2, "_"), end="_")