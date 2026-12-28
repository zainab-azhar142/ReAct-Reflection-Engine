
import ast
import operator


# Supported mathematical operations
OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv
}


def evaluate_node(node):

    # Handle numeric values
    if isinstance(node, ast.Constant):

        if type(node.value) in (int, float):
            return node.value

        raise ValueError("Only numeric values are allowed.")

    # Handle mathematical operations
    if isinstance(node, ast.BinOp):

        operation_type = type(node.op)

        if operation_type not in OPERATORS:
            raise ValueError("Unsupported mathematical operator.")

        left = evaluate_node(node.left)
        right = evaluate_node(node.right)

        return OPERATORS[operation_type](left, right)

    # Handle negative and positive numbers
    if isinstance(node, ast.UnaryOp):

        if isinstance(node.op, ast.USub):
            return -evaluate_node(node.operand)

        if isinstance(node.op, ast.UAdd):
            return evaluate_node(node.operand)

        raise ValueError("Unsupported unary operator.")

    raise ValueError("Invalid mathematical expression.")


def calculate(expression):
    """
    Safely evaluate a mathematical expression.
    Supported operations: +, -, *, /
    """

    try:

        if not isinstance(expression, str):
            raise ValueError("Expression must be a string.")

        expression = expression.strip()

        if not expression:
            raise ValueError("Expression cannot be empty.")

        # Convert expression into an Abstract Syntax Tree
        parsed_expression = ast.parse(expression, mode="eval")

        # Limit expression complexity
        if sum(1 for _ in ast.walk(parsed_expression)) > 100:
            raise ValueError("Expression is too complex.")

        result = evaluate_node(parsed_expression.body)

        return result

    except ZeroDivisionError:
        raise ZeroDivisionError("Cannot divide a number by zero.")

    except (SyntaxError, TypeError, OverflowError):
        raise ValueError("Invalid mathematical expression.")
