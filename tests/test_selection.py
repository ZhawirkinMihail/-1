import unittest
from calc.selection import statistic


class StatisticTests(unittest.TestCase):

    def test_example(self):
        values = [12, 71, 35, 80, 61, 50, 87, 11, 20]

        self.assertEqual(statistic(values[:], 1, seed=1), 11)
        self.assertEqual(statistic(values[:], 4, seed=1), 35)
        self.assertEqual(statistic(values[:], 9, seed=1), 87)

    def test_duplicates(self):
        values = [5, 2, 2, 9]
        self.assertEqual(statistic(values, 2, seed=1), 2)

    def test_single_element(self):
        self.assertEqual(statistic([10], 1), 10)

    def test_negative_values(self):
        values = [-5, -10, 0, 3, -2]
        self.assertEqual(statistic(values[:], 1), -10)
        self.assertEqual(statistic(values[:], 5), 3)

    def test_sorted_values(self):
        values = [1, 2, 3, 4, 5]
        for k in range(1, 6):
            with self.subTest(k=k):
                self.assertEqual(statistic(values[:], k), k)

    def test_reverse_values(self):
        values = [5, 4, 3, 2, 1]
        for k in range(1, 6):
            with self.subTest(k=k):
                self.assertEqual(statistic(values[:], k), k)

    def test_all_ranks(self):
        original = [5, -1, 2, 2]

        for seed in [1, 2, 3, 10]:
            for k in range(1, len(original) + 1):
                with self.subTest(seed=seed, k=k):
                    values = original[:]
                    result = statistic(values, k, seed=seed)

                    self.assertEqual(
                        result,
                        sorted(original)[k - 1]
                    )

                    self.assertEqual(
                        sorted(values),
                        sorted(original)
                    )

    def test_equal_values(self):
        values = [7, 7, 7, 7]
        self.assertEqual(statistic(values, 2), 7)

    def test_empty_values(self):
        with self.assertRaises(ValueError):
            statistic([], 1)

    def test_invalid_k(self):
        for k in [0, -1, 10, 1.5, True]:
            with self.subTest(k=k):
                with self.assertRaises(ValueError):
                    statistic([1, 2, 3], k)


if __name__ == "__main__":
    unittest.main()