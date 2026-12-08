import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

input_text = input("Ask your question: ")

response = client.responses.create(
    model="gpt-5.5",
    input=input_text
)

print(response.output_text)