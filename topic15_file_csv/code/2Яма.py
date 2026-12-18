import csv


roads = [["no", "kilometer", "stripe", "area", "depth", "priority"]]
V = int(input())
n = int(input())
for i in range(1, n + 1):
    road = [i] + [int(p) for p in input().split()]
    if road[3] * road[4] > V:
        road.append(1)
    else:
        road.append(0)
    roads.append(road)
with open("holes.csv", "w", encoding="utf-8", newline='') as file:
    writer = csv.writer(file, delimiter=";")
    writer.writerows(roads)
