ticket = input()
sum1 = 0
sum2 = 0
for i in range(len(ticket) // 2):
    sum1 += int(ticket[i])
    sum2 += int(ticket[-i - 1])
if sum1 == sum2:
    print('Счастливое')
else:
    print('Не счастливое')
