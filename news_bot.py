import json
import os
import time
import feedparser
from google import genai
import requests

TELEGRAM_TOKEN = os.environ["TELEGRAM_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]
GEMINI_API_KEY = os.environ["GEMINI_API_KEY"]

RSS_FEEDS = {
    "AI & TECHNOLOGY": [
        "https://openai.com/blog/rss.xml",
        "https://blog.google/technology/ai/rss/",
        "https://venturebeat.com/category/ai/feed/",
        "https://techcrunch.com/category/artificial-intelligence/feed/",
        "https://www.theverge.com/rss/ai-artificial-intelligence/index.xml",
        "https://news.google.com/rss/search?q=when:2h+(OpenAI+OR+Anthropic+OR+DeepMind+OR+xAI+OR+LLM)+when:2h&hl=en-US&gl=US&ceid=US:en",
    ],
    "ECONOMY": [
        "https://www.cnbc.com/id/100003114/device/rss/rss.html",
        "https://feeds.marketwatch.com/marketwatch/topstories/",
        "https://news.google.com/rss/search?q=when:2h+markets+OR+inflation+OR+economy+source:Reuters&hl=en-US&gl=US&ceid=US:en",
    ],
    "WORLD NEWS": [
        "http://feeds.bbci.co.uk/news/world/rss.xml",
        "https://www.aljazeera.com/xml/rss/all.xml",
        "https://news.google.com/rss/search?q=when:2h+breaking+OR+world+source:Reuters&hl=en-US&gl=US&ceid=US:en",
    ],
    "GEOPOLITICS": [
        "https://news.google.com/rss/search?q=when:2h+geopolitics+OR+sanctions+OR+summit+source:Reuters&hl=en-US&gl=US&ceid=US:en",
        "https://api.axios.com/feed/",
    ],
}

HISTORY_FILE = "seen_news.json"
client = genai.Client(api_key=GEMINI_API_KEY)


def load_seen():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_seen(seen_list):
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(seen_list[-1000:], f, indent=2)


def format_tweet(category, title, summary):
    prompt = f"""
    You are a senior news editor for 'Atlas Wire'. Rewrite this news for an X (Twitter) post in crisp, engaging journalistic English.
    Category: {category}
    Title: {title}
    Details: {summary}

    Format strictly like this (max 250 characters total, no hashtags, no links):
    🚨 {category}: [Punchy 1-sentence headline]

    • [Key detail 1]
    • [Key detail 2]

    Why this matters: [1 short sentence on global or market impact]
    """
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    return response.text.strip()


def send_telegram(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": message})


def main():
    seen = load_seen()
    new_items_found = False

    for category, feed_urls in RSS_FEEDS.items():
        for feed_url in feed_urls:
            feed = feedparser.parse(feed_url)
            for entry in feed.entries[:1]:
                if entry.link not in seen:
                    try:
                        tweet_text = format_tweet(
                            category, entry.title, entry.get("summary", "")
                        )
                        source_line = (
                            "📄 Source: Reuters / Official Wire"
                            if "news.google.com" in entry.link
                            else f"📄 Read full report: {entry.link}"
                        )
                        msg = (
                            f"📌 ANA TWEET:\n{tweet_text}\n\n"
                            f"💬 İLK YANIT (LİNK):\n{source_line}"
                        )
                        send_telegram(msg)
                        seen.append(entry.link)
                        new_items_found = True
                        time.sleep(2)
                    except Exception as e:
                        print(f"Hata ({entry.title}): {e}")

    if new_items_found:
        save_seen(seen)


if __name__ == "__main__":
    main()
