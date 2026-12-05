city = input()
cities = set()
while city != '':
    cities.add(city)
    city = input()
print(*cities, sep='\n')