import google.generativeai as genai
import os

GEMINI_API_KEY = "AIzaSyB0Ck9IynPTH-ey4JiNBrnqGZghqFsCpE0"
genai.configure(api_key=GEMINI_API_KEY)

try:
    with open("models_clean.txt", "w", encoding="utf-8") as f:
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                f.write(m.name + "\n")
except Exception as e:
    print(e)
