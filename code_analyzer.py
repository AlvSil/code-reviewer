import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

def analyze_code(code_snippet: str) -> str:
    prompt = f"""
    You are an expert software engineer. Review this code snippet and provide:
    1. Suggestions for improvement (performance, readability, maintainability)
    2. Potential bugs or issues
    3. Best practices if applicable

    Code:
    {code_snippet}
    """

    client = genai.Client()
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    return response.text
