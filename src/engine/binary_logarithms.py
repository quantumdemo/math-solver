from src.utils.formatting import format_solution
from sympy import sympify, log
from sympy.core.sympify import SympifyError

def _solve_logarithm(params):
    try:
        expression_str = params['expression']

        # Use sympify to parse the expression safely
        expr = sympify(expression_str, locals={'log': log})

        # Evaluate the expression
        result = expr.doit()

        # Check for unevaluated symbols or functions
        if result.has(log) or result.free_symbols:
            return None, None, None, "Error: Invalid mathematical expression."

        steps = [
            f"Given the expression: {expression_str}",
            "To evaluate, we apply the laws of logarithms.",
            f"The fundamental principle of a logarithm is that log(a, b) asks 'to what power must we raise the base (b) to get the number (a)?'",
            f"For example, log(100, 10) = 2 because 10² = 100.",
            f"After evaluating the expression, the result is {result}."
        ]

        final_answer = str(result)
        problem_title = f"Evaluate Logarithmic Expression: {expression_str}"

        return problem_title, "Logarithm Evaluation", steps, final_answer

    except (KeyError, ValueError, IndexError):
        return None, None, None, "Error: Invalid parameters. Please provide an 'expression', e.g., 'expression=log(100,10)'."
    except SympifyError:
         return None, None, None, "Error: Invalid mathematical expression."

def solve(problem):
    """
    Solves problems involving logarithms.
    Expected format: 'log:expression=log(value,base)'
    """
    if problem.startswith('log:'):
        try:
            params_part = problem.split(':', 1)[1]
            params = dict([params_part.split('=', 1)])
            problem_title, formula, steps, final_answer = _solve_logarithm(params)

            if not steps:
                return final_answer # Error message

            return format_solution(
                problem=problem_title,
                formula=formula,
                steps=steps,
                final_answer=final_answer
            )
        except ValueError:
            return "Error: Invalid problem format. Expected 'log:expression=...'"
        except Exception as e:
            return f"An unexpected error occurred: {e}"

    return "This solver currently only supports logarithm evaluation starting with 'log:'."
