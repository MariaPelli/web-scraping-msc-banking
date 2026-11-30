# Web Scraping

## Why study web scraping when AI can write the code?

Web scraping turns information on web pages into structured records that you can compare, analyse and use in an application. An AI assistant can draft a parser in seconds. To judge its output, you need to know what one record represents, which records the source covers and how a value on screen relates to the original page.

| What you learn | How you will use it |
|---|---|
| Choose an access method | Inspect what the server returns. Decide whether a download, an API, an HTML parser or a browser is appropriate. |
| Turn domain knowledge into data rules | Define one observation, its identifier, units and date. Decide when two records describe the same thing and when to keep them separate. |
| Evaluate AI-generated code | Pick a case that could expose an error. Compare the extracted result with the source and check whether the scraper collected every page. |
| Build a repeatable pipeline | Save the input and express recurring extraction and validation rules in code. The same input can then be processed again without another AI call. |
| Build an application from scraped data | Trace a value from the interface back to a source record. Show the units and date so another person can interpret the result. |

**Example.** A bookshop lists the same title on two catalogue pages. A scraper can read both pages correctly and still count the book twice. You will identify what makes a book unique, check the resulting catalogue and use its prices to build a budget calculator.

## Course navigation

1. [Preparation · Codespaces or a local Python environment](setup/README.md)
2. [Foundations · AI, domain knowledge and evaluation](foundations/README.md)
3. [Data acquisition · source systems, formats and access methods](acquisition/README.md)
4. [Scraping architecture · HTTP, HTML, browsers and repeatable runs](architecture/README.md)
5. [Guided demonstrations](demos/README.md): [ECB XML](demos/ecb/README.md) · [CoinGecko and Flickr APIs](demos/apis/README.md) · [Static catalogue](demos/static-html/README.md) · [Dynamic catalogue](demos/dynamic-html/README.md) · [CHF budget application](demos/budget-app/README.md)
6. [Independent task · ETF portfolio exposure](tasks/README.md)

**Reference reading:** [Data types and variables](reference/data/README.md) · [Operational systems, analytics and change capture](reference/systems/README.md) · [No-code scraping, transfer exercises, access conditions and readings](reference/workshop/README.md)

Teaching materials adapted from the ZHAW web scraping workshop and the Data Engineering unit on data generation and acquisition. [Original workshop repository](https://github.com/MariaPelli/webscraping-workshop-2026)
