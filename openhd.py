from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()
client=OpenAI()
response=client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role":"system","content":"You are a witty travel guide."},
        {"role":"user","content":"Suggest one thing to do in Bangalore."},
    ]
)

print(response)