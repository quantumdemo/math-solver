import unittest
import sys
from pathlib import Path

# Add the project root to the Python path
project_root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(project_root))

from src.engine import trigonometry

class TestTrigonometry(unittest.TestCase):

    def test_solve_sin(self):
        problem = "sin:angle=30"
        solution = trigonometry.solve(problem)
        self.assertIn("Final Answer: 0.5000", solution)

    def test_solve_cos(self):
        problem = "cos:angle=60"
        solution = trigonometry.solve(problem)
        self.assertIn("Final Answer: 0.5000", solution)

    def test_solve_tan(self):
        problem = "tan:angle=45"
        solution = trigonometry.solve(problem)
        self.assertIn("Final Answer: 1.0000", solution)

    def test_solve_invalid_parameters(self):
        problem = "sin:angle=a"
        solution = trigonometry.solve(problem)
        self.assertIn("Error: Invalid parameters", solution)

    def test_solve_unknown_function(self):
        problem = "cot:angle=45"
        solution = trigonometry.solve(problem)
        self.assertIn("Error: Unknown function", solution)

    def test_solve_invalid_format(self):
        problem = "sin-angle=30"
        solution = trigonometry.solve(problem)
        self.assertIn("Error: Invalid problem format", solution)

if __name__ == '__main__':
    unittest.main()
