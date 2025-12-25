import unittest
import sys
from pathlib import Path

# Add the project root to the Python path
project_root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(project_root))

from src.engine import geometry

class TestGeometry(unittest.TestCase):

    def test_solve_square(self):
        problem = "square:side=5"
        solution = geometry.solve(problem)
        self.assertIn("Area = 25.0", solution)
        self.assertIn("Perimeter = 20.0", solution)

    def test_solve_rectangle(self):
        problem = "rectangle:length=4,width=6"
        solution = geometry.solve(problem)
        self.assertIn("Area = 24.0", solution)
        self.assertIn("Perimeter = 20.0", solution)

    def test_solve_circle(self):
        problem = "circle:radius=3"
        solution = geometry.solve(problem)
        self.assertIn("Area ≈ 28.27", solution)
        self.assertIn("Circumference ≈ 18.85", solution)

    def test_solve_invalid_parameters(self):
        problem = "square:side=a"
        solution = geometry.solve(problem)
        self.assertIn("Error: Invalid parameters for a square", solution)

    def test_solve_unknown_shape(self):
        problem = "pentagon:side=5"
        solution = geometry.solve(problem)
        self.assertIn("Error: Unknown shape", solution)

    def test_solve_triangle(self):
        problem = "triangle:base=10,height=5"
        solution = geometry.solve(problem)
        self.assertIn("Area = 25.0", solution)

    def test_solve_invalid_format(self):
        problem = "square-side=5"
        solution = geometry.solve(problem)
        self.assertIn("Error: Invalid problem format", solution)

if __name__ == '__main__':
    unittest.main()
