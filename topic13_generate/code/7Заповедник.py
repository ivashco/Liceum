    from collections import defaultdict


    line = input()
    reserve = defaultdict(list)
    while line != '':
        animal, age = line.split(' - ')
        reserve[animal].append(int(age))
        line = input()
    print(*sorted(set(reserve[input()])))
