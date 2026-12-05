line = input()
for i in range(-2, -len(line) - 1, -1):
    if line[i] <= line[i + 1]:
        print(i + len(line))
        print(line[i])
        break
else:
    print(-1)

