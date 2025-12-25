from src.utils.formatting import format_solution
from src.utils.expression_parser import get_ast, solve_ast_stepwise

def solve(problem):
    """
    Solves a number systems problem step-by-step using an AST.
    """
    try:
        tree = get_ast(problem)
        if tree is None:
            return "Error: Invalid expression."

        steps, final_answer = solve_ast_stepwise(tree)

        return format_solution(
            problem=problem,
            formula=None,
            steps=steps,
            final_answer=str(final_answer)
        )
    except (TypeError, ValueError) as e:
        return f"Error solving problem: {e}"
    except Exception as e:
        return f"An unexpected error occurred: {e}"
