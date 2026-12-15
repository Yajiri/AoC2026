import unittest
from pathlib import Path
from solution import filling

file = Path(__file__).parent.parent / "inputs" / "input4.txt"


class TestExample(unittest.TestCase):
    def test_answer(self):
        self.assertEqual(filling(file), 8041, "This answer is wrong")
        print(filling(file))


if __name__ == "__main__":
    unittest.main()
