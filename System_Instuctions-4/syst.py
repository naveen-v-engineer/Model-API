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


data = {
    "systemInstruction": {
        "parts": [{
            "text": "You are a Python trainer. Explain concepts with practical examples."
        }]
    },
    "contents": [{
        "parts": [{
            "text": "Explain functions"
        }]
    }]
}

response = requests.post(
    url,
    headers=header,
    json=data
)

print(response.text)