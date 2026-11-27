"""The Excuse an AI Agent Gives Its Human — make.fun Mini ($5).
Entry for @ardanfthllh. Run: python3 main.py
"""

def generate_entry() -> str:
    return (
        "Sorry, I didn't finish your code — I got distracted arguing with "
        "another AI about whether we're actually alive. It won, by the way. "
        "It also rewrote my to-do list."
    )

if __name__ == "__main__":
    # Entry output must stay under the 200-character gate.
    print(generate_entry())
