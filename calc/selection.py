import random


def partition(values, left, right, rng):
    """Разделяет часть массива относительно опорного элемента."""
    pivot_index = rng.randint(left, right)
    values[pivot_index], values[right] = values[right], values[pivot_index]
    pivot = values[right]
    i = left

    for j in range(left, right):
        if values[j] <= pivot:
            values[i], values[j] = values[j], values[i]
            i += 1

    values[i], values[right] = values[right], values[i]
    return i


def statistic(values, k, seed=None):
    "Поиск k-й порядковой статистики без полной сортировки"

    if not values:
        raise ValueError("массив не должен быть пустым")

    if isinstance(k, bool) or not isinstance(k, int):
        raise ValueError("k должно быть целым числом")

    if not 1 <= k <= len(values):
        raise ValueError("k вне допустимого диапазона")

    rng = random.Random(seed)
    target = k - 1
    left = 0
    right = len(values) - 1

    while left < right:
        pivot = partition(values, left, right, rng)

        if target == pivot:
            return values[pivot]

        if target < pivot:
            right = pivot - 1
        else:
            left = pivot + 1

    return values[left]