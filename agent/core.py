"""
agent/core.py — Main agent loop.

The agent receives a user message, decides which tools to call,
calls them, and returns a final response. Classic ReAct pattern.

Not functional yet — tools will be added week by week.
"""


def run(user_message: str) -> str:
    """Entry point. Will wire up LLM + tools here."""
    raise NotImplementedError("Coming in week 2 — tool calling with Anthropic SDK")


if __name__ == "__main__":
    print(run("What are my tasks for today?"))
