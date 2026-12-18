    import csv


    with open('pets.csv', 'r', encoding='utf-8') as f:
        reader = list(csv.DictReader(f, delimiter=',', quotechar='"'))
        attr = input()
        list = sorted(
            {
                int(dic[attr]) if attr in ['id', 'age', 'health', 'tray']
                else dic[attr] for dic in reader
            }
        )
        print(*list, sep='\n')