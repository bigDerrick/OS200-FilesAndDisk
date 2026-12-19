import unittest
from modules.disk_scheduling import DiskScheduling


class TestDiskScheduling(unittest.TestCase):

    def setUp(self):
        self.disk = DiskScheduling()
        self.requests = [82, 170, 43, 140, 24, 16, 190]
        self.head = 50
        self.disk_size = 200

    def test_fcfs(self):
        result = self.disk.fcfs(self.requests, self.head)
        self.assertEqual(result["total_movement"], 642)

    def test_sstf(self):
        result = self.disk.sstf(self.requests, self.head)
        self.assertEqual(result["total_movement"], 208)

    def test_scan(self):
        result = self.disk.scan(
            self.requests, self.head, self.disk_size, "right"
        )
        self.assertEqual(result["total_movement"], 332)

    def test_c_scan(self):
        result = self.disk.c_scan(
            self.requests, self.head, self.disk_size, "right"
        )
        self.assertEqual(result["total_movement"], 391)

    def test_look(self):
        result = self.disk.look(
            self.requests, self.head, "right"
        )
        self.assertEqual(result["total_movement"], 314)


if __name__ == "__main__":
    unittest.main()