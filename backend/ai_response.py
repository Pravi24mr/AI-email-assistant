import google.generativeai as genai
import os

# Configure the API key
genai.configure(api_key=os.getenv("AIzaSyBrkMhUod-YuHEN-W-Jqwsa3ujUXPHO7gc"))

# Create a model object
model = genai.GenerativeModel("gemini-1.5-flash")  # or gemini-1.5-pro if you want

def generate_response(prompt: str) -> str:
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error generating response: {e}"
