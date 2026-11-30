# Extract a static catalogue

[Course overview](../../README.md) · [All chapters](../../README.md#course-navigation) · [Demo guide](../README.md)

A static parser takes the HTTP response as input. Select the repeating unit first, then inspect its attributes, text and links. Keep source observations until duplicates have been investigated. A URL that identifies a book can repeat across pages, whereas a title can identify several distinct editions.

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

---

[Previous · REST APIs](../apis/README.md) | [Next · Dynamic HTML](../dynamic-html/README.md)
