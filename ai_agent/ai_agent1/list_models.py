from google.genai import Client
import os

client = Client(api_key=os.environ["GOOGLE_API_KEY"])

for model in client.models.list():
    print(model.name)