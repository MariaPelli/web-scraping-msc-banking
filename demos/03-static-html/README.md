# Demo 03 · Extract a static catalogue

[Course overview](../../README.md) · [All chapters](../../README.md#course-navigation) · [Demo guide](../README.md)

A static parser takes the HTTP response as input. Select the repeating unit first, then inspect its attributes, text and links. Keep source observations until duplicates have been investigated. A URL that identifies a book can repeat across pages, whereas a title can identify several distinct editions.

**Learning objectives.** Separate acquisition, HTML parsing and validation. Resolve links, verify pagination and explain the scope of a collection.

**Run the demonstration.** Open the [guided notebook](03_static_books.ipynb), select the workshop Python kernel, and run the cells in order. The [Python scraper](../../scrapers/books.py) runs independently from a terminal at the project root.

```bash
python -m scrapers.books
```

The sample still makes real HTTP requests to a temporary server on your computer. Add `--live` to visit up to two Books to Scrape pages. The saved manifest records whether a next page remained.

**Case.** Build a shortlist of available books with at least four stars and a price up to GBP 25. The two teaching pages contain invented data. [Page one](../../data/teaching/books/page-1.html) · [Page two](../../data/teaching/books/page-2.html)

| Field | Extraction | Validation |
|---|---|---|
| Title and identity | `article.product_pod h3 a`, then `title` and `href`; resolve URL with `urljoin` | Require both, preserve the full title, identify by absolute detail URL. |
| Price | Text of `.price_color` | Validate the currency symbol and positive numeric value. |
| Rating | Class of `.star-rating` | Map One through Five to 1–5. Reject unfamiliar labels. |
| Availability | Visible text in `.availability` | Use an explicit in-stock/out-of-stock mapping. Missing text is unknown. |
| Next page | `li.next a` if present | Resolve against the response URL, check origin, prevent cycles, limit the run to two pages. |

**Worked reconciliation.** Page 1 contains Data Paths, Understanding HTML and Small Pipelines. Page 2 contains Everyday Web Data, Quality First and a second observation of Data Paths. Record each source page. For repeated identifiers compare the business fields before merging. Conflicting prices or ratings require review. The sample yields six observations, five distinct books and two selected titles: **Data Paths (GBP 19.90)** and **Everyday Web Data (GBP 24.00)**. Quality First fails availability despite its price and rating.

**Check and export.** Retain the fetched HTML, all unique books, the sorted shortlist and a manifest containing the sources, mode, retrieval time, counts and stop reason. Read the exported CSV back and check its types and keys. Distinguish exhaustion of the catalogue from stopping at a configured limit. A missing product selector producing zero rows on a known populated page is an error. [Live practice catalogue](https://books.toscrape.com/)

## Step-by-step workshop

Open [03_static_books.ipynb](03_static_books.ipynb) to execute each step. The saved sample outputs show what to compare when you run it yourself. [Original German notebook](https://github.com/MariaPelli/webscraping-workshop-2026/blob/95833b73d40d1888465cf10469b6300ab6485de7/demos/03_html_beautifulsoup.ipynb)

### Select the environment and source

Select **Python (webscraping-workshop)**. Keep `LIVE = False` for the first run and inspect the bundled response before changing sources.

### Read fields from one product

Each `article.product_pod` contains one product. Read the full title from the link’s `title` attribute because its visible text can be truncated. Use `urljoin` with the URL that actually served the listing to resolve a relative product link.

BeautifulSoup parses the HTML it receives. This catalogue already includes the product cards in the HTTP response. Check for required elements and the GBP price format so a changed selector cannot produce an apparently successful empty export.

### Fetch at most two pages

Check the HTTP status, response type and source host. Record visited URLs to detect a loop, follow `li.next a` and pause before the second live request.

Distinguish two stop reasons. `no_next_page` means the parser found no further link. `page_limit` means another link exists but the scraper has reached its limit. On an unfamiliar site, a missing link could also mean the selector has broken. Check the advertised page count or another independent indicator of completeness.

### Save raw pages, a CSV and provenance

Keep every observation in this first CSV. In the sample there are six cards and five distinct product URLs. The repeat remains visible so that you can evaluate it in the worked shopping brief.

Keep `sample` and `live` exports separate. Running this introductory export again replaces the files for that mode. The local server uses a temporary port and closes after the request. There are no product detail pages in the sample. The later application export uses stable sample identifiers across runs.

## Worked shopping brief

The original catalogue task is worked through at the end of this notebook. Extract the rating from the CSS class and parse known availability labels. Retain every observation and compare the business fields of repeated detail URLs before deduplicating. Filter for available books at GBP 25 or less and at least four stars. Check that you can explain every record excluded from the resulting shortlist.

Read both exported CSVs back. In the sample, six observations yield five books, one identical repeat and two eligible titles. The two selected prices sum to GBP 43.90. Check why this figure is a subtotal in GBP before using it in the CHF app.

How could you distinguish a broken Next selector from the last page? When could a detail URL change for the same book? Compare an official CSV or API with an HTML scraper in terms of coverage, permitted use and maintenance.

## Reflection and transfer

1. Which check stops an apparently successful export when no product cards are found?
2. Why is `response.url` the appropriate base for resolving a relative link?
3. If the scraper stops at `page_limit`, what can you say about the completeness of the catalogue?
4. Which additional fields and rules would let you select books by price, rating and availability?

Continue with the worked shopping brief in the notebook. Decide when two observations of one detail URL can be merged and what to do if their prices disagree.

## Sources and teaching material

The original workshop records a documentation review on 30 September 2026. Books to Scrape is a practice site with illustrative prices and ratings. The bundled pages contain invented books and reproduce selected HTML patterns for the exercise.

[Books to Scrape](https://books.toscrape.com/) · [Requests Quickstart](https://requests.readthedocs.io/en/latest/user/quickstart/) · [Beautiful Soup](https://www.crummy.com/software/BeautifulSoup/bs4/doc/) · [Python urljoin](https://docs.python.org/3/library/urllib.parse.html#urllib.parse.urljoin)

---

[Previous · Demo 02 · REST APIs](../02-apis/README.md) | [Next · Demo 04 · Dynamic HTML](../04-dynamic-html/README.md)
