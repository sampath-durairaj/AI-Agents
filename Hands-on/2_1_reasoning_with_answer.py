from dotenv import load_dotenv
import os
import sys
from  openai import OpenAI


load_dotenv()


client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

if (len(sys.argv)>1):
    task = sys.argv[1]
else:
    task ="Calculate how many hours in 5 days"

prompt =f"""
Task : {task}

Instructions:
1. show reasoning briefly in 2-3 lines max.
2. Then write a final answer follow by the result.
3. Do not include long explanation or numbered steps
"""

repose = client.chat.completions.create(
    model="gpt-4",
    messages=[{"role":"user", "content":prompt}]
)

print(repose.choices[0].message.content.strip())
