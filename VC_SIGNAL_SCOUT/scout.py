import feedparser
import pandas as pd
from datetime import datetime
import time
import hashlib
import html

# Public RSS Sources (VC-relevant signals)
rss_feeds = [
    "https://www.producthunt.com/feed",
    "https://hnrss.org/newest",
    "https://hnrss.org/frontpage",
    "https://techcrunch.com/feed/"
]

data = []
seen = set()

for feed_url in rss_feeds:
    feed = feedparser.parse(feed_url)

    # Clean source name (fix encoding issues)
    source_name = html.unescape(feed.feed.get("title", "Unknown Source"))

    # Assign confidence score based on source credibility
    if "techcrunch" in feed_url:
        confidence_score = 0.9
    elif "producthunt" in feed_url:
        confidence_score = 0.85
    elif "hnrss" in feed_url:
        confidence_score = 0.75
    else:
        confidence_score = 0.7

    for entry in feed.entries:

        link = entry.get("link", "")
        if not link:
            continue

        # Deduplication using hash of URL
        unique_id = hashlib.md5(link.encode()).hexdigest()
        if unique_id in seen:
            continue
        seen.add(unique_id)

        title_clean = html.unescape(entry.get("title", "Unknown Entity"))

        data.append({
            "entity_name": title_clean,
            "entity_url": link,
            "signal_type": "Launch / Media / Community Signal",
            "signal_text": title_clean,
            "signal_date": entry.get("published", "N/A"),
            "source_name": source_name,
            "source_url": feed_url,
            "category_tag": "launch_media_signal",
            "confidence": confidence_score,
            "scraped_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

    # Basic polite rate limiting
    time.sleep(1)

# Convert to DataFrame
df = pd.DataFrame(data)

# Save to CSV
df.to_csv("signals.csv", index=False)

print(f"Successfully collected {len(df)} unique signals.")