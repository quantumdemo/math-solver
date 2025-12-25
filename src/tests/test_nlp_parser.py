import unittest
import sys
from pathlib import Path

# Add the project root to the Python path
project_root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(project_root))

from src.utils.nlp_parser import parse_problem

class TestNlpParser(unittest.TestCase):

    def test_parse_geometry_problem(self):
        problem = "what is the area of a square with side 5"
        parsed = parse_problem(problem)
        self.assertEqual(parsed, "square:side=5")

    def test_parse_calculus_problem(self):
        problem = "find the derivative of 3*x**2 + 2*x"
        parsed = parse_problem(problem)
        self.assertEqual(parsed, "differentiate:expression=3*x**2 + 2*x")

    def test_parse_statistics_problem(self):
        problem = "calculate the mean of 1, 2, 3, 4, 5"
        parsed = parse_problem(problem)
        self.assertEqual(parsed, "1,2,3,4,5")

    def test_parse_unstructured_problem(self):
        problem = "2 + 2"
        parsed = parse_problem(problem)
        self.assertEqual(parsed, "2 + 2")

    def test_parse_grouped_data_problem(self):
        problem = "find the mean for grouped data with intervals of 0-10, 10-20 and frequencies of 5, 8"
        parsed = parse_problem(problem)
        self.assertEqual(parsed, "grouped:intervals=0-10,10-20;frequencies=5,8")

    def test_parse_base_conversion_problem(self):
        problem = "convert 1010 from base 2 to base 10"
        parsed = parse_problem(problem)
        self.assertEqual(parsed, "convert:value=1010,from_base=2,to_base=10")

    def test_parse_logarithm_problem(self):
        problem = "what is the log of 100 with base 10"
        parsed = parse_problem(problem)
        self.assertEqual(parsed, "log:expression=log(100, 10)")

    def test_parse_triangle_problem(self):
        problem = "area of a triangle with base 10 and height 5"
        parsed = parse_problem(problem)
        self.assertEqual(parsed, "triangle:base=10,height=5")

if __name__ == '__main__':
    unittest.main()
