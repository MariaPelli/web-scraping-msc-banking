# Web architecture and repeatable scraping

[Course overview](../README.md) · [All chapters](../README.md#course-navigation) · [Demo guide](../demos/README.md)

## From an HTTP response to a browser view

A client sends an HTTP method, a URL, headers and sometimes a request body. A server returns a status, headers and a body. Inspect the final URL after redirects, the content type and the response body. A successful status does not guarantee that the expected table exists: a login page or an API-level error can also be a valid HTTP response.

A browser adds a user interface, a browser engine coordinating navigation, networking, local storage, a rendering engine, a JavaScript engine and a UI backend that draws controls. Its parser tokenises HTML and builds a tree of nodes, the **Document Object Model (DOM)**. CSS rules form a CSS object model. Style calculation, layout and painting determine what is visible. Scripts and later network responses can mutate the DOM and trigger another layout and paint.

![Network response, DOM, rendering and browser automation](../figures/browser.svg)

**Example.** A script appends rows after the page loads. Python's HTTP client receives the original empty table. A browser running the same bytes can contain three rows several hundred milliseconds later. The Network response and the Elements panel now answer different questions. Inspect both before attributing an empty list to JavaScript.

## HTML, selectors and discovery

HTML describes content, CSS describes presentation, JavaScript expresses executable behaviour, XML represents tagged data and JSON serialises values. SQL and SPARQL express queries. The document head carries metadata, a title and references to resources. The body contains the document's content. Nested elements establish relationships that a parser can follow.

```html
<article class="product_pod">
  <h3><a href="catalogue/example/" title="Data Paths">Data Paths</a></h3>
  <p class="star-rating Five"></p>
  <p class="price_color">£19.90</p>
</article>
```

Start with a repeated container, then locate the fields inside that container. CSS `article.product_pod h3 a[title]` selects an anchor; read its `title` attribute. XPath `.//h3/a/@title` gives the attribute relative to the selected article. A long absolute XPath containing numbered divs tends to break when a banner or wrapper is added. A semantic attribute or a heading tied to a field better communicates the intent. Text extraction alone would miss the rating encoded in the class.

**Inspect in DevTools.** Select a visible field in Elements. Read its node, its attributes and its nearest repeated parent. Open the original response in Network and search for the same value. Check the number of matches in both views. Inspect a second item and the last available page. For a dynamic table, compare row counts before and after one action. This localises the first divergence between the source and your extraction. [MDN DOM reference](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model)

## Crawling, scraping and web mining

Content mining extracts values or text from documents. Structure mining studies links between pages, often as a graph. A crawler discovers and indexes URLs using a frontier, visited set and scope rule. Usage mining analyses interactions in event or server logs. A scraper can extract a single page without crawling. Pagination combines extraction with bounded discovery. Relative URLs must be resolved against the URL that served the page.

**Example.** A search engine follows links to build an index. A comparison service extracts product fields and normalises units. A site operator can use request logs to analyse navigation. The activity changes both the dataset and the responsibilities of the collector.

## An architecture for a recurring job

![Collection, validation, publication and replay](../figures/pipeline.svg)

| Stage | Implement in the scheduled job | What AI can help develop |
|---|---|---|
| Discover and retrieve | Documented endpoint or link rule, host and page limits, timeouts, status checks, retry policy and retrieval timestamp | Inspect one saved response and suggest where the full data may reside. |
| Parse and normalise | Explicit selectors, schema, units, identifiers and missing-value policy | Propose candidate rules or explain why a specific row failed. |
| Validate | Required fields, completeness, uniqueness, aligned dates, plausibility and independent control values | Suggest counterexamples and generate candidate tests. |
| Publish and operate | Write only validated data, preserve last good output, log run counts, cache or replay source files | Summarise a failure for review or propose a tested parser revision. |

**Cost and maintainability.** Starting a browser for each row adds browser startup, memory and network costs. Asking a language model to extract the same field on every run adds model calls, latency and variable answers. Encode a stable extraction rule in Python once and monitor its assumptions. A source-specific selector belongs in a named rule; a date that changes daily belongs in the input. A fixed download URL is economical when it is a documented stable contract. Discover the link from its parent page when the provider rotates filenames. Keep both paths testable using saved responses.

**Decision exercise.** Predict which would fail after a column moves: extracting the fifth column, looking up the named header, or asking an LLM to read the entire page. Name a test that protects your chosen approach. Explain when a browser is worth its additional cost.

---

[Previous · Acquisition](../acquisition/README.md) | [Next · Demo guide](../demos/README.md)
