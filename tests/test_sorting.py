
import unittest
from calc import sorting


class SortingTests(unittest.TestCase):

    def test_all_methods(self):
        """Проверяет работу всех методов сортировки по возрастанию и убыванию."""
        original = [5, 2, 8, 2, -1, 7]
        for name, method in sorting.METHODS.items():
            for descending in [False, True]:
                with self.subTest(method=name, descending=descending):
                    values = original.copy()
                    result = method(values, descending=descending)
                    self.assertIsNone(result)
                    self.assertEqual(
                        values,
                        sorted(original, reverse=descending)
                    )

    def test_single_element(self):
        """Проверяет работу всех сортировок со списком из одного элемента."""
        for name, method in sorting.METHODS.items():
            with self.subTest(method=name):
                values = [5]
                method(values)
                self.assertEqual(values, [5])

    def test_empty_or_ready_order(self):
        """Проверяет работу всех сортировок с уже упорядоченным списком."""
        for name, method in sorting.METHODS.items():
            with self.subTest(method=name):
                values = [1, 2, 3, 4]
                method(values)
                self.assertEqual(values, [1, 2, 3, 4])

    def test_all_cases_both_directions(self):
        """Проверяет все методы сортировки на разных списках в обоих направлениях."""
        cases = [
            [5, 2, 8, 2, -1, 7],
            [1],
            [1, 2, 3, 4],
            [4, 3, 2, 1],
        ]

        for name, method in sorting.METHODS.items():
            for original in cases:
                for descending in [False, True]:
                    with self.subTest(
                        method=name,
                        original=original,
                        descending=descending
                    ):
                        values = original.copy()
                        result = method(values, descending=descending)
                        self.assertIsNone(result)
                        self.assertEqual(
                            values,
                            sorted(original, reverse=descending)
                        )


if __name__ == "__main__":
    unittest.main()
