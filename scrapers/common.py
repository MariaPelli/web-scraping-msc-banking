"""Local teaching server and replayable exports shared by the demonstrations."""
import csv
import json
from contextlib import contextmanager
from datetime import datetime, timezone
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from tempfile import NamedTemporaryFile, mkdtemp
from threading import Thread

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "data/output"


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


@contextmanager
def teaching_server(directory):
    handler = partial(QuietHandler, directory=str(directory))
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            yield f"http://127.0.0.1:{server.server_port}/"
        finally:
            server.shutdown()
            thread.join()


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def read_csv(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def atomic_text(path, text):
    with NamedTemporaryFile("w", dir=path.parent, delete=False, encoding="utf-8", newline="\n") as tmp:
        temporary = Path(tmp.name)
        tmp.write(text)
    try:
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def save_run(dataset, mode, raw_files, tables, metadata):
    """Keep each run together. Advance latest.json only after all CSVs round-trip."""
    directory = OUTPUT / dataset / mode
    directory.mkdir(parents=True, exist_ok=True)
    run = Path(mkdtemp(prefix="run-", dir=directory))
    for name, content in raw_files.items():
        (run / name).write_bytes(content)
    for name, (fields, records) in tables.items():
        with (run / name).open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=fields)
            writer.writeheader()
            writer.writerows(records)
        expected = [{key: str(row[key]) for key in fields} for row in records]
        if read_csv(run / name) != expected:
            raise ValueError(f"CSV round-trip failed for {name}.")
    manifest = dict(metadata, dataset=dataset, mode=mode, synthetic=(mode == "sample"))
    (run / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    atomic_text(directory / "latest.json", json.dumps({"run": run.name}) + "\n")
    return run


def latest_run(dataset, mode):
    directory = OUTPUT / dataset / mode
    pointer = directory / "latest.json"
    if not pointer.exists():
        raise ValueError(f"Run the {dataset} scraper in {mode} mode first.")
    return directory / json.loads(pointer.read_text(encoding="utf-8"))["run"]
