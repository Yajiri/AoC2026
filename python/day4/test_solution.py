import unittest
from pathlib import Path
from solution import filling
from solution2 import one_line

file = Path(__file__).parent.parent / "inputs" / "input4.txt"


class TestExample(unittest.TestCase):
    def test_answer(self):
        self.assertEqual(filling(file), 8041, "This answer is wrong")
        print(filling(file))

    def test_answer2(self):
        self.assertEqual(one_line(file), 1601, "This answer is wrong")
        print(one_line(file))


if __name__ == "__main__":
    unittest.main()
