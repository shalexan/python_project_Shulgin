# Вариант 33. Задание 1.
import random

# поменять местами половины списка

n = int(input("N (чётное): "))
a = [random.randint(-10, 10) for _ in range(n)]
print("Список:", a)

half = n // 2
a = a[half:] + a[:half]

print("Новый список:", a)
