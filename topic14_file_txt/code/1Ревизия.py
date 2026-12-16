with open('revision.txt', 'r', encoding='utf-8') as f:
    dict_letter = {}
    place = []
    for letter in f.readline().strip():
        if letter in dict_letter:
            dict_letter[letter] += 1
        else:
            dict_letter[letter] = 1
        place.append(dict_letter[letter])
print(*place, sep=' ')
    
