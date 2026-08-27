import unittest
from regex_sampler import sample

class Tests(unittest.TestCase):
    def test_limit_and_offsets(self):
        rows = sample(r"\d+", "a12 b34", 1)
        self.assertEqual(rows, [{"match": "12", "start": 1, "end": 3, "groups": []}])

if __name__ == "__main__":
    unittest.main()
