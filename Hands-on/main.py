from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("OEPNAI_API_KEY")

if not api_key:
    print("No API Key defined")
else:
    print("API key defined")

    try:
        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[{
                "role":"user",
                "content":"Say Hello, OpenAI"
            }]
        )
        print(response.choices[0].message.content)
    except Exception as e:
        print(e)



    