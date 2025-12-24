"""Basit web scraper örneği: example.com başlığını alır."""

# Açıklama:
# - `requests` ile sayfa içeriğini çekiyoruz.
# - `BeautifulSoup` ile `title` ve `h1` etiketlerini parse ediyoruz.

import requests
from bs4 import BeautifulSoup

def scrape_example():
    url = 'https://example.com'
    resp = requests.get(url, timeout=10)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, 'html.parser')
    title = soup.find('title').get_text(strip=True) if soup.find('title') else None
    h1 = soup.find('h1').get_text(strip=True) if soup.find('h1') else None
    return {'url': url, 'title': title, 'h1': h1}

if __name__ == '__main__':
    data = scrape_example()
    print('Scrape result:')
    for k,v in data.items():
        print(f'{k}: {v}')
