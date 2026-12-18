import sys
import time
import cli
from calc import arrays, equation, integration, series, sorting, stats, selection

EXIT_OK = 0
EXIT_DATA_ERROR = 1


def ask_coefficient(name):
    """Запрашивает коэффициент у пользователя и преобразует его в целое число."""
    text = input(f"Введите {name}: ")
    try:
        return int(text)
    except ValueError:
        raise ValueError(f"коэффициент {name} не является целым числом") from None


def handle_solve(args):
    """Обрабатывает команду solve и выводит решение уравнения."""
    given = [args.a, args.b, args.c]

    if all(value is None for value in given):
        a, b, c = ask_coefficient("A"), ask_coefficient("B"), ask_coefficient("C")
    elif any(value is None for value in given):
        raise ValueError("укажите все три коэффициента либо ни одного")
    else:
        a, b, c = given

    equation.check_coefficients({"A": a, "B": b, "C": c})
    kind, discriminant, roots = equation.solve(a, b, c)

    print(f"Уравнение {kind}")
    if discriminant is not None:
        print(f"Дискриминант: {discriminant}")
    if len(roots) == 2:
        print(f"x1 = {roots[0]:.3f}")
        print(f"x2 = {roots[1]:.3f}")
    elif len(roots) == 1:
        print(f"x = {roots[0]:.3f}")
    else:
        print("Действительных корней нет")

    return EXIT_OK


def read_numbers(lines):
    """Читает строки и преобразует все найденные значения в числа."""
    values = []
    for line in lines:
        for word in line.split():
            values.append(stats.parse_number(word))
    return values


def handle_stats(args):
    """Обрабатывает команду stats и выводит статистические показатели."""
    if args.input is not None:
        with open(args.input, encoding="utf-8-sig") as handle:
            values = read_numbers(handle)
    else:
        numbers = []
        print('Введите числа: ')
        while True:
            text = input()
            if text == '':
                break
            numbers.extend(text.split())

    values = read_numbers(numbers)

    for label, function, form in stats.REPORT:
        value = function(values)
        if value is None:
            print(f"{label}: НЕ СУЩЕСТВУЕТ")
        else:
            print(f"{label}: {value:{form}}")

    return EXIT_OK


def handle_series(args):
    """Обрабатывает команду series и вычисляет сумму выбранного ряда."""
    if args.terms is not None:
        series.check_terms(args.terms)
    else:
        series.check_eps(args.eps)

    term, formula = series.FORMULAS[args.func]

    if args.terms is not None:
        count = args.terms
        result = series.sum_by_count(term, count)
    else:
        result, count = series.sum_by_eps(term, args.eps)

    print(formula)
    print(f"Слагаемых: {count}")
    print(f"Сумма ряда: {result:.{series.DIGITS}f}")

    return EXIT_OK


def handle_integrate(args):
    """Обрабатывает команду integrate и выводит результат интегрирования."""
    integration.check_params(args.func, args.start, args.end, args.steps)
    function, formula, _, _, _ = integration.FUNCTIONS[args.func]
    result = integration.integral(function, args.start, args.end, args.steps)
    print(formula)
    print(f"Значение интеграла: {result:.{integration.DIGITS}f}")

    return EXIT_OK


def measure(name, operation, parameters):
    """Выполняет операцию, измеряет её время и возвращает результат."""
    start = time.perf_counter()
    result = operation(*parameters)
    elapsed = time.perf_counter() - start
    print(f"Время операции {name}: {elapsed:.6f} с", file=sys.stderr)
    return result


def read_array(path):
    """Читает массив целых чисел из файла или с клавиатуры."""
    if path is not None:
        try:
            with open(path, encoding="utf-8-sig") as handle:
                text = handle.read()
        except UnicodeDecodeError:
            raise ValueError(f"файл не в кодировке UTF-8: {path}") from None
    else:
        lines = []
        print("Введите числа (пустая строка — конец ввода):", file=sys.stderr, flush=True)
        while True:
            try:
                line = input()
            except EOFError:
                break
            if line.strip() == "":
                break
            lines.append(line)
        text = " ".join(lines)

    words = text.replace(",", " ").split()
    values = []

    for word in words:
        try:
            values.append(int(word))
        except ValueError:
            raise ValueError(f"{word} не является целым числом") from None

    if not arrays.check_count(len(values)):
        raise ValueError(f"количество элементов вне диапазона 1..{arrays.MAX_COUNT}")

    if not arrays.check_values(values):
        raise ValueError(f"значение вне диапазона {arrays.MIN_VALUE}..{arrays.MAX_VALUE}")

    return values


