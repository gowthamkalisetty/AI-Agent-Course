import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

print("Welcome to the AI Agent Course! You can ask questions to the AI. Type 'quit' to exit.")

messages = [
    {
        "role": "system",
        "content": "You are a helpful AI teacher."
    }
]

while True:

    question = input("\nYou: ")

    if question.lower() == "quit":
        print("Goodbye!")
        break

    messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    response = client.responses.create(
        model="gpt-5.5",
        input=messages
    )

    answer = response.output_text

    print("\nAI:")
    print(answer)

    messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )