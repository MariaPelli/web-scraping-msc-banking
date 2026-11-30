"""Build the static budget app's dataset from successful catalogue and ECB exports."""
import argparse
import json
from datetime import date
from decimal import Decimal
from fractions import Fraction

from .common import ROOT, atomic_text, latest_run, read_csv


def fx_pair(rows):
    quotes = [r for r in rows if r["currency"] in {"GBP", "CHF"}]
    if (len(quotes) != 2 or {r["currency"] for r in quotes} != {"GBP", "CHF"}
            or {r["base_currency"] for r in quotes} != {"EUR"}
            or len({r["rate_date"] for r in quotes}) != 1):
        raise ValueError("Expected one GBP quote and one CHF quote against EUR for the same date.")
    day = date.fromisoformat(quotes[0]["rate_date"]).isoformat()
    rates = {r["currency"]: Decimal(r["rate_per_eur"]) for r in quotes}
    if any(not r.is_finite() or r <= 0 for r in rates.values()):
        raise ValueError("Both exchange rates must be positive and finite.")
    ratio = Fraction(rates["CHF"]) / Fraction(rates["GBP"])
    return dict(day=day, chf=str(rates["CHF"]), gbp=str(rates["GBP"]),
                numerator=str(ratio.numerator), denominator=str(ratio.denominator))


def build(mode="sample", destination=None):
    books_run, rates_run = latest_run("books", mode), latest_run("ecb", mode)
    books_info, rates_info = [json.loads((path / "manifest.json").read_text(encoding="utf-8"))
                              for path in (books_run, rates_run)]
    if (books_info["dataset"], rates_info["dataset"]) != ("books", "ecb"):
        raise ValueError("The input manifests describe unexpected datasets.")
    if any(m["mode"] != mode for m in (books_info, rates_info)):
        raise ValueError("The input manifests must match the selected mode.")
    rates = fx_pair(read_csv(rates_run / "rates.csv"))
    if rates_info["rate_date"] != rates["day"]:
        raise ValueError("Rates disagree with the date recorded at collection.")
    catalogue = []
    ids = set()
    for row in read_csv(books_run / "catalogue.csv"):
        book_id = row["detail_url"]
        amount = Decimal(row["price_gbp"]) * 100
        rating = int(row["rating"])
        if (not book_id or book_id in ids or not row["title"] or not amount.is_finite()
                or amount <= 0 or amount != amount.to_integral_value() or not 1 <= rating <= 5):
            raise ValueError(f"Invalid catalogue record: {book_id}")
        available = {"True": True, "False": False}[row["in_stock"]]
        ids.add(book_id)
        catalogue.append(dict(id=book_id, title=row["title"], pence=int(amount), rating=rating,
                              available=available, page=row["source_page"]))
    if not catalogue or len(catalogue) != books_info["unique_books"]:
        raise ValueError("Catalogue size disagrees with the source manifest.")
    shortlist = [r["detail_url"] for r in read_csv(books_run / "shortlist.csv")]
    eligible = {r["id"] for r in catalogue if r["available"] and r["rating"] >= 4 and r["pence"] <= 2500}
    if len(shortlist) != len(eligible) or set(shortlist) != eligible:
        raise ValueError("Shortlist does not reconcile with catalogue.")
    data = dict(mode=mode, books=catalogue, shortlist=shortlist, rates=rates,
                catalogueSource=books_info["source"], rateSource=rates_info["source"],
                catalogueRetrieved=books_info["retrieved_at_utc"], ratesRetrieved=rates_info["retrieved_at_utc"],
                pages=len(books_info["pages"]), observations=books_info["observations"], stop=books_info["stop_reason"])
    path = destination or ROOT / "docs/data.js"
    atomic_text(path, "window.BOOK_BUDGET = " + json.dumps(data, ensure_ascii=False, indent=2) + ";\n")
    return path


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--live", action="store_true", help="Use existing live exports from both scrapers.")
    print(build("live" if cli.parse_args().live else "sample"))
