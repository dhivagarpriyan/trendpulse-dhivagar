# task2_data_processing.py

"""
TrendPulse Task 2
This script loads JSON data from Task 1,
cleans it and saves it as CSV file.
"""

import json
import pandas as pd
import glob


# find latest json file automatically
json_files = glob.glob("data/trends_*.json")

latest_file = sorted(json_files)[-1]

print("Loading file:", latest_file)


# load json data
with open(latest_file, "r") as file:
    data = json.load(file)


df = pd.DataFrame(data)


# remove duplicate stories
df.drop_duplicates(subset="post_id", inplace=True)


# fill missing numeric values
df["score"].fillna(0, inplace=True)
df["num_comments"].fillna(0, inplace=True)


# convert to integer type
df["score"] = df["score"].astype(int)
df["num_comments"] = df["num_comments"].astype(int)


csv_path = "data/cleaned_trends.csv"


# save csv file
df.to_csv(csv_path, index=False)


print("CSV file created:", csv_path)
print("Total rows:", len(df))