# VC Signal Scout

## Overview
<img width="800" height="429" alt="image" src="https://github.com/user-attachments/assets/850c7e13-0e15-427c-bc71-72190770ec7d" />
<img width="800" height="340" alt="image" src="https://github.com/user-attachments/assets/0d98e3ef-49e9-4fad-859d-d333c0ad0fe8" />

This project is a lightweight signal collection tool designed to help venture funds identify high-signal startups using public web signals.

It collects structured signals from multiple public RSS feeds and presents them in a searchable interface.

## Sources Used

1. Product Hunt RSS – Startup launch signals
2. Hacker News RSS – Community traction & Show HN signals
3. TechCrunch RSS – Media coverage & funding signals

All sources are public and require no login or restricted access.

## What This Prototype Demonstrates

- Multi-source ingestion pipeline
- Deduplication using URL hashing
- Basic rate limiting (1 second per source)
- Source-weighted confidence scoring
- Structured output (CSV format)
- Streamlit viewer with:
  - Search by entity
  - Filter by source
  - Confidence threshold slider
  - CSV export

## Output Schema

Fields stored:

- entity_name
- entity_url
- signal_type
- signal_text
- signal_date
- source_name
- source_url
- category_tag
- confidence
- scraped_at

## Setup & Run

1. Install dependencies:
   pip install requests beautifulsoup4 pandas streamlit feedparser

2. Run signal collection:
   python scout.py

3. Launch viewer:
   streamlit run viewer.py
