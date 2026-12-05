n = int(input())
for i in range(n):
    line = input()
    print(tuple(line))
    print((len(line), line.count(' '), line.find(' ')))

