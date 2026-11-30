"""Browser connection for the notebooks. Extraction is shown in the notebook itself."""

from contextlib import contextmanager
from pathlib import Path
from urllib.parse import quote

from selenium import webdriver
from selenium.webdriver.common.proxy import Proxy, ProxyType
from selenium.webdriver.remote.client_config import ClientConfig
from selenium.webdriver.remote.remote_connection import RemoteConnection

from .checks import _wait_for_selenium, resolve_browser_url


def html_data_url(html: str) -> str:
    """Send a self-contained page to the browser without contacting the Python host."""
    return "data:text/html;charset=utf-8," + quote(html, safe="")


@contextmanager
def browser_session(repo_root: Path):
    """Connect to the configured local or Codespaces Selenium service and release the session after use."""
    remote_url = resolve_browser_url(repo_root)
    _wait_for_selenium(remote_url)
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1280,900")
    client = ClientConfig(
        remote_server_addr=remote_url,
        timeout=30,
        proxy=Proxy(raw={"proxyType": ProxyType.DIRECT}),
    )
    connection = RemoteConnection(client_config=client)
    driver = webdriver.Remote(command_executor=connection, options=options)
    body_failed = False
    try:
        driver.set_page_load_timeout(20)
        yield driver
    except BaseException:
        body_failed = True
        raise
    finally:
        try:
            driver.quit()
        except Exception:
            if not body_failed:
                raise RuntimeError(
                    "Could not close the browser session. Check the Selenium service."
                ) from None
