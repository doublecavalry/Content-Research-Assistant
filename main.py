import os
import requests
from bs4 import BeautifulSoup
from notion_client import Client
from datetime import datetime

# ======================
# Config
# ======================
NOTION_TOKEN = os.getenv("NOTION_TOKEN")
DATABASE_ID = os.getenv("DATABASE_ID")

KEYWORDS = [
    "AI",
    "Web3",
    "自媒体"
]

notion = Client(auth=NOTION_TOKEN)


# ======================
# Save to Notion
# ======================
def save_to_notion(title, url, platform, keyword):
    try:
        notion.pages.create(
            parent={"database_id": DATABASE_ID},
            properties={
                "Title": {
                    "title": [
                        {
                            "text": {
                                "content": title[:100]
                            }
                        }
                    ]
                },
                "Platform": {
                    "rich_text": [
                        {
                            "text": {
                                "content": platform
                            }
                        }
                    ]
                },
                "URL": {
                    "url": url
                },
                "Keyword": {
                    "rich_text": [
                        {
                            "text": {
                                "content": keyword
                            }
                        }
                    ]
                },
                "Time": {
                    "date": {
                        "start": datetime.utcnow().isoformat()
                    }
                }
            }
        )
        print(f"Saved: {title}")

    except Exception as e:
        print(f"Save failed: {e}")


# ======================
# Twitter Search
# ======================
def search_twitter(keyword):
    url = f"https://twitter.com/search?q={keyword}&src=typed_query"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:
        res = requests.get(url, headers=headers, timeout=10)

        if res.status_code != 200:
            return []

        soup = BeautifulSoup(res.text, "html.parser")

        results = []

        for a in soup.find_all("a", href=True):
            href = a["href"]
            text = a.get_text(strip=True)

            if "/status/" in href and text:
                results.append({
                    "title": text[:80],
                    "url": "https://twitter.com" + href,
                    "platform": "Twitter"
                })

            if len(results) >= 5:
                break

        return results

    except Exception as e:
        print(f"Twitter error: {e}")
        return []


# ======================
# Zhihu Search
# ======================
def search_zhihu(keyword):
    url = f"https://www.zhihu.com/search?type=content&q={keyword}"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    try:
        res = requests.get(url, headers=headers, timeout=10)

        soup = BeautifulSoup(res.text, "html.parser")

        results = []

        for a in soup.find_all("a", href=True):
            title = a.get_text(strip=True)
            href = a["href"]

            if title and href.startswith("http"):
                results.append({
                    "title": title[:80],
                    "url": href,
                    "platform": "知乎"
                })

            if len(results) >= 5:
                break

        return results

    except Exception as e:
        print(f"Zhihu error: {e}")
        return []


# ======================
# Run
# ======================
def main():
    all_results = []

    for keyword in KEYWORDS:
        print(f"Searching: {keyword}")

        twitter_results = search_twitter(keyword)
        zhihu_results = search_zhihu(keyword)

        results = twitter_results + zhihu_results
        all_results.extend(results)

        for item in results:
            save_to_notion(
                item["title"],
                item["url"],
                item["platform"],
                keyword
            )

    print(f"Done. Total: {len(all_results)}")


if __name__ == "__main__":
    main()
