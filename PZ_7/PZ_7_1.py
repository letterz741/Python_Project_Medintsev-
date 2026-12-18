# Дано целое положительное число. Вывести символы, изображающие цифры
# этого числа, в порядке слева направо.

while True:
    text = input("Введите целое положительное число: ")
    try:
        num = int(text)
        if num <= 0:
            raise ValueError
        break
    except ValueError:
        print("Введите целое число больше нуля.")

print("Исходная строка:", text)
result = " ".join(str(num))
print("Цифры слева направо:", result)
