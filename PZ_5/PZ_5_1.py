# Вариант 33. Задание 1.
# функция выводит строку из count символов

def print_chars(char, count):
    print(char * count)


char = input("Символ: ")
count = int(input("Количество: "))
print_chars(char, count)
