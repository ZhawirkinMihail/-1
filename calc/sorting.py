from calc.arrays import MIN_VALUE, MAX_VALUE

def out_of_order(a, b, descending):
    if descending:
        return a < b
    else:
        return a > b

def earlier(a, b, descending):
    return out_of_order(b, a, descending)

def bubble(values, descending):
    n = len(values)
    for i in range(0, n - 1):
        swapped = False
        for j in range(0, n - 1 - i):
            if out_of_order(values[j], values[j + 1], descending):
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True
        if swapped == False:
            break

def selection(values, descending=False):
    n = len(values)
    for i in range(0, n - 1):
        best = i
        for j in range(i + 1, n):
            if out_of_order(values[best], values[j], descending):
                best = j
        values[i], values[best] = values[best], values[i]

def insertion(values, descending=False):
    n = len(values)
    for i in range(1, n):
        current = values[i]
        j = i
        while j > 0 and out_of_order(values[j - 1], current, descending):
            values[j] = values[j - 1]
            j = j - 1
        values[j] = current

def counting(values, descending=False):
    counts = [0] * (MAX_VALUE - MIN_VALUE + 1)
    for value in values:
        counts[value - MIN_VALUE] += 1
    if descending:
        numbers = reversed(range(len(counts)))
    else:
        numbers = range(len(counts))
    k = 0
    for number in numbers:
        for _ in range(counts[number]):
            values[k] = number + MIN_VALUE
            k += 1

def quick(array, descending=False):
    """Быстрая сортировка Хоара (опорное значение — из середины части)."""
    quick_range(array, 0, len(array) - 1, descending)
    
def quick_range(array, left, right, descending):
    """Упорядочивает array[left..right]; рекурсия — только в меньшую часть."""
    while left < right:
        pivot = array[(left + right) // 2]  # значение, а не индекс
        i = left
        j = right
        while i <= j:
            while earlier(array[i], pivot, descending):
                i += 1
            while earlier(pivot, array[j], descending):
                j -= 1
            if i <= j:
                array[i], array[j] = array[j], array[i]
                i += 1
                j -= 1
        # части: left..j и i..right; в рекурсию — меньшая, большая — в цикле
        if j - left < right - i:
            quick_range(array, left, j, descending)
            left = i
        else:
            quick_range(array, i, right, descending)
            right = j


def merge(array, descending=False):
    """Сортировка слиянием."""
    merge_range(array, 0, len(array) - 1, descending)


def merge_range(array, left, right, descending):
    """Упорядочивает array[left..right]: делит пополам и сливает половины."""
    if left >= right:
        return
    middle = (left + right) // 2
    merge_range(array, left, middle, descending)
    merge_range(array, middle + 1, right, descending)
    merge_parts(array, left, middle, right, descending)


def merge_parts(array, left, middle, right, descending):
    """Сливает array[left..middle] и array[middle+1..right] во временный список."""
    result = []
    i = left
    j = middle + 1
    while i <= middle and j <= right:
        if earlier(array[j], array[i], descending):
            result.append(array[j])
            j += 1
        else:  # при равных первым берётся элемент левой половины
            result.append(array[i])
            i += 1
    result.extend(array[i:middle + 1])  # остаток левой части
    result.extend(array[j:right + 1])   # остаток правой части
    array[left:right + 1] = result

def sift_down(array, i, size, descending):
    """Просеивает элемент i вниз по куче из первых size элементов."""
    while True:
        chosen = i
        for c in (2 * i + 1, 2 * i + 2):
            if c < size and earlier(array[chosen], array[c], descending):
                chosen = c
        if chosen == i:
            return
        array[i], array[chosen] = array[chosen], array[i]
        i = chosen


def heap(array, descending=False):
    """Пирамидальная сортировка: макс-куча для asc, мин-куча для desc."""
    n = len(array)
    for i in range(n // 2 - 1, -1, -1):  # построение кучи
        sift_down(array, i, n, descending)
    for end in range(n - 1, 0, -1):      # корень — в конец, куча уменьшается
        array[0], array[end] = array[end], array[0]
        sift_down(array, 0, end, descending)

METHODS = {
    'bubble': bubble,
    'selection': selection,
    'insertion': insertion,
    'counting': counting,
    'quick': quick,
    'merge': merge,
    'heap': heap,
}