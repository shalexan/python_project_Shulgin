# Вариант 33. Задание 1.
# 1 + A + A^2 + ... + A^N

while True:
    try:
        a = float(input("A: "))
        n = int(input("N: "))
        if n > 0:
            break
        print("N должно быть больше 0")
    except ValueError:
        print("Нужно ввести числа")

total = 1
power = 1
i = 0

while True:
    if i == n:
        break
    power *= a
    total += power
    i += 1

print("Сумма:", total)
