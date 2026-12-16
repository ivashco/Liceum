from itertools import combinations


word = input().split('\t')
n = int(input())
for prod in combinations(word, n):
    print(', '.join(prod))
