from dotenv import load_dotenv
import os
import requests

load_dotenv()
NEWS_API_KEY = os.getenv("NEWS_API_KEY")
SOURCES = ["bbc-news", "cnn", "fox-news", "the-guardian-uk", "al-jazeera-english"]

def fetch_headlines():
    all_news = []
    for source in SOURCES:
        url = f"https://newsapi.org/v2/top-headlines?sources={source}&apiKey={NEWS_API_KEY}"
        try:
            r = requests.get(url, timeout=10)
            r.raise_for_status()
            data = r.json()

            for article in data.get("articles", []):
                title = article.get("title")
                url = article.get("url")  
                if title:
                    all_news.append({
                        "source": source,
                        "title": title,
                        "url": url
                    })
        except Exception as e:
            print(f"⚠️ Error fetching {source}: {e}")

    return all_news
