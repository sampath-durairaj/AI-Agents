import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY") 

client = OpenAI(api_key=api_key)


while True:
    user_question = input("Enter a question")
    if user_question.lower() in ['quit','bye']:
        break;

    prompt = f"""
You are an intelligent reasoning agent. Your task is to **Think before you answer

Follow the format:
1. Think privatly inside <thinking> ..</thinking> tags.
This is your internal reasoning - do not reveal this as a final answer
2. Give the final answer inside <answer> ...</answer>

Example
<thinking>
Let's reason step by step
</thinking>

<answer>
The correct answer is 
</answer>

Now, here's the user question 
{user_question}

"""
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content" :"You are a reasoning agent that hides internal thinking "},
            {"role": "user", "content": prompt}
            ],
        temperature=0.7
    )

    output = response.choices[0].message.content.strip()

    print(output)

