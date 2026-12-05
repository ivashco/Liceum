n1 = int(input())
cats1 = set()
for _ in range(n1):
    cats1.add(input())
n2 = int(input())
cats2 = set()
for _ in range(n2):
    cats2.add(input())
print(*(cats1 & cats2), sep='\n')
