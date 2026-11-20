# Вариант 33. Задание 2.
import random

# B[k] — среднее элементов A[k:]

n = int(input("N: "))
a = [random.randint(-10, 10) for _ in range(n)]
print("A:", a)

b = []
for k in range(n):
    part = a[k:]
    b.append(sum(part) / len(part))

print("B:", b)
