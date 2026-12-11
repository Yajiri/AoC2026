import unittest
from pathlib import Path
from solution import sort_file

file = Path(__file__).parent.parent / "inputs" / "input1.txt"

class TestDay1(unittest.TestCase):
    def test_answer(self):
        self.assertEqual(sort_file(file), 60660620, "This answer is wrong")
        print(sort_file(file))

if __name__ == "__main__":
    unittest.main()