line = input()
i = 0
while line.lower() != "помогло":
    match i:
        case 0:
            print(line.upper())
        case 1:
            print(line.lower())
        case 2:
            print(line.capitalize())
        case 3:
            print(line.title())
        case 4:
            print(line.swapcase())
    line = input()
    i = (i + 1) % 5
