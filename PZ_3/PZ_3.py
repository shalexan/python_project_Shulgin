# Вариант 35. Задание 1.
# положительное +1, отрицательное -2, ноль заменить на 10

while True:
    try:
        a = int(input("Введите число: "))
        break
    except ValueError:
        print("Нужно ввести число")

if a > 0:
    a += 1
elif a < 0:
    a -= 2
else:
    a = 10

print("Результат:", a)
