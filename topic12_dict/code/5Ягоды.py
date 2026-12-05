n = int(input())
places = {}
for _ in range(n):
    plant, coord = input().split(', ')
    lat, lon = coord.split()
    lat_lon = (float(lat), float(lon))
    places[lat_lon] = places.get(lat_lon, [])  + [plant]
for lat_lon, plant in places.items():
    places[lat_lon] = ', '.join(plant)
print(places)
