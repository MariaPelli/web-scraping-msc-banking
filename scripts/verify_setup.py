#!/usr/bin/env python3
"""Run from the project root with python scripts/verify_setup.py."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from webscraping_workshop.checks import (  # noqa: E402
    format_result,
    run_setup_checks,
    summary_text,
    write_report,
)


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify the workshop environment.")
    parser.add_argument("--skip-browser", action="store_true", help="Run core checks and skip the browser.")
    parser.add_argument("--online", action="store_true", help="Also check live access to the ECB and Books to Scrape.")
    parser.add_argument("--report", type=Path, default=None, help="Path for the JSON report. Defaults to data/output/setup_report.json.")
    args = parser.parse_args()
    print("Web Scraping environment check", flush=True)
    print("The browser check allows up to 45 seconds for Selenium to become ready.", flush=True)
    report = run_setup_checks(
        ROOT,
        include_browser=not args.skip_browser,
        online=args.online,
        on_result=lambda result: print(format_result(result), flush=True),
    )
    destination = args.report if args.report is not None else ROOT / "data/output/setup_report.json"
    try:
        write_report(report, destination)
    except OSError as exc:
        print(f"[ERROR] Could not save the JSON report ({type(exc).__name__}).", flush=True)
        print("CHECK FAILED – choose a writable destination for the report.", flush=True)
        return 1
    print("Saved the JSON report." if args.report is not None else "JSON report saved to data/output/setup_report.json", flush=True)
    print(summary_text(report), flush=True)
    return 0 if report["overall_status"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
