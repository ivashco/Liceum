n = int(input())
max = 0
chain = ''
for _ in range(n):
    line = input()
    if len(line) > max:
        max = len(line)
    chain += line
i = 0
with open("giraffe_equation.txt", "w", encoding="utf-8") as f:
    while True:
        print(chain[i:i + max], file=f)
        i = i + max
        if i > len(chain):
            break
  
