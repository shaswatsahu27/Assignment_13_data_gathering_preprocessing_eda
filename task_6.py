# Task 6: Data Cleaning
import pandas as pd

df = pd.read_csv("kaggle_dataset.csv")

# snake_case columns
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_", regex=False)

# fill missing values
for col in df.select_dtypes(include=["number"]).columns:
    df[col] = df[col].fillna(df[col].median())

for col in df.select_dtypes(exclude=["number"]).columns:
    mode = df[col].mode()
    df[col] = df[col].fillna(mode.iloc[0] if not mode.empty else "Unknown")

# remove duplicates
df = df.drop_duplicates()

# example datatype correction
if "age" in df.columns:
    df["age"] = pd.to_numeric(df["age"], errors="coerce")

print("Cleaned shape:", df.shape)
print("Remaining missing values:
", df.isna().sum())