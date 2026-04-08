import pandas as pd
import numpy as np
import os

# Input and output file paths
input_file = "data/trends_clean.csv"
output_file = "data/trends_analysed.csv"

# 1. Load and explore the data
def main():
    try:
        df = pd.read_csv(input_file)
        print(f"Loaded data: {df.shape}")
    except FileNotFoundError:
        print(f"File not found: {input_file}")
        return

    # Print first 5 rows
    print("\nFirst 5 rows:")
    print(df.head())

    # Print averages using Pandas
    avg_score = df["score"].mean()
    avg_comments = df["num_comments"].mean()

    print(f"\nAverage score   : {avg_score:.2f}")
    print(f"Average comments: {avg_comments:.2f}")

# 2. Basic analysis with NumPy
    
    scores = df["score"].to_numpy()
    comments = df["num_comments"].to_numpy()

    mean_score = np.mean(scores)
    median_score = np.median(scores)
    std_score = np.std(scores)
    max_score = np.max(scores)
    min_score = np.min(scores)

    print("\n--- NumPy Stats ---")
    print(f"Mean score   : {mean_score:.2f}")
    print(f"Median score : {median_score:.2f}")
    print(f"Std deviation: {std_score:.2f}")
    print(f"Max score    : {max_score}")
    print(f"Min score    : {min_score}")

    # Category with most stories
    top_category = df["category"].value_counts().idxmax()
    top_category_count = df["category"].value_counts().max()

    print(
        f"\nMost stories in: {top_category} "
        f"({top_category_count} stories)"
    )

    # Story with most comments
    max_comment_index = np.argmax(comments)
    most_commented_title = df.iloc[max_comment_index]["title"]
    most_comments = df.iloc[max_comment_index]["num_comments"]

    print(
        f'\nMost commented story: "{most_commented_title}" '
        f'— {most_comments} comments'
    )

# 3. Add new columns
    
    # Engagement metric
    df["engagement"] = df["num_comments"] / (df["score"] + 1)

    # Popular flag
    df["is_popular"] = df["score"] > avg_score

# 4. Save result
    print("\nSaving results...")
    os.makedirs("data", exist_ok=True)
    df.to_csv(output_file, index=False)

    print(f"\nSaved to {output_file}")


if __name__ == "__main__":
    main()