K = int(input())
R = int(input())
N = int(input())
S = 0
for i in range(1, N + 1):
    К = K - int(input())
    S = S + int(input())
    if К < 0 or S > R:
        print(i)
        break
else:
    print(0)