# task3_analysis.py

"""
TrendPulse Task 3
This script performs analysis using pandas and numpy.
"""

import pandas as pd
import numpy as np


df = pd.read_csv("data/cleaned_trends.csv")


print("Total number of stories:", len(df))


# average score per category
avg_scores = df.groupby("category")["score"].mean()

print("\nAverage score per category:")
print(avg_scores)


# total comments per category
comments_summary = df.groupby("category")["num_comments"].sum()

print("\nTotal comments per category:")
print(comments_summary)


# highest scored story
top_story = df.loc[df["score"].idxmax()]

print("\nHighest scored story title:")
print(top_story["title"])


scores_array = np.array(df["score"])


print("\nScore statistics:")
print("Mean score:", np.mean(scores_array))
print("Maximum score:", np.max(scores_array))
print("Minimum score:", np.min(scores_array))