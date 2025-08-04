
import operator

def calculate(expression: str) -> str:
    ops = {
        "plus": operator.add,
        "add": operator.add,
        "minus": operator.sub,
        "subtract": operator.sub,
        "times": operator.mul,
        "multiply": operator.mul,
        "divided": operator.truediv,
        "divide": operator.truediv,
    }

    expression = expression.lower().strip()
    tokens = expression.replace("?", "").split()

    try:
        for op_word, op_func in ops.items():
            if op_word in tokens:
                idx = tokens.index(op_word)
                a = int(tokens[idx - 1])
                b = int(tokens[idx + 1])
                result = op_func(a, b)
                return str(result)
    except Exception as e:
        return f"Error: {e}"

    return "Sorry, I couldn't understand the calculation."
