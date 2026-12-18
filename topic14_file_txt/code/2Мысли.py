with open('wises.txt', 'r', encoding='utf-8') as file:
    wises = [line.strip('') for line in file]
    n = int(input())
    if 0 < n <= len(wises):
        print(wises[n - 1])
    else:
        print("Мудрости закончились.")

    