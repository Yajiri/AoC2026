import unittest
from pathlib import Path
from solution import find_next
from solution2 import find_max

file = Path(__file__).parent.parent / "inputs" / "input2.txt"


class TestExample(unittest.TestCase):
    def test_answer(self):
        self.assertEqual(find_next(file), 3600, "This answer is wrong")
        print(find_next(file))

    def test_answer2(self):
        self.assertEqual(find_max(file), 5911, "This answer is wrong")
        print(find_max(file))


if __name__ == "__main__":
    unittest.main()
