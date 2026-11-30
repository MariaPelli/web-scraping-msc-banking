"""Download and parse a daily exchange-rate XML file. Run with python -m scrapers.ecb."""
import argparse
import re
from datetime import date
from decimal import Decimal
from xml.etree import ElementTree as ET

import requests

from .common import ROOT, now, save_run

URL = "https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml"
SAMPLE = "data/samples/ezb_sample.xml"
NS = {"fx": "http://www.ecb.int/vocabulary/2002-08-01/eurofxref"}
FIELDS = ("rate_date", "base_currency", "currency", "rate_per_eur")


def parse_rates(xml):
    days = ET.fromstring(xml).findall("fx:Cube/fx:Cube", NS)
    if len(days) != 1:
        raise ValueError("Expected one dated block in the daily feed.")
    day = date.fromisoformat(days[0].attrib["time"]).isoformat()
    rows = []
    seen = set()
    for item in days[0].findall("fx:Cube", NS):
        currency = item.attrib["currency"]
        rate = Decimal(item.attrib["rate"])
        if not re.fullmatch("[A-Z]{3}", currency) or currency in seen:
            raise ValueError(f"Duplicate or invalid currency: {currency}")
        if not rate.is_finite() or rate <= 0:
            raise ValueError(f"Invalid exchange rate for {currency}")
        seen.add(currency)
        rows.append(dict(rate_date=day, base_currency="EUR", currency=currency, rate_per_eur=str(rate)))
    if not {"GBP", "CHF"} <= seen:
        raise ValueError("Both GBP and CHF are required for the basket.")
    return sorted(rows, key=lambda row: row["currency"])


def run(live=False):
    retrieved = now()
    if live:
        response = requests.get(URL, timeout=(15, 30))
        response.raise_for_status()
        xml = response.content
    else:
        xml = (ROOT / SAMPLE).read_bytes()
    rows = parse_rates(xml)
    return save_run("ecb", "live" if live else "sample", {"raw.xml": xml},
                    {"rates.csv": (FIELDS, rows)}, dict(source=URL if live else SAMPLE,
                    retrieved_at_utc=retrieved, rate_date=rows[0]["rate_date"], rows=len(rows)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true")
    print(run(parser.parse_args().live))
