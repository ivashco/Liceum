with (
    open('run.txt', 'r', encoding='utf-8') as in_f,
    open('plan.txt', 'w', encoding='utf-8') as out_f
):
    lst_res = []
    for line in in_f:
        line = line.strip()
        for i in range(len(line)):
            if line[i].isdigit():
                line_new = line[i] + '. ' + line[:i] + line[i + 1:].strip()
                lst_res.append(line_new)
                break
    print(*sorted(lst_res), sep='\n', file=out_f)