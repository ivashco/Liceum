casse = input()
lst_casse = []
while casse != '':
    lst_casse.append(int(casse))
    casse = input()
for i in range(1, max(lst_casse)):
    if i not in lst_casse:
        print(i)