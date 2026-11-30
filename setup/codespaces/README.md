# Work in GitHub Codespaces

[Preparation](../README.md) · [Environment check](../00_setup_check.ipynb) · [Troubleshooting](../troubleshooting/README.md)

A Codespace supplies a Python workspace and a separate Selenium browser service. You need a GitHub account with repository access, available Codespaces quota and an internet connection. The repository must contain the extracted project files, including its dev container configuration.

## Create and verify the environment

1. Open the repository, select the course branch and choose **Code → Codespaces → Create codespace**.
2. Wait for the post-create installation to finish. The editor may open before Python packages are ready.
3. Open **Terminal → New Terminal**. From the directory containing `requirements.txt`, run the following commands.

```bash
source /home/vscode/.venvs/webscraping-workshop/bin/activate
python scripts/verify_setup.py
```

Expect **SETUP OK**, a report at `data/output/setup_report.json` and a CSV at `data/output/setup_records.csv`. The workspace reaches the browser at `http://selenium:4444` over the internal network. No public port is required for this check. The name `localhost` inside each container identifies that same container.

Open the [setup notebook](../00_setup_check.ipynb), choose **Select Kernel → Python (webscraping-workshop)**, restart and choose **Run All**. If the menu lists interpreters, select `/home/vscode/.venvs/webscraping-workshop/bin/python`. Verify the notebook result as well as the terminal result.

## Repair the Python environment

If the initial installation was interrupted, run the following in the existing Codespace before selecting the kernel again.

```bash
bash .devcontainer/post-create.sh
source /home/vscode/.venvs/webscraping-workshop/bin/activate
python scripts/verify_setup.py
```

This repairs the Python environment. Diagnose the Selenium service separately using the [troubleshooting guide](../troubleshooting/README.md).

## Pick up updated course files

Save and close open notebooks. In the repository terminal use `git status` to confirm the repository, branch and outstanding edits. To keep your work on the course branch, use `git pull --ff-only --autostash`. Git temporarily sets aside tracked edits, fetches the update and reapplies them. If Git reports a conflict, inspect it and preserve your own work before proceeding. Untracked files can also block an update when their names collide with incoming files.

If you want a fresh copy of the course, you can open a new Codespace from the updated branch and keep the old one until you have recovered your work. To return to a previous session, open your existing Codespace. When finished, save and **stop** it on the Codespaces page. Closing the editor tab is not a reliable way to stop compute use.

[Your Codespaces](https://github.com/codespaces) · [Create a Codespace](https://docs.github.com/en/codespaces/developing-in-a-codespace/creating-a-codespace-for-a-repository) · [Dev containers](https://docs.github.com/en/codespaces/setting-up-your-project-for-codespaces/introduction-to-dev-containers)
