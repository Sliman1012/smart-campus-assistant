"""
config.py
---------
Initializes the Anthropic client and exposes shared configuration constants.
All other modules import `client` and `MODEL` from here.
"""

import os
import anthropic
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

MODEL = "claude-haiku-4-5"
