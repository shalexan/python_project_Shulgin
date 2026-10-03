# Вариант 35
# номер столетия по номеру года

while True:
    try:
        year = int(input("Введите год: "))
        if year > 0:
            break
        print("Год должен быть положительным")
    except ValueError:
        print("Нужно ввести число")

century = (year - 1) // 100 + 1
print("Столетие:", century)
