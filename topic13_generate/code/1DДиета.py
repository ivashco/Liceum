from collections import defaultdict


line = input()
diets = defaultdict(list)
while line != '':
    kcal, prod = line.split()
    kcal_grad = (int(kcal) // 200) * 200
    diets[kcal_grad].append(prod)
    line = input()
for key, diet in diets.items():
    diets[key].sort()
print(dict(diets))

    
        

