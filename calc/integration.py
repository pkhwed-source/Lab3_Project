import math

RATIO_MIN = 0.0
RATIO_MAX = 20.0

ROOT_MIN = -5.0
ROOT_MAX = 5.0

MAX_STEPS = 100000

def ratio(x):
    return x / (x + 1)

def root(x):
    return math.sqrt(x * x + 1)

FUNCTIONS = {
    "ratio": (ratio, RATIO_MIN, RATIO_MAX, True),
    "root": (root, ROOT_MIN, ROOT_MAX, False),
}

def calculate_integral(func, start, end, steps):
    if func not in FUNCTIONS:
        raise ValueError("Неизвестная функция")

    if not isinstance(steps, int) or not 1 <= steps <= MAX_STEPS:
        raise ValueError("Количество шагов вне диапазона")

    if not math.isfinite(start) or not math.isfinite(end):
        raise ValueError("Некорректные пределы")

    if start >= end:
        raise ValueError("Начальный предел должен быть меньше конечного")

    function, lower, upper, inclusive = FUNCTIONS[func]

    if inclusive:
        if start < lower or end > upper:
            raise ValueError("Предел вне промежутка")
    else:
        if start <= lower or end >= upper:
            raise ValueError("Предел вне промежутка")

    h = (end - start) / steps
    total = 0.0

    for i in range(steps):
        x = start + i * h
        total += function(x)

    return total * h



