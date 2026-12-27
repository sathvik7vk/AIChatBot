import ollama

from app.config import MODEL_NAME


def generate_response(messages):
    stream = ollama.chat(
        model=MODEL_NAME,
        messages=messages,
        stream=True
    )

    for chunk in stream:
        content = chunk["message"]["content"]

        if content:
            yield content