import argparse
import math
import sys
import time
from cli import add_array_commands
from calc.arrays import fill_array, binary_search
from calc.sorting import METHODS
from calc.equation import solve_equation
from calc.stats import calculate_stats
from calc.series import calculate_series
from calc.integration import calculate_integral

MAX_VALUE = 10000

def read_numbers(text):
    parts = text.split()

    if not parts or len(parts) > 20:
        raise ValueError("Количество чисел должно быть от 1 до 20")

    numbers = []

    for item in parts:
        number = float(item)

        if not math.isfinite(number) or abs(number) > MAX_VALUE:
            raise ValueError("Число вне допустимого диапазона")

        numbers.append(number)

    return numbers

def run_stats(args):
    if args.input:
        with open(args.input, "r", encoding="utf-8") as file:
            content = file.read()
    else:
        content = sys.stdin.read()

    result = calculate_stats(read_numbers(content))

    labels = [
        ("Количество", "count"),
        ("Сумма", "sum"),
        ("Ср. арифм.", "average"),
        ("Сумма кв.", "squares_sum"),
        ("Ср. кв.", "square_average"),
        ("Дисперсия", "variance"),
        ("СКО", "std_deviation"),
        ("Станд. откл.", "standard_deviation"),
        ("Наименьшее", "minimum"),
        ("Наибольшее", "maximum"),
        ("Положительных", "positive"),
        ("Отрицательных", "negative"),
    ]

    for label, key in labels:
        value = result[key]

        if value is None:
            print(f"{label}: НЕ СУЩЕСТВУЕТ")
        elif isinstance(value, float):
            print(f"{label}: {value:.4f}")
        else:
            print(f"{label}: {value}")
def run_series(args):
    if args.eps is not None:
        if not math.isfinite(args.eps):
            raise ValueError("Некорректная точность")
        if not 0 < args.eps <= 0.0001:
            raise ValueError("Некорректная точность")

    count, total = calculate_series(
        args.func,
        terms=args.terms,
        eps=args.eps
    )

    if args.func == "sqplus":
        print("S = 1/(1^2+1) - 1/(2^2+1) + ...")
    else:
        print("S = 1/3 - 1/6 + 1/9 - ...")

    print(f"Слагаемых: {count}")
    print(f"Сумма ряда: {total:.4f}")

def run_integrate(args):
    result = calculate_integral(
        args.func, args.start, args.end, args.steps
    )

    print(f"Значение интеграла: {result:.4f}")

def run_fill(args):
    values = fill_array(
        args.count,
        args.low,
        args.high,
        args.seed
    )

    result = " ".join(map(str, values))

    if args.output:
        with open(args.output, "w", encoding="utf-8") as file:
            file.write(result)
    else:
        print(result)
def run_sort(args):
    if args.input:
        with open(args.input, "r", encoding="utf-8") as file:
            content = file.read()
    else:
        content = sys.stdin.read()

    values = list(map(int, content.split()))

    if not values:
        raise ValueError("Массив пуст")

    if len(values) > 1000000:
        raise ValueError("Слишком много элементов")

    method = METHODS[args.method]
    descending = args.order == "desc"

    start_time = time.perf_counter()
    method(values, descending)

    elapsed = time.perf_counter() - start_time

    print(f"Время сортировки: {elapsed:.6f} секунд")


    result = " ".join(map(str, values))

    if args.output:
        with open(args.output, "w", encoding="utf-8") as file:
            file.write(result)
    else:
        print(result)
def run_search(args):
    if args.input:
        with open(args.input, "r", encoding="utf-8") as file:
            content = file.read()
    else:
        content = sys.stdin.read()

    values = list(map(int, content.split()))

    if not values:
        raise ValueError("Массив пуст")

    if len(values) > 1000000:
        raise ValueError("Слишком много элементов")

    index = binary_search(values, args.value)

    if index is None:
        print("Элемент не найден")
    else:
        print(f"Элемент найден. Индекс: {index}")
def run_solve(args):
    values = [args.a, args.b, args.c]

    if all(value is None for value in values):
        try:
            values = list(map(
                int,
                input("Введите a, b, c через пробел: ").split()
            ))
        except ValueError:
            raise ValueError("Введите три целых числа")

        if len(values) != 3:
            raise ValueError("Необходимо ввести три числа")

    elif any(value is None for value in values):
        raise ValueError("Укажите все три коэффициента")

    if any(abs(value) > MAX_VALUE for value in values):
        raise ValueError("Коэффициент вне диапазона")

    return solve_equation(*values)
def build_parser():
    parser = argparse.ArgumentParser(
        description="Программа для математических вычислений"
    )

    subparsers = parser.add_subparsers(dest="command")
    add_array_commands(subparsers)

    solve_parser = subparsers.add_parser("solve")
    solve_parser.add_argument("-a", type=int)
    solve_parser.add_argument("-b", type=int)
    solve_parser.add_argument("-c", type=int)

    stats_parser = subparsers.add_parser("stats")
    stats_parser.add_argument("--input")

    series_parser = subparsers.add_parser("series")
    series_parser.add_argument(
        "--func", choices=["sqplus", "third"], required=True
    )

    group = series_parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--terms", type=int)
    group.add_argument("--eps", type=float)

    integrate_parser = subparsers.add_parser("integrate")
    integrate_parser.add_argument(
        "--func", choices=["ratio", "root"], required=True
    )
    integrate_parser.add_argument(
        "--from", dest="start", type=float, required=True
    )
    integrate_parser.add_argument(
        "--to", dest="end", type=float, required=True
    )
    integrate_parser.add_argument("--steps", type=int, required=True)

    return parser

def main():
    parser = build_parser()
    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
        return 0

    try:
        if args.command == "solve":
            result = run_solve(args)
            return result if isinstance(result, int) else 0

        elif args.command == "stats":
            run_stats(args)

        elif args.command == "series":
            run_series(args)

        elif args.command == "integrate":
            run_integrate(args)

        elif args.command == "fill":
            run_fill(args)

        elif args.command == "sort":
            run_sort(args)

        elif args.command == "search":
            run_search(args)
        return 0

    except (ValueError, OSError) as error:
        print(f"ОШИБКА: {error}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main())



