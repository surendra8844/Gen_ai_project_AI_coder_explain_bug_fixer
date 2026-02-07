
print("step 1: importing the libraries")

import os
from dotenv import load_dotenv
from openai import OpenAI
from prompts import SYSTEM_PROMPT

# Load API Key from .env
print("step 2: load api key")

load_dotenv()

# dispaly key
#key = os.getenv("OPENAI_API_KEY")
#print(key)

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def explain_and_fix(code):
    try:
        response = client.chat.completions.create(
            model = "gpt-4o-mini",
            messages = [
                {"role":"system","content":SYSTEM_PROMPT},
                {"role":"user","content":f"Here is the code:\n\n{code}"}
            ]
        )

        return response.choices[0].message.content
    except Exception as e:
        return f" Error:{str(e)}"
