# Build an ETF Portfolio X-Ray

[Course overview](../README.md) · [All chapters](../README.md#course-navigation) · [Demo guide](../demos/README.md)

A client allocates 80% of a portfolio to SPGM and 20% to XLK. Build a small app that shows which companies the portfolio is exposed to, which holdings overlap, and how the result changes when the client adjusts the allocation.

Use the two provider pages below. Deliver your runnable scraper, its extracted data, and a working app. Record the holdings date and include source links. Explain how you checked one result.

- [State Street SPDR Portfolio MSCI Global Stock Market ETF (SPGM)](https://www.ssga.com/us/en/intermediary/etfs/state-street-spdr-portfolio-msci-global-stock-market-etf-spgm)
- [State Street Technology Select Sector SPDR ETF (XLK)](https://www.ssga.com/us/en/intermediary/etfs/state-street-technology-select-sector-spdr-etf-xlk)

## Evidence to retain

Keep your initial prompt, first output and source date. Inspect one claim independently. When reporting the result, say what one row represents, show the corresponding source record and explain which conclusion the data support. You may use your preferred AI assistant throughout.

<details><summary>Open after your first attempt · prompts for investigation</summary>

- “What data did this particular HTTP request return? Show the original evidence that the selected table supports my question.”
- “Which assumptions does my scraper make about identifiers, dates and completeness? Give me one test that would fail if an assumption stopped holding.”
- “Here is a sample of my actual export. Help me trace one displayed portfolio figure to the source and specify the unit at each step.”

</details>

---

[Previous · Demo 05 · CHF budget](../demos/05-budget-app/README.md) | [Next · Data concepts](../reference/data/README.md)
