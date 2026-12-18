import json


with open('animals.json', 'r', encoding='utf-8') as f:
    data = json.load(f)
    max_key = ''
    max_v = max([v[1] - v[0] for v in data.values()])
    animals = sorted(
        [key for key, v in data.items() if v[1] - v[0] == max_v],
        reverse=True
    )
    print(*animals, sep='\n')
