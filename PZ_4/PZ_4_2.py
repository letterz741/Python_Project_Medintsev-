# Дано целое число N (> 0). Найти сумму 1^1 + 2^2 + ... + N^N.


while True:
    try:
        n = int(input("Введите N: "))
        if n > 0:
            break
        print("Число должно быть больше нуля.")
    except ValueError:
        print("Введите целое число.")


sum_powers = 0
number = 1

while number <= n:
    sum_powers += number ** number
    number += 1

print("Сумма 1^1 + 2^2 + ... + N^N:", sum_powers)