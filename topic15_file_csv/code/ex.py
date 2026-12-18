import csv


data = [
    ["Имя", "Возраст", "Роль"],
    ["Глеб", 29, "Главный по телемосту"],
    ["Леонид", "46", "Старший по неловким шуткам в чате"],
]

with open("new_staff.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(
        data
    )  # Можете попробовать вызвать метод с data[0] ради эксперимента (неудачного).
