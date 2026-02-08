import pandas as pd
import  streamlit as st

file = r"C:\Users\santhosh sk\Downloads\ONINE_FOOD_DELIVERY_ANALYSIS.csv"
df = pd.read_csv(file)

# -----------------------------
# Cancellation Reason
# For cancelled orders with missing reason, fill as 'Not Specified'
# -----------------------------
df.loc[
    (df['Order_Status'] == 'Cancelled') & df['Cancellation_Reason'].isna(),
    'Cancellation_Reason'
] = 'Not Specified'

# For delivered orders, set Cancellation_Reason to 'Not Cancelled'
df.loc[df['Order_Status'] == 'Delivered', 'Cancellation_Reason'] = 'Not Cancelled'


# -----------------------------
# Fill missing numerical columns with median
# -----------------------------
numerical_cols_median = ['Customer_Age', 'Distance_km', 'Delivery_Time_Min']
for col in numerical_cols_median:
    df[col] = df[col].fillna(df[col].median())


# -----------------------------
# Fill missing categorical columns with 'Unknown'
# -----------------------------
categorical_fill_unknown = [
    'Customer_Gender', 'Payment_Mode', 'Cuisine_Type', 'City', 'Area'
]
for col in categorical_fill_unknown:
    df[col] = df[col].fillna('Unknown')

# Delivery_Rating is numeric — fill missing with median (or 0 if you prefer)
df['Delivery_Rating_missing'] = df['Delivery_Rating'].isna().astype(int)
df['Delivery_Rating'] = df['Delivery_Rating'].fillna(df['Delivery_Rating'].median())

# Discount_Applied missing -> assume 0, keep missing flag
df['Discount_Applied_missing'] = df['Discount_Applied'].isna().astype(int)
df['Discount_Applied'] = df['Discount_Applied'].fillna(0)


# -----------------------------
# Fill Final_Amount carefully
# -----------------------------
# Track missing Final_Amount
df['Final_Amount_missing'] = df['Final_Amount'].isna().astype(int)

# Compute Final_Amount ONLY when it is safe
mask_compute = (
    (df['Order_Status'] == 'Delivered') &
    df['Final_Amount'].isna() &
    df['Order_Value'].notna() &
    (df['Discount_Applied_missing'] == 0)   # discount is known
)

df.loc[mask_compute, 'Final_Amount'] = (
    df.loc[mask_compute, 'Order_Value'] -
    df.loc[mask_compute, 'Discount_Applied']
)

# Mark source for computed values
df.loc[mask_compute, 'Final_Amount_source'] = 'Computed'

# Explicitly mark why Final_Amount is missing
mask_discount_missing = (
    df['Final_Amount'].isna() &
    (df['Discount_Applied_missing'] == 1)
)

df.loc[mask_discount_missing, 'Final_Amount_source'] = 'Discount Missing'

# Not delivered orders
df.loc[
    (df['Final_Amount'].isna()) &
    (df['Order_Status'] != 'Delivered'),
    'Final_Amount_source'
] = 'Not Delivered'

# Remaining missing values (other reasons)
df.loc[df['Final_Amount'].isna() & df['Final_Amount_source'].isna(),
       'Final_Amount_source'] = 'Unknown'


# -----------------------------
# Leave time-related columns as NaN
# Peak_Hour, Order_Time, Order_Date remain as is for now
# -----------------------------


missing_summary = df.isna().sum().sort_values(ascending=False)
print(missing_summary)

# -----------------------------
# Finding Outliers
#  -----------------------------

numeric_cols = ['Customer_Age', 'Delivery_Time_Min', 'Distance_km', 'Order_Value',
       'Discount_Applied', 'Final_Amount', 'Delivery_Rating',
       'Restaurant_Rating', 'Profit_Margin', 'Delivery_Rating_missing',
       'Discount_Applied_missing', 'Final_Amount_missing']
#WE CANT CONSIDER Delivery_Rating_missing and Discount_Applied_missing
for col in numeric_cols:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1
        lower = Q1 - 1.5 * IQR
        upper = Q3 + 1.5 * IQR
        outliers = df[(df[col] < lower) | (df[col] > upper)]
        print(f"{col}: {len(outliers)} outliers")

# -----------------------------
# Handling Outliers
#  -----------------------------

# Columns to winsorize
numeric_cols = ['Customer_Age','Discount_Applied']

for col in numeric_cols:
    lower = df[col].quantile(0.01)  # 1st percentile
    upper = df[col].quantile(0.99)  # 99th percentile
    df[col] = np.where(df[col] < lower, lower, df[col])
    df[col] = np.where(df[col] > upper, upper, df[col])

# Check results
for col in numeric_cols:
    print(f"{col}: min={df[col].min()}, max={df[col].max()}")

#Correct Invalid Values
# Distance must be positive
df.loc[df['Distance_km'] < 0, 'Distance_km'] = df['Distance_km'].median()

# Delivery time must be positive
df.loc[df['Delivery_Time_Min'] < 0, 'Delivery_Time_Min'] = df['Delivery_Time_Min'].median()

# Order value must be positive
df.loc[df['Order_Value'] <= 0, 'Order_Value'] = np.nan # keep as missing, don’t guess

# Discount cannot be negative
df.loc[df['Discount_Applied'] < 0, 'Discount_Applied'] = 0

#Standardize Categorical Values
cat_cols = ['Customer_Gender', 'Payment_Mode', 'Cuisine_Type', 'City', 'Area']

for col in cat_cols:
    df[col] = df[col].str.strip().str.title()
