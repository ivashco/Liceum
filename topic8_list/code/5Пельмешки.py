n = int(input())
numbers = []
for i in range(n):
    numbers.append(int(input()))
filling = int(input())
for i in range(len(numbers) - 1):
    if numbers[i] % 10 == 0 and numbers[i + 1] % 10 == filling:
        print(numbers[i], numbers[i + 1])
         