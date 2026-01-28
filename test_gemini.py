from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

response = client.models.generate_content(
    model="gemini-1.5-flash",
    contents="Say hello in one word"
)

if response.candidates:
    print(response.candidates[0].content.parts[0].text)
else:
    print("No candidates returned")
