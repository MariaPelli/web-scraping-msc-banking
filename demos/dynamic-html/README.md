# Inspect a dynamic catalogue

[Course overview](../../README.md) · [All chapters](../../README.md#course-navigation) · [Demo guide](../README.md)

A page can contain an empty table plus a script that populates it later. The distinction is observable: inspect the original table body, run the same HTML in a browser, wait for a specific DOM condition, and inspect the resulting rows. A wait for the first row proves only that rendering started. Completeness requires a separate check.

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

---

[Previous · Static HTML](../static-html/README.md) | [Next · CHF budget](../budget-app/README.md)
