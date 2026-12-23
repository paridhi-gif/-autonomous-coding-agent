
import requests
import re

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "llama3.2:1b"
MAX_ATTEMPTS = 3


def generate_code(task, error=None):
    prompt = task

    if error:
        prompt += (
            "\nThe previous code failed with this error:\n"
            + error
            + "\nCorrect the code and return the complete script."
        )

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "You are a Python coding agent. "
                        "Return only Python code inside a "
                        "```python code block. Do not use "
                        "network access, file access or input()."
                    )
                },
                {"role": "user", "content": prompt}
            ],
            "stream": False,
            "options": {"temperature": 0.2}
        },
        timeout=180
    )

    response.raise_for_status()
    answer = response.json()["message"]["content"]

    match = re.search(
        r"```python\s*(.*?)```",
        answer,
        re.DOTALL | re.IGNORECASE
    )

    if not match:
        raise ValueError("Model did not return a Python code block.")

    return match.group(1).strip()
