#!/usr/bin/env python3
"""Refresh the vendored test corpus from the docassemble GitHub repository.

Downloads the documentation example interviews listed in the project's own
docs index (example-list.yml) into tests/corpus/examples/, plus a few core
question files into tests/corpus/base/. Run this on a machine with normal
internet access, then re-run the test suite:

    python tools/refresh_corpus.py
    python tools/run_tests.py

Only standard library + pyyaml required.
"""

import sys
import urllib.request
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "tests" / "corpus"
RAW = ("https://raw.githubusercontent.com/jhpyle/docassemble/master/"
       "docassemble_base/docassemble/base/data/questions/")
CORE_FILES = ["default-interview.yml", "basic-questions.yml"]


def fetch(url: str) -> str:
    with urllib.request.urlopen(url, timeout=30) as response:
        return response.read().decode("utf-8")


def example_names() -> list:
    index = yaml.safe_load(fetch(RAW + "example-list.yml"))
    names = []
    for section in index:
        for items in section.values():
            names.extend(items)
    return sorted(set(names))


def main() -> None:
    (CORPUS / "examples").mkdir(parents=True, exist_ok=True)
    (CORPUS / "base").mkdir(parents=True, exist_ok=True)

    names = example_names()
    print(f"{len(names)} documentation examples listed upstream")
    missing = []
    for i, name in enumerate(names, 1):
        try:
            text = fetch(f"{RAW}examples/{name}.yml")
        except Exception as err:  # noqa: BLE001 — record and continue
            missing.append(f"{name} ({err})")
            continue
        (CORPUS / "examples" / f"{name}.yml").write_text(text, encoding="utf-8")
        if i % 50 == 0:
            print(f"  … {i}/{len(names)}")

    for name in CORE_FILES:
        try:
            (CORPUS / "base" / name).write_text(fetch(RAW + name), encoding="utf-8")
        except Exception as err:  # noqa: BLE001
            missing.append(f"{name} ({err})")

    print(f"done — {len(names) - len(missing)} examples + core files refreshed")
    if missing:
        print("not available upstream:")
        for entry in missing:
            print(f"  {entry}")
    print("Now re-run: python tools/run_tests.py "
          "(and update tests/PROVENANCE.md with today's date)")
    sys.exit(0)


if __name__ == "__main__":
    main()
