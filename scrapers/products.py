"""Read the source, render it with Selenium, and reconcile both states."""
import os
from collections import Counter
from decimal import Decimal
from urllib.parse import quote

import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from .common import ROOT, now, save_run, teaching_server

SOURCE = "data/teaching/dynamic_products.html"
SELECTOR = "#products tbody tr"
FIELDS = ("id", "name", "category", "price_chf", "available")


def render_page(raw_html, click_limit=3):
    load_dotenv(ROOT / ".env", override=False)
    endpoint = os.getenv("SELENIUM_REMOTE_URL") or f"http://127.0.0.1:{os.getenv('SELENIUM_PORT', '4444')}"
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1280,900")
    with webdriver.Remote(command_executor=endpoint, options=options) as browser:
        # The browser can be in another container. This page has no external assets.
        browser.get("data:text/html;charset=utf-8," + quote(raw_html, safe=""))
        wait = WebDriverWait(browser, 12)
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, SELECTOR)))
        first = browser.page_source
        total = int(browser.find_element(By.ID, "products").get_dom_attribute("data-total"))
        count = len(browser.find_elements(By.CSS_SELECTOR, SELECTOR))
        clicks = 0
        while count < total and clicks < click_limit:
            wait.until(EC.element_to_be_clickable((By.ID, "load-more"))).click()
            wait.until(lambda page: len(page.find_elements(By.CSS_SELECTOR, SELECTOR)) > count)
            count = len(browser.find_elements(By.CSS_SELECTOR, SELECTOR))
            clicks += 1
        if count != total:
            raise ValueError(f"Loaded {count} of {total} advertised rows after {clicks} clicks.")
        names = [node.text for node in browser.find_elements(By.CSS_SELECTOR, "#products tbody .name")]
        return first, browser.page_source, browser.get_screenshot_as_png(), names, clicks


def extract_products(html):
    records = []
    seen = set()
    for row in BeautifulSoup(html, "lxml").select(SELECTOR):
        values = {cell["class"][0]: cell.get_text(strip=True) for cell in row.select("td[class]")}
        product_id = row["data-id"]
        stock = {"true": True, "false": False}[row["data-available"]]
        if not product_id or product_id != values["id"] or product_id in seen:
            raise ValueError("Missing, inconsistent or duplicate product ID.")
        price = Decimal(values["price"])
        if not price.is_finite() or price <= 0 or not values["name"] or not values["category"]:
            raise ValueError(f"Incomplete product details for {product_id}.")
        if values["available"] != ("Yes" if stock else "No"):
            raise ValueError(f"Availability attribute and label disagree for {product_id}.")
        seen.add(product_id)
        records.append(dict(id=product_id, name=values["name"], category=values["category"],
                            price_chf=str(price), available=stock))
    return records


def run(click_limit=3):
    started = now()
    with teaching_server((ROOT / SOURCE).parent) as base, requests.Session() as session:
        session.trust_env = False
        response = session.get(base + "dynamic_products.html", timeout=10)
        response.raise_for_status()
        raw = response.content
    original = BeautifulSoup(raw, "lxml")
    if original.select_one("#products tbody") is None or original.select(SELECTOR):
        raise ValueError("Expected an empty table body in the original teaching page.")
    first, final, screenshot, names, clicks = render_page(raw.decode("utf-8"), click_limit=click_limit)
    initial, products = extract_products(first), extract_products(final)
    if len(initial) != 3 or len(products) != 6 or names != [r["name"] for r in products]:
        raise ValueError("Rendered rows disagree with the expected fixture or direct DOM inspection.")
    available = [p for p in products if p["available"]]
    selected = sorted((p for p in available if Decimal(p["price_chf"]) <= 30),
                      key=lambda r: (Decimal(r["price_chf"]), r["id"]))
    counts = Counter(p["category"] for p in selected)
    totals = [{"category": cat, "count": counts[cat],
               "total_chf": str(sum(Decimal(p["price_chf"]) for p in selected if p["category"] == cat))}
              for cat in sorted(counts)]
    files = {"original.html": raw, "first.html": first.encode(), "final.html": final.encode(),
             "rendered.png": screenshot}
    return save_run("products", "sample", files,
                    {"catalogue.csv": (FIELDS, products), "selection.csv": (FIELDS, selected),
                     "categories.csv": (("category", "count", "total_chf"), totals)},
                    dict(source=SOURCE, currency="CHF", retrieved_at_utc=started,
                         raw_rows=0, first_rows=len(initial), final_rows=len(products), clicks=clicks,
                         available=len(available), selected=len(selected), maximum_chf=30))


if __name__ == "__main__":
    print(run())
