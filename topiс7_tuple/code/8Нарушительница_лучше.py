line = input()
for i in range(len(line) - 2, -1, -1):
    if line[i] <= line[i + 1]:
        print(i)
        print(line[i])
        break
else:
    print(-1)
