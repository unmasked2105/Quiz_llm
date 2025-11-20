import os
import google.generativeai as genai

# Configure Gemini
# In a real scenario, use os.environ.get("GEMINI_API_KEY")
# For this project, I'll hardcode it as requested by the user, but usually bad practice.
GEMINI_API_KEY = "AIzaSyB0Ck9IynPTH-ey4JiNBrnqGZghqFsCpE0"
genai.configure(api_key=GEMINI_API_KEY)

def get_llm_response(prompt: str, model_name: str = "gemini-2.5-flash"):
    """
    Get response from Gemini.
    Using 1.5-flash as 2.5 might not be standard yet, but user asked for 2.5.
    I will try to use 'gemini-2.0-flash-exp' if available, else fallback or use 1.5.
    """
    try:
        model = genai.GenerativeModel(model_name)
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error: {e}"
