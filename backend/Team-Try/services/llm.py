# services/llm.py

import google.generativeai as genai
import json
import re
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Load model
model = genai.GenerativeModel("gemini-3.1-flash-lite-preview")


def analyze_complaint(image_url, issue_type, latitude, longitude):

    prompt = f"""
You are an AI assistant for civic complaint description.

Image URL: {image_url}
Issue Type: {issue_type}

Your job is ONLY to describe the issue in a clear and elaborated way.

Return JSON:
{{
    "complaint_description": "..."
}}
"""

    response = model.generate_content(prompt)

    text = response.text

    # Extract JSON safely
    match = re.search(r'\{[\s\S]*\}', text)
    if match:
        return json.loads(match.group())

    return {"error": "Invalid response", "raw": text}