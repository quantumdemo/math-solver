from src.utils.formatting import format_solution
from sympy import sympify, diff, symbols
from sympy.core.sympify import SympifyError

def _solve_differentiation(params):
    try:
        expression_str = params['expression']

        # Use sympify to parse the expression safely
        expr = sympify(expression_str)

        # Identify the variable
        variables = expr.free_symbols
        if len(variables) > 1:
            return None, None, None, "Error: This solver currently only supports expressions with a single variable."
        if not variables: # Handle constants
            variable = symbols('x') # Dummy variable
        else:
            variable = variables.pop()

        # Differentiate the expression with respect to the variable
        derivative = diff(expr, variable)

        steps = [
            f"Given the expression: f({variable}) = {expression_str}",
            "To find the derivative, we apply the rules of differentiation to each term.",
            f"The power rule of differentiation states that the derivative of {variable}ⁿ is n*{variable}ⁿ⁻¹.",
            "The derivative of a constant is 0.",
            f"Applying these rules, the derivative of f({variable}) is f'({variable}) = {derivative}."
        ]

        final_answer = str(derivative)
        problem_title = f"Differentiate the expression: {expression_str}"

        return problem_title, "Differentiation of a Polynomial", steps, final_answer

    except (KeyError, ValueError):
        return None, None, None, "Error: Invalid parameters. Please provide an 'expression'."
    except SympifyError:
         return None, None, None, "Error: Invalid mathematical expression."

def solve(problem):
    """
    Solves basic differentiation problems for polynomials.
    Expected format: 'diff:expression=...'
    """
    if problem.startswith('diff:'):
        try:
            params_part = problem.split(':', 1)[1]
            params = dict([params_part.split('=', 1)])
            problem_title, formula, steps, final_answer = _solve_differentiation(params)

            if not steps:
                return final_answer # Error message

            return format_solution(
                problem=problem_title,
                formula=formula,
                steps=steps,
                final_answer=final_answer
            )
        except ValueError:
            return "Error: Invalid problem format. Expected 'diff:expression=...'"
        except Exception as e:
            return f"An unexpected error occurred: {e}"

    return "This solver currently only supports differentiation with 'diff:'."
