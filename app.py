import os
from openai import OpenAI
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def ask_ai(question: str) -> str:
    """Send question to OpenAI and return the response."""
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": question}],
        max_tokens=150
    )
    return response.choices[0].message.content.strip()

if __name__ == "__main__":
    print("🤖 Tiny AI Q&A Bot (type 'exit' to quit)")
    while True:
        q = input("You: ")
        if q.lower() in ["exit", "quit"]:
            break
        try:
            answer = ask_ai(q)
            print("AI:", answer)
        except Exception as e:
            print("⚠️ Error:", e)
