# Prepare the workshop environment

[Course overview](../README.md) · [All chapters](../README.md#course-navigation) · [Demo guide](../demos/README.md)

Use Python 3.12 for the workshop. A notebook kernel and the shell must point to the same Python environment. The optional browser service runs Chromium separately. The bundled fixture files support inspection without API accounts. Keys are needed only for the corresponding live API examples.

[Full local instructions](local/README.md) · [Full Codespaces instructions](codespaces/README.md) · [Environment check notebook](00_setup_check.ipynb) · [Troubleshooting](troubleshooting/README.md) · [API access](api-access/README.md)

## Option A · GitHub Codespaces

In the GitHub repository, open **Code → Codespaces → Create codespace**. Wait for the dev container to finish its post-create command. Select **Python (webscraping-workshop)** for Jupyter. Open a terminal at the repository root and run the checks below. The dev container supplies a Selenium service named `selenium`.

## Option B · Local Python

On Windows you can use Anaconda Prompt. On macOS or Linux use a terminal with Conda initialised. From the directory containing `environment.yml` run:

```bash
conda env create -f environment.yml
conda activate webscraping-workshop
python -m ipykernel install --user --name webscraping-workshop --display-name "Python (webscraping-workshop)"
python -m jupyter lab
```

With Python 3.12 and an activated virtual environment, `python -m pip install -r requirements.txt` installs the same Python dependencies. Anaconda Navigator can start Jupyter in the selected environment, and VS Code can select its interpreter. A hosted notebook such as Colab also runs Python, but requires separate arrangements for the browser service and filesystem.

## Verify your environment

```bash
python -c "import sys, requests, bs4, selenium, openpyxl; print(sys.executable); print(sys.version)"
python -c "from pathlib import Path; print(Path('data/samples/ezb_sample.xml').is_file())"
```

The second result should be `True`. If a notebook import fails, inspect the final line of its traceback and print `sys.executable`. Install missing packages in that interpreter; then restart the kernel. A short repository path simplifies terminal commands. Keep paths relative to the project wherever possible.

**Browser automation.** Locally, start Docker Desktop and run `docker compose up -d` in the project root. Test the service with `python -c "import requests; print(requests.get('http://localhost:4444/status', timeout=5).json()['value']['ready'])"`. In Codespaces use `http://selenium:4444/status`. The service should report `True`. The container includes the browser and driver together. Manually pairing a desktop Chrome install with its ChromeDriver version was an alternative in the original workshop. Close local services with `docker compose down`. Other Data Engineering exercises may run MongoDB or Neo4j in containers; this course uses the browser service.

**Live API keys.** Copy `.env.example` to `.env` for local configuration. Never commit API keys. To load them explicitly in a notebook run `from dotenv import load_dotenv; load_dotenv()` from the project directory. [Python](https://www.python.org/downloads/) · [Anaconda](https://www.anaconda.com/download) · [Docker Desktop](https://www.docker.com/products/docker-desktop/) · [VS Code](https://code.visualstudio.com/download)

## Run your first scraper

From the directory containing `requirements.txt`, run `python -m scrapers.books`. A successful run prints the output directory. Open its `manifest.json` and check the sample counts: two pages, six observations and five unique books. For the interactive version, open the [Demo 03 book notebook](../demos/03-static-html/03_static_books.ipynb), select **Python (webscraping-workshop)** and choose **Run All**. [All runnable demonstrations](../demos/README.md) · [Open the budget app](../demos/05-budget-app/README.md#open-the-app)

## Run the original workshop environment check

From the repository root, run `python scripts/verify_setup.py` in the workshop environment. Then open the [setup notebook](00_setup_check.ipynb), restart its kernel and run all cells. Both entry points use the same checks. Running both also verifies that your terminal and notebook use the intended Python environment.

| Check | Evidence of success |
|---|---|
| Python, packages and paths | Python 3.12, successful imports and three local reference fixtures |
| HTTP and parsing | A temporary server returns JSON and static HTML describing the same three books |
| Persistence | The CSV, read back from disk, matches the in-memory table |
| Browser | A real Selenium session renders exactly three correct records, then closes |
| Optional online probes | ECB XML contains quotes and Books to Scrape HTML contains book cards |

**SETUP OK** includes the browser. Use `--skip-browser` for a clearly labelled partial check or `--online` to add separate connectivity and content checks. The default report is `data/output/setup_report.json`. To preserve separate terminal and notebook reports, supply `--report data/output/setup_terminal.json` on the command line. [Interpret a failure](troubleshooting/README.md) · [Data sources and exports](../data/README.md)

---

[Course overview](../README.md) | [Next · Foundations](../foundations/README.md)
