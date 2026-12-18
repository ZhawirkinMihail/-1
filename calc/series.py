import math

MAX_TERMS = 10_000
MAX_EPS = 0.0001
MAX_ITERATIONS = 100_000
DIGITS = math.ceil(-math.log10(MAX_EPS))


def sign(n):
    """Возвращает знак очередного слагаемого ряда."""
    if n % 2 == 0:
        return -1
    return 1


def term_third(n):
    """Вычисляет слагаемое ряда с знаменателем 3*n."""
    return sign(n) / (3 * n)


def term_sqplus(n):
    """Вычисляет слагаемое ряда со знаменателем n^2+1."""
    return sign(n) / (n * n + 1)


FORMULAS = {
    "third": (term_third, "S = 1/3 - 1/6 + 1/9 - ..."),
    "sqplus": (term_sqplus, "S = 1/(1^2+1) - 1/(2^2+1) + 1/(3^2+1) - ..."),
}


def check_terms(terms):
    """Проверяет допустимое количество слагаемых."""
    if not 1 <= terms <= MAX_TERMS:
        raise ValueError("количество слагаемых вне диапазона")


def check_eps(eps):
    """Проверяет допустимое значение точности вычислений."""
    if not (math.isfinite(eps) and 0 < eps <= MAX_EPS):
        raise ValueError("точность вне диапазона")


def sum_by_count(term, count):
    """Вычисляет сумму заданного количества слагаемых."""
    result = 0
    for n in range(1, count + 1):
        result += term(n)
    return result


def sum_by_eps(term, eps):
    """Складывает слагаемые, пока их модуль не станет меньше точности."""
    result = 0
    n = 0
    while True:
        n += 1
        value = term(n)
        result += value
        if abs(value) < eps:
            return result, n
        if n >= MAX_ITERATIONS:
            raise ValueError("точность не достигнута")