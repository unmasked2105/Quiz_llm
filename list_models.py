import google.generativeai as genai
import os

GEMINI_API_KEY = "AIzaSyB0Ck9IynPTH-ey4JiNBrnqGZghqFsCpE0"
genai.configure(api_key=GEMINI_API_KEY)

try:
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(m.name)
except Exception as e:
    print(e)
