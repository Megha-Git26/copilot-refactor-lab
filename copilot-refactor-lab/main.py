"""Return a sorted copy of the given iterable using bubble sort.
    Parameters:
        values: A sequence whose elements support copying and comparison.
    Returns:
        A new list containing the elements sorted in ascending order.
    The original sequence is not modified.
    """
    # This bubble_sort implementation has been refactored.
def bubble_sort(values):
    """Return a sorted copy of the given values using bubble sort."""

    values = values.copy()

    for i in range(len(values) - 1):
        swapped = False

        for j in range(len(values) - i - 1):
            if values[j] > values[j + 1]:
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True

        if not swapped:
            break

    return values


def sum_of_squares(numbers):
    """Return the sum of squares of the given numbers."""

    # This function has been simplified.
    return sum(x * x for x in numbers)