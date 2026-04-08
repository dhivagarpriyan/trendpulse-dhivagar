import pandas as pd
import os
from datetime import datetime

# File paths
file_date = datetime.now().strftime("%Y%m%d")
json_file = f"data/trends_{file_date}.json"
csv_file = "data/trends_clean.csv"

# 1. Load JSON file into DataFrame
def main():
    try:
        df = pd.read_json(json_file)
        print(f"Loaded {len(df)} stories from {json_file}")
    except FileNotFoundError:
        print(f"File not found: {json_file}")
        return
    except ValueError:
        print("Invalid JSON format.")
        return

 # 2. Clean the Data

    # Remove duplicate rows based on post_id
    df = df.drop_duplicates(subset="post_id")
    print(f"After removing duplicates: {len(df)}")

    # Remove rows with missing required values
    df = df.dropna(subset=["post_id", "title", "score"])
    print(f"After removing nulls: {len(df)}")

    # Remove extra spaces from title
    df["title"] = df["title"].astype(str).str.strip()

    # Convert score and num_comments to integers
    df["score"] = pd.to_numeric(df["score"], errors="coerce")
    df["num_comments"] = pd.to_numeric(
        df["num_comments"], errors="coerce"
    ).fillna(0)

    df["score"] = df["score"].astype(int)
    df["num_comments"] = df["num_comments"].astype(int)

    # Remove low-quality stories
    df = df[df["score"] >= 5]
    print(f"After removing low scores: {len(df)}")

# 3. Save cleaned data as CSV
    
    os.makedirs("data", exist_ok=True)

    df.to_csv(csv_file, index=False)

    print(f"\nSaved {len(df)} rows to {csv_file}")

    # Print stories per category
    print("\nStories per category:")
    print(df["category"].value_counts())


if __name__ == "__main__":
    main()