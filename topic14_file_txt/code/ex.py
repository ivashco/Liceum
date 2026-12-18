n = int(input())
max_len = 0
chain = ""
for _ in range(n):
    line = input()
    if len(line) > max_len:
        max_len = len(line)
    chain += line
    with open("giraffe_equation.txt", "r", encoding="utf-8") as f:
    i = 0
    while True:
        print(chain[i:i + max_len], file=f)
        i += max_len
        if i > len(chain):
            break
