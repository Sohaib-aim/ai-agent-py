import os
import argparse
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt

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
    temperature=0
)

CONTENT = response.choices[0].message.content

if args.verbose:
    print(f"User prompt: {args.user_prompt}")
    print(f"Prompt tokens: {response.usage.prompt_tokens}")
    print(f"Response tokens: {response.usage.completion_tokens}")
    print(f"Response:\n{response.choices[0].message.content}")
else:
    print(f"Response:\n{response.choices[0].message.content}")