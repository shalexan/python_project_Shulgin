# Вариант 33. Задание 2.
# перевернуть число через // и %

while True:
    try:
        n = int(input("N: "))
        if n > 0:
            break
        print("N должно быть больше 0")
    except ValueError:
        print("Нужно ввести число")

result = 0

while True:
    if n == 0:
        break
    result = result * 10 + n % 10
    n //= 10

print("Результат:", result)
