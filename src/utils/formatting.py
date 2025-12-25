def format_solution(problem, formula, steps, final_answer):
    """
    Formats the solution in a clear and structured way.
    """
    formatted_solution = f"Problem: {problem}\n\n"
    if formula:
        formatted_solution += f"Formula: {formula}\n\n"

    formatted_solution += "Steps:\n"
    for i, step in enumerate(steps, 1):
        formatted_solution += f"{i}. {step}\n"

    formatted_solution += f"\nFinal Answer: {final_answer}\n"

    return formatted_solution
