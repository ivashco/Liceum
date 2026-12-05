line = input()
product = []
while line != "That's all!":
    product.append(line)
    line = input()
quantity = int(input())
for i in range(quantity):
    ingr = input()
    if ingr in product:
        print(product.index(ingr))
    else:
        print(-1)
