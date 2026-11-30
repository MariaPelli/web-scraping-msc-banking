# Demo 05 · From scraped data to a CHF budget

[Course overview](../../README.md) · [All chapters](../../README.md#course-navigation) · [Demo guide](../README.md)

A static application can answer a changing user question while reading a fixed, validated data export. Python handles acquisition, validation and publication. The browser handles filtering, selection and arithmetic. A GitHub Pages site can serve the HTML, JavaScript and exported files together. A fresh source observation reaches the public app after the data are rebuilt and the site is published.

**Business question.** Which combination of available books fits my CHF budget and minimum rating? Use the full deduplicated catalogue, so increasing the budget can reveal books omitted from the initial shortlist. Join the GBP and CHF quotes by reference date. Show currency, rate date and sample/live mode in the app.

| Input from the other demos | Role in the application |
|---|---|
| Detail URL, title, rating, availability, GBP price | Identify a book once, filter eligibility and compute the selected basket. |
| CHF per EUR and GBP per EUR | Convert a GBP total into CHF for the same rate date. |
| Budget in CHF | Remaining budget = input budget minus converted basket total. |

**Control calculation.** At the synthetic rates, GBP 19.90 + GBP 24.00 = GBP 43.90. Converted once at checkout, this is 43.90 × 0.96 / 0.85 = **CHF 49.58** rounded to cents. A CHF 50 budget has **CHF 0.42** remaining. A rounding policy that rounds each line separately changes some baskets. State which policy is used.

**Check the boundary.** Change the basket and budget independently. An empty basket costs zero; increasing the budget should not turn an unavailable book into an available one. Reject mismatched rate dates before publishing. See [GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages).

## Open the app

The app reads `docs/data.js`, the export built by the notebook. Budget changes, filters and basket calculations run in the browser. Choose how to open the same app depending on whose copy of the data you want to inspect.

| Option | Use it to see |
|---|---|
| [1 · Local browser](#1-local-browser) | The export on your computer, including changes you just made in JupyterLab. |
| [2 · GitHub Pages](#2-github-pages) | The published course example at a shared URL. A visitor only needs a browser. |
| [3 · GitHub Codespaces](#3-github-codespaces) | Your own edits in a running Codespace through a private preview. |

### 1. Local browser

Extract the complete course ZIP. In your file manager, open `docs/index.html` with your browser. The bundled sample is ready to explore. The HTML file in GitHub’s repository viewer opens as source code.

If you prefer HTTP, open a **separate terminal in the repository root**, the folder containing `docs/` and `requirements.txt`. Leave JupyterLab running and enter:

```bash
python -m http.server 8000 --bind 127.0.0.1 --directory docs
```

Open [localhost:8000](http://localhost:8000/) on that computer. After rebuilding the dataset, refresh the tab. Use **Ctrl+C** in the server terminal when you finish.

### 2. GitHub Pages

**To view the app**, open the Pages link shared by your instructor. A project site normally uses `https://<owner>.github.io/<repository>/`. The URL points directly to the app when `/docs` is the publishing folder. You can use it while the instructor’s computer and Codespace are both switched off.

**To publish your own copy**, use a repository where you can manage Pages.

1. Push the contents of `docs/` to `main`, including `index.html`, `style.css`, `app.js` and `data.js`.
2. In the repository, open **Settings → Pages**. Under **Build and deployment**, choose **Deploy from a branch**, select **main** and **/docs**, then **Save**.
3. Once deployment succeeds, choose **Visit site** on the Pages settings page. Share that address with the class.
4. To publish new observations, rebuild the dataset, commit the updated `docs/data.js` and push it to the publishing branch. After deployment, refresh the site. Opening the site runs the browser code against that published export.

For a personal private repository on GitHub.com, Pages requires GitHub Pro. The published app and its browser-readable data are public, even though the repository stays private. For an individual exercise, the private Codespaces preview below keeps each student’s work in their own workspace. [Pages availability](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages) · [Publishing settings and visibility](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

### 3. GitHub Codespaces

1. Open your course Codespace and choose **Terminal → New Terminal**. In the repository root, check that you can see `docs/index.html`.
2. Start the server in that terminal. Keep it running while you use the app.

   ```bash
   python -m http.server 8000 --directory docs
   ```

3. Open the **Ports** tab beside the terminal. If port **8000** is missing, choose **Add port**, enter **8000** and press **Enter**.
4. Check that **Port Visibility** is **Private**. In the row for port **8000**, use the globe icon (**Open in Browser**) or open its **Forwarded Address**. Sign in with the GitHub account that owns your Codespace if prompted.

Rebuild the export in your notebook and refresh this preview to see your own changes immediately. The preview is available while your server and Codespace are running. **Ctrl+C** stops the preview server. [Course Codespaces setup](../../setup/codespaces/README.md) · [GitHub port forwarding](https://docs.github.com/en/codespaces/developing-in-a-codespace/forwarding-ports-in-your-codespace)

**Check the result.** With the supplied sample, the initial basket contains two books. At a CHF 50 budget the total is **CHF 49.58** and **CHF 0.42** remains. Lower the budget to CHF 40 and the app should show **CHF 9.58 over budget**. Remove a title, try **Only additions within budget**, and inspect **Sources and calculation** for the rate date and catalogue coverage.

## Rebuild from the scraper outputs

The [publication notebook](05_book_budget.ipynb) traces the calculation. These commands reproduce the same workflow at the terminal after installing the course dependencies.

```bash
python -m scrapers.ecb
python -m scrapers.books
python -m scrapers.budget
```

The first two commands write raw responses, CSVs and a manifest under `data/output/`. The [publisher](../../scrapers/budget.py) reads the latest completed run for each source, verifies the currency pair, the catalogue and its shortlist, and replaces `docs/data.js`. Reload the app to see the result. To use a bounded live catalogue and current rates, add `--live` to **all three** commands. Run the three sample commands again to restore the teaching snapshot.

---

[Previous · Demo 04 · Dynamic HTML](../04-dynamic-html/README.md) | [Next · ETF task](../../tasks/README.md)
