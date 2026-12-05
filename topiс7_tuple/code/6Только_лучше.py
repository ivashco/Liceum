n = int(input())
for i in range(n):
    line = input()
    for s in line:
        if s.isalpha() or s == '':
            print(s, end="")
        if i % 2 != 0 and s.isdigit():
            print(s, end="")
