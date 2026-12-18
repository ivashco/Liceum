import json


word = input()
letters = {v.upper(): i for i, v in enumerate(word)}
with open('placeholder.json', 'w', encoding='utf-8') as file:
    json.dump(letters, file, indent=4, ensure_ascii=False)