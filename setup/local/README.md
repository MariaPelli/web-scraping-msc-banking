# Local installation and first run

[Preparation](../README.md) · [Environment check](../00_setup_check.ipynb) · [Troubleshooting](../troubleshooting/README.md)

Use a Python 3.12 environment for the notebooks. Docker supplies a matching browser and driver for the setup check and dynamic catalogue. Internet access is needed to install packages and download the container image. Once installed, the synthetic exercises run on your machine.

## 1 · Open the project directory

Extract the entire ZIP. Open the directory that contains `environment.yml`, `requirements.txt` and `compose.yaml`. On Windows, use **Anaconda Prompt**, for example `cd /d "C:\Workshops\web-scraping"`. On macOS or Linux, open a terminal with Conda available and change to your extracted directory.

Start Docker Desktop (Linux containers on Windows) or Docker Engine on Linux. Run these commands in the project directory.

```bash
conda --version
docker compose version
docker info
```

The first two commands check the tools. The last one checks the connection to the running Docker engine.

## 2 · Configure the services

If you already have a local `.env`, keep it. To create one for the first time, use `copy .env.example .env` in Anaconda Prompt on Windows, or `cp .env.example .env` on macOS/Linux. The default local Selenium port is 4444. Leave the API keys empty for the sample exercises. [Optional API access](../api-access/README.md)

## 3 · Install Python and register the kernel

```bash
conda env create -f environment.yml
conda activate webscraping-workshop
python -m ipykernel install --user --name webscraping-workshop --display-name "Python (webscraping-workshop)"
```

For an existing environment that requires updated dependencies, use `conda env update -n webscraping-workshop -f environment.yml`, activate it and register the kernel again. The environment file installs the shared `requirements.txt`.

## 4 · Test the terminal and the notebook separately

```bash
docker compose up -d
python scripts/verify_setup.py
```

On its first run Docker downloads the image. The check opens a headless browser, waits for JavaScript and verifies the returned records. Look for **SETUP OK**. Read `data/output/setup_report.json` for the individual checks and `data/output/setup_records.csv` for the three records.

| Interface | How to start | What to select |
|---|---|---|
| JupyterLab | Run `python -m jupyter lab` in the activated environment. | Open the setup notebook, choose **Kernel → Change Kernel → Python (webscraping-workshop)**, then restart the kernel and run all cells. |
| VS Code | Run `code .` in the project root or choose **File → Open Folder**. Install the Microsoft Python and Jupyter extensions. | Open the setup notebook and use **Select Kernel**. **Python: Select Interpreter** also sets the interpreter for Python files and the terminal. Check the notebook kernel separately. |

If `code` is unavailable on macOS, the command palette offers **Shell Command: Install 'code' command in PATH**. On Windows/Linux, open the folder from the editor or add the VS Code command to your PATH and open a new terminal.

Finish the terminal check before starting the notebook check. The browser service accepts one session at a time. An activated terminal alone cannot confirm which interpreter runs a previously opened notebook. [Open the setup notebook](../00_setup_check.ipynb)

## Return for another session

Activate `webscraping-workshop`, start Docker and run `docker compose up -d`. Launch your chosen editor. At the end, save your work. Stop the JupyterLab server with **Ctrl+C** in its terminal or shut down the VS Code notebook kernel. Use `docker compose stop` to stop the workshop browser service.

[Conda environments](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html) · [Selenium Docker](https://github.com/SeleniumHQ/docker-selenium) · [VS Code command line](https://code.visualstudio.com/docs/configure/command-line) · [VS Code notebooks](https://code.visualstudio.com/docs/datascience/jupyter-notebooks)
