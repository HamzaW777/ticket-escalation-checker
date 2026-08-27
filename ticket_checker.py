from dotenv import load_dotenv
import os
from openai import OpenAI
import json

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

client=OpenAI(
    api_key=api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)
system_prompt="""you are a ticket escalation checker,read the message and decide if it needs to be escalated to human manager or can be handled by auto reply,
if it needs escalation reply with true else false:
{"escalate":"true/false","reason":"short phase"}
"""
user_inp=input('type:')
response1=client.chat.completions.create(
    model="gemini-3.6-flash",
    messages=[
        {"role":"system","content":system_prompt},
        {"role":"user","content":user_inp}

    ],
    temperature=0.3
)
raw_text=response1.choices[0].message.content

data=json.loads(raw_text)
print("escalate",data["escalate"])
print("reason",data["reason"]) 

if data['escalate']:
    reply="generate an apologetic message telling the customer a manager will follow up"
else:
    reply="Generate a normal, helpful reply directly addressing the customer's question"
response2 = client.chat.completions.create(
    model="gemini-3.6-flash",
    messages=[
        {"role": "system", "content": reply},
        {"role": "user", "content": user_inp}
    ],
    temperature=0.5
)
final=response2.choices[0].message.content
print("final reply:",final)


