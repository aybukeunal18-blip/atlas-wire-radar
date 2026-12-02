# 🌍 Atlas Wire Radar — Automated Global News Curation Pipeline

**Atlas Wire Radar** is a serverless, zero-cost automated news aggregation, summarization, and editorial curation pipeline built with Python, Google Gemini AI, GitHub Actions, and the Telegram Bot API.

It continuously monitors trusted global media sources across **AI & Technology, Economy, World News, and Geopolitics**, filters out duplicate stories, transforms raw RSS feeds into structured journalistic briefs using LLM prompt engineering, and delivers ready-to-publish drafts directly to an editorial Telegram channel.

---

## 🏗️ System Architecture & Workflow

1. **Scheduled Trigger (`GitHub Actions`):** Runs automatically every hour (`cron: '0 * * * *'`) on an Ubuntu runner without requiring dedicated server infrastructure.
2. **Multi-Source Ingestion (`feedparser`):** Aggregates real-time RSS feeds from major outlets (TechCrunch, The Verge, VentureBeat, OpenAI, Google AI, CNBC, MarketWatch, BBC, Al Jazeera, Axios, and Reuters).
3. **Deduplication & State Management (`JSON`):** Tracks processed article URLs in `seen_news.json` and automatically commits state updates back to the repository to prevent duplicate alerts.
4. **AI Editorial Summarization (`Google Gemini API`):** Uses `gemini-3.5-flash-lite` with structured prompt constraints to synthesize breaking news into concise, high-impact X (Twitter) drafts with key takeaways and market/global impact analysis.
5. **Real-Time Delivery (`Telegram Bot API`):** Pushes formatted drafts paired with clean source attribution links to a private Telegram workspace for final editorial review.

---

## 🛠️ Tech Stack

* **Language:** Python 3.11
* **LLM & AI:** Google GenAI SDK (`gemini-3.5-flash-lite`)
* **Automation / CI-CD:** GitHub Actions (Cron Scheduler & Automated Git Commits)
* **Data Parsing & HTTP:** `feedparser`, `requests`
* **Notification Interface:** Telegram Bot API

---

## 🔒 Security & Configuration

All sensitive credentials (`GEMINI_API_KEY`, `TELEGRAM_TOKEN`, `CHAT_ID`) are decoupled from the codebase and securely injected at runtime via **GitHub Repository Secrets**.
