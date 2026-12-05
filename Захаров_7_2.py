from sympy import *

x = symbols('x')

# Задание 1. Создание полинома

p = 5 + 7*x + 7*x**2 + 2*x**4 + x**5

print("Задание 1")
print("Полином:", p)


# Задание 2. Производная функции

f = x * coth(7*x)**2

df = diff(f, x)

print("\nЗадание 2")
print("Функция:", f)
print("Производная:", df)


# Задание 3. Неопределенный интеграл

f = sqrt(sin(x)) * cos(x)

F = integrate(f, x)

print("\nЗадание 3")
print("Функция:", f)
print("Интеграл:", F, "+ C")


# Задание 4. Упрощение дроби

f = (x**2 - 4) / (x - 2)**2

result = simplify(f)

print("\nЗадание 4")
print("Исходная дробь:", f)
print("После упрощения:", result)
print("x не равно 2")


# Задание 5. Дифференциальное уравнение

y = Function('y')

eq = Eq(diff(y(x), x), (y(x) + 1) / x)

result = dsolve(eq)

print("\nЗадание 5")
print("Уравнение:", eq)
print("Решение:", result)

