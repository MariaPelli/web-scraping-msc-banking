# Operational systems, analytics and changes

[Course overview](../../README.md) · [All chapters](../../README.md#course-navigation) · [Demo guide](../../demos/README.md)

## Architecture levels and ownership

The presentation layer accepts input and displays results. Application logic implements business rules. Data services persist and retrieve state. Operational applications optimise short concurrent reads and writes (OLTP); analytical systems optimise scans, aggregations and historical comparisons (OLAP). A warehouse integrates data with shared definitions across sources. A data mart offers a subject- or team-specific analytical view. **ETL** extracts, transforms and loads into the destination. In **ELT**, transformation primarily runs after loading.

![Transactional changes and analytical consumption](../../figures/systems.svg)

End-user computing (EUC) includes business-managed spreadsheets, scripts and reports. End-user development means that domain users build or modify software. End-user software engineering adds version control, tests, documentation and handover to that practice. A business-owned prototype can adapt quickly; an IT-operated service typically adds release management, access controls, monitoring and support. Both need clear ownership. A domain expert defines the metric; a data engineer manages ingestion; a developer implements the interface; operations monitors the job; a data owner or steward approves definitions and permitted use.

**Example.** An OLTP payment transfer debits and credits accounts. Atomicity groups both writes into one transaction; consistency preserves constraints; isolation controls concurrent views and updates; durability preserves a committed result after failure. A warehouse can aggregate daily balances and serve a treasury mart without running large scans against the payments application. A scheduled scraper can feed a separate market-data mart.

## Capturing states and events

A periodic snapshot records observable state at a point in time. Change data capture (CDC) extracts inserts, updates and deletes from a change log or event stream. Relational databases can provide transaction logs; managed services may expose a change stream. CRUD covers create, read, update and delete. A read is usually not a change event. A system can append new records for each event while maintaining a separate current-state view.

Distinguish event time, publication time, processing time and ingestion time. Late records and revisions change how a history should be reconstructed. A missing observation in a web preview gives weak evidence of deletion. An explicit deletion event or a verified comparison of complete snapshots provides a stronger basis.

## Logs and their resolution

Logs record events and metadata such as who acted, what happened and when. Applications, operating systems, servers, containers, networks and devices all produce logs. Use them for diagnosis, operational monitoring and usage analysis. Binary logs are compact and require a decoder. Structured text such as JSON supports field-level queries. Free-text console logs can be read by humans and often require custom parsing. Database write-ahead logs support recovery by durably recording write information under the system's commit policy.

**Resolution** describes detail and granularity. A job-level status cannot identify every affected row. **Logging level** commonly means a severity threshold such as DEBUG, INFO or ERROR. The source exercise also compares event-selection policies. State which events and fields are retained: the phrase “higher level” alone can mean either more events or less detail in different teams.

### Worked transfer exercise from the data engineering unit

A computer manufacturer records production and stock by production block and component. Staff also maintain names, descriptions and prices for an online shop.

1. Design a production change record with one time quantity, one nominal field and one ordinal field. Describe three conditions that generate an entry.
2. Design a shop log that records more kinds of update while retaining less detail per item. Explain what can and cannot be reconstructed.

| Record design | Example values | Recording rule |
|---|---|---|
| Detailed production diagnostic record | Event time `2024-12-12 08:15`, actor `OP-17`, impact `medium` on the low/medium/high scale. Include affected component where row-level diagnosis is required. | Record inserts, deletes and failed updates in the diagnostics stream. Preserve the database change stream separately to reconstruct successful changes. |
| Coarser shop activity record | Event time `2024-12-12 08:15`, actor `SHOP-4`, event category `update`. | Record every insert, update and delete. Omit old/new field values. This establishes activity and timing; exact prior prices cannot be reconstructed from these records. |

The event category itself is nominal. Its values form an ordinal variable only if an explicit ordering, such as severity, is defined. A sampled or error-only log is insufficient as a complete CDC source. [Fundamentals of Data Engineering, chapter 5](https://www.oreilly.com/library/view/fundamentals-of-data/9781098108298/)

---

[Previous · Data concepts](../data/README.md) | [Next · Transfer exercises](../workshop/README.md)
