import unittest
from modules.file_allocation import FileAllocation


class TestFileAllocation(unittest.TestCase):

    def test_contiguous_allocation(self):
        disk = FileAllocation(10)

        result = disk.contiguous_allocation("FileA", 3)

        self.assertEqual(
            disk.files["FileA"]["blocks"],
            [0, 1, 2]
        )
        self.assertIn("allocated", result)

    def test_linked_allocation(self):
        disk = FileAllocation(10)

        disk.linked_allocation("FileA", 3)

        self.assertEqual(
            disk.disk[0]["next"], 1
        )
        self.assertEqual(
            disk.disk[1]["next"], 2
        )
        self.assertIsNone(disk.disk[2]["next"])

    def test_indexed_allocation(self):
        disk = FileAllocation(10)

        disk.indexed_allocation("FileA", 3)

        self.assertEqual(
            disk.disk[0]["index"],
            [1, 2, 3]
        )

    def test_insufficient_contiguous_space(self):
        disk = FileAllocation(5)

        disk.disk = ["A", None, "B", None, "C"]

        result = disk.contiguous_allocation("FileD", 2)

        self.assertIn("Not enough consecutive space", result)


if __name__ == "__main__":
    unittest.main()