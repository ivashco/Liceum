from math import *


func = input().strip()

with open('function.txt', 'w', encoding='utf-8') as f:
    for i in range(201):
        x = i / 100
        print(f'{round(x, 3)}\t{round(eval(func), 3)}', file=f)
