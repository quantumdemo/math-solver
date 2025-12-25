from src.utils.formatting import format_solution
import statistics as stats_lib
from collections import Counter

def _solve_grouped_data(params):
    try:
        intervals_str = params['intervals'].split(',')
        frequencies_str = params['frequencies'].split(',')

        if len(intervals_str) != len(frequencies_str):
            return None, None, None, "Error: The number of intervals must match the number of frequencies."

        intervals = []
        for i_str in intervals_str:
            low, high = map(float, i_str.split('-'))
            intervals.append((low, high))

        frequencies = [float(f) for f in frequencies_str]

        steps = ["Given the grouped data:"]
        steps.append("Intervals: " + ", ".join([f"{i[0]}-{i[1]}" for i in intervals]))
        steps.append("Frequencies: " + ", ".join(map(str, frequencies)))

        # Calculate Mean
        midpoints = [(low + high) / 2 for low, high in intervals]
        fx_products = [mid * freq for mid, freq in zip(midpoints, frequencies)]
        sum_fx = sum(fx_products)
        total_freq = sum(frequencies)
        mean = sum_fx / total_freq
        steps.append(f"1. Mean: (Σ(f*x) / Σf) = {sum_fx} / {total_freq} = {mean:.2f}")

        # Find Modal Class
        max_freq = max(frequencies)
        modal_class_index = frequencies.index(max_freq)
        modal_class = f"{intervals[modal_class_index][0]}-{intervals[modal_class_index][1]}"
        steps.append(f"2. Modal Class: The class with the highest frequency ({max_freq}) is {modal_class}.")

        # Find Median Class
        median_pos = total_freq / 2
        cumulative_freq = 0
        median_class = ""
        for i, freq in enumerate(frequencies):
            cumulative_freq += freq
            if cumulative_freq >= median_pos:
                median_class = f"{intervals[i][0]}-{intervals[i][1]}"
                break
        steps.append(f"3. Median Class: The class where the cumulative frequency passes N/2 ({median_pos}) is {median_class}.")

        final_answer = f"Mean ≈ {mean:.2f}, Modal Class = {modal_class}, Median Class = {median_class}"
        problem_title = "Analysis of Grouped Data"

        return problem_title, "Statistics for Grouped Data", steps, final_answer

    except (KeyError, ValueError):
        return None, None, None, "Error: Invalid parameters. Please provide 'intervals' and 'frequencies'."


def solve(problem):
    """
    Solves a statistics problem for both grouped and ungrouped data.
    """
    if problem.startswith('grouped:'):
        try:
            params_part = problem.split(':', 1)[1]
            params = dict(param.split('=') for param in params_part.split(';'))
            problem_title, formula, steps, final_answer = _solve_grouped_data(params)

            if not steps:
                return final_answer # Error message

            return format_solution(
                problem=problem_title,
                formula=formula,
                steps=steps,
                final_answer=final_answer
            )
        except (ValueError, KeyError):
            return "Error: Invalid problem format for grouped data."
        except Exception as e:
            return f"An unexpected error occurred: {e}"

    # Handle ungrouped data
    try:
        numbers = [float(num) for num in problem.split(',')]

        mean = stats_lib.mean(numbers)
        mean_step = f"Sum all numbers and divide by the count. Sum = {sum(numbers)}, Count = {len(numbers)}. Mean = {mean}"

        median = stats_lib.median(numbers)
        sorted_numbers = sorted(numbers)
        median_step = f"Sort numbers and find the middle value. Sorted: {sorted_numbers}. Median = {median}"

        counts = Counter(numbers)
        max_count = max(counts.values())
        if max_count == 1:
            mode = "No mode"
            mode_step = "No number appears more than once."
        else:
            modes = [num for num, count in counts.items() if count == max_count]
            mode = ", ".join(map(str, modes))
            mode_step = f"Find the most frequent number(s). Mode(s) = {mode}"

        steps = [
            f"Given numbers: {numbers}",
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
