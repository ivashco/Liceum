from math import ceil


count_line = int(input())
green = 0
blue = 0
for _ in range(count_line):
    line = input()
    if 'red' in line:
        continue
    if 'green' in line:
        green += 1
    if 'blue' in line:
        blue += 1
if blue:
    print(ceil(green / blue * 100))
else:
    print(-1)
