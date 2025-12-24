Gelişmiş Örnekler — Web Scraping

Bu klasör `web_scraper.py` ile aynı konuya (web scraping) ilişkin gelişmiş örnekler içerir.

Dosyalar:
- `async_aiohttp_scraper.py`: `aiohttp` ile asenkron, semaphore, retry uygulaması.
- `scraper_rate_limited.py`: Basit rate limiter ile istek hız kontrolü.
- `scraper_to_sqlite.py`: `requests` ile senkron çekim ve sonuçları SQLite'a kaydetme.

Gereksinimler (örnek):
- aiohttp
- beautifulsoup4
- lxml
- requests

Sanal ortamınızda yüklemek için (örnekte `egitim_ortami` kullanıldı):

```bash
/home/mehmetcelik/Uludağ/egitim_ortami/bin/pip install aiohttp beautifulsoup4 lxml requests
```

Çalıştırma örnekleri:

Asenkron örnek:

```bash
/home/mehmetcelik/Uludağ/egitim_ortami/bin/python gelişmiş\ örnekler/async_aiohttp_scraper.py
```

Senkron -> SQLite:

```bash
/home/mehmetcelik/Uludağ/egitim_ortami/bin/python gelişmiş\ örnekler/scraper_to_sqlite.py
```

Rate-limited asenkron:

```bash
/home/mehmetcelik/Uludağ/egitim_ortami/bin/python gelişmiş\ örnekler/scraper_rate_limited.py
```

Notlar:
- Çalıştırmadan önce gerekli paketleri yükleyin.
- Başka araçlarla (Selenium, Playwright) başlık, dinamik içerik veya JS render gereken sayfalar için örnekler eklenebilir.
