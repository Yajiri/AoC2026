import unittest
from pathlib import Path
from solution import (
    read_file,
    parse_pairs,
    build_undirected,
    connected_components,
    component_center,
)

file = Path(__file__).parent.parent / "inputs" / "input6.txt"


class TestExample(unittest.TestCase):
    def test_answer(self):
        lines = read_file(file)
        mapping = parse_pairs(lines)
        graph = build_undirected(mapping)

        comps = connected_components(graph)
        main_comp = max(comps, key=len)

        center_node, ecc = component_center(graph, main_comp)
        self.assertEqual(center_node, 513, "This answer is wrong")
        print(center_node)


if __name__ == "__main__":
    unittest.main()
