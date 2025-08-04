# Smart Assistant CLI 🤖

This is a simple CLI-based Python chatbot with tool integration (e.g., calculator). Designed as a modular command-line utility.

## 📁 Project Structure

New folder/
├── chatbot.py # Main chatbot logic
├── calculator_tool.py # Tool used by the chatbot (calculator)
├── requirements.txt # Required Python packages
├── README.md # Project documentation

## 🧠 Features

- CLI chatbot using basic Python
- Built-in calculator tool
- Wikipedia integration
- DuckDuckGo search integration (via `ddgs`)
- Modular code for easy extension

## 🛠 Requirements

- Python 3.10+
- Required libraries:
  ```bash
  pip install ddgs wikipedia

## 🚀 How to Run

1. Make sure you have Python 3.10 or higher installed.
2. Navigate to the folder in your terminal:
   ```bash
   cd "New folder"

4.  Install dependencies:
   bash
   pip install -r requirements.txt
   ```
3. Run the chatbot:
   ```bash
   python chatbot.py
   ```

> Ensure `calculator_tool.py` is in the same directory as `chatbot.py`.


## 📌 Example Interaction

```
> Welcome to the chatbot. Type 'exit' to quit.
You: calculate 5 + 3
Bot: The result is 8
```

