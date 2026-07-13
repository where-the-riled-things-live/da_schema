#!/usr/bin/env python3
"""Generate docs/reference.md from the bundled schema.

Every top-level key and every shared definition is documented from its
`description` in the schema, so the schema stays the single source of
truth — edit descriptions there, then re-run this script.

Usage:
    python tools/gen_docs.py
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist" / "docassemble-block.schema.json"
OUT = ROOT / "docs" / "reference.md"


def type_of(spec: dict) -> str:
    if "$ref" in spec:
        name = spec["$ref"].split("/")[-1]
        return f"[{name}](#{name.lower()})"
    if "enum" in spec:
        return "enum"
    t = spec.get("type")
    if isinstance(t, list):
        return " or ".join(t)
    if t:
        return t
    if "oneOf" in spec or "anyOf" in spec:
        return " or ".join(type_of(s) for s in spec.get("oneOf", spec.get("anyOf", [])))
    return "any"


def clean(text: str) -> str:
    return " ".join((text or "").split())


def kind_of(spec: dict, defs: dict) -> str:
    """Resolve the x-da-kind content annotation(s) for a property spec."""
    if "x-da-kind" in spec:
        return spec["x-da-kind"]
    if "$ref" in spec:
        target = defs.get(spec["$ref"].split("/")[-1], {})
        return target.get("x-da-kind", "")
    kinds = []
    for sub in spec.get("oneOf", spec.get("anyOf", [])):
        k = kind_of(sub, defs)
        if k and k not in kinds:
            kinds.append(k)
    return " / ".join(kinds)


def table(rows, header=("Key", "Type", "Description")) -> list:
    lines = ["| " + " | ".join(header) + " |",
             "|" + "|".join("---" for _ in header) + "|"]
    for row in rows:
        lines.append("| " + " | ".join(cell.replace("|", "\\|") for cell in row) + " |")
    return lines


def main() -> None:
    schema = json.loads(DIST.read_text(encoding="utf-8"))
    lines = [
        "# docassemble block schema — reference",
        "",
        "*Generated from `dist/docassemble-block.schema.json` by "
        "`tools/gen_docs.py` — do not edit by hand.*",
        "",
        "Each YAML document (block) in an interview file is validated against "
        "this schema. The tables below list every recognized top-level key, "
        "then the shared definitions they refer to.",
        "",
        "## Content kinds",
        "",
        "A JSON Schema `string` says nothing about what the text *means*, so "
        "every string value in this schema carries a content kind (the "
        "`x-da-kind` annotation on its definition) saying how docassemble "
        "processes it:",
        "",
        "| Kind | Meaning |",
        "|---|---|",
        "| `markdown-mako` | Rendered as Markdown; Mako is executed (`${ … }`, `% if …`) |",
        "| `mako-text` | Inline text; Mako is executed, no block-level Markdown |",
        "| `plain-text` | Literal text — nothing is executed or rendered |",
        "| `python-code` | Python statements, executed by the interview |",
        "| `python-expression` | A single Python expression, evaluated |",
        "| `variable-name` | The name of an interview variable |",
        "| `identifier` | An internal name (block id, analytics id, section keyword, …) |",
        "| `action-name` | The name of an action/event to invoke |",
        "| `module-name` | A Python module (dotted) name |",
        "| `class-name` | A Python class name |",
        "| `file-path` | A file in the package, `package:path`, or URL |",
        "| `url` | A URL; Mako is executed |",
        "| `html` | Raw HTML inserted into the page |",
        "| `javascript` | JavaScript source executed in the browser |",
        "| `css-classes` | Space-separated CSS class name(s) |",
        "| `icon-name` | A decoration / Font Awesome icon name |",
        "| `bootstrap-color` | A Bootstrap color keyword |",
        "| `mime-type` | A MIME content type |",
        "| `language-code` | An ISO-639 language code |",
        "| `keyword` | One of a fixed set of enum values |",
        "",
        "## Top-level keys",
        "",
    ]
    defs = schema["$defs"]
    rows = []
    for key, spec in schema["properties"].items():
        rows.append((f"`{key}`", type_of(spec), kind_of(spec, defs) or "—",
                     clean(spec.get("description", ""))))
    lines += table(rows, header=("Key", "Type", "Content kind", "Description"))

    lines += ["", "## Shared definitions", ""]
    for name, spec in schema["$defs"].items():
        lines += [f"### {name}", ""]
        if spec.get("x-da-kind"):
            lines += [f"Content kind: `{spec['x-da-kind']}`", ""]
        desc = clean(spec.get("description", "")) or clean(spec.get("title", ""))
        if desc:
            lines += [desc, ""]
        props = spec.get("properties")
        if props:
            rows = [(f"`{key}`", type_of(sub), clean(sub.get("description", "")))
                    for key, sub in props.items()]
            lines += table(rows) + [""]
        elif "enum" in spec:
            lines += ["Allowed values: " + ", ".join(f"`{v}`" for v in spec["enum"]), ""]
        else:
            lines += [f"Type: {type_of(spec)}", ""]

    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)} ({len(schema['properties'])} keys, "
          f"{len(schema['$defs'])} definitions)")


if __name__ == "__main__":
    main()
