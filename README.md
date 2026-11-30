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

1. [Preparation · Codespaces or a local Python environment](setup/README.md) · [Local guide](setup/local/README.md) · [Codespaces guide](setup/codespaces/README.md) · [Setup check notebook](setup/00_setup_check.ipynb) · [Troubleshooting](setup/troubleshooting/README.md)
2. [Foundations · AI, domain knowledge and evaluation](foundations/README.md)
3. [Data acquisition · source systems, formats and access methods](acquisition/README.md)
4. [Web architecture and repeatable scraping](architecture/README.md) · [Web mining](architecture/README.md#crawling-scraping-and-web-mining) · [Access and reuse](architecture/README.md#access-and-reuse) · [IP blocking, VPNs and browsing behaviour](architecture/README.md#ip-blocking-vpns-and-browsing-behaviour) · [HTML and selectors](architecture/README.md#html-selectors-and-discovery) · [Layout and reflow](architecture/README.md#layout-and-reflow) · [Tool choice](architecture/README.md#choosing-a-tool)
5. [Guided demonstrations](demos/README.md): [01 · ECB XML](demos/01-ecb/README.md) · [02 · CoinGecko and Flickr APIs](demos/02-apis/README.md) · [03 · Static catalogue](demos/03-static-html/README.md) · [04 · Dynamic catalogue](demos/04-dynamic-html/README.md) · [05 · CHF budget application](demos/05-budget-app/README.md)
   - [Executable notebooks and Python scrapers](demos/README.md) · [Open or rebuild the budget app](demos/05-budget-app/README.md#open-the-app)
6. [Independent task · ETF portfolio exposure](tasks/README.md)

**Practical references** · [Data sources and output files](data/README.md) · [API access and optional live requests](setup/api-access/README.md) · [Check your sample run](demos/README.md#check-your-sample-run)

**Reference reading:** [Data types and variables](reference/data/README.md) · [Operational systems, analytics and change capture](reference/systems/README.md) · [No-code scraping, transfer exercises, access conditions and readings](reference/workshop/README.md)

Teaching materials adapted from the ZHAW web scraping workshop and the Data Engineering unit on data generation and acquisition. [Original workshop repository](https://github.com/MariaPelli/webscraping-workshop-2026)
