S = int(input())
N = int(input())
D = int(input())
screen = input()
if screen == 'NO':
    if S - N >= 30 and D <= 8:
        print('YES')
    else:
        print('NO')
else:
    if S - N >= 20 and D <= 15:
        print('YES')
    else:
        print('NO')