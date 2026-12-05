N = int(input())
M = int(input())
V = int(input())
D = int(input())
rigth = 0
for i in range(N):
    code = input()
    vowels = 0
    digits = 0
    for s in code:
        if s in ('a', 'e', 'i', 'o', 'u', 'y'):
            vowels += 1
        elif s in ('q', 'x'):
            break
        elif s.isdigit():
            digits += 1
    else:
        if len(code) >= M and vowels >= V and digits >= D:
            rigth += 1
print(rigth)