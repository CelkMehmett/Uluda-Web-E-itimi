"""Senkron örnek: `requests` + `BeautifulSoup` ile sayfayı çekip SQLite'a kaydetme."""

import requests
import sqlite3
import time
from bs4 import BeautifulSoup

DB_PATH = "scraped.db"


def ensure_db(path: str = DB_PATH) -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS pages (
            id INTEGER PRIMARY KEY,
            url TEXT UNIQUE,
            title TEXT,
            fetched_at REAL
        )
        """
    )
    conn.commit()
    return conn


def scrape_and_store(urls: list[str], db_path: str = DB_PATH) -> None:
    conn = ensure_db(db_path)
    cur = conn.cursor()
    for url in urls:
        try:
            r = requests.get(url, timeout=10)
            r.raise_for_status()
            soup = BeautifulSoup(r.text, "lxml")
            title = soup.title.string.strip() if soup.title else None
            cur.execute(
                "INSERT OR REPLACE INTO pages (url, title, fetched_at) VALUES (?, ?, ?)",
                (url, title, time.time()),
            )
            conn.commit()
            print(f"Stored: {url} -> {title}")
        except Exception as e:
            print(f"Error scraping {url}: {e}")
    conn.close()


if __name__ == "__main__":
    sample = ["https://example.com", "https://httpbin.org/html"]
    scrape_and_store(sample)
