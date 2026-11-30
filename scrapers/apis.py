"""Read CoinGecko prices and Flickr metadata. Run with python -m scrapers.apis."""
import argparse
import json
import math
import os
from datetime import datetime, timezone

import requests
from dotenv import load_dotenv

from .common import ROOT, now, save_run

COINGECKO = "https://api.coingecko.com/api/v3/simple/price"
FLICKR = "https://www.flickr.com/services/rest/"
COINS = ("bitcoin", "ethereum")
QUOTES = ("eur", "chf")
PRICE_FIELDS = ("coin_id", "quote_currency", "price", "provider_updated_at_utc")
PHOTO_FIELDS = ("photo_id", "owner_id", "title", "license_id")


def coin_prices(payload, coins=COINS, quotes=QUOTES):
    rows = []
    for asset in coins:
        record = payload.get(asset)
        if not isinstance(record, dict):
            raise ValueError(f"CoinGecko response is missing {asset}.")
        stamp = record.get("last_updated_at")
        if type(stamp) is not int or stamp <= 0:
            raise ValueError(f"Invalid update time for {asset}.")
        updated = datetime.fromtimestamp(stamp, timezone.utc).isoformat()
        for quote in quotes:
            price = record.get(quote)
            if type(price) not in (int, float) or not math.isfinite(price) or price <= 0:
                raise ValueError(f"Invalid price for {asset}/{quote}.")
            rows.append(dict(coin_id=asset, quote_currency=quote.upper(),
                             price=price, provider_updated_at_utc=updated))
    return rows


def flickr_photos(payload, limit=5):
    if payload.get("stat") != "ok":
        raise ValueError(f"Flickr rejected the request (API code {payload.get('code', 'unknown')}).")
    page = payload.get("photos")
    if not isinstance(page, dict) or not isinstance(page.get("photo"), list):
        raise ValueError("Missing photos.photo array.")
    items = page["photo"]
    total, pages, size = int(page["total"]), int(page["pages"]), int(page["perpage"])
    if (int(page["page"]) != 1 or not 0 <= len(items) <= min(limit, size, total)
            or pages < 0 or (total > 0 and pages < 1)):
        raise ValueError("Inconsistent page numbers or result counts.")
    rows = []
    seen = set()
    for item in items:
        photo_id = item.get("id")
        if not isinstance(photo_id, str) or not photo_id or photo_id in seen:
            raise ValueError("Missing or duplicate Flickr photo ID.")
        if not isinstance(item.get("owner"), str) or not item["owner"] or not isinstance(item.get("title"), str):
            raise ValueError("Missing photo owner or title.")
        if not str(item.get("license")).isdigit():
            raise ValueError("Missing or invalid licence ID.")
        seen.add(photo_id)
        rows.append(dict(photo_id=photo_id, owner_id=item["owner"],
                         title=item["title"], license_id=str(item["license"])))
    return rows


def load_payload(provider, endpoint, params, live):
    if not live:
        relative = f"data/samples/{provider}_sample.json"
        raw = (ROOT / relative).read_bytes()
        envelope = json.loads(raw)
        if envelope["_sample_metadata"]["synthetic"] is not True:
            raise ValueError("Expected an explicitly labelled teaching sample.")
        return envelope["payload"], raw, relative
    load_dotenv(ROOT / ".env", override=False)
    key_name = "FLICKR_API_KEY" if provider == "flickr" else "COINGECKO_DEMO_API_KEY"
    key = os.getenv(key_name, "").strip()
    if not key:
        raise ValueError(f"Set {key_name} in .env to enable this live demonstration.")
    headers = {}
    if provider == "flickr":
        params = dict(params, api_key=key)
    else:
        headers["x-cg-demo-api-key"] = key
    # A Flickr request URL can contain a key. Keep diagnostics and provenance free of it.
    try:
        response = requests.get(endpoint, params=params, headers=headers,
                                allow_redirects=False, timeout=(5, 20))
    except requests.RequestException:
        raise RuntimeError(f"{provider}: network error or timeout.") from None
    if response.status_code != 200:
        advice = {401: "Check credentials.", 403: "Check access.", 429: "Wait before retrying."}
        raise RuntimeError(f"{provider}: HTTP {response.status_code}. "
                           + advice.get(response.status_code, "Check the endpoint and provider status."))
    return response.json(), response.content, endpoint


def run(provider, live=False):
    retrieved = now()
    if provider == "coingecko":
        params = dict(ids=",".join(COINS), vs_currencies=",".join(QUOTES), include_last_updated_at="true")
        payload, raw, source = load_payload(provider, COINGECKO, params, live)
        rows, fields = coin_prices(payload), PRICE_FIELDS
    elif provider == "flickr":
        params = dict(method="flickr.photos.search", text="Winterthur", media="photos",
                      safe_search=1, page=1, per_page=5, extras="license", format="json", nojsoncallback=1)
        payload, raw, source = load_payload(provider, FLICKR, params, live)
        rows, fields = flickr_photos(payload), PHOTO_FIELDS
    else:
        raise ValueError(f"Unknown provider {provider}.")
    return save_run(provider, "live" if live else "sample", {"raw.json": raw},
                    {"records.csv": (fields, rows)}, dict(source=source, retrieved_at_utc=retrieved,
                    rows=len(rows), live_request_parameters=params))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live-coingecko", action="store_true")
    parser.add_argument("--live-flickr", action="store_true")
    args = parser.parse_args()
    print(run("coingecko", args.live_coingecko))
    print(run("flickr", args.live_flickr))
