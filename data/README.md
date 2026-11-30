# Data sources and exports

[Course overview](../README.md) · [Setup check](../setup/00_setup_check.ipynb) · [Demo guide](../demos/README.md) · [API access](../setup/api-access/README.md)

All supplied records are synthetic. They reproduce selected source structures so that you can test your scraper against known results. No bundled value is a historical ECB reference rate, market quote, real customer record or photo downloaded from a provider.

| Input | Observation to check |
|---|---|
| [Reference JSON](fixtures/synthetic_records.json), [static table](fixtures/static_catalog.html), [dynamic table](fixtures/dynamic_catalog.html) | Three invented books, each with an ID, title and CHF price. The same values must survive HTTP, JavaScript rendering and a CSV round-trip. |
| [ECB XML](samples/ezb_sample.xml) | Four quotes per EUR for CHF, USD, GBP and JPY. The invented date is 1 September 2026. |
| [CoinGecko JSON](samples/coingecko_sample.json), [Flickr JSON](samples/flickr_sample.json) | Two assets in two quote currencies and three photo metadata records. The workshop envelope labels each payload as synthetic. |
| [Book page 1](teaching/books/page-1.html), [book page 2](teaching/books/page-2.html) | Six listing observations for five distinct books. One detail URL repeats across pages. |
| [Dynamic product catalogue](teaching/dynamic_products.html) | The source table is empty, JavaScript renders three products and one click loads three more. The data is embedded in the fixture. |

A temporary HTTP server binds to a free local port and serves the fixtures. The separate Selenium browser receives the same self-contained HTML through a `data:` URL. This models a change in the DOM without requiring the container to call back into the Python process or pretending that the fixture contacts an external API.

## Find the results of your run

The following paths are relative to `data/output/`, which is created when you run the exercises. The step-by-step notebook exports replace the previous teaching export in that mode. The reusable pipeline saves each successful run separately. Its `latest.json` identifies the run the app can use.

| Exercise | Step-by-step export | Versioned pipeline export |
|---|---|---|
| Environment check | `setup_report.json`, `setup_records.csv` | — |
| ECB | `demo01_ecb/<mode>/` contains `raw.xml`, `rates.csv`, `metadata.json` | `ecb/<mode>/run-…/` contains XML, CSV and manifest |
| CoinGecko and Flickr | `demo02_apis/<provider>/<mode>/` contains the raw JSON payload, records and metadata | `<provider>/<mode>/run-…/` also retains the acquired bytes, including the teaching envelope in sample mode |
| Static books | `static_demo/<mode>/` contains the raw HTML pages, catalogue observations and per-page metadata | `books/<mode>/run-…/` contains HTML, observations, unique catalogue, shortlist and manifest |
| Dynamic products | `demo04_selenium_sample/` contains the screenshot, products CSV and provenance | `products/sample/run-…/` contains source and rendered HTML, screenshot, catalogue, selection, category totals and manifest |
| CHF budget app | Reads the latest successful ECB and book runs for the same mode | The publisher writes the browser dataset to `docs/data.js` |

Inspect the mode, retrieval time and row counts in the current run. Live values can vary. Keep API credentials outside metadata, logs and notebook outputs. The local `.env` and generated `data/output/` are excluded from Git.
