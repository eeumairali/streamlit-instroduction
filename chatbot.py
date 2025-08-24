import ollama
def chat_with_deepseek(msg):
    """Function to chat with the DeepSeek model using Ollama."""
    res = ollama.chat(
        model="deepseek-r1:1.5b",
        messages=[
            {"role": "user", "content": msg}
        ]
    )
    return (res['message']['content'].replace('<think>', '').replace('</think>', '').strip())


if __name__ == "__main__":
    # Example usage
    response = chat_with_deepseek("Hello, how are you?")
    print(response)