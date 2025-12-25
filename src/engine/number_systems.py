from src.utils.formatting import format_solution
from src.utils.expression_parser import get_ast, solve_ast_stepwise

def _solve_base_conversion(params):
    try:
        value = params['value']
        from_base = int(params['from_base'])
        to_base = int(params['to_base'])

        # Step 1: Convert the number to base 10
        decimal_value = int(str(value), from_base)
        steps = [f"Given the number {value} in base {from_base}."]
        if from_base != 10:
            steps.append(f"Convert {value} (base {from_base}) to a decimal (base 10) number: {decimal_value}.")

        # Step 2: Convert the decimal number to the target base
        if to_base == 10:
            final_answer = str(decimal_value)
            steps.append(f"The number in base 10 is {final_answer}.")
        else:
            if to_base == 2:
                final_answer = bin(decimal_value)[2:]
            elif to_base == 8:
                final_answer = oct(decimal_value)[2:]
            elif to_base == 16:
                final_answer = hex(decimal_value)[2:].upper()
            else:
                # Manual conversion for other bases
                if decimal_value == 0:
                    final_answer = '0'
                else:
                    digits = []
                    temp_val = decimal_value
                    while temp_val > 0:
                        rem = temp_val % to_base
                        digits.insert(0, str(rem))
                        temp_val //= to_base
                    final_answer = "".join(digits)
            steps.append(f"Convert the decimal number {decimal_value} to base {to_base}: {final_answer}.")

        problem_title = f"Convert {value} from base {from_base} to base {to_base}"
        return problem_title, "Number Base Conversion", steps, final_answer

    except (KeyError, ValueError):
        return None, None, None, "Error: Invalid parameters for base conversion. Please provide 'value', 'from_base', and 'to_base'."

def solve(problem):
    """
    Solves a number systems problem, including arithmetic with powers and base conversions.
    """
    if problem.startswith('convert:'):
        try:
            params_part = problem.split(':', 1)[1]
            params = dict(param.split('=') for param in params_part.split(','))
            problem_title, formula, steps, final_answer = _solve_base_conversion(params)

            if not steps:
                return final_answer # Error message

            return format_solution(
                problem=problem_title,
                formula=formula,
                steps=steps,
                final_answer=final_answer
            )
        except ValueError:
            return "Error: Invalid problem format for conversion."
        except Exception as e:
            return f"An unexpected error occurred: {e}"

    try:
        tree = get_ast(problem)
        if tree is None:
            return "Error: Invalid expression."

        steps, final_answer = solve_ast_stepwise(tree)

        return format_solution(
            problem=problem,
            formula="Arithmetic Expression",
            steps=steps,
            final_answer=str(final_answer)
        )
    except (TypeError, ValueError) as e:
        return f"Error solving problem: {e}"
    except Exception as e:
        return f"An unexpected error occurred: {e}"
