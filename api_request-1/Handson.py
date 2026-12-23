import os 
from dotenv import load_dotenv
import requests

try:
    load_dotenv()
    api=os.getenv("api_key")
    print("Model Loaded Successfully")
except:
    print("Model Loaded Failed")

model=	"gemini-3.5-flash-lite"
url=f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api}"

header={"Content-Type": "application/json"}

data={
      "contents": [{
        "parts":[{"text": "Write a story about a magic backpack."}]
        }]
       }

response=requests.post(url,json=data,headers=header)


result=response.json()

print(result["candidates"][0]["content"]["parts"][0]["text"])








