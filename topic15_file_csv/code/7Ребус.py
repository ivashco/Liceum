import json


with open('just_a_riddle.jsonl', 'r', encoding='utf=8') as file:
    word = {}
    for line in file:
        dict = json.loads(line)
        letter = chr(dict['ord'])
        if dict['register']:
            letter = letter.upper()
        else:
            letter = letter.lower()
        word[dict['index']] = letter
    for i in range(len(word)):
        print(word[i], end='')
