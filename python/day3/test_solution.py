import unittest
from pathlib import Path
from solution import find_squares
from solution2 import find_rotated_squares

file = Path(__file__).parent.parent / "inputs" / "input3.txt"


class TestExample(unittest.TestCase):
    def test_answer(self):
        self.assertEqual(find_squares(file), 273, "This answer is wrong")
        print(find_squares(file))

    def test_answer2(self):
        self.assertEqual(find_rotated_squares(file), 972, "This answer is wrong")
        print(find_rotated_squares(file))


if __name__ == "__main__":
    unittest.main()
