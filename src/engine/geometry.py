from src.utils.formatting import format_solution
import math

def _solve_square(params):
    try:
        side = float(params['side'])
        area = side ** 2
        perimeter = 4 * side
        steps = [
            f"Given a square with a side of {side}.",
            f"Area = side * side = {side} * {side} = {area}",
            f"Perimeter = 4 * side = 4 * {side} = {perimeter}"
        ]
        final_answer = f"Area = {area}, Perimeter = {perimeter}"
        return "Area and Perimeter of a Square", "Area = s², Perimeter = 4s", steps, final_answer
    except (KeyError, ValueError):
        return None, None, None, "Error: Invalid parameters for a square. Please provide 'side'."

def _solve_rectangle(params):
    try:
        length = float(params['length'])
        width = float(params['width'])
        area = length * width
        perimeter = 2 * (length + width)
        steps = [
            f"Given a rectangle with a length of {length} and a width of {width}.",
            f"Area = length * width = {length} * {width} = {area}",
            f"Perimeter = 2 * (length + width) = 2 * ({length} + {width}) = {perimeter}"
        ]
        final_answer = f"Area = {area}, Perimeter = {perimeter}"
        return "Area and Perimeter of a Rectangle", "Area = l * w, Perimeter = 2(l + w)", steps, final_answer
    except (KeyError, ValueError):
        return None, None, None, "Error: Invalid parameters for a rectangle. Please provide 'length' and 'width'."

def _solve_circle(params):
    try:
        radius = float(params['radius'])
        area = math.pi * (radius ** 2)
        circumference = 2 * math.pi * radius
        steps = [
            f"Given a circle with a radius of {radius}.",
            f"Area = π * r² = π * {radius}² ≈ {area:.2f}",
            f"Circumference = 2 * π * r = 2 * π * {radius} ≈ {circumference:.2f}"
        ]
        final_answer = f"Area ≈ {area:.2f}, Circumference ≈ {circumference:.2f}"
        return "Area and Circumference of a Circle", "Area = πr², Circumference = 2πr", steps, final_answer
    except (KeyError, ValueError):
        return None, None, None, "Error: Invalid parameters for a circle. Please provide 'radius'."

def solve(problem):
    """
    Solves a basic geometry problem for shapes like squares, rectangles, and circles.
    Expected format: 'shape:param1=value1,param2=value2'
    """
    try:
        shape_part, params_part = problem.split(':', 1)
        shape = shape_part.strip().lower()

        params = dict(param.split('=') for param in params_part.split(','))

def _solve_triangle(params):
    try:
        base = float(params['base'])
        height = float(params['height'])
        area = 0.5 * base * height
        steps = [
            f"Given a triangle with a base of {base} and a height of {height}.",
            f"Area = 0.5 * base * height = 0.5 * {base} * {height} = {area}"
        ]
        final_answer = f"Area = {area}"
        return "Area of a Triangle", "Area = 0.5 * b * h", steps, final_answer
    except (KeyError, ValueError):
        return None, None, None, "Error: Invalid parameters for a triangle. Please provide 'base' and 'height'."

def solve(problem):
    """
    Solves a basic geometry problem for shapes like squares, rectangles, and circles.
    Expected format: 'shape:param1=value1,param2=value2'
    """
    try:
        shape_part, params_part = problem.split(':', 1)
        shape = shape_part.strip().lower()

        params = dict(param.split('=') for param in params_part.split(','))

        solvers = {
            'square': _solve_square,
            'rectangle': _solve_rectangle,
            'circle': _solve_circle,
            'triangle': _solve_triangle,
        }

        solver = solvers.get(shape)

        if not solver:
            return "Error: Unknown shape. Supported shapes are 'square', 'rectangle', 'circle', and 'triangle'."

        problem_title, formula, steps, final_answer = solver(params)

        if not steps:
            return final_answer # This will be an error message from the solver

        return format_solution(
            problem=f"{problem_title} for '{problem}'",
            formula=formula,
            steps=steps,
            final_answer=final_answer
        )
    except ValueError:
        return "Error: Invalid problem format. Expected format: 'shape:param1=value1,param2=value2'"
    except Exception as e:
        return f"An unexpected error occurred: {e}"
