import unittest
from pathlib import Path
from solution import find_largest
from solution2 import find_smallest

file = Path(__file__).parent.parent / "inputs" / "input1.txt"


class TestDay1(unittest.TestCase):
    def test_answer(self):
        self.assertEqual(find_largest(file), 60660620, "This answer is wrong")
        print(find_largest(file))

    def test_answer2(self):
        self.assertEqual(find_smallest(file), 506810304, "This answer is wrong")
        print(find_smallest(file))


if __name__ == "__main__":
    unittest.main()
