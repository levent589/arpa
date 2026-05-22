import ast
import math
import operator


OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}

UNARY_OPERATORS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}

FUNCTIONS = {
    "abs": abs,
    "ceil": math.ceil,
    "floor": math.floor,
    "round": round,
    "sqrt": math.sqrt,
}

CONSTANTS = {
    "e": math.e,
    "pi": math.pi,
}


def evaluate(expression):
    tree = ast.parse(expression, mode="eval")
    return _evaluate_node(tree.body)


def _evaluate_node(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value

    if isinstance(node, ast.BinOp) and type(node.op) in OPERATORS:
        left = _evaluate_node(node.left)
        right = _evaluate_node(node.right)
        return OPERATORS[type(node.op)](left, right)

    if isinstance(node, ast.UnaryOp) and type(node.op) in UNARY_OPERATORS:
        value = _evaluate_node(node.operand)
        return UNARY_OPERATORS[type(node.op)](value)

    if isinstance(node, ast.Name) and node.id in CONSTANTS:
        return CONSTANTS[node.id]

    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
        function = FUNCTIONS.get(node.func.id)
        if function is None:
            raise ValueError(f"Bilinmeyen fonksiyon: {node.func.id}")

        args = [_evaluate_node(arg) for arg in node.args]
        return function(*args)

    raise ValueError("Gecersiz ifade")


def main():
    print("Hesap Makinesi")
    print("Ornekler: 2 + 3 * 4, sqrt(16), pi * 2")
    print("Cikmak icin q yazin.")

    while True:
        expression = input("> ").strip()

        if expression.lower() in {"q", "quit", "exit"}:
            print("Gule gule!")
            break

        if not expression:
            continue

        try:
            print(evaluate(expression))
        except (SyntaxError, ValueError, TypeError, ZeroDivisionError) as error:
            print(f"Hata: {error}")


if __name__ == "__main__":
    main()
