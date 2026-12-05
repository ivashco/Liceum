mask = input()
number1 = input()
number2 = input()
# mask = '12*34?5'
# number1 = '123405'
# number2 = '1203406'
min_star = len(mask) - 1
max_star = len(number2)
n_star = max_star - len(mask) + 1
i_star = mask.index('*')
i_q = mask.index('?')
res = []
for i in range(n_star + 1):
    for k in range(int('9' * n_star) + 1):
        for t in range(10):
            if i_star < i_q:
                numb = mask[:i_star] + str(i * str(k)) + mask[i_star + 1:i_q] + str(t) + mask[i_q + 1:]
            else:
                numb = mask[:i_q] + str(t) + mask[i_q + 1:i_star] + str(i * str(k)) + mask[i_star + 1:]
            if int(number1) <= int(numb) <= int(number2):
                if int(numb) not in res:
                    res.append(int(numb))
print(sorted(res, reverse=True))