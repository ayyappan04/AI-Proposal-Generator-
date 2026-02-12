import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables from the .env file
load_dotenv()

Gemini_API_KEY = AIzaSyAnSDI8qCjaJbMUEJ6DzY_hL5VKvU1hU7o
# Safely retrieve the key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("API Key not found! Make sure it is set in your .env file.")

# Configure the Gemini library
genai.configure(api_key=api_key)

# Now you can build your proposal generator logic...