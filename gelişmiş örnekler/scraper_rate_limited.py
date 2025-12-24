"""Basit rate-limited asenkron örnek: token-bucket benzeri basit sınıf ile saniyede N isteği sınırla."""

import asyncio
import aiohttp
from time import monotonic
from bs4 import BeautifulSoup


class SimpleRateLimiter:
    def __init__(self, rate: int, per: float = 1.0):
        # rate: izin verilen istek sayısı, per: zaman aralığı (saniye)
        self._interval = per / rate
        self._lock = asyncio.Lock()
        self._last = 0.0

    async def wait(self) -> None:
        async with self._lock:
            now = monotonic()
            wait_for = self._interval - (now - self._last)
            if wait_for > 0:
                await asyncio.sleep(wait_for)
            self._last = monotonic()


async def fetch_with_rate(session: aiohttp.ClientSession, url: str, limiter: SimpleRateLimiter):
    await limiter.wait()
    async with session.get(url, timeout=10) as resp:
        resp.raise_for_status()
        return await resp.text()


async def main(urls: list[str]):
    limiter = SimpleRateLimiter(rate=2, per=1.0)  # 2 istek / saniye
    async with aiohttp.ClientSession(headers={"User-Agent": "ExampleBot/1.0"}) as session:
        tasks = [asyncio.create_task(fetch_with_rate(session, u, limiter)) for u in urls]
        results = await asyncio.gather(*tasks, return_exceptions=True)
    for u, r in zip(urls, results):
        if isinstance(r, Exception):
            print(u, "-> error:", r)
        else:
            soup = BeautifulSoup(r, "lxml")
            title = soup.title.string.strip() if soup.title else None
            print(u, "->", title)


if __name__ == "__main__":
    sample = [
        "https://example.com",
        "https://httpbin.org/html",
        "https://example.com",
    ]
    asyncio.run(main(sample))
