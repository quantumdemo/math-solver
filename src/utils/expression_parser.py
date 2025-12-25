import ast

def _validate_ast(node):
    """
    Validates that the AST only contains supported nodes.
    """
    supported_nodes = (
        ast.Expression,
        ast.Constant,
        ast.BinOp,
        ast.Add,
        ast.Sub,
        ast.Mult,
        ast.Div,
        ast.Pow,
    )
    # ast.Num is deprecated, use ast.Constant
    if hasattr(ast, 'Num'):
        supported_nodes += (ast.Num,)

    for n in ast.walk(node):
        if not isinstance(n, supported_nodes):
            return False
    return True

def get_ast(expression):
    """
    Parses an expression and returns the AST if it's valid.
    """
    try:
        tree = ast.parse(expression, mode='eval')
        if not _validate_ast(tree):
            return None
        return tree
    except SyntaxError:
        return None

def solve_ast_stepwise(node):
    """
    Recursively solves an AST and returns the steps and the result.
    """
    if isinstance(node, ast.Expression):
        return solve_ast_stepwise(node.body)

    if isinstance(node, ast.Constant): # In Python 3.8+, ast.Num is deprecated
        return [], node.value

    if isinstance(node, ast.BinOp):
        left_steps, left_val = solve_ast_stepwise(node.left)
        right_steps, right_val = solve_ast_stepwise(node.right)

        op_map = {
            ast.Add: ('+', lambda a, b: a + b),
            ast.Sub: ('-', lambda a, b: a - b),
            ast.Mult: ('*', lambda a, b: a * b),
            ast.Div: ('/', lambda a, b: a / b),
            ast.Pow: ('**', lambda a, b: a ** b),
        }
        op_symbol, op_func = op_map.get(type(node.op), ('?', lambda a, b: 0))

        result = op_func(left_val, right_val)
        current_step = f"Calculate {left_val} {op_symbol} {right_val} = {result}"

        steps = left_steps + right_steps + [current_step]
        return steps, result

    raise TypeError(f"Unsupported node type: {type(node)}")
