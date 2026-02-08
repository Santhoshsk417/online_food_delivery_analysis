import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

def eda_analysis(df):
    #1)Distribution of order values and delivery time
    sns.histplot(df['Order_Value'],kde=True,bins=50)
    plt.title('Distribution of Order Value')
    plt.show()

    sns.histplot(df['Delivery_Time_Min'],kde=True,bins=50)
    plt.title(('Distribution of Delivery Time (Min)'))
    plt.show()

    sns.histplot(x='Order_Value', y='Delivery_Time_Min',data=df,kde=True,bins=50)
    plt.show()

    #2)City-wise and cuisine-wise order analysis
    df['City'].value_counts()
    sns.barplot(df['City'].value_counts())
    plt.title('Orders_per_city')
    plt.show()

    df['Cuisine_Type'].value_counts()
    sns.barplot(df['Cuisine_Type'].value_counts())
    plt.title('Orders_per_Cusine')
    plt.show()

    #3)Weekend vs weekday demand
    df['Order_Day'].value_counts()
    sns.barplot(df['Order_Day'].value_counts())
    plt.title('WEEKDAY VS WEEKEND')
    plt.show()

    #4)Distance vs delivery delay relationship
    # Average speed (minutes per km)
    df['Minutes_per_km'] = df['Delivery_Time_Min'] / df['Distance_km']
    # Use median speed to define expected delivery time
    median_speed = df['Minutes_per_km'].median()
    # Calculate expected delivery time
    df['Expected_Time'] = df['Distance_km'] * median_speed
    # Mark delayed deliveries
    df['Delivery_Delay'] = df.apply(lambda x: 'Delayed' if x['Delivery_Time_Min'] > x['Expected_Time'] else 'On Time', axis=1)
    df['Distance_Bin'] = pd.cut(df['Distance_km'], bins=5)  # Adjust bins as needed

    sns.countplot(x='Distance_Bin', hue='Delivery_Delay', data=df)
    plt.title('Count of On Time vs Delayed by Distance Range')
    plt.xlabel('Distance Range (km)')
    plt.ylabel('Number of Deliveries')
    plt.show()

    #5)Cancellation reasons analysis
    sns.barplot(df['Cancellation_Reason'].value_counts())
    plt.title('Cancellation_Reason')
    plt.xticks(rotation = 30)
    plt.show()
    
    #6)Correlation analysis among numeric features
    numeric_cols =[
        'Customer_Age', 'Delivery_Time_Min', 'Distance_km', 
        'Order_Value', 'Discount_Applied', 'Final_Amount', 
        'Delivery_Rating', 'Restaurant_Rating', 'Profit_Margin'
    ]

    corr_matrix = df[numeric_cols].corr()

    sns.heatmap(corr_matrix,
        annot=True,
        cmap='coolwarm',
        fmt='.2f',
        linewidths=0.5)
    plt.title('Correlation Analysis Among Numeric Features')
    plt.show()

    return df



