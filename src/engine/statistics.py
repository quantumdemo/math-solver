from src.utils.formatting import format_solution
import statistics as stats_lib
from collections import Counter

def solve(problem):
    """
    Solves a basic statistics problem for a list of numbers.
    Calculates mean, median, and mode.
    """
    try:
        # Assuming the problem is a comma-separated list of numbers
        numbers = [float(num) for num in problem.split(',')]

        # Calculate Mean
        mean = stats_lib.mean(numbers)
        mean_step = f"Sum all the numbers and divide by the count. Sum = {sum(numbers)}, Count = {len(numbers)}. Mean = {mean}"

        # Calculate Median
        median = stats_lib.median(numbers)
        sorted_numbers = sorted(numbers)
        median_step = f"Sort the numbers and find the middle value. Sorted list: {sorted_numbers}. Median = {median}"

        # Calculate Mode
        counts = Counter(numbers)
        max_count = max(counts.values())
        if max_count == 1:
            mode = "No mode"
            mode_step = "No number appears more than once."
        else:
            modes = [num for num, count in counts.items() if count == max_count]
            mode = ", ".join(map(str, modes))
            mode_step = f"Find the number(s) that appear most frequently. Mode(s) = {mode}"

        steps = [
            f"Given the list of numbers: {numbers}",
            f"1. Mean: {mean_step}",
            f"2. Median: {median_step}",
            f"3. Mode: {mode_step}"
        ]

        final_answer = f"Mean = {mean}, Median = {median}, Mode(s) = {mode}"

        return format_solution(
            problem=problem,
            formula="Basic Statistics (Mean, Median, Mode)",
            steps=steps,
            final_answer=final_answer
        )

    except ValueError:
        return "Error: Invalid input. Please provide a comma-separated list of numbers."
    except Exception as e:
        return f"An unexpected error occurred: {e}"
