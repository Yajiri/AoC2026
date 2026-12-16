import unittest
from pathlib import Path
from solution import sum
from solution2 import sum_numbers

file = Path(__file__).parent.parent / "inputs" / "input5.txt"


class TestExample(unittest.TestCase):
    def test_answer(self):
        self.assertEqual(sum(file), 25836, "This answer is wrong")
        print(sum(file))

    def test_answer2(self):
        self.assertEqual(sum_numbers(file), 38417765, "This is wrong")
        print(sum_numbers(file))


if __name__ == "__main__":
    unittest.main()
