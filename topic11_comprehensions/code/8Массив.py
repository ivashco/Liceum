n = int(input())
m = int(input())
massive = [[i * m + k + 1 for k in range(m)] for i in range(n)]
print(*massive, sep='\n')


