animals = input().split(' : ')
n = int(input())
print('; '.join([animals[i % len(animals)] for i in range(n)]))


