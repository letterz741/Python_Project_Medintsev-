# Дан прямоугольник с натуральными длинами сторон A и B. Составить функцию,
# которая найдёт, на сколько квадратов можно разрезать прямоугольник, если
# каждый раз отрезать квадрат наибольшей площади.


def count_squares(a, b):
    a, b = max(a, b), min(a, b)
    count = 0
    while b:
        # За один шаг учитываем все квадраты со стороной b.
        part, rest = divmod(a, b)
        count += part
        a, b = b, rest
    return count


while True:
    try:
        a = int(input("Введите длину стороны A: "))
        b = int(input("Введите длину стороны B: "))
        if a <= 0 or b <= 0:
            raise ValueError
        break
    except ValueError:
        print("Введите два натуральных числа.")

print("Количество квадратов:", count_squares(a, b))
