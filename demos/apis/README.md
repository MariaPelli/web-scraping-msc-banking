# Query REST APIs and interpret errors

[Course overview](../../README.md) · [All chapters](../../README.md#course-navigation) · [Demo guide](../README.md)

An endpoint combines a request method, resource URL, parameters and any credentials. Read its response as a contract. Check the transport status, decode the content, then validate the provider's status and schema. One JSON document can contain rate observations keyed by identifiers; another can wrap a paginated array in metadata.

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

---

[Previous · ECB XML](../ecb/README.md) | [Next · Static HTML](../static-html/README.md)
