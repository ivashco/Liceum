words = input().split()
width = 0
for word in words:
    if len(word) > width:
        width = len(word)
for word in words:
    if width % 2 == len(word) % 2:
        print(word.center(width, '_'))
    else:
        print(word.center(width - 1, '_'), end='')
        print('_')