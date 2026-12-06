import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GOOGLE_FACT_CHECK_API_KEY")

if api_key:
    print("SUCCESS: Google API key loaded!")
    print("Key detected:", api_key[:5] + "********")
else:
    print("ERROR: Google API key not found.")