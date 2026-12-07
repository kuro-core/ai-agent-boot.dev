import json 
import argparse
import os
import sys
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions
from call_function import call_function

def main():
    load_dotenv()
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key is None:
        raise RuntimeError("no api key is found")


    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [
        {"role": "system", "content":system_prompt}, 
        {"role": "user", "content": args.user_prompt}
    ]

    client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=api_key)
    counter = 0
    limit = 20
    for _ in range (limit):
        counter += 1
        if counter >= limit:
            sys.exit(1)
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=messages,
            temperature=0,
            tools=available_functions,
        )
        if response.usage is None:
            raise RuntimeError("usage of tokens in unknown!")
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {response.usage.prompt_tokens}")
            print(f"Response tokens: {response.usage.completion_tokens}")
        message = response.choices[0].message
        messages.append(message)
        
        if not message.tool_calls:
            print("Response:")
            print(message.content)
            break
        else:
            for tool_call in message.tool_calls:
                if tool_call.type != "function":
                    continue
#                function_args = json.loads(tool_call.function.arguments or "{}")
                result_message = call_function(tool_call, args.verbose)
                messages.append(result_message)
                if not result_message['content']:
                    raise Exception("content shouldnt be empty")
                if args.verbose:
                    print(f"-> {result_message['content']}")

if __name__ == "__main__":
    main()
