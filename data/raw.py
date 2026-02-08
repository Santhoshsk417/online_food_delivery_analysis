import pandas as pd

def load_data():
    file = r"C:\Users\santhosh sk\Downloads\ONINE_FOOD_DELIVERY_ANALYSIS.csv"
    df= pd.read_csv(file)
    return df
