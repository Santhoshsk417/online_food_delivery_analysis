import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

def add_features(df):
        #feauture engineering
        #1)Order day type
        df['Order_Day'].value_counts()
        #alreday done in eda 3 ques
        sns.countplot(x='Order_Day', data=df)
        plt.title('Order Day')
        plt.show()

        #2)Peak hour indicator
        # Count of orders in Peak vs Non-Peak
        sns.barplot(df['Peak_Hour'].value_counts())
        plt.title('Number of Orders: Peak vs Non-Peak')
        plt.show()

        #3)Profit margin percentage
        # Multiply by 100 to convert decimal to %
        df['Profit_Margin_Percent'] = (df['Profit_Margin'] * 100).round(2)        
        df['Profit_Margin_Bin'] = pd.cut(df['Profit_Margin_Percent'],
        bins = [0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 100],
        labels = ['0-5%','5-10%','10-15%','15-20%','20-25%','25-30%', '30-35%','35-40%', '40-45%','45-50%','50%+'])

        # Count of orders per bin
        sns.countplot(x='Profit_Margin_Bin', data=df, color='orange')
        plt.title("Number of Orders by Profit Margin (%)")
        plt.xlabel("Profit Margin Range")
        plt.ylabel("Number of Orders")
        plt.xticks(rotation = 30)
        plt.show()

        #4)Delivery performance categories
        # rating ranges        
        # Create Delivery Performance column
        df['Delivery_Performance'] = pd.cut(df['Delivery_Rating'],
        bins = [0, 3, 4, 4.5, 5], labels = ['Poor', 'Average', 'Good', 'Excellent'])

        sns.countplot(x ='Delivery_Performance', data=df, order=['Poor', 'Average', 'Good', 'Excellent'])
        plt.title("Delivery performance")
        plt.show()

        #5)Customer age groups
        df['Customer_Age_Group'] = pd.cut(
        df['Customer_Age'],
        bins=[0,18,25,35,45,60,100],
        labels=['Teen','Young Adult','Adult','Mid Age','Senior','Elder'],
        right=True
        )

        sns.countplot(x ='Customer_Age_Group', data=df, order=['Teen','Young Adult','Adult','Mid Age','Senior','Elder'])
        plt.title("Customer_Age_Groups")
        plt.show()

        for col in df.select_dtypes(['category']).columns:
                df[col] = df[col].astype(str)

        df['Customer_Age_Group'] = df['Customer_Age_Group'].astype(str)
        df['Distance_Bin'] = df['Distance_Bin'].astype(str)
        df['Profit_Margin_Bin'] = df['Profit_Margin_Bin'].astype(str)

        df['Distance_Bin'] = pd.cut(df['Distance_km'], bins=[0, 10, 20, 30, 40, 50])
        df['Distance_Bin_Min'] = df['Distance_Bin'].apply(lambda x: x.left)
        df['Distance_Bin_Max'] = df['Distance_Bin'].apply(lambda x: x.right)
        df.drop('Distance_Bin', axis=1, inplace=True)

        df['Profit_Margin_Bin'] = pd.cut(df['Profit_Margin_Percent'], bins=[0, 10, 20, 30, 40, 50])
        df['Profit_Margin_Bin_Min'] = df['Profit_Margin_Bin'].apply(lambda x: x.left)
        df['Profit_Margin_Bin_Max'] = df['Profit_Margin_Bin'].apply(lambda x: x.right)
        df.drop('Profit_Margin_Bin', axis=1, inplace=True)
        return df