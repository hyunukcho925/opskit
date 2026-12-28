"""Naver blog search through NAVER API HUB. Stdlib only.

Limits from 2027-01-25 (ncloud notice 2366): display <= 20, start <= 181, no sort=date, 5,000 calls a day and
20 a second per application.
"""
import json
import time
import urllib.parse
import urllib.request

API = 'https://naverapihub.apigw.ntruss.com/search/v1/blog'
PAGE = 20


def blog_page(query, key_id, key, start=1, timeout=20) -> list:
    """One page of blog results (relevance order). HTTP errors are raised."""
    url = API + '?' + urllib.parse.urlencode({'query': query, 'display': PAGE, 'start': start})
    req = urllib.request.Request(url, headers={'X-NCP-APIGW-API-KEY-ID': key_id, 'X-NCP-APIGW-API-KEY': key})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)['items']


def blog_found(query, log_no, key_id, key, pages=5) -> bool:
    """Is post `log_no` in the first pages*20 blog results? Stops at the page that has it, or at the last page."""
    for n in range(pages):
        if n:
            time.sleep(0.1)  # stay under 20 calls a second
        items = blog_page(query, key_id, key, start=1 + n * PAGE)
        if any(i.get('link', '').rstrip('/').endswith(f'/{log_no}') for i in items):
            return True
        if len(items) < PAGE:
            break
    return False
