# Task 8: Univariate Analysis
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("kaggle_dataset.csv")

num_col = df.select_dtypes(include=["number"]).columns[0]
cat_col = df.select_dtypes(exclude=["number"]).columns[0]

plt.figure(figsize=(7, 4))
sns.histplot(df[num_col], kde=True)
plt.title(f"Histogram + KDE: {num_col}")
plt.show()

plt.figure(figsize=(7, 4))
sns.countplot(data=df, x=cat_col)
plt.xticks(rotation=30)
plt.title(f"Count Plot: {cat_col}")
plt.show()

plt.figure(figsize=(7, 4))
sns.boxplot(x=df[num_col])
plt.title(f"Boxplot: {num_col}")
plt.show()