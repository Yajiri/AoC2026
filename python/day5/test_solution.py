import unittest
from pathlib import Path
from solution import sum

file = Path(__file__).parent.parent / "inputs" / "input5.txt"


class TestExample(unittest.TestCase):
    def test_answer(self):
        self.assertEqual(sum(file), 25836, "This answer is wrong")
        print(sum(file))


if __name__ == "__main__":
    unittest.main()
