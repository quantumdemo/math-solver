import unittest
import sys
from pathlib import Path

# Add the project root to the Python path
project_root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(project_root))

from src.engine import calculus

class TestCalculus(unittest.TestCase):

    def test_solve_simple_polynomial(self):
        problem = "diff:expression=3*x**2 + 2*x + 1"
        solution = calculus.solve(problem)
        self.assertIn("Final Answer: 6*x + 2", solution)

    def test_solve_constant(self):
        problem = "diff:expression=5"
        solution = calculus.solve(problem)
        self.assertIn("Final Answer: 0", solution)

    def test_solve_invalid_expression(self):
        problem = "diff:expression=3*x**a + 2"
        solution = calculus.solve(problem)
        self.assertIn("Error: This solver currently only supports expressions with a single variable.", solution)

    def test_solve_with_different_variable(self):
        problem = "diff:expression=4*t**3 - t**2"
        solution = calculus.solve(problem)
        self.assertIn("Final Answer: 12*t**2 - 2*t", solution)

    def test_solve_invalid_format(self):
        problem = "diff-expression=3*x**2"
        solution = calculus.solve(problem)
        self.assertIn("This solver currently only supports differentiation", solution)

if __name__ == '__main__':
    unittest.main()
