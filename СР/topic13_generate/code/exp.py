from itertools import combinations_with_replacement , combinations


binge_watch_kit = [
    "чипсы",
    "пицца",
    "газировка",
    "плед",
    "зарядка на 3 метра",
    "моральная поддержка кота",
]

# for binge in combinations_with_replacement(binge_watch_kit, 2):
#     print(binge)

for binge in combinations(binge_watch_kit, 2):
    print(binge)
