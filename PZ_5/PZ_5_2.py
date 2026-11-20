# Вариант 33. Задание 2.
# правый сдвиг трёх чисел

def shift_right3(a, b, c):
    return c, a, b


a1 = float(input("A1: "))
b1 = float(input("B1: "))
c1 = float(input("C1: "))
a2 = float(input("A2: "))
b2 = float(input("B2: "))
c2 = float(input("C2: "))

a1, b1, c1 = shift_right3(a1, b1, c1)
a2, b2, c2 = shift_right3(a2, b2, c2)

print(a1, b1, c1)
print(a2, b2, c2)
