# Task 9: Bivariate Analysis
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("kaggle_dataset.csv")

num_cols = df.select_dtypes(include=["number"]).columns.tolist()
cat_cols = df.select_dtypes(exclude=["number"]).columns.tolist()

plt.figure(figsize=(7, 4))
sns.scatterplot(data=df, x=num_cols[0], y=num_cols[1])
plt.title(f"Scatter: {num_cols[0]} vs {num_cols[1]}")
plt.show()

plt.figure(figsize=(6, 5))
sns.heatmap(df[num_cols].corr(), annot=True, cmap="YlGnBu")
plt.title("Correlation Heatmap")
plt.show()

plt.figure(figsize=(8, 4))
sns.barplot(data=df, x=cat_cols[0], y=num_cols[0])
plt.xticks(rotation=30)
plt.title(f"Bar Plot: {cat_cols[0]} vs {num_cols[0]}")
plt.show()

plt.figure(figsize=(8, 4))
sns.boxplot(data=df, x=cat_cols[0], y=num_cols[0])
plt.xticks(rotation=30)
plt.title(f"Box Plot: {cat_cols[0]} vs {num_cols[0]}")
plt.show()