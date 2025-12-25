from src.utils.formatting import format_solution
import math

def _solve_trig_ratio(func, params):
    try:
        angle_degrees = float(params['angle'])
        angle_radians = math.radians(angle_degrees)

        if func == 'sin':
            result = math.sin(angle_radians)
            formula = "sin(θ) = Opposite / Hypotenuse"
        elif func == 'cos':
            result = math.cos(angle_radians)
            formula = "cos(θ) = Adjacent / Hypotenuse"
        elif func == 'tan':
            result = math.tan(angle_radians)
            formula = "tan(θ) = Opposite / Adjacent"

        steps = [
            f"Given the angle θ = {angle_degrees}°.",
            f"The trigonometric ratio for {func}(θ) is defined as: {formula}.",
            f"Convert the angle from degrees to radians for calculation: {angle_degrees}° * (π/180) ≈ {angle_radians:.4f} radians.",
            f"Calculate {func}({angle_degrees}°) ≈ {result:.4f}."
        ]

        final_answer = f"{result:.4f}"
        problem_title = f"Calculate {func.capitalize()}({angle_degrees}°)"

        return problem_title, formula, steps, final_answer

    except (KeyError, ValueError):
        return None, None, None, "Error: Invalid parameters. Please provide 'angle' in degrees."

def solve(problem):
    """
    Solves basic trigonometric ratio problems.
    Expected format: 'function:angle=value' (e.g., 'sin:angle=30')
    """
    try:
        func_part, params_part = problem.split(':', 1)
        func = func_part.strip().lower()

        params = dict([params_part.split('=')])

        supported_funcs = ['sin', 'cos', 'tan']

        if func not in supported_funcs:
            return f"Error: Unknown function. Supported functions are {', '.join(supported_funcs)}."

        problem_title, formula, steps, final_answer = _solve_trig_ratio(func, params)

        if not steps:
            return final_answer # Error message

        return format_solution(
            problem=problem_title,
            formula=formula,
            steps=steps,
            final_answer=final_answer
        )
    except ValueError:
        return "Error: Invalid problem format. Expected 'function:angle=value'."
    except Exception as e:
        return f"An unexpected error occurred: {e}"
