import unittest
from algorithms.comparison import Comparison


class TestComparison(unittest.TestCase):

    def test_disk_scheduling_comparison(self):
        comparison = Comparison()

        requests = [82, 170, 43, 140, 24, 16, 190]
        head = 50
        disk_size = 200

        results = comparison.compare_disk_scheduling(
            requests, head, disk_size
        )

        self.assertEqual(len(results), 5)
        self.assertEqual(len(comparison.results), 5)

        movements = [
            result["total_movement"] for result in results
        ]

        self.assertEqual(movements, [642, 208, 332, 391, 314])


if __name__ == "__main__":
    unittest.main()