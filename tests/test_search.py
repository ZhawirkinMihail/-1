
import unittest
from calc.arrays import binary_search


class SearchTests(unittest.TestCase):

    def test_found(self):
        values = [1, 2, 3, 4, 5]

        index = binary_search(values, 3)

        self.assertIsNotNone(index)
        self.assertEqual(values[index], 3)

    def test_first_element(self):
        values = [1, 2, 3, 4, 5]

        index = binary_search(values, 1)

        self.assertEqual(index, 0)

    def test_not_found(self):
        values = [1, 2, 3, 4, 5]

        self.assertIsNone(binary_search(values, 10))

    def test_duplicates(self):
        values = [1, 2, 2, 2, 3]

        index = binary_search(values, 2)

        self.assertIsNotNone(index)
        self.assertEqual(values[index], 2)

    def test_every_element_found(self):
        for size in range(1, 12):
            values = list(range(-5, -5 + size))
            for target in values:
                with self.subTest(size=size, target=target):
                    index = binary_search(values, target)
                    self.assertIsNotNone(index)
                    self.assertEqual(values[index], target)

    def test_empty_list(self):
        self.assertIsNone(binary_search([], 1))
        
if __name__ == "__main__":
    unittest.main()
