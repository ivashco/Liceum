line = input()
players = []
i = 0
while line != '':
    name1, name2, ball1, ball2, ball3 = line.split()
    players.append((int(ball1) + int(ball2) + int(ball3), -i, name1 + " " + name2))
    line = input()
    i += 1
players.sort(reverse=True)
for player in players[:5]:
    print(player[2])
prizer_ball = players[4][0]
No = 0
for k in range(5, len(players)):
    if players[k][0] == prizer_ball:
        No += 1
    else:
        break
print(No)