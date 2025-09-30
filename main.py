import os
from dotenv import load_dotenv

load_dotenv()

API_TOKEN = os.getenv('API_TOKEN')

if not API_TOKEN:
    print("Please set your API_TOKEN in the .env file or Render Environment Variables!")
else:
    print(f"Your API_TOKEN is set: {API_TOKEN[:4]}****")
