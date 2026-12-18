
import unittest
from calc.arrays import shuffle


class ShuffleTests(unittest.TestCase):

    def test_composition(self):
        """Проверяет, что перемешивание не изменяет состав списка и возвращает None."""
        original = [2, 2, -1, 5]
        values = original.copy()
        result = shuffle(values, seed=1)
        self.assertIsNone(result)
        self.assertEqual(sorted(values), sorted(original))

    def test_empty_list(self):
        """Проверяет работу перемешивания с пустым списком."""
        values = []
        result = shuffle(values, seed=1)
        self.assertIsNone(result)
        self.assertEqual(values, [])

    def test_single_element(self):
        """Проверяет, что список из одного элемента не изменяется."""
        values = [10]
        shuffle(values, seed=1)
        self.assertEqual(values, [10])

    def test_equal_values(self):
        """Проверяет перемешивание списка, состоящего из одинаковых значений."""
        values = [5, 5, 5, 5]
        shuffle(values, seed=1)
        self.assertEqual(values, [5, 5, 5, 5])

    def test_reproducibility(self):
        """Проверяет, что одинаковое начальное значение seed даёт одинаковый результат."""
        first = [1, 2, 3, 4, 5]
        second = [1, 2, 3, 4, 5]
        shuffle(first, seed=10)
        shuffle(second, seed=10)
        self.assertEqual(first, second)

    def test_length(self):
        """Проверяет, что после перемешивания количество элементов не меняется."""
        values = [1, 2, 3, 4, 5]
        old_length = len(values)
        shuffle(values)
        self.assertEqual(len(values), old_length)

    def test_duplicates(self):
        """Проверяет, что после перемешивания сохраняются все элементы, включая повторы."""
        values = [2, 2, 3, 3, 5, -1]
        original = values.copy()
        shuffle(values, seed=1)
        self.assertCountEqual(values, original)


if __name__ == "__main__":
    unittest.main()
