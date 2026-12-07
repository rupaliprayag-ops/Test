import os
import subprocess
from openai import OpenAI

# Initialize client
client = OpenAI()



def ai_review(code_snippet: str) -> str:
    response = client.chat.completions.create(
        model="gpt-4o-mini",   # or "gpt-4o-mini" for faster/cheaper runs
        messages=[
            {"role": "system", "content": "You are a code review assistant. Review code for bugs, style, and MISRA C compliance."},
         
            {"role": "user", "content": f"Review this code:\n{code_snippet}"}
        ]
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    # Example: read a file to review
    file_to_review = "main.c"
    with open(file_to_review, "r") as f:
        code = f.read()

    report = ai_review(code)
    print("=== AI Code Review Report ===")
    print(report)