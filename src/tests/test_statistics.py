import unittest
import sys
from pathlib import Path

# Add the project root to the Python path
project_root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(project_root))

from src.engine import statistics

class TestStatistics(unittest.TestCase):

    def test_solve_simple_list(self):
        problem = "1, 2, 3, 4, 5"
        solution = statistics.solve(problem)
        self.assertIn("Mean = 3.0", solution)
        self.assertIn("Median = 3.0", solution)
        self.assertIn("Mode(s) = No mode", solution)

    def test_solve_list_with_multiple_modes(self):
        problem = "1, 2, 2, 3, 3, 4"
        solution = statistics.solve(problem)
        self.assertIn("Mean = 2.5", solution)
        self.assertIn("Median = 2.5", solution)
        self.assertIn("Mode(s) = 2.0, 3.0", solution)

    def test_solve_invalid_input(self):
        problem = "1, 2, a, 4"
        solution = statistics.solve(problem)
        self.assertIn("Error: Invalid input", solution)

    def test_solve_grouped_data(self):
        problem = "grouped:intervals=0-10,10-20,20-30;frequencies=5,8,2"
        solution = statistics.solve(problem)
        self.assertIn("Mean ≈ 13.00", solution)
        self.assertIn("Modal Class = 10.0-20.0", solution)
        self.assertIn("Median Class = 10.0-20.0", solution)

    def test_solve_invalid_grouped_data(self):
        problem = "grouped:intervals=0-10,10-20;frequencies=5"
        solution = statistics.solve(problem)
        self.assertIn("Error: The number of intervals must match the number of frequencies.", solution)

if __name__ == '__main__':
    unittest.main()
