n= int(input())
astr = {}
for _ in range(n):
    dist, name = input().split()
    if name in astr:
        astr[name] = [min(astr[name][0], int(dist)), max(astr[name][1], int(dist))]
    else:
        astr[name] = [int(dist), int(dist)]
print(astr)
