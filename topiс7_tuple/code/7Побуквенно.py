n = int(input())
for _ in range(n):
    line = input()
    print(tuple(line))
    cnt = line.count(" ")
    one = line.find(" ")
    # print(f"({len(line)}, {cnt}, {one})")
    print((len(line), cnt, one)) 