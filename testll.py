from openai import OpenAI
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Initialize client
client = OpenAI(api_key=OPENAI_API_KEY)

try:
    response = client.responses.create(
        model="gpt-5",
        input=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Say hello in one line of text."}
        ]
    )

    # Extract output text
    print("Response object:", response.output_text )

    print("✅ API key works! Model responded with:")
    # print(text)

except Exception as e:
    print("❌ OpenAI API failed:", e)
