import os
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv


load_dotenv()

DB_URL = os.getenv("DB_URL")

if not DB_URL:
    raise ValueError("❌ DB_URL not found in environment variables")

def save_to_postgres(df, table_name="fooddelivery"):
    engine_pgsql = create_engine(DB_URL)
    df.to_sql(table_name, engine_pgsql, if_exists="replace", index=False)
    print("✅ Data saved to PostgreSQL successfully!")
