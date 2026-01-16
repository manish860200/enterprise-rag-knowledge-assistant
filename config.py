# This file will read environment variables
# This file will configure Gemini later
import os
# Used to read environment variables

from dotenv import load_dotenv
# Loads variables from .env file

load_dotenv()
# Activate .env loading

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
# Read Gemini API key from environment
