# Demo 01 · Read exchange rates from XML

[Course overview](../../README.md) · [All chapters](../../README.md#course-navigation) · [Demo guide](../README.md)

An XML document uses an element tree with attributes. A namespace gives an element name its scope; a default namespace still applies when the tag has no visible prefix. Inspect the outer envelope and the date-level element before reading currency entries. Store one record per **currency and reference date**, with the rate's base and quote currencies.

**Learning objectives.** Distinguish a structured download from HTML scraping, bind an XML namespace, validate the quote fields and export the result with provenance.

**Run the demonstration.** Open the [guided notebook](01_ecb_rates.ipynb), select the workshop Python kernel, and run the cells in order. The [Python scraper](../../scrapers/ecb.py) runs independently from a terminal at the project root.

```bash
python -m scrapers.ecb
```

Add `--live` to download the daily ECB feed. The default run uses the synthetic response.

**Walkthrough.** Open the [synthetic ECB-shaped response](../../data/samples/ezb_sample.xml). It nests a date-bearing Cube above the individual currency observations. This Python fragment runs from the repository root.

```python
import xml.etree.ElementTree as ET
from pathlib import Path

root = ET.parse(Path("data/samples/ezb_sample.xml"))
ns = {"fx": "http://www.ecb.int/vocabulary/2002-08-01/eurofxref"}
day = root.find(".//fx:Cube[@time]", ns)
rates = {row.attrib["currency"]: float(row.attrib["rate"])
         for row in day.findall("fx:Cube", ns)}
print(day.attrib["time"], rates["CHF"], rates["GBP"])
```

**Interpretation.** In the fixture, EUR 1 buys CHF 0.9600 or GBP 0.8500. A GBP price multiplied by `0.9600 / 0.8500` becomes a CHF price. The date is the publication's reference date. Record retrieval time separately. The fixture uses invented rates.

**Verify and transfer.** Calculate the CHF value of GBP 8.50 by going via EUR 10; the result must be CHF 9.60. Test that GBP and CHF are present once on the same date before converting. Save raw XML, a normalised table and provenance. A time-series chart requires multiple observation dates; changing a currency code alone does not create history. [ECB reference rates](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html)

## Step-by-step workshop

Open [01_ecb_rates.ipynb](01_ecb_rates.ipynb) to execute each step. The saved sample outputs show what to compare when you run it yourself. [Original German notebook](https://github.com/MariaPelli/webscraping-workshop-2026/blob/95833b73d40d1888465cf10469b6300ab6485de7/demos/01_strukturierte_daten_ezb.ipynb)

### Select the environment and data source

Choose **Python (webscraping-workshop)** and run the cells in order. For a new installation, run the [environment check](../../setup/00_setup_check.ipynb) first. Use a project-relative path so the same notebook works on another computer.

### Acquire the data

Set separate connection and read timeouts and check the HTTP status before using the body. A server can return HTTP 200 along with an HTML error page. The XML parser in the next section checks what actually arrived.

`acquired_at_utc` records when you read the local file or contacted the service. The **reference date** is supplied inside the XML. On weekends and holidays the latest reference date can precede the day you downloaded it.

### Parse XML with namespaces

An XML element is identified by its **namespace URI and local name**. The default namespace also applies to elements that have no printed prefix. In the parser, we assign our own prefix, `ecb`, to the URI used by the source.

Follow the nesting from the envelope to the outer `Cube`, the dated `Cube` and finally one child `Cube` per currency. The daily feed should have exactly one date block and at least one quote. Validate the date, currency-code format, positive finite rates and uniqueness before returning the table. These checks make a changed schema visible.

| Parser check | Example to reject | What a failure tells you |
|---|---|---|
| XML syntax and namespace | An HTML error page or an unfamiliar namespace | HTTP success alone did not establish a valid daily feed. |
| One dated parent and an ISO date | Two daily blocks, or a missing date | The assumed grain of the dataset has changed. |
| One valid quote per currency | A repeated CHF code or an empty currency | Counting rows would misstate coverage. |
| Positive finite rate | Zero, a negative rate or NaN | The quote cannot support a valid conversion. |

The notebook constructs a hardened lxml parser, applies these checks, displays the full rates table and deliberately corrupts copies of the sample to verify the rejection paths.

### Interpret the direction of a rate

**EUR is the base currency.** In the sample, a CHF `rate_per_eur` of 0.96 gives **1 EUR = 0.96 CHF**. Take its reciprocal for EUR per CHF. Currency units differ in size, so comparing the numerical values of two rates does not rank the “strength” of the currencies.

Use the conversion cell to follow the units in both directions. The ECB publishes reference values. A transaction with a bank can use a different bid or ask price.

### Save the input, table and provenance

Write three artefacts. `raw.xml` preserves the bytes you parsed, `rates.csv` holds the observations, and `metadata.json` identifies their source and records how to interpret them. Keep sample and live exports in separate folders. Read the CSV back to check that the row count and mode survived the export.

This first exercise replaces the previous export for the same mode. The final application exercise in the notebook adds a versioned run directory so later downloads can coexist with earlier ones.

## Reflection and transfer

1. Why choose the XML download for this task? What could break if you scraped the visible HTML table?
2. Which question does the reference date answer, and which question does the acquisition time answer?
3. What could an empty currency table mean? Which checks make a namespace or schema change visible?
4. How would you calculate CHF per USD from the two EUR-based quotes? Write the numerator and denominator with their units.
5. Which directory structure and metadata would let a colleague reproduce yesterday’s result after another download?

**Sample checkpoint.** Four currencies, reference date `2026-09-01`, and EUR 100 converts to CHF 96. Inspect the XML, CSV and metadata under `data/output/demo01_ecb/sample/`. Every rate is synthetic.

## Sources and teaching material

- [ECB reference rates and download options](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html)
- [ECB daily XML feed](https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml)
- [lxml tutorial on XML and namespaces](https://lxml.de/tutorial.html)

The original workshop records a documentation and endpoint review on 30 September 2026. The supplied XML was written for teaching. The exercise follows the earlier `BS_ECB_example.ipynb` example. The collection draws on M. Gellrich (2021), *Exercises in the theme block “Data Ingestion”*, ZHAW. [Original workshop](https://github.com/MariaPelli/webscraping-workshop-2026)

---

[Previous · Demo guide](../README.md) | [Next · Demo 02 · REST APIs](../02-apis/README.md)
