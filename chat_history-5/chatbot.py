import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

apikey=os.getenv("api_key")
total_tokens=0

client = genai.Client(api_key=apikey)
chats = client.chats.create(
    model="gemini-3.5-flash-lite",)
while True:
    user_input=input("Ask anything")
    if user_input=="exit":
        print("Good Bye")
        break
    
    response=chats.send_message(user_input)
    print(response.text)
    total_tokens=total_tokens+response.usage_metadata.total_token_count
    print(total_tokens)
    if total_tokens>15:
            print("open a new chat context window is full")
            break
   


