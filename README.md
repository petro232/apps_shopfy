# apps_shopy

A Scrapy spider that scrapes app data from the Shopify App Store.

## Features
- Scrapes app name, URL, rating, description, categories, and developer info.
- Supports pagination to go through multiple search pages.
- Uses Playwright to handle dynamic content and JavaScript-rendered pages.
- Includes simple stealth measures (navigator.webdriver override, random scrolls).
- Saves scraped data to **SQLite** via pipeline and optionally to JSON/CSV.

## Requirements
- Python 3.11+
- Scrapy
- scrapy-playwright
- Playwright browsers installed (`playwright install`)
- SQLite (built into Python)

## How to Run
1. Clone the repository:
```bash
git clone https://github.com/petro232/apps_shopy.git
cd apps_shopy
