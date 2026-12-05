line1 = input()
line2 = input()
pair = [', '.join((w1, w2)) for w1 in line1 for w2 in line2]
print(*pair, sep='\n')