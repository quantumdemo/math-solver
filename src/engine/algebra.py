from src.utils.formatting import format_solution
from sympy import sympify, solve as sympy_solve, symbols, Poly
from sympy.core.sympify import SympifyError

def solve(problem):
    """
    Solves a simple linear algebra problem step-by-step.
    Assumes the equation is in the form 'f(x) = g(x)' and the variable is 'x'.
    """
    try:
        x = symbols('x')

        if '=' not in problem:
            return "Error: Invalid equation format. Missing '='."

        lhs_str, rhs_str = problem.split('=', 1)

        lhs = sympify(lhs_str)
        rhs = sympify(rhs_str)

        all_symbols = lhs.free_symbols.union(rhs.free_symbols)
        if any(s != x for s in all_symbols):
            return "Error: Invalid mathematical expression in the equation."

        # Get coefficients
        lhs_poly = Poly(lhs, x)
        rhs_poly = Poly(rhs, x)

        lhs_x_coeff = lhs_poly.coeff_monomial(x)
        lhs_const = lhs_poly.coeff_monomial(1)
        rhs_x_coeff = rhs_poly.coeff_monomial(x)
        rhs_const = rhs_poly.coeff_monomial(1)

        steps = [f"Given the equation: {problem}"]

        # Step 1: Move x terms to LHS, constants to RHS
        new_lhs_x = lhs_x_coeff - rhs_x_coeff
        new_rhs_const = rhs_const - lhs_const
        steps.append(f"Move variable terms to one side and constants to the other: {lhs_x_coeff}*x - {rhs_x_coeff}*x = {rhs_const} - {lhs_const}")

        # Step 2: Simplify both sides
        steps.append(f"Simplify both sides: {new_lhs_x}*x = {new_rhs_const}")

        # Step 3: Solve for x
        if new_lhs_x == 0:
            if new_rhs_const == 0:
                final_answer = "Infinite solutions"
            else:
                final_answer = "No solution"
            steps.append(f"The equation results in a contradiction or identity.")
        else:
            final_answer = new_rhs_const / new_lhs_x
            steps.append(f"Divide by the coefficient of x: x = {new_rhs_const} / {new_lhs_x}")
            steps.append(f"The value of x is {final_answer}.")

        return format_solution(
            problem=problem,
            formula="Linear Equation: ax + b = c",
            steps=steps,
            final_answer=str(final_answer)
        )

    except SympifyError:
        return "Error: Invalid mathematical expression in the equation."
    except Exception as e:
        return f"An unexpected error occurred: {e}"
