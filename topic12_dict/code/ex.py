n = int(input())
places = {}
for _ in range(n):
    items, place = input().split(", ")
    lat_lon = tuple([float(p) for p in place.split()])
    places[lat_lon] = places.get(lat_lon, []) + [items]
for place in places:
    places[place] = ", ".join(places[place])
print


