import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key == None:
    raise RunTimeError("api key not found")

client = genai.Client(api_key=api_key)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt: ")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

args = parser.parse_args()
# Now we can access `args.user_prompt`


messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
response = client.models.generate_content(model="gemini-2.5-flash", contents=messages)

if response.usage_metadata is None:
    raise RunTimeError("metadata dont exsist right now")

if args.verbose:
    prompt = f"User prompt: {args.user_prompt}"
    text1 = f"Prompt tokens: {response.usage_metadata.prompt_token_count}"
    text2 = f"Response tokens: {response.usage_metadata.candidates_token_count}"
    print(prompt)
    print(text1)
    print(text2)

print(response.text)
