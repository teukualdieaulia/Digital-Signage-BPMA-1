"""Lightweight static + real-time commodity proxy server for BPMA Digital Signage."""

from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone, timedelta
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
import os
import re
import time
import urllib.parse
import urllib.request

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PORT = int(os.environ.get("PORT", "8000"))

COMMODITIES = [
    {"id": "tembaga", "name": "Tembaga", "symbol": "HG=F", "icon": "us", "decimals": 4, "defaultMonth": "Mar 27", "defaultPrice": 5.5992},
    {"id": "wti", "name": "Minyak Mentah WTI", "symbol": "CL=F", "icon": "us", "decimals": 2, "defaultMonth": "Jan 27", "defaultPrice": 82.31},
    {"id": "brent", "name": "Minyak Brent", "symbol": "BZ=F", "icon": "uk", "decimals": 2, "defaultMonth": "Feb 27", "defaultPrice": 90.66},
    {"id": "gas_alam", "name": "Gas Alam", "symbol": "NG=F", "icon": "us", "decimals": 3, "defaultMonth": "Jan 27", "defaultPrice": 3.630},
    {"id": "emas", "name": "Emas", "symbol": "GC=F", "icon": "gold", "decimals": 2, "defaultMonth": "Feb 27", "defaultPrice": 3736.87},
    {"id": "perak", "name": "Perak", "symbol": "SI=F", "icon": "silver", "decimals": 3, "defaultMonth": "Mar 27", "defaultPrice": 45.408},
]

_CACHE = {"timestamp": 0.0, "payload": None}
_CACHE_TTL_SEC = 15.0

_MONTH_RE = re.compile(r"\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+\d{2}\b")


def _fetch_yahoo_quote(item):
    """Fetch a single futures quote from Yahoo Finance v8 chart API."""
    symbol = urllib.parse.quote(item["symbol"], safe="")
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}?interval=1d&range=2d"
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            "Accept": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=6) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        meta = data["chart"]["result"][0]["meta"]
        price = float(meta["regularMarketPrice"])
        prev_close = meta.get("chartPreviousClose") or meta.get("previousClose") or price
        prev_close = float(prev_close)
        change = price - prev_close
        change_pct = (change / prev_close * 100.0) if prev_close else 0.0
        short_name = meta.get("shortName") or ""
        m = _MONTH_RE.search(short_name)
        month = m.group(0) if m else item["defaultMonth"]
        return {
            "id": item["id"],
            "name": item["name"],
            "symbol": item["symbol"],
            "icon": item["icon"],
            "decimals": item["decimals"],
            "month": month,
            "price": price,
            "change": change,
            "changePct": change_pct,
            "live": True,
        }
    except Exception:
        return None


def get_commodities_payload():
    """Return cached or freshly fetched commodity futures quotes."""
    now = time.time()
    if _CACHE["payload"] and (now - _CACHE["timestamp"] < _CACHE_TTL_SEC):
        return _CACHE["payload"]

    with ThreadPoolExecutor(max_workers=6) as pool:
        results = list(pool.map(_fetch_yahoo_quote, COMMODITIES))

    items = []
    live_count = 0
    for item, fetched in zip(COMMODITIES, results):
        if fetched is not None:
            items.append(fetched)
            live_count += 1
        else:
            items.append({
                "id": item["id"],
                "name": item["name"],
                "symbol": item["symbol"],
                "icon": item["icon"],
                "decimals": item["decimals"],
                "month": item["defaultMonth"],
                "price": item["defaultPrice"],
                "change": 0.0,
                "changePct": 0.0,
                "live": False,
            })

    wib = timezone(timedelta(hours=7))
    payload = {
        "updatedAt": datetime.now(wib).strftime("%H:%M:%S WIB"),
        "liveCount": live_count,
        "items": items,
    }
    if live_count > 0:
        _CACHE["timestamp"] = now
        _CACHE["payload"] = payload
    return payload


class SignageHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE_DIR, **kwargs)

    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        super().end_headers()

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == "/api/commodities":
            payload = get_commodities_payload()
            body = json.dumps(payload).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        super().do_GET()


if __name__ == "__main__":
    httpd = ThreadingHTTPServer(("0.0.0.0", PORT), SignageHandler)
    print(f"BPMA Digital Signage server running at http://localhost:{PORT}")
    httpd.serve_forever()
