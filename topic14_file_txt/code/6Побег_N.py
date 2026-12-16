with open("run.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()
plan = [""] * len(lines)
with open("plan.txt", "w", encoding="utf-8") as file:
    for line in lines:
        words = line.rstrip().split()
        for i in range(len(words)):
            if words[i].isdigit():
                line = f"{words[i]}. {' '.join(words[:i] + words[i + 1 :])}"
                plan[int(words[i]) - 1] = line
                break
    print(*plan, sep="\n", file=file)
