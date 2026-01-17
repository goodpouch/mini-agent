# agent ideas:
# 1. trail recommender: alltrails API, weather checker, parking checker 

import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

response = client.models.generate_content(
    model="gemini-3-pro-preview",
    contents="Hello Gemini",
)

print(response.text)