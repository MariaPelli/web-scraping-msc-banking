# Diagnose the first failed check

[Preparation](../README.md) · [Local installation](../local/README.md) · [Codespaces](../codespaces/README.md) · [Setup notebook](../00_setup_check.ipynb)

Start with the first failed step. Read its status and detail in `data/output/setup_report.json`. A CSV from an earlier run can survive a later failure.

| Observation | What to inspect |
|---|---|
| `conda` is unavailable | Use Anaconda Prompt on Windows or initialise Conda in the macOS/Linux shell. The Codespaces workspace uses a virtual environment. |
| Python version, import or kernel check fails | Print `sys.executable` inside the notebook and compare with `python -c "import sys; print(sys.executable)"` in the terminal. Check `python -m pip check`. Select the workshop kernel and restart it after correcting the installation. |
| Relative files are missing | Extract the whole ZIP and open the folder containing `requirements.txt`, `data/` and `src/`. |
| Local JSON/HTML records differ, or the CSV fails | Check the three fixtures, write access to `data/output/`, and whether another check is running. The local fixture requests use loopback. |
| Browser test reports a partial pass | Run the default check including Selenium. A headless browser does not open a desktop window. |
| Only the online checks fail | Diagnose connectivity, HTTP status and response content for that provider separately. Sample and live runs answer different questions. |
| Package or image download fails | Read the first error. Check connectivity, proxy configuration, certificates, storage and the package or image source. Keep TLS verification enabled. |

## Local browser service

From the repository root run `docker info`, `docker compose ps` and `docker compose logs --tail 80 selenium`. Start the service with `docker compose up -d`. After the image starts, allow the setup check to wait for readiness. Run browser notebooks one at a time.

If another service occupies 4444, set `SELENIUM_PORT=4445` in `.env`. Run `docker compose up -d --force-recreate selenium` to apply the new port mapping, restart the notebook kernel and rerun the check. An explicitly set `SELENIUM_REMOTE_URL` takes precedence over the local port. Check for an old override.

## Codespaces browser service

Check the companion service from inside the workspace.

```bash
python -c "import requests; r = requests.get('http://selenium:4444/status', timeout=10); print(r.status_code, r.json()['value']['ready'])"
```

Expect `200 True`. If the service name or status fails, inspect **Codespaces: View Creation Log** and check the dev container configuration and Selenium image. Use the post-create script to repair Python packages. If the container configuration or service creation failed, save your work and use **Codespaces: Rebuild Container**. Publishing port 4444 does not repair internal connectivity. [Codespaces logs](https://docs.github.com/en/codespaces/troubleshooting/github-codespaces-logs) · [Rebuilding a container](https://docs.github.com/en/codespaces/developing-in-a-codespace/rebuilding-the-container-in-a-codespace)

## Isolate or report a failure

`python scripts/verify_setup.py --skip-browser` isolates Python, HTTP and file handling. `--online` adds separate ECB and Books to Scrape probes. `--report PATH` preserves a report at a chosen location. A new check otherwise replaces the default report.

When requesting help, give your environment, local OS and processor if relevant, exact command or first failing cell, and the relevant report or container log. Share sanitised text. API keys, tokens, request URLs containing credentials and private configuration should stay local.
