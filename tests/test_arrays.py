
import unittest
from calc.arrays import shuffle


class ShuffleTests(unittest.TestCase):

    def test_composition(self):
        original = [2, 2, -1, 5]
        values = original[:]

        result = shuffle(values, seed=1)

        self.assertIsNone(result)
        self.assertEqual(sorted(values), sorted(original))

    def test_empty_list(self):
        values = []
        self.assertIsNone(shuffle(values, seed=1))
        self.assertEqual(values, [])

    def test_single_element(self):
        values = [10]
        shuffle(values, seed=1)
        self.assertEqual(values, [10])

    def test_equal_values(self):
        values = [5, 5, 5, 5]
        shuffle(values, seed=1)
        self.assertEqual(values, [5, 5, 5, 5])

    def test_reproducibility(self):
        first = [1, 2, 3, 4, 5, 6]
        second = [1, 2, 3, 4, 5, 6]

        shuffle(first, seed=10)
        shuffle(second, seed=10)

        self.assertEqual(first, second)

    def test_length(self):
        values = [1, 2, 3, 4, 5]
        original_length = len(values)

        shuffle(values)

        self.assertEqual(len(values), original_length)

    def test_duplicates(self):
        original = [2, 2, 3, 3, 5, -1]
        values = original[:]

        shuffle(values, seed=5)

        self.assertCountEqual(values, original)


if __name__ == "__main__":
    unittest.main()
