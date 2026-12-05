words = input().split()
max_len = 0
for word in words:
    if len(word) > max_len:
        max_len = len(word)
for word in words:
    if (max_len - len(word)) % 2 == 0:
        print(word.center(max_len, '_'))
    else:
        print(word.center(max_len - 1, '_'), end='')
        print('_')
    # print(word.rjust((maxlen - len(word)) // 2 + len(word), '_').ljust(maxlen, '_'))