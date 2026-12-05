n = int(input())
deeds = {}
for _ in range(n):
    name, deed = input().split(' ', maxsplit=1)
    deeds[name] = deed if len(deed) > len(deeds.get(name, '')) else deeds.get(name, '')
    # deeds[name] = max(deeds.get(name, ''), deed, key=len)
print(deeds) 
