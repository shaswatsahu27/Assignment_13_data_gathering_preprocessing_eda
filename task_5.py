# Task 5: Understanding the Data
import pandas as pd

df = pd.read_csv("kaggle_dataset.csv")

print("Shape:", df.shape)
print("Data types:
", df.dtypes)

num_cols = df.select_dtypes(include=["number"]).columns.tolist()
cat_cols = df.select_dtypes(exclude=["number"]).columns.tolist()

print("Numerical columns:", num_cols)
print("Categorical columns:", cat_cols)
print("Missing values per column:
", df.isna().sum())