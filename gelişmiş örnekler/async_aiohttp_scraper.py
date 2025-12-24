"""Gelişmiş asenkron örnek: `aiohttp` ile eşzamanlı istek, semaphore, basit retry ve başlık parse.

Özellikler:
- `asyncio.Semaphore` ile eşzamanlılık kontrolü
- basit exponential backoff retry
- `aiohttp.TCPConnector` ile bağlantı sınırları
- `BeautifulSoup` ile başlık (title) çıkarma
"""

import asyncio
import aiohttp
from bs4 import BeautifulSoup


async def fetch(session: aiohttp.ClientSession, url: str, sem: asyncio.Semaphore, retries: int = 3):
    backoff = 1.0
    for attempt in range(1, retries + 1):
        try:
            async with sem:
                async with session.get(url, timeout=10) as resp:
                    resp.raise_for_status()
                    return await resp.text()
        except Exception as exc:
            if attempt == retries:
                return exc
            await asyncio.sleep(backoff)
            backoff *= 2


async def parse_title(html: str) -> str | None:
    soup = BeautifulSoup(html, "lxml")
    return soup.title.string.strip() if soup.title else None


async def scrape(urls: list[str]) -> list[dict]:
    sem = asyncio.Semaphore(8)
    connector = aiohttp.TCPConnector(limit_per_host=4)
    headers = {"User-Agent": "Mozilla/5.0 (compatible; ExampleBot/1.0)"}

    async with aiohttp.ClientSession(connector=connector, headers=headers) as session:
        tasks = [asyncio.create_task(fetch(session, u, sem)) for u in urls]
        results = await asyncio.gather(*tasks)

    out: list[dict] = []
    for u, r in zip(urls, results):
        if isinstance(r, Exception):
            out.append({"url": u, "error": str(r)})
        else:
            title = await parse_title(r)
            out.append({"url": u, "title": title})
    return out


if __name__ == "__main__":
    sample = [
        "https://example.com",
        "https://httpbin.org/html",
    ]
    scraped = asyncio.run(scrape(sample))
    for item in scraped:
        print(item)
