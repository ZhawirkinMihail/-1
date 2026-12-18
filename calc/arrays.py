import random

MIN_VALUE = -100
MAX_VALUE = 100
MAX_COUNT = 1_000_000
MAX_SEARCH = 1000


def fill(count, low=MIN_VALUE, high=MAX_VALUE, seed=None):
    """Создаёт список случайных целых чисел."""
    random.seed(seed)
    values = []
    for _ in range(count):
        values.append(random.randint(low, high))
    return values


def check_count(count):
    """Проверяет допустимое количество элементов массива."""
    return 1 <= count <= MAX_COUNT


def check_range(low, high):
    """Проверяет допустимость минимальной и максимальной границ."""
    return MIN_VALUE <= low <= high <= MAX_VALUE


def check_values(values):
    """Проверяет, что все элементы массива находятся в допустимом диапазоне."""
    return all(MIN_VALUE <= x <= MAX_VALUE for x in values)


def is_sorted_asc(values):
    """Проверяет, упорядочен ли массив по возрастанию."""
    for i in range(len(values) - 1):
        if values[i] > values[i + 1]:
            return False
    return True

def binary_search(values, target):
    """Ищет элемент в отсортированном массиве методом бинарного поиска."""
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


def shuffle(values, seed=None):
    """Перемешивает элементы массива алгоритмом Фишера—Йетса."""
    rng = random.Random(seed)
    for i in range(len(values) - 1, 0, -1):
        j = rng.randint(0, i)
        values[i], values[j] = values[j], values[i]