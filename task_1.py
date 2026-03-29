# Task 1: Load Data from CSV
import pandas as pd

df_csv = pd.read_csv("kaggle_dataset.csv")

print("Shape:", df_csv.shape)
print("Columns:", list(df_csv.columns))
print("First 5 rows:
", df_csv.head())
print("Data types:
", df_csv.dtypes)
print("Missing values per column:
", df_csv.isna().sum())
print("Duplicate rows:", df_csv.duplicated().sum())