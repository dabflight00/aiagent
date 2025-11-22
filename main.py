import os
import sys
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

if len(sys.argv) > 0:
    content = sys.argv[1:]
else: 
    sys.exit(1)

output = client.models.generate_content(model="gemini-2.0-flash", contents=content).text

response = client.models.generate_content(model="gemini-2.0-flash", contents=content)

print(output)


print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}\nResponse tokens: {response.usage_metadata.candidates_token_count}")
