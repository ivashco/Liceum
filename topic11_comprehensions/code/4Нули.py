n1 = int(input())
n2 = int(input())
print([x for x in range(n1, n2 + 1) if '0' in str(x)])
print([x for x in range(n1, n2 + 1) if '0' not in str(x)])