#!/usr/bin/env python3
"""
List available Gemini models from the API.
"""

import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
if not api_key:
    print("❌ No API key found. Set GEMINI_API_KEY or GOOGLE_API_KEY")
    exit(1)

genai.configure(api_key=api_key)

print("📋 Available Gemini Models:\n")
try:
    for model in genai.list_models():
        print(f"  {model.name}")
        print(f"    Display: {model.display_name}")
        print(f"    Supported methods: {model.supported_generation_methods}")
        print()
except Exception as e:
    print(f"❌ Error listing models: {e}")
