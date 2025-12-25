import unittest
import sys
from pathlib import Path

# Add the project root to the Python path
project_root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(project_root))

from src.engine import number_systems

class TestNumberSystems(unittest.TestCase):

    def test_solve_simple_arithmetic(self):
        problem = "2 + 2"
        solution = number_systems.solve(problem)
        self.assertIn("Final Answer: 4", solution)
        self.assertIn("Steps:", solution)

    def test_solve_complex_arithmetic(self):
        problem = "(10 * 2) / 4"
        solution = number_systems.solve(problem)
        self.assertIn("Final Answer: 5.0", solution)
        self.assertIn("Steps:", solution)

    def test_solve_invalid_expression(self):
        problem = "2 + a"
        solution = number_systems.solve(problem)
        self.assertIn("Error: Invalid expression", solution)

    def test_solve_with_powers(self):
        problem = "2 ** 3"
        solution = number_systems.solve(problem)
        self.assertIn("Final Answer: 8", solution)
        self.assertIn("Steps:", solution)

    def test_solve_base_conversion(self):
        problem = "convert:value=10,from_base=10,to_base=2"
        solution = number_systems.solve(problem)
        self.assertIn("Final Answer: 1010", solution)
        self.assertIn("Steps:", solution)

    def test_solve_invalid_conversion_input(self):
        problem = "convert:value=10,from_base=10"
        solution = number_systems.solve(problem)
        self.assertIn("Error: Invalid parameters for base conversion", solution)

if __name__ == '__main__':
    unittest.main()
