from src.utils.formatting import format_solution
from sympy import sympify, solve as sympy_solve, symbols, Poly
from sympy.core.sympify import SympifyError

def _solve_linear(problem, variable, lhs, rhs):
    lhs_poly = Poly(lhs, variable)
    rhs_poly = Poly(rhs, variable)

    lhs_var_coeff = lhs_poly.coeff_monomial(variable)
    lhs_const = lhs_poly.coeff_monomial(1)
    rhs_var_coeff = rhs_poly.coeff_monomial(variable)
    rhs_const = rhs_poly.coeff_monomial(1)

    steps = [f"Given the equation: {problem}"]

    new_lhs_var = lhs_var_coeff - rhs_var_coeff
    new_rhs_const = rhs_const - lhs_const
    steps.append(f"Move variable terms to one side and constants to the other: {lhs_var_coeff}*{variable} - {rhs_var_coeff}*{variable} = {rhs_const} - {lhs_const}")
    steps.append(f"Simplify both sides: {new_lhs_var}*{variable} = {new_rhs_const}")

    if new_lhs_var == 0:
        final_answer = "Infinite solutions" if new_rhs_const == 0 else "No solution"
        steps.append("The equation results in a contradiction or identity.")
    else:
        final_answer = new_rhs_const / new_lhs_var
        steps.append(f"Divide by the coefficient of the variable: {variable} = {new_rhs_const} / {new_lhs_var}")
        steps.append(f"The value of {variable} is {final_answer}.")

    return f"Linear Equation: a*{variable} + b = c", steps, str(final_answer)

def _solve_quadratic(problem, variable, lhs, rhs):
    # Rearrange to ax^2 + bx + c = 0
    equation = lhs - rhs
    poly = Poly(equation, variable)

    a = poly.coeff_monomial(variable**2)
    b = poly.coeff_monomial(variable)
    c = poly.coeff_monomial(1)

    steps = [
        f"Given the equation: {problem}",
        f"Rearrange into the form a*{variable}² + b*{variable} + c = 0: {equation} = 0",
        f"Identify coefficients: a={a}, b={b}, c={c}",
        "Apply the quadratic formula: x = [-b ± sqrt(b²-4ac)] / (2a)",
    ]

    discriminant = b**2 - 4*a*c
    if discriminant < 0:
        final_answer = "No real solutions"
        steps.append("The discriminant is negative, so there are no real solutions.")
    else:
        sol1 = (-b + discriminant**0.5) / (2*a)
        sol2 = (-b - discriminant**0.5) / (2*a)
        final_answer = f"{sol1}, {sol2}"
        steps.append(f"Calculate the solutions: {variable}₁ = {sol1}, {variable}₂ = {sol2}")

    return f"Quadratic Equation: a*{variable}² + b*{variable} + c = 0", steps, final_answer


def solve(problem):
    """
    Solves linear and quadratic algebra problems step-by-step with a dynamic variable.
    """
    try:
        if '=' not in problem:
            return "Error: Invalid equation format. Missing '='."

        lhs_str, rhs_str = problem.split('=', 1)

        lhs = sympify(lhs_str)
        rhs = sympify(rhs_str)

        all_symbols = lhs.free_symbols.union(rhs.free_symbols)
        if len(all_symbols) > 1:
            return "Error: This solver currently only supports equations with a single variable."
        if not all_symbols:
             return "Error: No variable found in the equation."

        variable = all_symbols.pop()

        # Determine if the equation is linear or quadratic
        equation = lhs - rhs
        degree = Poly(equation, variable).degree()

        if degree == 1:
            formula, steps, final_answer = _solve_linear(problem, variable, lhs, rhs)
        elif degree == 2:
            formula, steps, final_answer = _solve_quadratic(problem, variable, lhs, rhs)
        else:
            return "Error: This solver only supports linear and quadratic equations."

        return format_solution(
            problem=problem,
            formula=formula,
            steps=steps,
            final_answer=final_answer
        )

    except SympifyError:
        return "Error: Invalid mathematical expression in the equation."
    except Exception as e:
        return f"An unexpected error occurred: {e}"
