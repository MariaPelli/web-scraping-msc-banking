"""Collect at most two catalogue pages. Run with python -m scrapers.books [--live]."""
import argparse
import re
import time
from contextlib import nullcontext
from decimal import Decimal
from urllib.parse import urljoin, urlsplit

import requests
from bs4 import BeautifulSoup

from .common import ROOT, now, save_run, teaching_server

LIVE_URL = "https://books.toscrape.com/"
SAMPLE_BASE = "https://catalogue.invalid/"  # Stable sample identities across local server ports.
RATINGS = {word: i for i, word in enumerate(("One", "Two", "Three", "Four", "Five"), 1)}
AVAILABILITY = {"In stock": True, "Out of stock": False}
FIELDS = ("title", "detail_url", "price_gbp", "rating", "in_stock", "source_page")


def page_link(page_url, href):
    if not href or not href.strip():
        raise ValueError("Missing catalogue link.")
    target = urljoin(page_url, href)
    base, link = urlsplit(page_url), urlsplit(target)
    if (base.scheme, base.netloc) != (link.scheme, link.netloc):
        raise ValueError("Catalogue link leaves the selected origin.")
    return target


def extract_page(html, page_url):
    soup = BeautifulSoup(html, "lxml", from_encoding="utf-8")
    cards = soup.select("article.product_pod")
    if not cards:
        raise ValueError("No product cards. Inspect the response and selector.")
    rows = []
    for card in cards:
        link = card.select_one("h3 a[title][href]")
        price = card.select_one(".price_color")
        rating = card.select_one(".star-rating")
        availability = card.select_one(".availability")
        if any(node is None for node in (link, price, rating, availability)):
            raise ValueError("Incomplete product card.")
        title = link["title"].strip()
        amount = re.fullmatch(r"£(\d+\.\d{2})", price.get_text(strip=True))
        stars = [RATINGS[label] for label in rating.get("class", []) if label in RATINGS]
        stock = " ".join(availability.stripped_strings)
        if not title or not amount or Decimal(amount[1]) <= 0 or len(stars) != 1 or stock not in AVAILABILITY:
            raise ValueError(f"Unknown or missing product value on {page_url}: {title!r}.")
        rows.append(dict(title=title, detail_url=page_link(page_url, link["href"]),
                         price_gbp=amount[1], rating=stars[0], in_stock=AVAILABILITY[stock],
                         source_page=page_url))
    nav = soup.select_one("li.next")
    next_url = None
    if nav is not None:
        anchor = nav.select_one("a[href]")
        next_url = page_link(page_url, anchor.get("href") if anchor else None)
    # Check the navigation against the catalogue's independently printed page count.
    position = soup.select_one("li.current")
    label = " ".join(position.stripped_strings) if position else ""
    counter = re.fullmatch(r"Page\s+(\d+)\s+of\s+(\d+)", label)
    if not counter:
        raise ValueError("Unable to confirm the catalogue page count.")
    number, total = map(int, counter.groups())
    if not 1 <= number <= total or (number < total) != bool(next_url):
        raise ValueError("Page counter and Next link disagree.")
    return rows, next_url, number, total


def unique_books(observations):
    books = {}
    for row in observations:
        key = row["detail_url"]
        if key in books:
            if any(books[key][f] != row[f] for f in ("title", "price_gbp", "rating", "in_stock")):
                raise ValueError(f"Conflicting observations for {key}")
        else:
            books[key] = row
    return list(books.values())


def shortlist(books, minimum_rating=4, ceiling_gbp=Decimal("25")):
    selected = [r for r in books if r["in_stock"] and r["rating"] >= minimum_rating
                and Decimal(r["price_gbp"]) <= ceiling_gbp]
    return sorted(selected, key=lambda r: (Decimal(r["price_gbp"]), r["detail_url"]))


def run(live=False):
    mode = "live" if live else "sample"
    started = now()
    pages, observations, raw, visited = [], [], {}, set()
    server = nullcontext(LIVE_URL) if live else teaching_server(ROOT / "data/teaching/books")
    with server as transport, requests.Session() as session:
        session.trust_env = live
        session.headers["User-Agent"] = "WebScrapingWorkshop/1.0 (educational exercise)"
        origin = LIVE_URL if live else SAMPLE_BASE
        current = origin if live else urljoin(origin, "page-1.html")
        for index in (1, 2):
            if live and index > 1:
                time.sleep(1)
            request_url = current if live else urljoin(transport, urlsplit(current).path.lstrip("/"))
            response = session.get(request_url, timeout=(15, 30), allow_redirects=False)
            if response.status_code != 200 or "text/html" not in response.headers.get("Content-Type", ""):
                raise ValueError(f"Expected an HTML page at {current}. HTTP {response.status_code}.")
            visited.add(current)
            rows, following, number, total = extract_page(response.content, current)
            if number != index or following in visited:
                raise ValueError("Pagination returned a repeated or unexpected page.")
            filename = f"page-{index}.html"
            raw[filename] = response.content
            pages.append(dict(url=current, raw_file=filename, records=len(rows), total_pages=total))
            observations.extend(rows)
            current = following
            if current is None:
                break
    books = unique_books(observations)
    selected = shortlist(books)
    if not live and (len(pages), len(observations), len(books), len(selected)) != (2, 6, 5, 2):
        raise ValueError("Synthetic catalogue reconciliation failed.")
    metadata = dict(source=LIVE_URL if live else "data/teaching/books", retrieved_at_utc=started,
                    pages=pages, observations=len(observations), unique_books=len(books),
                    duplicates=len(observations) - len(books), selected=len(selected),
                    stop_reason="page_limit" if current else "no_next_page", next_page=current)
    return save_run("books", mode, raw, {"observations.csv": (FIELDS, observations),
                    "catalogue.csv": (FIELDS, books), "shortlist.csv": (FIELDS, selected)}, metadata)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--live", action="store_true")
    print(run(cli.parse_args().live))
