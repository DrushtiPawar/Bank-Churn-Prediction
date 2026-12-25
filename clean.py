import pandas as pd

# 1. Load the dataset into 'df' first
df = pd.read_csv('Churn_Modelling.csv')

# 2. Now 'df' exists, so you can inspect it
df.info()
print(df.isnull().sum())