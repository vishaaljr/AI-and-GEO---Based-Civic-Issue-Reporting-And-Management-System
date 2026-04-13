# services/supabase.py

from supabase import create_client
import os
from dotenv import load_dotenv

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

supabase = create_client(url, key)


def insert_complaint(data):
    response = supabase.table("complaints").insert(data).execute()
    return response

def run_sql(sql: str):
    # ❗ remove semicolon
    sql = sql.strip().rstrip(";")

    response = supabase.rpc("execute_sql", {"query": sql}).execute()
    
    return response.data[0] if response.data else []