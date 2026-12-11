import unittest
from pathlib import Path

file = Path(__file__).parent.parent / "inputs" / "input1.txt"


class TestExample(unittest.TestCase):
    def test_always_pass(self):
        self.assertTrue(True)


if __name__ == "__main__":
    unittest.main()
