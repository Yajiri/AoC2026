import unittest
from pathlib import Path
from solution import find_squares

file = Path(__file__).parent.parent / "inputs" / "input3.txt"


class TestExample(unittest.TestCase):
    def test_answer(self):
        self.assertEqual(find_squares(file), 273, "This answer is wrong")
        print(find_squares(file))

    # def test_answer2(self):
        # self.assertEqual(find_max(file), 5911, "This answer is wrong")
        # print(find_max(file))


if __name__ == "__main__":
    unittest.main()
