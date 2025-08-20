import sys
import os
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

args = sys.argv[1]
content = args[1:]
if not content:
    print("Please provide instruction for the command.")
    sys.exit(1)
system_prompt = "You are a CLI assistant(on MacOS). The user will give you natural language instructions, and you must respond with a single valid zsh command that performs the request. Do not explain, just output the command and remove ```bash and ``` from result"
user_prompt = f"The user typed: {content}"

# Call Chat Completions
resp = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt},
    ],
    max_tokens=100
)

# Get text output
suggestion = resp.choices[0].message.content.strip()

# Print it → goes back into Zsh BUFFER
print(suggestion)