# Guided demonstrations

[Course overview](../README.md) · [All chapters](../README.md#course-navigation)

Each demonstration starts with the method, then presents a worked observation and a way to check it. The first four chapters can be read independently. The fifth uses the book and exchange-rate data together.

| Chapter | Notebook | Method | Check the result |
|---|---|---|---|
| [01 · ECB exchange rates](01-ecb/README.md) | [Run notebook](01-ecb/01_ecb_rates.ipynb) | Download, namespaces and currency units | Verify the direction of a cross-rate. |
| [02 · CoinGecko and Flickr](02-apis/README.md) | [Run notebook](02-apis/02_rest_apis.ipynb) | HTTP requests and JSON | Distinguish transport errors, invalid API payloads and genuinely empty data. |
| [03 · Static book catalogue](03-static-html/README.md) | [Run notebook](03-static-html/03_static_books.ipynb) | HTML parsing and pagination | Reconcile observed records, unique books and the final shortlist. |
| [04 · Dynamic product catalogue](04-dynamic-html/README.md) | [Run notebook](04-dynamic-html/04_dynamic_products.ipynb) | Browser automation and DOM inspection | Count rows at three stages and explain the change. |
| [05 · CHF book budget](05-budget-app/README.md) | [Run notebook](05-budget-app/05_book_budget.ipynb) | Join datasets and serve a static app | Trace one converted price and the remaining budget to source fields. |

**Run locally or in Codespaces.** Start with the [setup instructions](../setup/README.md). Open one notebook and choose **Run All**. The default inputs are synthetic and require no API keys. The dynamic demo needs the Selenium browser service. Sample and live outputs use separate folders under `data/output/<dataset>/<mode>/`. Each successful pipeline run has its own directory with raw inputs, CSVs and a manifest. The file `latest.json` identifies the latest completed run.

**Open the finished app.** Choose a [local preview](05-budget-app/README.md#1-local-browser), the [GitHub Pages instructions](05-budget-app/README.md#2-github-pages) for the published example, or a [private Codespaces preview](05-budget-app/README.md#3-github-codespaces). To rebuild the app, run the ECB and book scrapers and then the publisher.

[Course overview](../README.md) · [Independent task](../tasks/README.md)

## Compare the methods on the same evidence

| What you observe | What to try next |
|---|---|
| A documented file or API contains the fields you need | Check its scope and terms, inspect a response, then parse its structured records. |
| Product cards appear in the original HTTP body | Scope the selectors to one card. Follow the next link and reconcile your observed count. |
| A selector returns zero rows | Check the status, page content, selector and source. A login or error page needs a different diagnosis. |
| Products appear after a script or a click | Inspect network responses. If interaction is required, use a browser and wait for the expected change. |
| The first view shows part of a catalogue | Inspect pagination, a load-more control or scrolling. Choose an independent completeness check. |

The dynamic demo gives Requests and the browser the same self-contained HTML. The raw table has zero rows, the first render has three and the final render has six. BeautifulSoup can parse both response HTML and the captured DOM. The browser demonstrates the interaction, and the parser turns that state into records.

## Check your sample run

| Demo | Expected result |
|---|---|
| 01 · ECB | Four distinct currency quotes dated 2026-09-01. EUR 100 converts to CHF 96. Raw XML, normalised CSV and provenance are saved and checked. |
| 02 · APIs | Four asset/currency observations and three photo metadata records. Provider timestamps, acquisition times and credentials-free parameters remain distinguishable. |
| 03 · Static HTML and shopping brief | Two pages, six observations, five unique books and two eligible titles. The two selected prices total GBP 43.90. |
| 04 · Dynamic HTML and procurement brief | Zero, three and six rows at the three stages. Four available products. Three qualify at CHF 30 or less and together cost CHF 63.90. |
| 05 · Application | At a CHF 50 budget, the sample shortlist costs CHF 49.58 and leaves CHF 0.42. |

Run `python -m unittest discover -s tests -v` from the repository root to replay the original offline checks, including changed namespaces, duplicate records, API errors and credentials-free diagnostics. [XML and API tests](../tests/test_api_examples.py) · [Setup tests](../tests/test_setup_checks.py)

Use a fresh kernel and the [setup check](../setup/00_setup_check.ipynb) when first preparing an environment. Execute browser notebooks sequentially. Compare one CSV with its raw source and the manifest from the same run. Live results can have different counts. [Data and output paths](../data/README.md) · [Optional live access](../setup/api-access/README.md) · [Troubleshooting](../setup/troubleshooting/README.md)

---

[Previous · Architecture](../architecture/README.md) | [Next · Demo 01 · ECB XML](01-ecb/README.md)
