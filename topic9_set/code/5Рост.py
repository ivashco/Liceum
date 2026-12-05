n = int(input())
types = []
types_tot = set()
types_uniq = set()
for i in range(n):
    types.append(set(input()))
for type in types:
    types_uniq |= type - types_tot  #определяется уникльный номер и добавляется как кандидат в уникальные
    types_uniq -= type & types_tot # удаляются из кнадидатов уже всттречающиеся
    types_tot |= type
print(*types_tot, sep='')
print(*types_uniq, sep='')
          
