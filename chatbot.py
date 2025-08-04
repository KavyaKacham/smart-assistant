import wikipedia
from ddgs import DDGS
import operator

# ========== Calculator Tool ==========
def is_math_question(query: str) -> bool:
    return any(op in query.lower() for op in ["+", "-", "*", "/", "plus", "minus", "times", "divided", "multiply", "add", "subtract"])

def calculate(expression: str) -> str:
    ops = {
        "plus": operator.add,
        "add": operator.add,
        "+": operator.add,
        "minus": operator.sub,
        "subtract": operator.sub,
        "-": operator.sub,
        "times": operator.mul,
        "multiply": operator.mul,
        "*": operator.mul,
        "divided": operator.truediv,
        "divide": operator.truediv,
        "/": operator.truediv,
    }

    try:
        tokens = expression.lower().replace("?", "").split()
        for i, token in enumerate(tokens):
            if token in ops:
                a = float(tokens[i - 1])
                b = float(tokens[i + 1])
                return str(ops[token](a, b))
    except Exception as e:
        return f"Error in calculation: {e}"

    return "Sorry, I couldn't understand the calculation."

# ========== DuckDuckGo Search Tool ==========
def get_duckduckgo_answer(query: str) -> str:
    try:
        with DDGS() as ddgs:
            results = ddgs.text(query, region='wt-wt', safesearch='Moderate', max_results=1)
            for result in results:
                if result.get("body"):
                    return result["body"]
    except Exception:
        pass
    return ""

# ========== Wikipedia Fallback ==========
def get_wikipedia_summary(query: str) -> str:
    try:
        results = wikipedia.search(query)
        if not results:
            return "Sorry, I couldn't find an answer for that."
        page_title = results[0]
        summary = wikipedia.summary(page_title, sentences=2)
        return summary
    except Exception:
        return "Sorry, I couldn't find an answer for that."

# ========== Smart Assistant ==========
def smart_assistant(query: str) -> str:
    if is_math_question(query):
        return calculate(query)

    answer = get_duckduckgo_answer(query)
    if answer:
        return answer

    return get_wikipedia_summary(query)

# ========== Chat Loop ==========
def main():
    print("🤖 Smart Assistant (type 'exit' to quit)")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ['exit', 'quit']:
            print("Bot: Goodbye!")
            break
        try:
            response = smart_assistant(user_input)
            print(f"Bot: {response}")
        except Exception as e:
            print(f"❌ Error during chat: {e}")

if __name__ == "__main__":
    main()
