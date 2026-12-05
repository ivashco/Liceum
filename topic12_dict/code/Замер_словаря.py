# Тот же набор контактов, но в виде словаря
contacts = {f"Герой_{i}": f"email_{i}@example.com" for i in range(100_000)}

# Обращаемся по ключу — один шаг(не важно, 10 записей или 10 миллионов)
target = "Герой_99999"
email = contacts[target]
print(email)
