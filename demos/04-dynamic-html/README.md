# Demo 04 · Inspect a dynamic catalogue

[Course overview](../../README.md) · [All chapters](../../README.md#course-navigation) · [Demo guide](../README.md)

A page can contain an empty table plus a script that populates it later. The distinction is observable: inspect the original table body, run the same HTML in a browser, wait for a specific DOM condition, and inspect the resulting rows. A wait for the first row proves only that rendering started. Completeness requires a separate check.

**Learning objectives.** Compare the source and rendered DOM, wait for a meaningful state, operate a button and verify a complete catalogue.

**Run the demonstration.** Open the [guided notebook](04_dynamic_products.ipynb), select the workshop Python kernel, and run the cells in order. The [Python scraper](../../scrapers/products.py) runs independently from a terminal at the project root.

```bash
python -m scrapers.products
```

Start the Selenium service first. Locally, start Docker Desktop and run `docker compose up -d` in the project root. In Codespaces the companion service starts with the workspace.

**Case.** Open the [synthetic product catalogue](../../data/teaching/dynamic_products.html) locally in a browser. Compare **View page source** with **Inspect → Elements**. The fixture embeds its dataset in JavaScript and inserts two batches. A live service might request the second batch from an API.

![DOM states in the dynamic catalogue](../../figures/catalogue.svg)

| Observation | Expected | What it establishes |
|---|---:|---|
| Original `#products tbody tr` | 0 rows | The initial HTML has a table shell. |
| After the first render | 3 rows | The browser has executed JavaScript. |
| After the load-more action | 6 unique product IDs | The displayed count matches `data-total`. |

**Method.** Use an explicit wait for rows, save the initial rendered HTML, click the enabled button, and wait for the row count to increase. Repeat only up to an agreed click limit; signal an incomplete run when the limit is reached early. Use BeautifulSoup on the captured `page_source` to extract the same columns from both states. Close the browser session even when parsing fails. A screenshot supports diagnosis; the row-count assertion establishes the result.

**Worked procurement list.** Extract ID, product, category, positive CHF price and availability. Map the strings `"true"` and `"false"` explicitly. Four products are available. Three meet the CHF 30 ceiling: P103 Cable (9.50), P105 Switch (24.50) and P101 Adapter (29.90). The selected accessories total CHF 39.40, the controls total CHF 24.50, and the overall total is **CHF 63.90**. Export the full table, the selection and source metadata. Check the CSVs after reading them back.

**Transfer.** If a page yields zero rows, test the status, response and selector before starting a browser. Then check whether an appropriate documented data interface exists. [Selenium waits](https://www.selenium.dev/documentation/webdriver/waits/)

## Step-by-step workshop

Open [04_dynamic_products.ipynb](04_dynamic_products.ipynb) to execute each step. The saved sample outputs show what to compare when you run it yourself. [Original German notebook](https://github.com/MariaPelli/webscraping-workshop-2026/blob/95833b73d40d1888465cf10469b6300ab6485de7/demos/04_dynamische_seiten_selenium.ipynb)

### Load the tools and locate the project

Requests retrieves the response. BeautifulSoup parses supplied HTML. Selenium drives a browser that executes JavaScript. The `browser_session` helper connects to the configured service and closes the session afterwards. The waits, click and extraction appear in the notebook so you can inspect and change them.

### Inspect the HTTP response first

**Predict** how many table rows BeautifulSoup will find. Open the [teaching page](../../data/teaching/dynamic_products.html) in an editor or browser. Compare **View Page Source** with the DOM in the developer tools.

An empty list is the expected observation here. The table body exists but is empty. JavaScript adds three products initially and three more after a click.

The fixture embeds its synthetic records in the page script so it works offline. Those structured records are another possible source. On a live site, inspect the Network tab for a permitted API or structured download. Also check the selector, response status and page content. Zero matches alone cannot establish a need for Selenium.

### Execute the same HTML in the browser

Send `raw_html` to the browser as a `data:` URL. This gives the container exactly the bytes decoded by the Python client without requiring it to connect back to that client’s local server. For a real site, the browser can navigate to its URL.

Use `WebDriverWait` to wait for a measurable state. Wait for three rows, capture the initial DOM, read the declared total from `data-total` and click **Load more**. Then wait for the declared total and a disabled button before reading the final DOM.

### Extract the rendered records with BeautifulSoup

The browser has inserted elements into the document. Its `page_source` now contains them, so BeautifulSoup can extract the same fields you observed with Selenium. Compare the names from both methods. Check the row count, unique IDs, non-empty names and positive prices before exporting.

### Save the result and its provenance

A screenshot helps diagnose an unexpected page state. To verify the data, also save the table and provenance, read the CSV back, and compare it with the in-memory frame. Running this introductory export again replaces its files. The worked procurement brief adds versioned outputs for each run.

## Worked procurement brief

The original dynamic catalogue task is worked through in this notebook. Generalise the one-click example to a loop with a click limit. Read the declared total, wait for a clickable control, and require an increase in the number of rows after each click. Reject partial runs. Compare the direct DOM names with the parsed final HTML.

Check ID, category, positive price and the availability flag for every row. A non-empty string such as `"false"` is truthy in Python. Map the allowed text values to booleans explicitly. Select available products up to CHF 30, sort by price and ID, and aggregate the selected count and cost per category. Compare those results with the full catalogue, selection and category CSVs.

Why is an exhausted click limit different from a complete catalogue? What would you observe in the Network panel if a real site fetched more records? Explain how reading the fixture’s embedded data directly would change the purpose of the exercise.

## Reflection and transfer

| Observation | Next step |
|---|---|
| API or structured export available | Check access and terms, then use the structured source if it meets the requirement. |
| Fields present in the HTTP response | Retrieve the page with Requests and parse it with BeautifulSoup. |
| Fields appear after JavaScript or interaction | Inspect network responses, then use Selenium if browser interaction is necessary. |
| The browser shows an access restriction or unexpected error page | Diagnose the response and respect the restriction. |

1. Why would a procurement list exported immediately after the first render be incomplete?
2. Why is a fixed `time.sleep(2)` less reliable than checking the required load state?
3. Why use BeautifulSoup after Selenium has finished?
4. What evidence would justify choosing an API call instead of a browser session?
5. What if the advertised total changed during collection on a live site?

The original workshop adapted an earlier BeautifulSoup/Selenium comparison using Yahoo to a controlled catalogue. Determine the access method by observing the response and the required interaction. The original documentation review was recorded on 30 September 2026. [Selenium waits](https://www.selenium.dev/documentation/webdriver/waits/) · [Remote WebDriver](https://www.selenium.dev/documentation/webdriver/drivers/remote_webdriver/) · [Beautiful Soup](https://www.crummy.com/software/BeautifulSoup/bs4/doc/)

---

[Previous · Demo 03 · Static HTML](../03-static-html/README.md) | [Next · Demo 05 · CHF budget](../05-budget-app/README.md)
