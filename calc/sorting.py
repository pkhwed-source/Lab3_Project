from calc.arrays import MIN_VALUE, MAX_VALUE

def bubble_sort(values, descending=False):
    """Sort using bubble sort."""
    n = len(values)

    for i in range(n - 1):
        swapped = False

        for j in range(n - 1 - i):
            wrong = values[j] < values[j + 1] if descending else values[j] > values[j + 1]

            if wrong:
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True

        if not swapped:
            break

def selection_sort(values, descending=False):
    """Sort using selection sort."""
    n = len(values)

    for i in range(n - 1):
        best = i

        for j in range(i + 1, n):
            wrong = values[best] < values[j] if descending else values[best] > values[j]

            if wrong:
                best = j

        values[i], values[best] = values[best], values[i]

def insertion_sort(values, descending=False):
    """Sort using insertion sort."""

    for i in range(1, len(values)):
        current = values[i]
        j = i

        while j > 0:
            wrong = values[j - 1] < current if descending else values[j - 1] > current

            if not wrong:
                break

            values[j] = values[j - 1]
            j -= 1

        values[j] = current

def counting_sort(values, descending=False):
    """Sort using counting sort."""
    counts = [0] * (MAX_VALUE - MIN_VALUE + 1)

    for value in values:
        counts[value - MIN_VALUE] += 1

    numbers = range(len(counts) - 1, -1, -1) if descending else range(len(counts))

    k = 0

    for number in numbers:
        for _ in range(counts[number]):
            values[k] = number + MIN_VALUE
            k += 1

METHODS = {
    "bubble": bubble_sort,
    "selection": selection_sort,
    "insertion": insertion_sort,
    "counting": counting_sort,
}


