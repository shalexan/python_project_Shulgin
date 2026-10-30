# Вариант 35. Задание 2.
# сколько положительных и отрицательных среди трёх чисел

while True:
    try:
        a = int(input("A: "))
        b = int(input("B: "))
        c = int(input("C: "))
        break
    except ValueError:
        print("Нужно ввести числа")

numbers = [a, b, c]
positive = 0
negative = 0
i = 0

while True:
    if i == len(numbers):
        break
    x = numbers[i]
    if x > 0:
        positive += 1
    elif x < 0:
        negative += 1
    i += 1

print("Положительных:", positive)
print("Отрицательных:", negative)
