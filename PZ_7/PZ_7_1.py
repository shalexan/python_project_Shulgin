# Вариант 33. Задание 1.
# удалить последнее вхождение S0

s = input("S: ")
s0 = input("S0: ")

index = s.rfind(s0)
if index == -1:
    print(s)
else:
    print(s[:index] + s[index + len(s0):])
