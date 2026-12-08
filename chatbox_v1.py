import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

print("Welcome to the AI Agent Course! You can ask questions to the AI. Type 'quit' to exit.")

while True:

    question = input("\nYou: ")

    if question.lower() == "quit":
        print("Goodbye!")
        break

    response = client.responses.create(
        model="gpt-5.5",
        input=question
    )

    print("\nAI:")
    print(response.output_text)