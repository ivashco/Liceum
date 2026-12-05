n = int(input())
words = []
for _ in range(n):
    word = input()
    # tup = (-len(set(word)), word)
    # words.append(tup)
    words.append((-len(set(word)), word))
# sort_words = sorted(words)
# for tup in sort_words:
for tup in sorted(words):
    print(tup[1], end=' ')
