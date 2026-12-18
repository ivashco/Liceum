import csv


line = input()
songs = {}
while line != '':
    name, sound = line.split(': ')
    songs[name] = sound
    line = input()
times = {}
line = input()
while line != "":
    name, time = line.split(": ")
    times[name] = time
    line = input()
plases = {}
line = input()
while line != "":
    name, plase = line.split(": ")
    plases[name] = plase
    line = input()
sort_names = sorted([item for item in songs])
birds = []
for i, name in enumerate(sort_names):
    birds.append({
        'no': i + 1,
        'bird': name,
        'song': songs[name],
        'time': times[name],
        'place': plases[name]
    })
with open('birds.csv', 'w', encoding='utf-8', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=birds[0].keys(), delimiter=";", quotechar='"')
    writer.writeheader()
    writer.writerows(birds)
