n = int(input())
for i in range(n):
    line = input()
    if i % 2 == 0:
        for s in line:
            if s.isalpha() or s == " ":
                print(s, end='')
    else:
        for s in line:
            if s.isdigit() or s.isalpha() or s == " ":
                print(s, end='')
    print()
# "Противоречие принципу DRY, Don't Repeat Yourself"