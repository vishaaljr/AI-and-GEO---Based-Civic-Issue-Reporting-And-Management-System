# services/llm_agent.py

import os
import json
import re
from groq import Groq
from dotenv import load_dotenv
from utils.utils import is_safe_sql

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

TABLE_SCHEMA = """
Table: complaints

Columns:
id, username, issue_type, latitude, longitude,
severity, complaint_desc, upvotes, status, submitted_at
"""

def generate_sql_and_chart(user_query: str):

    prompt = f"""
You are an AI data analyst.

{TABLE_SCHEMA}

Tasks:
1. Convert user query into PostgreSQL SQL query
2. Decide best chart type: line, bar, histogram

Rules:
- Only SELECT queries
- Use GROUP BY if aggregation
- Use proper column names
- Limit 100 rows

Return JSON:
{{
  "sql": "...",
  "chart": "line/bar/histogram"
}}

User Query:
{user_query}
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    content = response.choices[0].message.content
    content = re.sub(r"```json|```", "", content).strip()

    result = json.loads(content)

    if not is_safe_sql(result["sql"]):
        raise Exception("Unsafe SQL detected!")

    return result