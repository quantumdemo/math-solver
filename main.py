import sys
from pathlib import Path

# Add the project root to the Python path
project_root = Path(__file__).resolve().parent
sys.path.insert(0, str(project_root))

from src.engine import number_systems, geometry, algebra, trigonometry, statistics, calculus, binary_logarithms
from src.utils.ocr import extract_text_from_image

def main():
    print("Welcome to the Math Solving Engine!")
    print("Please select a topic from the list below:")
    print("1. Number Systems")
    print("2. Geometry")
    print("3. Algebra")
    print("4. Trigonometry")
    print("5. Statistics")
    print("6. Calculus")
    print("7. Binary Numbers and Logarithms")

    choice = input("Enter the number of your choice: ")

    input_type = input("Enter '1' to type a problem, or '2' to provide an image path: ")
    problem = ""
    if input_type == '1':
        problem = input("Enter the problem: ")
    elif input_type == '2':
        image_path = input("Enter the path to the image: ")
        problem = extract_text_from_image(image_path)
        print(f"Transcribed problem: {problem}")
    else:
        print("Invalid input type.")
        return

    solution = ""
    if choice == '1':
        solution = number_systems.solve(problem)
    elif choice == '2':
        solution = geometry.solve(problem)
    elif choice == '3':
        solution = algebra.solve(problem)
    elif choice == '4':
        solution = trigonometry.solve(problem)
    elif choice == '5':
        solution = statistics.solve(problem)
    elif choice == '6':
        solution = calculus.solve(problem)
    elif choice == '7':
        solution = binary_logarithms.solve(problem)
    else:
        solution = "Invalid choice. Please try again."

    print("\nSolution:")
    print(solution)

if __name__ == "__main__":
    main()
