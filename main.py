import pandas as pd
import os
import subprocess
from data.raw import load_data
from sql_queries.sql import save_to_postgres
from src.data_cleaning import clean_data
from src.feature_engineering import add_features
from src.eda import eda_analysis

def open_powerbi():
    dashboard_path = os.path.join(os.getcwd(), "power_bi", "ONLINE_FOOD_DELIVERY_DASHBOARD_2.pbix")

    if os.path.exists(dashboard_path):
        try:
            # Launch Power BI Desktop with your dashboard
            subprocess.Popen(['start', '', dashboard_path], shell=True)
            print("✅ Dashboard launched successfully!")
        except Exception as e:
            print(f"❌ Could not open dashboard: {e}")
    else:
        print(f"❌ Dashboard file not found at {dashboard_path}") 


df = load_data()
print("✅ data loaded successfully!")
# Clean data
df = clean_data(df)
print("✅ data cleaned successfully!")
# eda analysis
df = eda_analysis(df)
print("✅ eda analysis successfully!")
# Feature engineering
df = add_features(df)
print("✅ feature engineering successfully!")
df = save_to_postgres(df)
print("✅ data loaded to postgre successfully!")

open_powerbi()

 

