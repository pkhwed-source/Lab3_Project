import math

def calculate_stats(numbers):
    count = len(numbers)

    if count == 0:
        raise ValueError("Последовательность пуста")

    total = sum(numbers)
    average = total / count
    squares_sum = sum(x * x for x in numbers)
    square_average = math.sqrt(squares_sum / count)

    variance = sum((x - average) ** 2 for x in numbers) / count
    std_deviation = math.sqrt(variance)

    standard_deviation = (
        math.sqrt(sum((x - average) ** 2 for x in numbers) / (count - 1))
        if count > 1 else None
    )

    return {
        "count": count,
        "sum": total,
        "average": average,
        "squares_sum": squares_sum,
        "square_average": square_average,
        "variance": variance,
        "std_deviation": std_deviation,
        "standard_deviation": standard_deviation,
        "minimum": min(numbers),
        "maximum": max(numbers),
        "positive": sum(x > 0 for x in numbers),
        "negative": sum(x < 0 for x in numbers)
    }


