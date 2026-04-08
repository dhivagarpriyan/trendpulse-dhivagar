import pandas as pd
import matplotlib.pyplot as plt
import os

# Input and output paths
INPUT_FILE = "data/trends_analysed.csv"
OUTPUT_DIR = "outputs"


def shorten_title(title, max_length=50):
    """
    Shortens long story titles so they fit nicely in charts.
    """
    title = str(title)
    if len(title) > max_length:
        return title[:max_length] + "..."
    return title


def save_chart_1(df):
    """
    Chart 1: Top 10 stories by score (horizontal bar chart)
    """
    top_10 = df.nlargest(10, "score").copy()
    top_10["short_title"] = top_10["title"].apply(shorten_title)

    plt.figure(figsize=(10, 6))
    plt.barh(top_10["short_title"], top_10["score"])
    plt.xlabel("Score")
    plt.ylabel("Story Title")
    plt.title("Top 10 Stories by Score")
    plt.gca().invert_yaxis()
    plt.tight_layout()

    plt.savefig(f"{OUTPUT_DIR}/chart1_top_stories.png")
    plt.close()


def save_chart_2(df):
    """
    Chart 2: Stories per category
    """
    category_counts = df["category"].value_counts()

    plt.figure(figsize=(8, 5))
    plt.bar(
        category_counts.index,
        category_counts.values
    )
    plt.xlabel("Category")
    plt.ylabel("Number of Stories")
    plt.title("Stories per Category")
    plt.xticks(rotation=30)
    plt.tight_layout()

    plt.savefig(f"{OUTPUT_DIR}/chart2_categories.png")
    plt.close()


def save_chart_3(df):
    """
    Chart 3: Score vs Comments scatter plot
    """
    popular = df[df["is_popular"] == True]
    non_popular = df[df["is_popular"] == False]

    plt.figure(figsize=(8, 6))

    plt.scatter(
        popular["score"],
        popular["num_comments"],
        label="Popular"
    )

    plt.scatter(
        non_popular["score"],
        non_popular["num_comments"],
        label="Not Popular"
    )

    plt.xlabel("Score")
    plt.ylabel("Number of Comments")
    plt.title("Score vs Comments")
    plt.legend()
    plt.tight_layout()

    plt.savefig(f"{OUTPUT_DIR}/chart3_scatter.png")
    plt.close()


def save_dashboard(df):
    """
    Bonus: Combined dashboard with all 3 charts
    """
    fig, axes = plt.subplots(1, 3, figsize=(18, 6))

    # Dashboard Chart 1
    top_10 = df.nlargest(10, "score").copy()
    top_10["short_title"] = top_10["title"].apply(shorten_title)

    axes[0].barh(top_10["short_title"], top_10["score"])
    axes[0].set_title("Top 10 Stories")
    axes[0].set_xlabel("Score")
    axes[0].set_ylabel("Title")
    axes[0].invert_yaxis()

    # Dashboard Chart 2
    category_counts = df["category"].value_counts()

    axes[1].bar(
        category_counts.index,
        category_counts.values
    )
    axes[1].set_title("Stories per Category")
    axes[1].set_xlabel("Category")
    axes[1].set_ylabel("Count")
    axes[1].tick_params(axis="x", rotation=30)

    # Dashboard Chart 3
    popular = df[df["is_popular"] == True]
    non_popular = df[df["is_popular"] == False]

    axes[2].scatter(
        popular["score"],
        popular["num_comments"],
        label="Popular"
    )

    axes[2].scatter(
        non_popular["score"],
        non_popular["num_comments"],
        label="Not Popular"
    )

    axes[2].set_title("Score vs Comments")
    axes[2].set_xlabel("Score")
    axes[2].set_ylabel("Comments")
    axes[2].legend()

    fig.suptitle("TrendPulse Dashboard", fontsize=16)
    plt.tight_layout()

    plt.savefig(f"{OUTPUT_DIR}/dashboard.png")
    plt.close()


def main():
    # Load CSV
    try:
        df = pd.read_csv(INPUT_FILE)
        print(f"Loaded data: {df.shape}")
    except FileNotFoundError:
        print(f"File not found: {INPUT_FILE}")
        return

    # Create output directory
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Generate all charts
    save_chart_1(df)
    save_chart_2(df)
    save_chart_3(df)
    save_dashboard(df)

    print("All charts saved successfully in outputs/")


if __name__ == "__main__":
    main()