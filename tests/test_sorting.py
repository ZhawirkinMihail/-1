
import unittest
from calc import sorting


class SortingTests(unittest.TestCase):

    def test_all_methods(self):
        original = [5, 2, 8, 2, -1, 7]

        for name, method in sorting.METHODS.items():
            for descending in [False, True]:
                with self.subTest(
                    method=name,
                    descending=descending
                ):
                    values = original[:]

                    result = method(values, descending)

                    expected = sorted(
                        original,
                        reverse=descending
                    )

                    self.assertIsNone(result)
                    self.assertEqual(values, expected)

    def test_single_element(self):
        for name, method in sorting.METHODS.items():
            with self.subTest(method=name):
                values = [5]
                method(values, False)
                self.assertEqual(values, [5])

    def test_empty_or_ready_order(self):
        for name, method in sorting.METHODS.items():
            with self.subTest(method=name):
                values = [1, 2, 3, 4]
                method(values, False)
                self.assertEqual(values, [1, 2, 3, 4])


if __name__ == "__main__":
    unittest.main()