def write_array(values, path):
    """Записывает элементы массива в файл одной строкой."""
    try:
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(" ".join(str(x) for x in values) + "\n")
    except OSError:
        raise ValueError(f"не удалось записать файл: {path}") from None


def output_array(values, path):
    """Выводит массив на экран или записывает его в файл."""
    if path is not None:
        write_array(values, path)
        print(f"Записано элементов: {len(values)} в файл {path}")
    else:
        print(" ".join(str(x) for x in values))


def handle_fill(args):
    """Обрабатывает команду fill и создаёт массив случайных чисел."""
    if not arrays.check_count(args.count):
        raise ValueError(f"количество элементов вне диапазона 1..{arrays.MAX_COUNT}")

    if not arrays.check_range(args.low, args.high):
        raise ValueError(
            f"границы значений должны лежать в диапазоне "
            f"{arrays.MIN_VALUE}..{arrays.MAX_VALUE}, min <= max"
        )

    values = measure(
        "fill", arrays.fill,
        [args.count, args.low, args.high, args.seed]
    )

    output_array(values, args.output)
    return EXIT_OK


def handle_sort(args):
    """Обрабатывает команду sort и сортирует массив выбранным методом."""
    values = read_array(args.input)
    method = sorting.METHODS[args.method]
    descending = (args.order == "desc")

    measure(f"sort ({args.method})", method, [values, descending])
    output_array(values, args.output)
    print("Массив отсортирован.")
    return EXIT_OK


def handle_search(args):
    """Обрабатывает команду search и выполняет бинарный поиск."""
    if abs(args.value) > arrays.MAX_SEARCH:
        raise ValueError(f"модуль искомого числа больше {arrays.MAX_SEARCH}")

    values = read_array(args.input)

    if not arrays.is_sorted_asc(values):
        raise ValueError("массив не упорядочен по возрастанию")

    index = measure("search", arrays.binary_search, [values, args.value])

    if index is None:
        print(f"Значение {args.value} не найдено.")
        return EXIT_DATA_ERROR
    print(f"Значение {args.value} имеет элемент с индексом {index + 1}.")
    return EXIT_OK

def handle_select(args):
    values = read_array(args.input)

    result = measure(
        "select",
        selection.statistic,
        [values, args.rank, args.seed]
    )

    print(f"Значение порядковой статистики: {result}")
    return EXIT_OK

def handle_shuffle(args):
    values = read_array(args.input)

    measure(
        "shuffle",
        arrays.shuffle,
        [values, args.seed]
    )

    output_array(values, args.output)
    print("Массив перемешан.")
    return EXIT_OK

HANDLERS = {
    "solve": handle_solve,
    "stats": handle_stats,
    "series": handle_series,
    "integrate": handle_integrate,
    "fill": handle_fill,
    "sort": handle_sort,
    "search": handle_search,
    "select": handle_select,
    "shuffle": handle_shuffle,
}


def describe_error(error):
    """Формирует понятное текстовое сообщение об ошибке."""
    if isinstance(error, OSError) and error.filename is not None:
        return f"файл не открывается: {error.filename}"
    return str(error)

def main(argv):
    """Запускает программу, обрабатывает команду и возвращает код завершения."""
    parser = cli.build_parser()
    args = parser.parse_args(argv)
    if args.command is None:
        parser.print_help()
        return EXIT_OK
    try:
        return HANDLERS[args.command](args)
    except (ValueError, OSError) as error:
        print(f"ОШИБКА: {describe_error(error)}", file=sys.stderr)
        return EXIT_DATA_ERROR
    except EOFError:
        print("ОШИБКА: ввод прерван", file=sys.stderr)
        return EXIT_DATA_ERROR

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))