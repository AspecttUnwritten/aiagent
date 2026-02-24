import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from call_functions import available_functions
from functions.call_function import call_function
from prompts import system_prompt

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key is None:
    raise RuntimeError("api key not found")

client = genai.Client(api_key=api_key)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt: ")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

args = parser.parse_args()
# Now we can access `args.user_prompt`

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]


def instance_maker():
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=system_prompt
        ),
    )
    if response.candidates:
        for cand in response.candidates:
            messages.append(cand.content)

    if response.usage_metadata is None:
        raise RuntimeError("metadata dont exsist right now")

    if args.verbose:
        prompt = f"User prompt: {args.user_prompt}"
        text1 = f"Prompt tokens: {response.usage_metadata.prompt_token_count}"
        text2 = f"Response tokens: {response.usage_metadata.candidates_token_count}"
        print(prompt)
        print(text1)
        print(text2)

        # print(response.text)
    function_responses = []
    if response.function_calls:
        for function_call in response.function_calls:
            function_call_result = call_function(function_call, args.verbose)

            if not function_call_result.parts:
                raise RuntimeError("Function result had no parts")

            if not function_call_result.parts[0].function_response:
                raise RuntimeError("Missing function_response")

            if function_call_result.parts[0].function_response.response is None:
                raise RuntimeError("Missing function response payload")

            function_responses.append(function_call_result.parts[0])
            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")

        messages.append(types.Content(role="user", parts=function_responses))
        return (False, None)
    else:
        return (True, response.text)


for a in range(20):
    done, text = instance_maker()
    if done:
        print("Final response:")
        print(text)
        break
else:
    raise SystemExit("couldn't reach result in 20 takes")
