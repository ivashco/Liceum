n = int(input())
i = 2
simple = []
while n != 1:
    if n % i == 0:
        n = n // i
        simple.append(i)
    else:
        i += 1
print(*sorted(simple), sep=" ")
print(*sorted(set(simple)), sep=" ")    
    