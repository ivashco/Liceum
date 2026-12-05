    items = []
    item = input()
    while item != '':
        items.append(item)
        item = input()
    friends = int(input())
    for i in range(friends):
        start = int(input())
        stop = int(input())
        print(*items[start:stop])