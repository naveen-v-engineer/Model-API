import os
from dotenv import load_dotenv
from google import genai

load_dotenv(r"E:\Model-API-Repo\Model-API\.env")

apikey=os.getenv("api_key")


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
   


