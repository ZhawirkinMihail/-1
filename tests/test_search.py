
import unittest
from calc.arrays import binary_search


class SearchTests(unittest.TestCase):

    def test_found(self):
        """Проверяет поиск существующего элемента в списке."""
        values = [1, 2, 3, 4, 5]
        index = binary_search(values, 3)
        self.assertIsNotNone(index)
        self.assertEqual(values[index], 3)

    def test_first_element(self):
        """Проверяет поиск элемента, находящегося в начале списка."""
        values = [1, 2, 3, 4, 5]
        index = binary_search(values, 1)
        self.assertEqual(index, 0)

    def test_not_found(self):
        """Проверяет, что при отсутствии элемента функция возвращает None."""
        values = [1, 2, 3, 4, 5]
        self.assertIsNone(binary_search(values, 10))

    def test_duplicates(self):
        """Проверяет поиск элемента, который встречается в списке несколько раз."""
        values = [1, 2, 2, 2, 3]
        index = binary_search(values, 2)
        self.assertIsNotNone(index)
        self.assertEqual(values[index], 2)

    def test_every_element_found(self):
        """Проверяет поиск каждого элемента в нескольких списках разного размера."""
        for size in range(1, 12):
            values = list(range(-5, -5 + size))
            for value in values:
                with self.subTest(size=size, value=value):
                    index = binary_search(values, value)
                    self.assertIsNotNone(index)
                    self.assertEqual(values[index], value)

    def test_empty_list(self):
        """Проверяет, что поиск в пустом списке возвращает None."""
        self.assertIsNone(binary_search([], 1))


if __name__ == "__main__":
    unittest.main()
