with open("menu.txt", encoding="utf-8") as f:
    menu = []
    for line in f:
        line = line.rstrip()
        menu.append((len(line), -len(line.split()), line))
srt_menu = sorted(menu)
for prod in srt_menu:
    print(prod[2])
