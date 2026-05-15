import pandas as pd
df = pd.read_csv('customer_shopping_behavior.csv')
print(df.head())

print(df.info())

print(df.describe(include='all'))

df['Review Rating'] = df.groupby('Category')['Review Rating'].transform(lambda x: x.fillna(x.median()))
print(df.isnull().sum())

df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(' ','_')
df = df.rename(columns={'purchase_amount_(usd)':'purchase_amount'})
print(df.columns)

# create a column age_group 
labels = ['Young Adult','Adult','Middle-aged','Senior']
df['age_group'] = pd.qcut(df['age'], q=4 , labels = labels)
print(df[['age','age_group']].head(10))

# create column purchase_frequency_days
frequency_mapping = {
    'Fortnightly': 14,
    'Weekly': 7,
    'Monthly': 30,
    'Quarterly': 90,
    'Bi-Weekly': 14,
    'Annually': 365,
    'Every 3 Months': 90
}

df['purchase_frequency_days'] = df['frequency_of_purchases'].map(frequency_mapping)
print(df[['purchase_frequency_days','frequency_of_purchases']].head(10))

print(df[['discount_applied','promo_code_used']].head(10))

print((df['discount_applied'] == df['promo_code_used']).all())

df = df.drop('promo_code_used', axis=1)
print(df.columns)


import pandas as pd
import mysql.connector

# Read CSV
df = pd.read_csv("customers.csv")

# Connect MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="customer_db"
)

cursor = conn.cursor()

# Insert Data
for row in df.itertuples(index=False):

    sql = """
    INSERT INTO customer_analysis
    VALUES (%s,%s,%s,%s,%s)
    """

    values = (
        row.customer_id,
        row.age,
        row.gender,
        row.category,
        row.purchase_amount
    )

    cursor.execute(sql, values)

conn.commit()

print("CSV Imported Successfully!")

conn.close()

