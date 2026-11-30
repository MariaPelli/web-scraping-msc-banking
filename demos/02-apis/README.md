# Demo 02 · Query REST APIs and interpret errors

[Course overview](../../README.md) · [All chapters](../../README.md#course-navigation) · [Demo guide](../README.md)

An endpoint combines a request method, resource URL, parameters and any credentials. Read its response as a contract. Check the transport status, decode the content, then validate the provider's status and schema. One JSON document can contain rate observations keyed by identifiers; another can wrap a paginated array in metadata.

**Learning objectives.** Identify endpoints, parameters, credentials and result formats. Flatten JSON and distinguish an HTTP success from an API success.

**Run the demonstration.** Open the [guided notebook](02_rest_apis.ipynb), select the workshop Python kernel, and run the cells in order. The [Python scraper](../../scrapers/apis.py) runs independently from a terminal at the project root.

```bash
python -m scrapers.apis
```

Add `--live-coingecko` or `--live-flickr` to enable only that provider. Store the corresponding key in `.env`. Each source has its own output directory.

![Request and two response checks](../../figures/http.svg)

| Source | Request and response | What one output row means |
|---|---|---|
| CoinGecko | A simple-price request takes asset IDs and quote currencies. The response keys are asset IDs and nested currency keys. | Price of one identified cryptoasset in one quote currency at the reported update time. |
| Flickr | A photo search takes a query and pagination settings. Inspect `stat` and then `photos.page`, `pages`, `perpage`, `total` and `photo`. | Metadata about a returned photo, keyed by photo ID. A public metadata response and an image-reuse licence answer different questions. |

**Worked observation.** The [CoinGecko sample](../../data/samples/coingecko_sample.json) contains two assets, each priced in EUR and CHF. Flattening to one row per asset and currency gives four prices. Preserve the timestamps separately. The [Flickr sample](../../data/samples/flickr_sample.json) has three photo records on one page. The outer `payload` and `_sample_metadata` keys in these fixtures belong to the workshop.

```python
import json
from pathlib import Path

payload = json.loads(Path("data/samples/flickr_sample.json").read_text())["payload"]
if payload.get("stat") != "ok":
    raise ValueError(f"Flickr rejected the request: {payload.get('message')}")
photos = payload["photos"]
assert len({item["id"] for item in photos["photo"]}) == len(photos["photo"])
```

**Diagnose.** HTTP 429 calls for respecting the provider's retry instructions. A timeout or HTTP 5xx may merit a bounded retry. An HTTP 200 carrying `{"stat":"fail","message":"Invalid API Key"}` requires a credentials or request change. An empty successful photo array can be a valid search result; an absent `photos` key indicates a different response shape. Report these conditions separately.

**Transfer.** Compare five additional cryptoassets in the same quote currency and unit. For photos, select a topic, inspect the licence field and bound pagination. Save credentials in the local environment only. Provider wrappers such as pycoingecko and flickrapi can wrap HTTP calls; direct requests expose the contract for this exercise. [CoinGecko](https://docs.coingecko.com/reference/simple-price) · [Flickr search](https://www.flickr.com/services/api/flickr.photos.search.html)

## Step-by-step workshop

Open [02_rest_apis.ipynb](02_rest_apis.ipynb) to execute each step. The saved sample outputs show what to compare when you run it yourself. [Original German notebook](https://github.com/MariaPelli/webscraping-workshop-2026/blob/95833b73d40d1888465cf10469b6300ab6485de7/demos/02_rest_apis_coingecko_flickr.ipynb)

### Configure the two sources independently

Select **Python (webscraping-workshop)**. To try a live source, add its key to your existing `.env` using the [API access guide](../../setup/api-access/README.md). With `override=False`, a value already set in the process environment takes precedence.

Keep secrets out of cell output and published files. Flickr takes its application key as a query parameter, so printing a complete request URL, request object or exception can expose the key. The notebook export includes only explicitly selected public metadata.

### Define the common HTTP behaviour

The helper handles the HTTP exchange. The following cells show each provider’s request parameters and response parser.

- Bound the connection and read timeouts.
- Handle 401/403, 429 and server errors separately. On 429, wait and check the provider quota before another request.
- Inspect the original status by disabling automatic redirects.
- Stop after a live failure. A fallback to synthetic data would change the meaning of the result.
- Report a diagnostic that omits the response text and underlying request details.

### Request prices from CoinGecko

`ids` selects provider identifiers and `vs_currencies` selects quote currencies. Ask for `include_last_updated_at` to retain the provider timestamp. Send the Demo API key in the **`x-cg-demo-api-key`** header.

The sample contains bitcoin and ethereum, each priced in EUR and CHF. To experiment with other identifiers, supply matching synthetic input or enable a live request.

### Flatten nested prices into observations

One row represents a **coin ID and quote currency**. Two assets quoted in two currencies yield four rows. A missing asset or a JSON `null` price provides no evidence that an asset is worth zero francs or euros.

Convert the Unix timestamp in seconds to UTC. Store the time the provider updated the price and the time your scraper acquired it in separate columns.

### Request one page of photo metadata

`flickr.photos.search` searches public photos by text. Request **page 1 and up to five records**, plus the licence ID. `format=json` selects JSON and `nojsoncallback=1` suppresses its JSONP callback wrapper.

An application key identifies the calling application. Authorised access to non-public content would require a different flow, such as user OAuth. Before reusing an image, check the licence ID, licence text, attribution and other conditions.

The fixture always contains the same three invented records. Changing the search text cannot apply a new search to a saved response. Supply another fixture or run the live query if you need different results.

### Check the API status as well as HTTP

Flickr can report `stat="fail"` in a JSON body delivered with HTTP 200. Validate `stat` before interpreting the array. Read individual records from `photos.photo`. The field `total` counts matches for the entire search. Here we retrieve just the first page of metadata, without fetching image files.

### Export tables with provenance

Keep separate folders for each provider and mode. Save the response payload, CSV and metadata, including only the public parameters. Exclude keys, request headers and full credential-bearing request URLs. In sample mode the parameters describe the exercise; they were never sent to a provider.

Read each CSV back to check its record count. A licence identifier is an attribute to investigate before reuse. The synthetic Flickr records refer to no real photographs.

## Reflection and transfer

1. What do a coin ID, quote currency and API key each identify? Which belong in published project files?
2. How can the provider operation fail after HTTP 200?
3. Why can `total_matches` differ from the number of exported photos?
4. What do you lose by saving prices without the provider update time and acquisition time?
5. How would the authentication flow change for authorised access to private Flickr content?
6. For a scheduled ingestion, how would you choose its frequency and handle quotas, pagination, storage and schema changes?

**Sample checkpoint.** Four asset/currency rows and three synthetic photo records under `data/output/demo02_apis/<provider>/sample/`.

**Try one live source.** Change only the relevant switch, rerun its configuration, acquisition and parsing cells, then rerun the export. A full **Run All** sends one new request per enabled provider. Passing the sample checks verifies the local code path. A personal key and a successful live response are needed to verify your access.

## Sources and teaching material

The original workshop records a documentation review on 30 September 2026.

- [CoinGecko Demo API · Simple Price](https://docs.coingecko.com/demo/reference/simple-price)
- [CoinGecko Demo authentication](https://docs.coingecko.com/demo/reference/authentication)
- [Flickr photo search](https://www.flickr.com/services/api/flickr.photos.search.html)
- [Flickr JSON format](https://www.flickr.com/services/api/response.json.html)
- [Flickr licence information](https://www.flickr.com/services/api/flickr.photos.licenses.getInfo.html)

These cases follow the earlier `goingecko_example.ipynb` and `flickr_example_01.ipynb`, which credit M. Gellrich (2021), *Exercises in the theme block “Data Ingestion”*, ZHAW Winterthur. The original workshop rewrote the code, credential handling and synthetic examples. [Original workshop](https://github.com/MariaPelli/webscraping-workshop-2026)

---

[Previous · Demo 01 · ECB XML](../01-ecb/README.md) | [Next · Demo 03 · Static HTML](../03-static-html/README.md)
