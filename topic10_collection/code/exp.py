subjects = ['Матем', 'Физика', 'Инфа']
grades = [
    [5, 4, 3],
    [2, 5, 5],
    [4, 4, 4]
]
subj_pretty = []
for subj in subjects:
    subj_pretty.append(subj.center(6))
print('Студент'.ljust(10), *subj_pretty)
for i, row in enumerate(grades, 1):
    tmp_line = []
    tmp_line.append(f"Ученик{i}".ljust(10))
    for mark in row:
        tmp_line.append(str(mark).center(6))
    print(*tmp_line)