# Task 2: Load Data from JSON
import json
import pandas as pd

with open("sample_products.json", "r", encoding="utf-8") as f:
    json_data = json.load(f)

df_json = pd.DataFrame(json_data)
print(df_json)