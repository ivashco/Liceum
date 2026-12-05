n= int(input())
astr = {}
for _ in range(n):
    dist, name = input().split()
    astr[name] = astr.get(name, []) + [int(dist)]
for name in astr:
    astr[name] = (min(astr[name]), max(astr[name]))    
print(astr)
