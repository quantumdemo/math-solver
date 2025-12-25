import sys
from pathlib import Path

# Add the project root to the Python path
project_root = Path(__file__).resolve().parent
sys.path.insert(0, str(project_root))

from src.engine import number_systems, geometry, algebra, trigonometry, statistics, calculus, binary_logarithms
from src.utils.ocr import extract_text_from_image
from src.utils.nlp_parser import parse_problem

def main():
    print("Welcome to the Math Solving Engine!")

    input_type = input("Enter '1' to type a problem, or '2' to provide an image path: ")
    problem_text = ""
    if input_type == '1':
        problem_text = input("Enter the problem: ")
    elif input_type == '2':
        image_path = input("Enter the path to the image: ")
        problem_text = extract_text_from_image(image_path)
        if problem_text.startswith("Error:"):
            print(problem_text)
            return
        print(f"Transcribed problem: {problem_text}")
    else:
        print("Invalid input type.")
        return

    # Parse the natural language problem
    parsed_problem = parse_problem(problem_text)
    print(f"Parsed problem: {parsed_problem}")

    # Determine which solver to use based on the parsed problem
    solution = ""
    if parsed_problem.startswith(('square:', 'rectangle:', 'circle:')):
        solution = geometry.solve(parsed_problem)
    elif parsed_problem.startswith(('sin:', 'cos:', 'tan:')):
        solution = trigonometry.solve(parsed_problem)
    elif parsed_problem.startswith('log:'):
        solution = binary_logarithms.solve(parsed_problem)
    elif parsed_problem.startswith('differentiate:'):
        solution = calculus.solve(parsed_problem)
    elif 'grouped:' in parsed_problem:
        solution = statistics.solve(parsed_problem)
    elif '=' in parsed_problem:
        solution = algebra.solve(parsed_problem)
    elif any(c.isdigit() for c in parsed_problem):
        # Check if it's a statistics problem (list of numbers) or number systems
        parts = parsed_problem.replace(',', ' ').split()
        if all(p.isdigit() or p == '.' for p in parts):
            solution = statistics.solve(parsed_problem)
        else:
            solution = number_systems.solve(parsed_problem)
    else:
        solution = "Could not determine the problem type."

    print("\nSolution:")
    print(solution)

if __name__ == "__main__":
    main()
