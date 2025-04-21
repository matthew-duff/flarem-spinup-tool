
from openai import OpenAI
from dotenv import load_dotenv
import os
import random

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_post(prompt):
    print("Generating post...")

    max_tokens = random.randint(100, 2000)

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.8,
        max_tokens=max_tokens
    )
    return response.choices[0].message.content

def generate_heading(post):
    pretext = "Generate a user-created heading (may have mistakes) that acts as clickbait or the question in the following post. Do not include any other text or punctuation other than the heading itself."
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": pretext + "\n\n" + post}],
        temperature=0.8,
        max_tokens=30
    )
    return response.choices[0].message.content