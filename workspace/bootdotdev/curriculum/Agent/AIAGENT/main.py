import os
import sys
import json
import argparse
from prompts import system_prompt
from dotenv import load_dotenv
from call_function import available_functions
from call_function import call_function 
parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

args = parser.parse_args()

messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": args.user_prompt},
            ]
load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

if api_key is None:
    raise RuntimeError("API Key not found")        
from openai import OpenAI

    
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
                )
response = client.chat.completions.create(
    model="openrouter/free",
    messages=messages,
    tools=available_functions,
)
tokens = 20
completed = False
while tokens > 0:
    tokens -= 1
    if response.usage is None:
        raise RuntimeError ("Usage is none")                                          
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")
        
    message = response.choices[0].message
    messages.append(message)

    
    if message.tool_calls is None:
        print(f"Response: {response.choices[0].message.content}")
        completed = True
        break
    else:
        for tool_call in message.tool_calls:
            result_message = call_function(tool_call, verbose = args.verbose)
            messages.append(result_message)
            if not result_message["content"]:
                sys.exit(1)
            if args.verbose :
                print(f"-> {result_message['content']}")
        response = client.chat.completions.create(
        model="openrouter/free", messages=messages, tools=available_functions,)
        
if tokens == 0 and not completed :
    print(f"-> The Agent could not determine and answer in time")
    sys.exit(1)
