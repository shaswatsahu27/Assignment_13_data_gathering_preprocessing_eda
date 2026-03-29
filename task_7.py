# Task 7: Feature Preparation (Basic)
import pandas as pd

df = pd.read_csv("kaggle_dataset.csv")
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_", regex=False)

for col in df.columns:
    if df[col].dtype == "object":
        df[col] = df[col].fillna("Unknown")
    else:
        df[col] = df[col].fillna(df[col].median())

target_col = "target"  # change based on your dataset

encoded_df = pd.get_dummies(df, drop_first=True)

if target_col in encoded_df.columns:
    X = encoded_df.drop(columns=[target_col])
    y = encoded_df[target_col]
    print("X shape:", X.shape)
    print("y shape:", y.shape)
else:
    print(f"Column '{target_col}' not found. Update target_col.")