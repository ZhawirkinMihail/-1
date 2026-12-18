from calc.arrays import MIN_VALUE, MAX_VALUE

def out_of_order(a, b, descending):
    """Проверяет, нужно ли поменять два соседних элемента местами."""
    return a < b if descending else a > b


def _before(a, b, descending):
    """Проверяет, должен ли первый элемент стоять перед вторым."""
    return a > b if descending else a < b


def bubble_sort(array, descending=False):
    """Сортирует массив пузырьком."""
    n = len(array)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if out_of_order(array[j], array[j + 1], descending):
                array[j], array[j + 1] = array[j + 1], array[j]
                swapped = True
        if not swapped:
            break


def selection_sort(array, descending=False):
    """Сортирует массив выбором минимального или максимального элемента."""
    n = len(array)
    for i in range(n - 1):
        best = i
        for j in range(i + 1, n):
            if out_of_order(array[best], array[j], descending):
                best = j
        array[i], array[best] = array[best], array[i]


def insertion_sort(array, descending=False):
    """Сортирует массив методом вставок."""
    for i in range(1, len(array)):
        current = array[i]
        j = i
        while j > 0 and out_of_order(array[j - 1], current, descending):
            array[j] = array[j - 1]
            j -= 1
        array[j] = current


def counting_sort(array, descending=False):
    """Сортирует массив подсчётом количества каждого значения."""
    counters = [0] * (MAX_VALUE - MIN_VALUE + 1)

    for value in array:
        counters[value - MIN_VALUE] += 1

    index = 0
    numbers = range(len(counters) - 1, -1, -1) if descending else range(len(counters))

    for number in numbers:
        for _ in range(counters[number]):
            array[index] = number + MIN_VALUE
            index += 1


def quick(array, descending=False):
    """Сортирует массив быстрой сортировкой Хоара."""

    def order(left, right):
        """Сортирует выбранную часть массива между индексами left и right."""
        while left < right:
            pivot = array[(left + right) // 2]
            i, j = left, right

            while i <= j:
                while _before(array[i], pivot, descending):
                    i += 1
                while _before(pivot, array[j], descending):
                    j -= 1
                if i <= j:
                    array[i], array[j] = array[j], array[i]
                    i += 1
                    j -= 1

            if j - left < right - i:
                if left < j:
                    order(left, j)
                left = i
            else:
                if i < right:
                    order(i, right)
                right = j

    if array:
        order(0, len(array) - 1)


def merge(array, descending=False):
    """Сортирует массив методом слияния."""

    def sort_range(left, right):
        """Сортирует часть массива и объединяет две отсортированные половины."""
        if left >= right:
            return

        middle = (left + right) // 2
        sort_range(left, middle)
        sort_range(middle + 1, right)

        merged = []
        i, j = left, middle + 1

        while i <= middle and j <= right:
            if _before(array[j], array[i], descending):
                merged.append(array[j])
                j += 1
            else:
                merged.append(array[i])
                i += 1

        merged.extend(array[i:middle + 1])
        merged.extend(array[j:right + 1])
        array[left:right + 1] = merged

    if array:
        sort_range(0, len(array) - 1)


def heap(array, descending=False):
    """Сортирует массив пирамидальной сортировкой."""

    def sift(root, size):
        """Восстанавливает свойство кучи, начиная с указанного элемента."""
        while True:
            chosen = root
            left, right = 2 * root + 1, 2 * root + 2

            if left < size and _before(array[chosen], array[left], descending):
                chosen = left

            if right < size and _before(array[chosen], array[right], descending):
                chosen = right

            if chosen == root:
                return

            array[root], array[chosen] = array[chosen], array[root]
            root = chosen

    n = len(array)

    for i in range(n // 2 - 1, -1, -1):
        sift(i, n)

    for end in range(n - 1, 0, -1):
        array[0], array[end] = array[end], array[0]
        sift(0, end)


METHODS.update({
    "bubble": bubble_sort,
    "selection": selection_sort,
    "insertion": insertion_sort,
    "counting": counting_sort,
    "quick": quick,
    "merge": merge,
    "heap": heap,
})