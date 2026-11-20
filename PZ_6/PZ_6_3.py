# Вариант 33. Задание 3.
import random

# сдвиг влево на K, последние K элементов — нули

n = int(input("N: "))
k = int(input("K: "))
a = [random.randint(-10, 10) for _ in range(n)]
print("Список:", a)

a = a[k:] + [0] * k
print("Новый список:", a)
