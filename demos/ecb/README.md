# Read exchange rates from XML

[Course overview](../../README.md) · [All chapters](../../README.md#course-navigation) · [Demo guide](../README.md)

An XML document uses an element tree with attributes. A namespace gives an element name its scope; a default namespace still applies when the tag has no visible prefix. Inspect the outer envelope and the date-level element before reading currency entries. Store one record per **currency and reference date**, with the rate's base and quote currencies.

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

---

[Previous · Demo guide](../README.md) | [Next · REST APIs](../apis/README.md)
