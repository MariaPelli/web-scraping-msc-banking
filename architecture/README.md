# Web architecture and repeatable scraping

[Course overview](../README.md) · [All chapters](../README.md#course-navigation) · [Demo guide](../demos/README.md)

A web page offers several kinds of evidence. Its content describes things, its hyperlinks connect documents, and the operator’s event records describe how people use the site. The question you want to answer determines which evidence to collect. The way the site delivers that evidence determines which tool to use.

[Web mining](#crawling-scraping-and-web-mining) · [Access and reuse](#access-and-reuse) · [IP blocking, VPNs and browsing behaviour](#ip-blocking-vpns-and-browsing-behaviour) · [Browser architecture](#from-an-http-response-to-a-browser-view) · [HTML and selectors](#html-selectors-and-discovery) · [Layout and reflow](#layout-and-reflow) · [Benefits and costs](#benefits-and-costs-of-web-mining) · [Tool choice](#choosing-a-tool) · [Repeatable pipelines](#an-architecture-for-a-recurring-job)

## Crawling, scraping and web mining

**Web mining** uses web data to discover information or patterns. One website can support three distinct investigations.

| Approach | Evidence and method | Question you can answer |
|---|---|---|
| **Web content mining** | Extract fields or meaning from text, tables or other unstructured or semi-structured content. A web scraper can transform repeated HTML elements into structured records. | What price does each product page show? |
| **Web structure mining** | Represent pages as nodes and hyperlinks as directed edges. A crawler discovers links. Graph analysis can then identify hubs or count incoming links. | Which categories link to the same product? |
| **Web usage mining** | Analyse observed behaviour using authorised access to web-server logs or analytics events. A server log records requests. A service such as Google Analytics can also record instrumented clicks. | How often did visitors actually click “Next”? |

![A product card, a directed hyperlink graph and a pair of analytics events illustrate the different evidence used in web mining.](../figures/web-mining.svg)

**Example.** The presence of a “Next” link proves that the publisher offered that route. Counting visitors who took it requires usage data. A scraper that follows the link records its own visit. [Google Analytics event model](https://support.google.com/analytics/answer/9322688?hl=en)

### What a crawler and a scraper produce

A **crawler**, also called a *spider* or *bot*, starts with one or more seed URLs. It fetches a page, resolves relative links against the page URL and adds eligible, unseen URLs to a queue called the *frontier*. A visited set avoids repeated fetches. Scope rules limit which hosts, paths and number of pages the agent may visit. A search engine can pass fetched pages to an **indexer**, which stores the URL and searchable information about its content. Discovery, fetching and indexing are distinct decisions. Google and Bing use crawling for search. Yahoo and AltaVista are historical examples from the original workshop. [How Google Search works](https://developers.google.com/search/docs/fundamentals/how-search-works)

A **scraper** reads a document and extracts selected fields using rules for a repeated record. The result could be a spreadsheet, XML file or rows in a SQL database. It can work on a single saved page. A paginated catalogue combines both operations. The crawler finds the next listing page and the scraper extracts the products on it.

![Following the next link discovers two listing pages. Each page yields three book cards. The six cards contain five distinct books.](../figures/crawl-and-extract.svg)

**Check the distinction.** Open the two catalogue pages and locate the book *Data Paths* on each. Its detail link is identical in both appearances. Counting visited listing URLs gives **2 pages**. Counting product cards gives **6 appearances**. Counting distinct book links gives **5 books**. Each number answers a different question. [First page](../data/teaching/books/page-1.html) · [Second page](../data/teaching/books/page-2.html) · [Demo 03 · Static scraping](../demos/03-static-html/README.md)

## Access and reuse

A public URL can serve a page without issuing an API key. That describes how the server delivers the page. For a project, assess **retrieving the page**, **retaining and processing the fields**, and **republishing the result** separately. The operator’s terms, the type of data, the collection purpose and the jurisdictions involved can affect each action differently.

### IP blocking, VPNs and browsing behaviour

| Concept | What happens at the website |
|---|---|
| **Public IP address and IP blocklist** | A website can record the public source IP address of an incoming connection. The operator can put that address on a blocklist and refuse further requests from it. Several people can share one public IP address. |
| **VPN** | When a connection passes through a VPN, the website sees the VPN server’s public exit address. An IP-based rule therefore applies to that address. The operator’s access rules still apply to the person making the request. |
| **Imitating human browsing** | Automated traffic can resemble a person clicking through pages. Request timing is one signal a website can use to estimate whether traffic is automated. Human-looking timing alone cannot establish who made a request. |

[How a VPN routes traffic](https://protonvpn.com/blog/how-does-a-vpn-work) · [How websites detect automated traffic](https://developers.cloudflare.com/bots/concepts/bot-detection-engines/)

**Classroom example.** Ten students run a permitted scraper from the university network. If they share one public IP and the provider counts requests per IP, their combined traffic can reach the limit even when each student sends only a few requests. A **429 Too Many Requests** response signals a rate limit. Pause collection and follow the provider’s published limit and any `Retry-After` instruction. [HTTP 429](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/429)

### Access rules and reuse

Operators may require authentication or refuse automated access. If access is refused, stop collection and use an approved API, export or agreement. Check crawler instructions in `robots.txt` and assess any licence needed for copying or publication separately. [Robots Exclusion Protocol](https://www.rfc-editor.org/rfc/rfc9309)

| Jurisdiction | What to examine before collecting or publishing |
|---|---|
| **Switzerland** | Several rules can apply to one collection. The Copyright Act (URG/CopA) protects qualifying works and collections. The Data Protection Act (DSG/FADP) applies to personal data. Check who made the data public, for what purpose you will process them, and the site terms. For processing by private persons, consent is one possible justification for an infringement of personality rights. Articles 30–31 also address public availability, overriding interests and statutory grounds. [Copyright Act, Arts. 2 and 4](https://www.fedlex.admin.ch/eli/cc/1993/1798_1798_1798/en) · [Data Protection Act, Arts. 6 and 30–31](https://www.fedlex.admin.ch/eli/cc/2022/491/en) |
| **European Union** | Identify any personal data and the applicable GDPR legal basis. Consent and legitimate interests have different conditions. For copyright and database rights, Article 3 of the DSM Directive covers scientific text and data mining by qualifying research organisations and cultural heritage institutions with lawful access. Article 4 also covers other users with lawful access unless rights have been expressly reserved in an appropriate manner. Assess republication separately. For electronic contracts, the E-Commerce Directive addresses how providers make terms available. [GDPR, Art. 6](https://eur-lex.europa.eu/eli/reg/2016/679/ojv) · [DSM Directive, Arts. 3–4](https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A32019L0790) · [E-Commerce Directive, Art. 10](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32000L0031) |
| **United States and cross-border use** | The Computer Fraud and Abuse Act (CFAA) addresses unauthorised access. In *hiQ Labs v. LinkedIn* (2022), the Ninth Circuit upheld a preliminary injunction in a dispute over publicly accessible profiles. The ruling concerned a specific access question. The public interest in access to information can conflict with an operator’s control over its service. Contract enforcement, copyright, privacy and possible litigation over reuse require separate analysis. For a cross-border project, record whose data are involved, where the parties operate and where the output will be published. [18 U.S.C. § 1030](https://uscode.house.gov/us/usc/119-118/t18/s1030/) · [Ninth Circuit opinion](https://cdn.ca9.uscourts.gov/datastore/opinions/2022/04/18/17-16783.pdf) |

**Example.** A provider offers a public product price and attaches a licensed product photograph. A comparison app can assess collecting the numerical price, storing the image and publishing the image as three separate uses. If the source also lists a named contact, decide whether the project needs that personal data at all. [Responsible collection and transfer exercises](../reference/workshop/README.md#access-reuse-and-publication)

## From an HTTP response to a browser view

A client sends an HTTP method, a URL, headers and sometimes a request body. A server returns a status, headers and a body. Inspect the final URL after redirects, the content type and the response body. HTTP 200 alone gives no assurance that the expected table exists. A login form or an API error message can arrive with the same status.

A browser adds a user interface, a browser engine coordinating navigation, networking, local storage, a rendering engine, a JavaScript engine and a UI backend that draws controls. Its parser tokenises HTML and builds a tree of nodes, the **Document Object Model (DOM)**. CSS rules form a CSS object model. The browser computes styles, lays out elements and paints pixels. JavaScript and later network responses can change the DOM and trigger another layout. [How browsers construct the render tree](https://web.dev/articles/critical-rendering-path/render-tree-construction)

![Network response, DOM, rendering and browser automation](../figures/browser.svg)

**Example.** In the dynamic catalogue the original table body is empty. Once JavaScript runs, the browser displays three rows. Open **Network → Response** to inspect what arrived and **Elements** to see the current DOM. A row count at one of these stages tells you little about the other. [Demo 04 · Dynamic scraping](../demos/04-dynamic-html/README.md)

## HTML, selectors and discovery

HTML describes document structure, CSS describes presentation and JavaScript specifies executable behaviour. XML represents tagged data and JSON serialises values. SQL and SPARQL express queries.

An HTML document begins with a **doctype** declaration. Inside the root `html` element, the **head** carries metadata such as character encoding, page title, optional keywords and references to resources. The **body** holds page content such as text, images, links, buttons and application containers. Scripts can appear in either section. A parser preserves the parent–child relationships between these elements.

**Example.** In this smart-home catalogue the browser can display *IKEA Smart Home* as the tab title. A scraper looking for the button caption will find it in the body.

```html
<!doctype html>
<html lang="en">
  <head>
    <title>IKEA Smart Home</title>
    <meta charset="utf-8">
    <meta name="keywords" content="lighting, smart home">
    <script src="controls.js" defer></script>
  </head>
  <body>
    <div>Introduction text</div>
    <div><button type="button">Show products</button></div>
  </body>
</html>
```

![The HTML root splits into the metadata in head and the visible content in body. The button belongs inside the second div.](../figures/html-document.svg)

### Selecting fields within a record

Identify the element that repeats once per record. Then apply field selectors relative to that element. This preserves the association between a title and its price when one product has a missing field.

```html
<article class="product_pod">
  <h3><a href="catalogue/datenpfade_001/index.html" title="Data Paths">Data Paths</a></h3>
  <p class="star-rating Five" aria-label="5 stars"></p>
  <p class="price_color">£19.90</p>
</article>
```

CSS `article.product_pod h3 a[title]` selects the title-bearing link. Read its `title` attribute. Within one article, XPath `.//h3/a/@title` retrieves the same attribute. The rating is encoded in attributes and would disappear if you collected only visible text. A long absolute XPath with numbered divs can break when the publisher inserts a banner. A repeated product container and a field-specific attribute tie the rule to what the field means.

**Check in DevTools.** Inspect a price, find its nearest product container and locate the same price in the original response. Repeat for the last product and the last listing page. For a dynamic table, compare row counts before and after one action. This identifies the first point at which your extraction and the source diverge. [MDN DOM reference](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model)

## Layout and reflow

During **layout**, the browser calculates the position and dimensions of visible boxes using their CSS rules and available space. A **reflow** recalculates geometry after a relevant change, such as resizing the viewport or inserting an element. The same DOM can yield different arrangements on a large and a small screen.

![A layout with header, navigation, main content, sidebar and footer beside nested divs measuring 400 and 200 pixels within an 800-pixel containing block.](../figures/layout-reflow.svg)

**Example.** In the left diagram, a page places a sidebar next to its main content. A narrow-screen stylesheet could move the sidebar below the content while both elements keep their place in the DOM. In the right diagram, both divs have `width: 50%`. With 800 CSS pixels available and no padding, borders or margins, the outer div measures 400 pixels. The inner div measures 50% of its parent, giving **200 pixels**. At 600 pixels available, the same markup gives **300 and 150 pixels**.

```html
<div style="width: 50%">
  <div style="width: 50%">Hello world!</div>
</div>
```

**Implication for scraping.** “The value in the right-hand box” depends on layout. “The price inside this product’s container” identifies a relationship that the parser can test across viewport sizes.

## Benefits and costs of web mining

Making web content searchable or comparable changes who can find it and what context they see. A project should assess the benefit to the user alongside the cost to the site operator and the effect on the people or providers being compared.

| Potential effect | What to examine in the design |
|---|---|
| Faster discovery | A search index helps users find pages across many publishers. An export that includes source links lets users inspect the originals. |
| Easier comparison | Aggregating offers makes differences visible. Specify what each price includes, which providers are covered and when the prices were observed. |
| Extra traffic and operating costs | A crawler that frequently re-fetches unchanged pages consumes bandwidth and server capacity. Bound the crawl, cache responses and set the refresh interval to match the rate of change. |
| Distorted competition or rankings | Omitting providers, ranking stale prices or comparing offers on different terms can favour one supplier. Report coverage and make the ranking rule visible. |
| Lost conditions and rights | Product images or descriptions may be protected. Copying a headline price can also hide fees, eligibility, disclaimers or terms. Preserve material conditions and check the intended reuse. |

**Example.** Google and Bing illustrate search indexes. Swiss comparison portals such as Comparis and Preisvergleich illustrate the different purpose of comparing offers side by side. For a hypothetical shopping app, a CHF 49 item with CHF 10 compulsory delivery costs more than a CHF 55 item with free delivery. Ranking by headline price gives the opposite order from ranking by delivered price. A comparison service can obtain offers through scraping, partner feeds or APIs.

## Choosing a tool

First inspect the response and identify the fields your question requires. If the provider offers an appropriate, permitted download or documented API, use it as the comparison point. For page extraction, consider whether the fields are already present, what interaction is required and how often the collection must run.

| Tool family | Typical use | Examples |
|---|---|---|
| Visual tools | Select repeated elements in a browser, preview the matches and export records. Check how pagination works and whether you can inspect the saved extraction rules. | Web Scraper for Chrome, Octoparse, ParseHub. [Worked visual scraping example](../reference/workshop/README.md#visual-and-code-based-tools) |
| Managed services | Specify the desired data or send a request to a service. Check the inputs, the inspectable evidence, the permitted use and the cost per run. | The original tool survey included ScrapeSimple and ScraperAPI. The latter exposes an API. |
| Python libraries and frameworks | Use a parser for a document, a crawling framework for queues and pipelines, or browser automation for interactions. | Beautiful Soup, Scrapy and Selenium WebDriver. [Scrapy overview](https://docs.scrapy.org/en/latest/intro/overview.html) |
| R packages | Work in an R analysis pipeline. Extract HTML fields or schedule link discovery according to the package’s role. | rvest for extraction and Rcrawler for crawling. [rvest documentation](https://rvest.tidyverse.org/) |

### Beautiful Soup and Selenium

| Decision | Beautiful Soup with an HTTP client | Selenium WebDriver with a browser |
|---|---|---|
| What you can inspect | The parser receives the HTML or XML you supply. With `requests`, that is the HTTP response body. | The browser executes JavaScript. WebDriver can inspect the DOM at a chosen moment. |
| Where it fits | Server-rendered catalogues, static tables and XML with an appropriate parser. Low overhead helps when many documents expose the fields directly. | Pages where records appear after interaction or asynchronous updates. You can click, type or scroll and wait for a specific DOM change. |
| Limitation and cost | It does not execute JavaScript. An element created later will be absent from a parse of the initial response. | Browser startup, memory, CPU and waiting make runs more expensive. A successful click or a completed page load alone cannot establish completeness. |

A site built with React or Vue can still deliver the relevant data in its initial HTML. A later request, sometimes called AJAX, may also deliver JSON. Inspect the evidence before deciding to automate a browser. If the required interaction is part of a financial product screener, for example, an authorised Selenium run can select a filter and wait for the holdings table to update. [Beautiful Soup documentation](https://beautiful-soup-4.readthedocs.io/en/latest/) · [Selenium WebDriver](https://www.selenium.dev/documentation/webdriver/)

**Try both decisions.** The static book fixture exposes the first book’s price in the response. For the dynamic exercise, count rendered table rows across the “Load more” action. Expect **0** rows in the original table body, **3** after the initial render and **6** after the click. Record which observation justifies each tool choice. [Demo 03 · Static catalogue](../demos/03-static-html/README.md) · [Demo 04 · Dynamic catalogue](../demos/04-dynamic-html/README.md)

## An architecture for a recurring job

A recurring scraper needs a record of what it retrieved, explicit extraction rules and checks that govern publication. Saving the input makes it possible to investigate a changed result after the source page has changed again.

![Collection, validation, publication and replay](../figures/pipeline.svg)

| Stage | Implement in the scheduled job | What AI can help develop |
|---|---|---|
| Discover and retrieve | Documented endpoint or link rule, host and page limits, timeouts, status checks, retry policy and retrieval timestamp | Inspect one saved response and suggest where the full data may reside. |
| Parse and normalise | Explicit selectors, schema, units, identifiers and missing-value policy | Propose candidate rules or explain why a specific row failed. |
| Validate | Required fields, completeness, uniqueness, aligned dates, plausibility and independent control values | Suggest counterexamples and generate candidate tests. |
| Publish and operate | Write only validated data, preserve the last good output, log run counts, cache or replay source files | Summarise a failure for review or propose a tested parser revision. |

**Cost and maintainability.** Starting a browser for each row adds startup, memory and network costs. Asking a language model to extract the same field on every run adds model calls, latency and variable answers. Encode a stable extraction rule in Python once and monitor its assumptions. A source-specific selector belongs in a named rule. A date that changes daily belongs in the input. A fixed download URL is economical when the provider documents it as stable. Discover the link from its parent page when the provider rotates filenames. Test either approach against saved responses.

**Decision exercise.** A publisher moves the price from the fifth column to the third and keeps the heading “Price”. Predict what happens to a positional selector, a header-based lookup and an AI-generated extraction you have yet to test. Specify a check that would reveal a wrong price. Explain what evidence would justify the extra cost of a browser.

---

[Previous · Acquisition](../acquisition/README.md) | [Next · Demo guide](../demos/README.md)
