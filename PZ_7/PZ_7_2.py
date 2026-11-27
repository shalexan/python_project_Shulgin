# Вариант 33. Задание 2.
# слова с буквой А

text = input("Строка: ")
words = text.split()

count = 0
for word in words:
    if "А" in word:
        count += 1

print("Количество:", count)
