line = input()
digits = {}
for s in line:
    if s.isdigit():
        digits[int(s)] = digits.get(int(s), 0) + 1
print(digits)