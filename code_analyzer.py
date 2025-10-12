import os
# from dotenv import load_dotenv
from google import genai
import boto3
import json

# load_dotenv()

secret_name = "code-reviewer-openai-api-key"
region_name = "us-east-1"  # replace with your AWS region

client_sm = boto3.client('secretsmanager', region_name=region_name)
response = client_sm.get_secret_value(SecretId=secret_name)
secret = json.loads(response['SecretString'])
api_key = secret['API_KEY']  # adjust if your key has a different field name

genai_client = genai.Client(api_key=api_key)

def analyze_code(code_snippet: str) -> str:
    prompt = f"""
    You are an expert software engineer. Review this code snippet and provide:
    1. Suggestions for improvement (performance, readability, maintainability)
    2. Potential bugs or issues
    3. Best practices if applicable
    If the code snippet is not valid please return the following response text: "A valid code snippet not been provided, please try again"

    Code:
    {code_snippet}
    """

    response = genai_client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    
    return response.text
