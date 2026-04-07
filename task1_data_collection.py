# task1_data_collection.py

"""
TrendPulse Task 1
This script fetches trending stories from HackerNews API
and groups them into categories based on keywords.
"""

import requests
import json
import os
import time
from datetime import datetime


# API links
top_url = "https://hacker-news.firebaseio.com/v0/topstories.json"
item_url = "https://hacker-news.firebaseio.com/v0/item/{}.json"

# required header
headers = {"User-Agent": "TrendPulse/1.0"}


# category keywords
keyword_map = {
    "technology": ["ai","software","tech","code","computer","data","cloud","api","gpu","llm"],
    "worldnews": ["war","government","country","president","election","climate","attack","global"],
    "sports": ["nfl","nba","fifa","sport","game","team","player","league","championship"],
    "science": ["research","study","space","physics","biology","discovery","nasa","genome"],
    "entertainment": ["movie","film","music","netflix","game","book","show","award","streaming"]
}


stories_list = []
count_per_category = {cat: 0 for cat in keyword_map}

timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# function to detect category
def detect_category(title):

    title = title.lower()

    for category, words in keyword_map.items():

        for word in words:

            if word in title:
                return category

    return None


# get top story ids
try:

    response = requests.get(top_url, headers=headers)

    if response.status_code != 200:
        print("Could not fetch story IDs")
        exit()

    top_ids = response.json()[:500]

except Exception as e:

    print("Error:", e)
    exit()


# collect stories category wise
for category in keyword_map:

    print("Collecting:", category)

    for story_id in top_ids:

        if count_per_category[category] >= 25:
            break

        try:

            story = requests.get(
                item_url.format(story_id),
                headers=headers
            ).json()

            if story is None or "title" not in story:
                continue

            found_category = detect_category(story["title"])

            if found_category == category:

                stories_list.append({
                    "post_id": story.get("id"),
                    "title": story.get("title"),
                    "category": category,
                    "score": story.get("score", 0),
                    "num_comments": story.get("descendants", 0),
                    "author": story.get("by", "unknown"),
                    "collected_at": timestamp
                })

                count_per_category[category] += 1

        except:
            print("Skipping story:", story_id)

    # wait before next category
    time.sleep(2)


# create data folder if missing
if not os.path.exists("data"):
    os.makedirs("data")


date_today = datetime.now().strftime("%Y%m%d")

file_name = f"data/trends_{date_today}.json"


# save json file
with open(file_name, "w", encoding="utf-8") as file:
    json.dump(stories_list, file, indent=4)


print("Collected", len(stories_list), "stories")
print("Saved file:", file_name)