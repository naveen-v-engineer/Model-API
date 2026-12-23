import os
from dotenv import load_dotenv
import requests

load_dotenv()

try:
    api=os.getenv("api_key")
    print("Api Loaded Successfully")
except:
    print("Load Failed")

model="gemini-3.5-flash-lite"

url=f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"

header={"x-goog-api-key": api}
data={
      "contents": [{
        "parts":[{"text": "Write a story about a magic backpack."}]
        }]
       }

response=requests.post(url,json=data,headers=header,timeout=60)

print(response.text)


