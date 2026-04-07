# task4_visualization.py

"""
TrendPulse Task 4
This script creates charts using matplotlib.
"""

import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("data/cleaned_trends.csv")


# stories per category chart
category_counts = df["category"].value_counts()


plt.figure()

category_counts.plot(kind="bar")

plt.title("Stories per Category")

plt.xlabel("Category")

plt.ylabel("Number of Stories")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("data/category_chart.png")

plt.show()


# score distribution chart
plt.figure()

df["score"].plot(kind="hist", bins=20)

plt.title("Score Distribution")

plt.xlabel("Score")

plt.ylabel("Frequency")

plt.tight_layout()

plt.savefig("data/score_chart.png")

plt.show()