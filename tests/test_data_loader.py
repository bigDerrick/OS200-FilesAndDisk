import unittest
from modules.data_loader import DataLoader


class TestDataLoader(unittest.TestCase):

    def test_load_csv_requests(self):
        requests = DataLoader.load_csv_requests(
            "data/disk_requests.csv"
        )

        self.assertEqual(
            requests,
            [82, 170, 43, 140, 24, 16, 190]
        )

    def test_load_json_config(self):
        data = DataLoader.load_json_config(
            "data/disk_requests.json"
        )

        self.assertEqual(data["head"], 50)
        self.assertEqual(data["disk_size"], 200)
        self.assertEqual(len(data["requests"]), 7)

    def test_load_empty_requests(self):
        data = DataLoader.load_json_config(
            "data/disk_requests_edge.json"
        )

        self.assertEqual(data["requests"], [])


if __name__ == "__main__":
    unittest.main()