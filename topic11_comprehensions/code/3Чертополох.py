row = input().split()
print(" - ".join([str(int(x) // 3) if int(x) % 3 == 0 else x for x in row]))
print(*[int(x) // 3 if int(3) % 3 == 0 else int(x) for x in row], sep=' - ')