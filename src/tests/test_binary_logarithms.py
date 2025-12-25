import unittest
import sys
from pathlib import Path

# Add the project root to the Python path
project_root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(project_root))

from src.engine import binary_logarithms

class TestBinaryLogarithms(unittest.TestCase):

    def test_solve_simple_logarithm(self):
        problem = "log:expression=log(100, 10)"
        solution = binary_logarithms.solve(problem)
        self.assertIn("Final Answer: 2", solution)

    def test_solve_logarithm_with_expression(self):
        problem = "log:expression=log(16, 2) + log(8, 2)"
        solution = binary_logarithms.solve(problem)
        self.assertIn("Final Answer: 7", solution)

    def test_solve_invalid_parameters(self):
        problem = "log:expression=log(100)"
        solution = binary_logarithms.solve(problem)
        self.assertIn("Error: Invalid mathematical expression", solution)

    def test_solve_invalid_format(self):
        problem = "log-expression=log(100, 10)"
        solution = binary_logarithms.solve(problem)
        self.assertIn("This solver currently only supports logarithm evaluation", solution)

    def test_solve_invalid_expression(self):
        problem = "log:expression=log(a, 10)"
        solution = binary_logarithms.solve(problem)
        self.assertIn("Error: Invalid mathematical expression", solution)

if __name__ == '__main__':
    unittest.main()
