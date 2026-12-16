from collections import defaultdict


with open("revision.txt", encoding="utf-8") as f:
    dict_letter = defaultdict(int)
    place = []
    for letter in f.readline().strip():
        dict_letter[letter] += 1
        print(dict_letter[letter], end=' ')
        
