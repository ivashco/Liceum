# 100 000 контактов в виде списка кортежей
superheroes = [(f"Герой_{i}", f"email_{i}@example.com") for i in range(100_000)]
target = "Герой_99999"
i = 0
for hero, email in superheroes:
    i += 1
    if hero == target: 
        print(email, f"i = {i}")
        break
else:
    print('Не нашёл')


