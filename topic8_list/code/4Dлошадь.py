color = input()
colors = []
while color != '':
    colors.append(color)
    color = input()
max = 0
color_count = []
for color in colors:
    n = colors.count(color)
    if (color, n) not in color_count:
        color_count.append((color, n))
    if n > max:
        max = n
max_colors = []
for color, n in color_count:
    if n == max:
        max_colors.append(color)
print(*sorted(max_colors))
