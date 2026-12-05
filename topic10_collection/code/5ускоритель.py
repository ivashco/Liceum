n = int(input())
for i in range(n):
    lines = input().split()
    for line in lines:
        print(int(line) + i + 1, end=' ')
    print()