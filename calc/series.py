MAX_TERMS = 10000

def sqplus(n):
    return 1 / (n * n + 1)

def third(n):
    return 1 / (3 * n)

SERIES = {
    "sqplus": sqplus,
    "third": third
}

def calculate_series(func, terms=None, eps=None):
    if func not in SERIES:
        raise ValueError("Неизвестный ряд")

    if (terms is None) == (eps is None):
        raise ValueError("Укажите только один параметр: terms или eps")

    if terms is not None and not 1 <= terms <= MAX_TERMS:
        raise ValueError("Количество слагаемых вне диапазона")

    if eps is not None and eps < 0.0001:
        raise ValueError("Точность вне диапазона")

    term_function = SERIES[func]
    total = 0.0
    n = 1

    while n <= MAX_TERMS:
        term = term_function(n)

        if eps is not None and term < eps:
            total += term if n % 2 == 1 else -term
            break

        total += term if n % 2 == 1 else -term

        if terms is not None and n >= terms:
            break

        n += 1

    return n, total


