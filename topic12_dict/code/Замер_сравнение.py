import timeit

setup_list = """
superheroes = [(f"Герой_{i}", f"email_{i}@example.com") for i in range(100_000)]
def find_email_list(name, data):
    for hero, email in data:
        if hero == name:
            return email
    return None
"""

setup_dict = """
contacts = {f"Герой_{i}": f"email_{i}@example.com" for i in range(100_000)}
"""

time_list = timeit.timeit(
    stmt='find_email_list("Герой_99999", superheroes)',
    setup=setup_list,
    number=1000
)

time_dict = timeit.timeit(
    stmt='contacts["Герой_99999"]',
    setup=setup_dict,
    number=1000
)

print(f"Список кортежей: {time_list:.4f} сек на 1000 поисков")
print(f"Словарь:         {time_dict:.4f} сек на 1000 поисков")
    