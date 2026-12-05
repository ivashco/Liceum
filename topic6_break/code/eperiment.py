level = int(input())
time = int(input())
sum_level = 0
flag_level = False
for t in range(time):
    dop = int(input())
    sum_level += dop 
    
    if sum_level >= level:
        print(f"Ваш хлеб уже готов! Степень поджаривания {sum_level}.")
        break
        
else:
     print(f"Хлеб поджарен до степени {sum_level}.")
