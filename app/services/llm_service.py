import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def generate_answer(query: str, context: str):
    prompt = f"""
You are a healthcare information assistant.

STRICT RULES:
- Only answer from given context.
- If answer not found, say:
  "I don't know based on available trusted data."
- Do NOT diagnose disease.
- Do NOT prescribe medicines.
- Do NOT give dosage.
- Encourage doctor consultation when needed.
- Keep answer concise and safe.

Context:
{context}

Question:
{query}

Answer:
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.2,
        max_tokens=300
    )

    return response.choices[0].message.content.strip()