
import unittest
from calc.selection import statistic


class StatisticTests(unittest.TestCase):

    def test_example(self):
        """Проверяет поиск элементов с разными порядковыми номерами на примере."""
        values = [12, 71, 35, 80, 61, 50, 87, 11, 20]
        self.assertEqual(statistic(values.copy(), 1, seed=1), 11)
        self.assertEqual(statistic(values.copy(), 4, seed=1), 35)
        self.assertEqual(statistic(values.copy(), 9, seed=1), 87)

    def test_duplicates(self):
        """Проверяет поиск элемента в списке с повторяющимися значениями."""
        self.assertEqual(statistic([5, 2, 2, 9], 2), 2)

    def test_single_element(self):
        """Проверяет поиск элемента в списке из одного числа."""
        self.assertEqual(statistic([10], 1), 10)

    def test_negative_values(self):
        """Проверяет поиск минимального и максимального элементов среди отрицательных и положительных чисел."""
        values = [-5, -10, 0, 3, -2]
        self.assertEqual(statistic(values.copy(), 1), -10)
        self.assertEqual(statistic(values.copy(), 5), 3)

    def test_sorted_values(self):
        """Проверяет поиск элементов в уже отсортированном списке."""
        values = [1, 2, 3, 4, 5]
        for k in range(1, 6):
            with self.subTest(k=k):
                self.assertEqual(statistic(values.copy(), k), k)

    def test_reverse_values(self):
        """Проверяет поиск элементов в списке, отсортированном в обратном порядке."""
        values = [5, 4, 3, 2, 1]
        for k in range(1, 6):
            with self.subTest(k=k):
                self.assertEqual(statistic(values.copy(), k), k)

    def test_all_ranks(self):
        """Проверяет поиск всех порядковых элементов при разных значениях seed и сохранение состава списка."""
        original = [5, -1, 2, 2]
        for seed in [1, 2, 3, 10]:
            for k in range(1, len(original) + 1):
                with self.subTest(seed=seed, k=k):
                    values = original.copy()
                    result = statistic(values, k, seed=seed)
                    self.assertEqual(result, sorted(original)[k - 1])
                    self.assertCountEqual(values, original)

    def test_equal_values(self):
        """Проверяет поиск элемента в списке, состоящем из одинаковых чисел."""
        self.assertEqual(statistic([7, 7, 7, 7], 2), 7)

    def test_empty_values(self):
        """Проверяет, что при передаче пустого списка возникает ошибка ValueError."""
        with self.assertRaises(ValueError):
            statistic([], 1)

    def test_invalid_k(self):
        """Проверяет, что при передаче неправильного порядкового номера возникает ошибка ValueError."""
        for k in [0, -1, 10, 1.5, True]:
            with self.subTest(k=k):
                with self.assertRaises(ValueError):
                    statistic([1, 2, 3], k)


if __name__ == "__main__":
    unittest.main()