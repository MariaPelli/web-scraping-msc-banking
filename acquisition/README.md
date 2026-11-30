# Data acquisition and source selection

[Course overview](../README.md) · [All chapters](../README.md#course-navigation) · [Demo guide](../demos/README.md)

## How information becomes data

A source system is the origin of the observations consumed downstream. An observation may be born digital, such as a booked payment, or created by digitising an analogue signal, such as transcribing an interview. **Primary collection** produces observations for the question at hand. Surveys and field measurements can yield quantitative data, while interviews commonly yield qualitative evidence. **Secondary collection** reuses information already collected by others. In either case the original purpose constrains interpretation.

A collection method can answer only questions its source represents. Define a record, its key, its unit, the population, the observation date and the change history you require. Published, retrieved and effective dates answer different questions.

| Source | Access pattern | First question |
|---|---|---|
| Flat file, spreadsheet or archive | Direct download of a named resource over HTTP | Which sheet, header, encoding and period contain the observations? |
| Relational database or lake | Query or file access, for example via SQL and an ODBC driver | Who owns the schema and what is the cost of reading it? |
| Physical device | Measurements via a protocol such as MQTT | How do sampling frequency and missing messages affect the result? |
| Open-data portal | Dataset download or documented API | What do the licence, release notes and revision policy permit? |
| Web API | Call an endpoint with parameters and parse the response | Are pagination, quotas, authentication and errors documented? |
| RSS feed | An aggregator periodically requests XML and deduplicates items | How long do items remain in the feed? |
| Website | Inspect the HTTP response, HTML structure and rendered DOM | Does the page contain all observations or only a preview? |

## Downloads, feeds and interfaces

A direct download transfers a file from a server to a client. An API is an interface contract; public, partner and internal APIs have different audiences and access conditions. Public availability and an open-source implementation are separate properties. A web API receives requests over HTTP and typically returns a representation such as JSON, XML or HTML. Connecting is often easy. Maintaining pagination, retries, schema interpretation and update semantics consumes ongoing engineering effort.

| Interface | How it works | Typical use |
|---|---|---|
| REST | Clients address resources with URLs and use HTTP methods. Each request carries the context required by the server. | GET a representation with parameters; PUT a replacement when an API explicitly supports writes. |
| GraphQL | Clients request named fields and relationships against a typed schema. Responses are commonly JSON. | Retrieve selected fields across related objects. |
| Webhook | A producer calls a consumer-hosted endpoint when an event occurs. | Receive a publication notification, then fetch the document. |
| RPC / gRPC | A client invokes a named remote procedure. gRPC commonly uses Protocol Buffers and generated clients. | Typed communication between distributed services. |

![Source access: polling, push and extraction](../figures/access.svg)

RSS groups items within a channel. An item can have a title, link, publication date and stable identifier. Subscribers experience new items arriving automatically; a conventional RSS reader polls the feed. A webhook initiates delivery from the producer. An RSS item can point to a page whose full content must be retrieved separately.

```xml
<rss version="2.0"><channel><title>Research releases</title>
  <item><title>Monthly bulletin</title><guid isPermaLink="false">2026-10</guid>
    <link>https://example.org/bulletin/2026-10</link></item>
</channel></rss>
```

**Examples.** Overpass selects geographic features matching tags in an area. A routing API can return a route between points or an isochrone for places reachable in a given time. Social-platform APIs can expose posts and metadata within their access scopes. In banking, an RSS feed can identify new publications, a download can deliver the full table, and the product page can explain definitions and access conditions.

## Evaluate the system before extracting

Check upstream dependencies, retention, update cadence, expected volume and latency. Inspect missing values, duplicate keys, schema version and late corrections. Determine whether the system provides snapshots of state, events or both. Ask how the provider communicates changes, what quality checks exist and whether repeated reads add load to a transactional service.

**Example.** A product page listing current rates supports a cross-sectional comparison. A study of changes after a policy announcement also needs earlier snapshots or a revision archive. Downloading today's page repeatedly cannot recover yesterday's unpublished state.

**Practice.** For a public rate table, write one sentence defining a row. Identify the source date, planned extraction interval and an observable sign that the schema changed. See the [data reference](../reference/data/README.md) for types, structures and variable definitions.

---

[Previous · Foundations](../foundations/README.md) | [Next · Architecture](../architecture/README.md)
