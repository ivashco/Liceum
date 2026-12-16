with open('sequence.txt', 'r', encoding='utf-8') as file:
    data = [line.strip() for line in file.readlines()]
    trees = []
    min_data = min([int(d) for d in data])
    for i in range(len(data) - 2):
        lst = data[i:i + 3]
        lst_int = [int(x) for x in lst]
        if  (sum([1 for n in lst if len(n) == 3]) == 1 and
                any(x[-1] == str(min_data)[-1] for x in lst ) and
                sum(lst_int) - min(lst_int) > min(lst_int) ** 2):
            trees.append((sum(lst_int)))
print(len(trees), max(trees))