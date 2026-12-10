import argparse
 
from calc import arrays, integration, series, sorting, selection
 
def build_parser():
    parser = argparse.ArgumentParser(
        prog="mathtool",
        description="mathtool — расчёты над уравнениями и числовыми последовательностями",
        allow_abbrev=False,
    )
    commands = parser.add_subparsers(dest="command", title="команды")
 
    solve = commands.add_parser(
        "solve", help="решение уравнения A*x^2 + B*x + C = 0",
        description="Решение уравнения A*x^2 + B*x + C = 0. "
                    "Без параметров коэффициенты запрашиваются с клавиатуры.",
        allow_abbrev=False)
    solve.add_argument("-a", type=int, help="коэффициент A: целое, по модулю не более 10000")
    solve.add_argument("-b", type=int, help="коэффициент B: целое, по модулю не более 10000")
    solve.add_argument("-c", type=int, help="коэффициент C: целое, по модулю не более 10000")
 
    stats = commands.add_parser(
        "stats", help="показатели числовой последовательности",
        description="Чтение чисел (не более 20) и вывод показателей последовательности.",
        allow_abbrev=False)
    stats.add_argument("--input", help="файл с числами; без него числа читаются "
                                       "со стандартного ввода")
 
    ser = commands.add_parser(
        "series", help="сумма знакочередующегося ряда",
        description="Сумма ряда: остановка по количеству слагаемых или по точности.",
        allow_abbrev=False)
    ser.add_argument("--func", required=True, choices=sorted(series.FORMULAS),
                     help="какой ряд суммировать")
    group = ser.add_mutually_exclusive_group(required=True)
    group.add_argument("--terms", type=int,
                       help="сколько слагаемых сложить: целое от 1 до 10000")
    group.add_argument("--eps", type=float,
                       help="считать, пока слагаемое по модулю не станет меньше eps; "
                            "0 < eps <= 0.0001")
 
    integ = commands.add_parser(
        "integrate", help="численное интегрирование (левые прямоугольники)",
        description="Значение интеграла методом левых прямоугольников.",
        allow_abbrev=False)
    integ.add_argument("--func", required=True, choices=sorted(integration.FUNCTIONS),
                       help="какую функцию интегрировать")
    integ.add_argument("--from", dest="start", type=float, required=True,
                       help="нижний предел интегрирования")
    integ.add_argument("--to", dest="end", type=float, required=True,
                       help="верхний предел интегрирования, больше нижнего")
    integ.add_argument("--steps", type=int, required=True,
                       help="число прямоугольников: целое от 1 до 100000")

    fill = commands.add_parser(
        "fill", help="создать массив случайных целых чисел",
        description="Генерация массива случайных целых чисел (вывод на экран или в файл).",
        allow_abbrev=False)
    fill.add_argument("-c", "--count", type=int, required=True,
                      help=f"количество элементов: от 1 до {arrays.MAX_COUNT}")
    fill.add_argument("--min", dest="low", type=int, default=arrays.MIN_VALUE,
                      help=f"нижняя граница значений; по умолчанию {arrays.MIN_VALUE}")
    fill.add_argument("--max", dest="high", type=int, default=arrays.MAX_VALUE,
                      help=f"верхняя граница значений; по умолчанию {arrays.MAX_VALUE}")
    fill.add_argument("--seed", type=int, default=None,
                      help="начальное значение генератора (для повторяемости)")
    fill.add_argument("-o", "--output", help="файл для массива; без него вывод на экран")

    sort = commands.add_parser(
        "sort", help="сортировка массива целых чисел",
        description="Сортировка массива: пузырьком, выбором, вставками или подсчётом.",
        allow_abbrev=False)
    sort.add_argument("-m", "--method", required=True, choices=sorted(sorting.METHODS),
                      help="метод сортировки")
    sort.add_argument("--order", choices=["asc", "desc"], default="asc",
                      help="asc — по возрастанию, desc — по убыванию; по умолчанию asc")
    sort.add_argument("-i", "--input", help="файл с массивом; без него ввод с клавиатуры")
    sort.add_argument("-o", "--output", help="файл для результата; без него вывод на экран")

    search = commands.add_parser(
        "search", help="двоичный поиск значения в упорядоченном массиве",
        description="Двоичный поиск числа в массиве, упорядоченном по возрастанию.",
        allow_abbrev=False)
    search.add_argument("-v", "--value", type=int, required=True,
                        help=f"искомое целое число, по модулю не более {arrays.MAX_SEARCH}")
    search.add_argument("-i", "--input",
                        help="файл с массивом по возрастанию; без него ввод с клавиатуры")

    select = commands.add_parser(
        "select",
        help="поиск k-й порядковой статистики",
        allow_abbrev=False
    )

    select.add_argument(
        "-k", "--rank",
        dest="rank",
        type=int,
        required=True,
        help="номер порядковой статистики"
    )

    select.add_argument(
        "-i", "--input",
        help="файл с массивом; без него ввод с клавиатуры"
    )

    select.add_argument(
        "--seed",
        type=int,
        default=None,
        help="начальное значение генератора"
    )

    shuffle = commands.add_parser(
        "shuffle",
        help="перемешивание массива",
        allow_abbrev=False
    )

    shuffle.add_argument(
        "-i", "--input",
        help="файл с массивом; без него ввод с клавиатуры"
    )

    shuffle.add_argument(
        "--seed",
        type=int,
        default=None,
        help="начальное значение генератора"
    )

    shuffle.add_argument(
        "-o", "--output",
        help="файл для результата"
    )

    return parser
 