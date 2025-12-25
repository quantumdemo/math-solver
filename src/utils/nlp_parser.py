import spacy
from spacy.matcher import Matcher

# Load the English language model
nlp = spacy.load("en_core_web_sm")
import re

def parse_problem(problem_text):
    """
    Parses a natural language problem and converts it into a structured format.
    """
    doc = nlp(problem_text)

    # Check for keywords to identify the problem type
    if any(kw in problem_text.lower() for kw in ["log", "logarithm"]):
        return _parse_logarithm(problem_text)
    if any(kw in problem_text.lower() for kw in ["grouped", "intervals", "frequencies"]):
        return _parse_grouped_data(problem_text)
    if any(kw in problem_text.lower() for kw in ["convert", "base"]):
        return _parse_base_conversion(problem_text)
    if any(kw in problem_text.lower() for kw in ["derivative", "differentiate"]):
        return _parse_calculus(problem_text)
    if any(kw in problem_text.lower() for kw in ["square", "rectangle", "circle"]):
        return _parse_geometry(problem_text)
    if any(kw in problem_text.lower() for kw in ["sin", "cos", "tan"]):
        return _parse_trigonometry(problem_text)
    if any(kw in problem_text.lower() for kw in ["mean", "median", "mode"]):
        return _parse_statistics(problem_text)

    # Fallback for general expressions
    return problem_text

def _parse_grouped_data(text):
    intervals = re.search(r"intervals\s*of\s*([\d\s,-]+)", text, re.IGNORECASE)
    frequencies = re.search(r"frequencies\s*of\s*([\d\s,]+)", text, re.IGNORECASE)
    if intervals and frequencies:
        intervals_str = intervals.group(1).replace(" ", "").strip()
        frequencies_str = frequencies.group(1).replace(" ", "").strip()
        return f"grouped:intervals={intervals_str};frequencies={frequencies_str}"
    return text

def _parse_base_conversion(text):
    value = re.search(r"convert\s+(\d+)", text, re.IGNORECASE)
    from_base = re.search(r"from\s+base\s+(\d+)", text, re.IGNORECASE)
    to_base = re.search(r"to\s+base\s+(\d+)", text, re.IGNORECASE)
    if value and from_base and to_base:
        return f"convert:value={value.group(1)},from_base={from_base.group(1)},to_base={to_base.group(1)}"
    return text

def _parse_logarithm(text):
    # Try to capture log(value, base) format first
    match = re.search(r"log\s*\(\s*(\d+)\s*,\s*(\d+)\s*\)", text, re.IGNORECASE)
    if match:
        return f"log:expression=log({match.group(1)}, {match.group(2)})"

    # Fallback to the "log of..." format
    expression = re.search(r"(log|logarithm)\s*of\s*(.+)", text, re.IGNORECASE)
    if expression:
        # This is tricky, as "base" could be part of the expression.
        # Let's try to extract it.
        expr_text = expression.group(2)
        base_match = re.search(r"with\s+base\s+(\d+)", expr_text, re.IGNORECASE)
        if base_match:
            value = expr_text.split("with")[0].strip()
            return f"log:expression=log({value}, {base_match.group(1)})"
        return f"log:expression={expr_text}"
    return text

def _parse_calculus(text):
    expression = re.search(r"(derivative|differentiate)\s*(of|for)\s*(.+)", text, re.IGNORECASE)
    if expression:
        return f"differentiate:expression={expression.group(3)}"
    return text

def _parse_geometry(text):
    shape_match = re.search(r"(square|rectangle|circle|triangle)", text, re.IGNORECASE)
    if not shape_match:
        return text
    shape = shape_match.group(1).lower()

    params = {}

    # A simple regex for key-value pairs
    pairs = re.findall(r"(\w+)\s+is\s+(\d+)|(\w+)\s+of\s+(\d+)|(\w+)\s+(\d+)", text, re.IGNORECASE)
    for pair in pairs:
        # pair is a tuple of 3 groups, only one of which will have content
        key = next((k for k in [pair[0], pair[2], pair[4]] if k), None)
        value = next((v for v in [pair[1], pair[3], pair[5]] if v), None)
        if key and value:
            params[key.lower()] = value

    if params:
        param_str = ",".join(f"{k}={v}" for k, v in params.items())
        return f"{shape}:{param_str}"

    return text

def _parse_trigonometry(text):
    func_match = re.search(r"(sin|cos|tan)", text, re.IGNORECASE)
    angle_match = re.search(r"(\d+(\.\d+)?)", text)
    if func_match and angle_match:
        return f"{func_match.group(1)}:angle={angle_match.group(1)}"
    return text

def _parse_statistics(text):
    numbers = re.findall(r'\d+(?:\.\d+)?', text)
    return ",".join(numbers)
