import os 
from dotenv import load_dotenv
from google import genai

load_dotenv()

try:
    apikey=os.getenv("api_key")
    print("Loaded Successfully")
except:
    print("Load error")

client = genai.Client(api_key=apikey)
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explain Gen AI in three words",
)

print(type(response))
print(response.text)
print(response.model_version)


