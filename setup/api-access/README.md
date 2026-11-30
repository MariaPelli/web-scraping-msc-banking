# API access and optional live requests

[Setup](../README.md) · [Demo 01 · ECB](../../demos/01-ecb/README.md) · [Demo 02 · REST APIs](../../demos/02-apis/README.md) · [Data and outputs](../../data/README.md)

A source mode identifies which system supplied the observations. Keep it visible in your tables and output directories. Synthetic responses let you test field definitions, error handling and exports before requesting live access.

| Source | Sample | Optional live setting in the notebook |
|---|---|---|
| ECB | Invented rates in an ECB-shaped XML feed | `ECB_LIVE = True`, no API key |
| CoinGecko | Two assets priced in EUR and CHF | `COINGECKO_LIVE = True`, personal Demo API key |
| Flickr | Three public-photo metadata records with invented IDs and titles | `FLICKR_LIVE = True`, personal application key |
| Books to Scrape | Two local pages | `LIVE = True`, up to two live pages, no key |
| Dynamic catalogue | Six products in a local JavaScript fixture | Local browser service only |

## Configure one provider

Keep existing entries such as `SELENIUM_PORT` in your local `.env`. If you need either credential, add the relevant name and fill in its value privately.

```dotenv
COINGECKO_DEMO_API_KEY=
FLICKR_API_KEY=
```

Existing process variables take precedence over the file. After changing a key, check which environment launches your kernel and restart it. A Codespace has its own environment. A local ignored `.env` is not transferred by a Git push. Avoid displaying the file, complete requests or request headers in a shared notebook.

**CoinGecko.** Use the provider’s Developer Dashboard to obtain a **Demo** key and configure `COINGECKO_DEMO_API_KEY`. The exercise passes it in the `x-cg-demo-api-key` header to the Demo endpoint. Check your plan and quota in the dashboard. Coin IDs identify assets more precisely than tickers. [Authentication](https://docs.coingecko.com/demo/reference/authentication) · [Simple Price](https://docs.coingecko.com/demo/reference/simple-price)

**Flickr.** Apply for an application key under the access category appropriate to your use. Set `FLICKR_API_KEY`. The exercise requests at most five metadata records from the first page of public search. Private photos would require user authorisation. For the public search, leave the API secret out of the project. Check the specific licence and attribution before using any actual photo. [API keys](https://www.flickr.com/services/api/misc.api_keys.html) · [Public search](https://www.flickr.com/services/api/flickr.photos.search.html) · [Licence IDs](https://www.flickr.com/services/api/flickr.photos.licenses.getInfo.html)

## Diagnose the result

A missing key stops the enabled live cell. For 401/403 check credentials, plan and endpoint. For 429 stop requesting and respect the provider’s retry instructions. For timeouts or 5xx examine availability before a bounded retry. For HTTP 200, validate the JSON and provider status before accepting a table. A genuine empty photo array is different from a failure payload or an absent array.

The notebook exports only public parameters and provenance. Flickr’s URL may contain its key. Share a sanitised diagnostic when reporting a failure. Check the timestamps and `live` mode on an actual response before claiming that your own credentials work. [ECB download options](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html)
