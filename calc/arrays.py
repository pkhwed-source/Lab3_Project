import random

MIN_VALUE = -100
MAX_VALUE = 100
MAX_COUNT = 1_000_000
MAX_SEARCH = 1000

def fill_array(count, low=MIN_VALUE, high=MAX_VALUE, seed=None):
    """Generate a list of random integers."""
    if not 1 <= count <= MAX_COUNT:
        raise ValueError("Количество элементов вне диапазона 1..1000000")

    if low < MIN_VALUE or high > MAX_VALUE or low > high:
        raise ValueError("Некорректные границы значений")

    random.seed(seed)
    return [random.randint(low, high) for _ in range(count)]

def binary_search(values, target):
    """Find a value using binary search."""
    left = 0
    right = len(values) - 1

    while left <= right:
        middle = (left + right) // 2

        if values[middle] == target:
            return middle

        if values[middle] < target:
            left = middle + 1
        else:
            right = middle - 1

    return None
