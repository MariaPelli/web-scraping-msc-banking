# From scraped data to a CHF budget

[Course overview](../../README.md) · [All chapters](../../README.md#course-navigation) · [Demo guide](../README.md)

A static application can answer a changing user question while reading a fixed, validated data export. Python handles acquisition, validation and publication. The browser handles filtering, selection and arithmetic. A GitHub Pages site can serve the HTML, JavaScript and exported files together. A fresh source observation reaches the public app after the data are rebuilt and the site is published.

**Business question.** Which combination of available books fits my CHF budget and minimum rating? Use the full deduplicated catalogue, so increasing the budget can reveal books omitted from the initial shortlist. Join the GBP and CHF quotes by reference date. Show currency, rate date and sample/live mode in the app.

| Input from the other demos | Role in the application |
|---|---|
| Detail URL, title, rating, availability, GBP price | Identify a book once, filter eligibility and compute the selected basket. |
| CHF per EUR and GBP per EUR | Convert a GBP total into CHF for the same rate date. |
| Budget in CHF | Remaining budget = input budget minus converted basket total. |

**Control calculation.** At the synthetic rates, GBP 19.90 + GBP 24.00 = GBP 43.90. Converted once at checkout, this is 43.90 × 0.96 / 0.85 = **CHF 49.58** rounded to cents. A CHF 50 budget has **CHF 0.42** remaining. A rounding policy that rounds each line separately changes some baskets. State which policy is used.

**Check the boundary.** Change the basket and budget independently. An empty basket costs zero; increasing the budget should not turn an unavailable book into an available one. Reject mismatched rate dates before publishing. See [GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages).

---

[Previous · Dynamic HTML](../dynamic-html/README.md) | [Next · ETF task](../../tasks/README.md)
