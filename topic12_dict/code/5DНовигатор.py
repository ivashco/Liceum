line = input()
distance = {}
while line != 'КОНЕЦ МАРШРУТА':
    sity, dist = line. split('\t')
    distance[sity] = int(dist)
    line = input()
print(' - '.join(sorted(distance, key=distance.get)))
