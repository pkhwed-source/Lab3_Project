import sys
import math

def solve_equation(a, b, c):
    if a == 0:
        if b == 0:
            print("ОШИБКА: это не уравнение, неизвестное отсутствует",
                  file=sys.stderr)
            return 1

        print("Уравнение линейное")
        x = -c / b
        print(f"x = {x:.3f}")
        return 0

    print("Уравнение квадратное")
    d = b * b - 4 * a * c
    print(f"D = {d}")

    if d > 0:
        x1 = (-b + math.sqrt(d)) / (2 * a)
        x2 = (-b - math.sqrt(d)) / (2 * a)
        print(f"x1 = {x1:.3f}")
        print(f"x2 = {x2:.3f}")
    elif d == 0:
        x = -b / (2 * a)
        print(f"x = {x:.3f}")
    else:
        print("Действительных корней нет")

    return 0