with open('menu.txt', 'r', encoding='utf-8') as f:
    menu = []
    for line in f:
        menu.append(line.rstrip())
srt_menu = sorted(menu, key=lambda x: (len(x), -len(x.split()), x))
print( *srt_menu, sep='\n')
