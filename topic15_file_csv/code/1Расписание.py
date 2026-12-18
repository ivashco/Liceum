import csv


with open('schedule.csv', 'r', encoding='utf-8') as file:
    data = csv.reader(file)
    headers = next(data)
    for d in data:
        print(f'{d[1]}\t{int(d[2]) * 60 + int(d[3])}')