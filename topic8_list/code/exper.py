n = int(input())
tasks = []
for i in range(n):
    tasks.append(input())
for day in ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']:
    task_day = []
    for i in range(n):
        if tasks[i][:3] == day:
            task_day.append(tasks[i][4:])
    print(*sorted(task_day), sep=', ')
