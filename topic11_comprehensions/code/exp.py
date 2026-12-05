n1 = int(input())
n2 = int(input())
massive = [[j + n2 * (i - 1)  for j in range(1, n2 + 1)] for i in range(1, n1 + 1)]
print(*massive, sep='\n')
