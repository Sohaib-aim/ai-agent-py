import os
import argparse
import json
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from functions.call_function import available_functions

parser = argparse.ArgumentParser(description="Chat agent")
parser.add_argument("user_prompt", type=str, help="Enter prompt:")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

if api_key == None:
    raise RuntimeError("Api key not found.")

client = OpenAI(base_url="https://openrouter.ai/api/v1",
api_key=api_key,)

#user_prompt = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
messages=[
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": args.user_prompt}
]

response = client.chat.completions.create(
    model="openrouter/free",
    messages=messages,
    tools=available_functions
)

message = response.choices[0].message
if message.tool_calls:
    for tool_call in message.tool_calls:
        function_args = json.loads(tool_call.function.arguments or "{}")
        print(f"Calling function: {tool_call.function.name}({function_args})")
else:
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")
        print(f"Response:\n{response.choices[0].message.content}")
    else:
        print(f"Response:\n{response.choices[0].message.content}")