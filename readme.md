# Online Food Delivery Analysis Dashboard

## Overview
This project analyzes an online food delivery dataset to uncover insights about customer behavior, order patterns, delivery performance, and restaurant performance. It includes data cleaning, exploratory data analysis (EDA), feature engineering, and visualization of results in Power BI.

## Technical Libraries used
- pandas
- numpy
- requests
- psycopg2-binary
- sqlalchemy
- streamlit
- matplotlib
- seaborn
- python-dotenv

## Features
- Load and clean raw data.
- Handle missing values, outliers, and categorical standardization.
- 6 EDA visulas
- 5 feature engineering visuals
- 15 SQL queries
- Save cleaned and enriched dataset to **PostgreSQL**.
- Interactive Power BI dashboard launch from Python
- Secure db credentials via .env

## Project Structure

ONLINE_FOOD_DELIVERY/
│
├── data/
│   └── raw/
│       └── ONLINE_FOOD_DELIVERY_ANALYSIS.csv   # Raw dataset
│
├── sql_queries/
│   ├── sql.py              # Functions to save data to PostgreSQL
│   └── queries.py          # SQL queries for analysis
│
├── src/ 
│   ├── data_cleaning.py    # Functions to clean and preprocess data
│   ├── eda.py              # Exploratory Data Analysis functions
│   └── feature_engineering.py  # Feature engineering functions
│
├── power_bi/
│   └── ONLINE_FOOD_DELIVERY_DASHBOARD_2.pbix  # Power BI dashboard
│
├── main.py                 # Main script to run the entire workflow
├── .env                    # Environment variables (DB connection)
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation

## How to Run
```bash
pip install -r requirements.txt
python main.py
cd "C:\Users\santhosh sk\OneDrive\Desktop\ONLINE_FOOD_DELIVERY"
