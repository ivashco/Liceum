n = int(input())
words = []
for i in range(n):
    word = input()
    tup = (-len(set(word)), word)
    words.append(tup)
words.sort()
# words = sorted(words)
for i, word in words:
    print(word, end=' ')

