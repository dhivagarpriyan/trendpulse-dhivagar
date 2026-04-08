import requests
import json
import os
import time
from datetime import datetime

TOP_STORIES_URL = "https://hacker-news.firebaseio.com/v0/topstories.json"
STORIES_DETAILS_URL = "https://hacker-news.firebaseio.com/v0/item/{id}.json"

headers = {"User-Agent": "TrendPulse/1.0"}

categories = {
    "technology": [
        "ai", "software", "tech", "code", "computer",
        "data", "cloud", "api", "gpu", "llm"
    ],
    "worldnews": [
        "war", "government", "country", "president",
        "election", "climate", "attack", "global"
    ],
    "sports": [
        "nfl", "nba", "fifa", "sport", "game",
        "team", "player", "league", "championship"
    ],
    "science": [
        "research", "study", "space", "physics",
        "biology", "discovery", "nasa", "genome"
    ],
    "entertainment": [
        "movie", "film", "music", "netflix",
        "game", "book", "show", "award", "streaming"
    ]
}

def get_category(title):
    """
    Check story title WITH  category keywords.
    Returns matching category name or None.
    """
    if not title:
        return None

    title_lower = title.lower()

    for category, keywords in categories.items():
        for keyword in keywords:
            if keyword.lower() in title_lower:
                return category

    return None

def fetch_top_story_ids():
    """
    Fetch first 500 top story IDs from the TOP_STORIES_URL.
    """
    try:
        response = requests.get(TOP_STORIES_URL, headers=headers)
        response.raise_for_status()
        return response.json()[:500]
    except requests.RequestException as e:
        print(f"Failed to fetch top story IDs: {e}")
        return []

def fetch_story_details(story_id):
    """
    Fetch individual story details using every story's  ID.
    """
    try:
        response = requests.get(
            STORIES_DETAILS_URL.format(id=story_id),
            headers=headers
        )
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Failed to fetch story {story_id}: {e}")
        return None

def main():
    top_story_ids = fetch_top_story_ids()

    if not top_story_ids:
        print("No stories fetched.")
        return

    stories_data = []
    category_counts = {category: 0 for category in categories}

    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Loop through each category
    for category in categories.keys():
        print(f"Collecting {category} stories...")

        # Sleep once per category as per instructions given 
        time.sleep(2)

        for story_id in top_story_ids:
            # Stop once when the 25 stories collected for this category
            if category_counts[category] >= 25:
                break

            story = fetch_story_details(story_id)

            if not story:
                continue

            title = story.get("title", "")

            matched_category = get_category(title)

            if matched_category == category:
                extracted_story = {
                    "post_id": story.get("id"),
                    "title": title,
                    "category": category,
                    "score": story.get("score", 0),
                    "num_comments": story.get("descendants", 0),
                    "author": story.get("by", "unknown"),
                    "collected_at": current_time
                }

                stories_data.append(extracted_story)
                category_counts[category] += 1

    # Create data folder if the folder doesn't exist
    os.makedirs("data", exist_ok=True)

    # File name with the current date
    file_date = datetime.now().strftime("%Y%m%d")
    file_path = f"data/trends_{file_date}.json"

    # Saving JSON file
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(stories_data, file, indent=4)

    print(
        f"Collected {len(stories_data)} stories. "
        f"Saved to {file_path}"
    )


if __name__ == "__main__":
    main()