import unittest
from modules.buffering_caching import BufferingCaching


class TestBufferingCaching(unittest.TestCase):

    def setUp(self):
        self.simulator = BufferingCaching()

    def test_add_to_buffer(self):
        self.simulator.add_to_buffer("FileA")
        self.assertEqual(self.simulator.buffer, ["FileA"])

    def test_process_buffer(self):
        self.simulator.add_to_buffer("FileA")
        result = self.simulator.process_buffer()

        self.assertEqual(result, "Processed: FileA")
        self.assertEqual(self.simulator.buffer, [])

    def test_empty_buffer(self):
        result = self.simulator.process_buffer()
        self.assertEqual(result, "Buffer is empty.")

    def test_add_to_cache(self):
        self.simulator.add_to_cache("FileA", "Student Records")

        self.assertEqual(
            self.simulator.cache["FileA"],
            "Student Records"
        )

    def test_cache_hit(self):
        self.simulator.add_to_cache("FileA", "Student Records")
        result = self.simulator.access_cache("FileA")

        self.assertIn("Cache HIT", result)
        self.assertEqual(self.simulator.cache_hits, 1)

    def test_cache_miss(self):
        result = self.simulator.access_cache("FileB")

        self.assertIn("Cache MISS", result)
        self.assertEqual(self.simulator.cache_misses, 1)

    def test_hit_ratio(self):
        self.simulator.add_to_cache("FileA", "Student Records")

        self.simulator.access_cache("FileA")
        self.simulator.access_cache("FileA")
        self.simulator.access_cache("FileB")

        self.assertAlmostEqual(self.simulator.hit_ratio(), 2 / 3)

    def test_miss_ratio(self):
        self.simulator.add_to_cache("FileA", "Student Records")

        self.simulator.access_cache("FileA")
        self.simulator.access_cache("FileB")

        self.assertAlmostEqual(self.simulator.miss_ratio(), 1 / 2)


if __name__ == "__main__":
    unittest.main()