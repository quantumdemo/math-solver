import unittest
import sys
from pathlib import Path

# Add the project root to the Python path
project_root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(project_root))

from src.engine import algebra

class TestAlgebra(unittest.TestCase):

    def test_solve_simple_linear_equation(self):
        problem = "2*x + 5 = 15"
        solution = algebra.solve(problem)
        self.assertIn("Final Answer: 5", solution)

    def test_solve_equation_with_x_on_both_sides(self):
        problem = "3*x - 2 = x + 4"
        solution = algebra.solve(problem)
        self.assertIn("Final Answer: 3", solution)

    def test_solve_invalid_equation(self):
        problem = "2*x + 5"
        solution = algebra.solve(problem)
        self.assertIn("Error: Invalid equation format", solution)

    def test_solve_invalid_expression(self):
        problem = "2*x + a = 10"
        solution = algebra.solve(problem)
        self.assertIn("Error: This solver currently only supports equations with a single variable.", solution)

    def test_solve_with_different_variable(self):
        problem = "4*y - 10 = 2"
        solution = algebra.solve(problem)
        self.assertIn("Final Answer: 3", solution)

    def test_solve_quadratic_equation(self):
        problem = "x**2 - 5*x + 6 = 0"
        solution = algebra.solve(problem)
        self.assertIn("Final Answer: 3.0, 2.0", solution)

if __name__ == '__main__':
    unittest.main()
