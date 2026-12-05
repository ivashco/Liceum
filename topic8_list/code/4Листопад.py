collor = input()
collors = []
while len(collor) <= 15:
    collors.append(collor)
    collor = input()
bad_collor = input()
while bad_collor in collors:
    collors.remove(bad_collor)
print(collors)
