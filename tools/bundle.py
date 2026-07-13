#!/usr/bin/env python3
"""Bundle the modular YAML schema sources into one JSON Schema file.

Reads schema/block.schema.yaml plus every schema/defs/*.yaml file, merges
the defs files' top-level entries into the root schema's `$defs`, and
writes dist/docassemble-block.schema.json.

The defs files use `#/$defs/<name>` references directly, so no reference
rewriting is needed — the file split is purely organizational.

Usage:
    python tools/bundle.py [--check]

    --check   Don't write; exit 1 if dist/ is out of date (useful in CI).
"""

import argparse
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_SRC = ROOT / "schema" / "block.schema.yaml"
DEFS_DIR = ROOT / "schema" / "defs"
DIST = ROOT / "dist" / "docassemble-block.schema.json"


def load_yaml(path: Path):
    with path.open(encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def bundle() -> dict:
    schema = load_yaml(SCHEMA_SRC)
    if not isinstance(schema, dict):
        sys.exit(f"error: {SCHEMA_SRC} did not parse to a mapping")

    defs = dict(schema.get("$defs", {}))
    for path in sorted(DEFS_DIR.glob("*.yaml")):
        entries = load_yaml(path)
        if not isinstance(entries, dict):
            sys.exit(f"error: {path} did not parse to a mapping of definitions")
        for name, definition in entries.items():
            if name in defs:
                sys.exit(f"error: duplicate $defs entry '{name}' (in {path.name})")
            defs[name] = definition
    schema["$defs"] = defs
    return schema


def dangling_refs(schema: dict) -> list:
    """Return $ref targets that don't resolve to a $defs entry."""
    known = set(schema.get("$defs", {}))
    missing = []

    def walk(node):
        if isinstance(node, dict):
            ref = node.get("$ref")
            if isinstance(ref, str) and ref.startswith("#/$defs/"):
                if ref.split("/")[-1] not in known:
                    missing.append(ref)
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for item in node:
                walk(item)

    walk(schema)
    return sorted(set(missing))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true",
                        help="verify dist/ is up to date instead of writing")
    args = parser.parse_args()

    schema = bundle()

    missing = dangling_refs(schema)
    if missing:
        sys.exit("error: unresolved $ref targets:\n  " + "\n  ".join(missing))

    rendered = json.dumps(schema, indent=2, ensure_ascii=False) + "\n"

    if args.check:
        if not DIST.exists() or DIST.read_text(encoding="utf-8") != rendered:
            sys.exit(f"{DIST.relative_to(ROOT)} is out of date — run: python tools/bundle.py")
        print("bundle up to date")
        return

    DIST.parent.mkdir(parents=True, exist_ok=True)
    DIST.write_text(rendered, encoding="utf-8")
    print(f"wrote {DIST.relative_to(ROOT)} "
          f"({len(schema['$defs'])} definitions, {len(schema['properties'])} top-level keys)")


if __name__ == "__main__":
    main()
