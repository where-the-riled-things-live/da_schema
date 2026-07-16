# DA_schema — a schema for docassemble interview YAML

A [JSON Schema](https://json-schema.org) (draft 2020-12) describing the
blocks of a [docassemble](https://docassemble.org) interview file, together
with a validator CLI, editor integration, examples, and generated reference
documentation.

The schema is **authored in YAML** — commented, modular, and human-readable —
and compiled into a single JSON file that standard tooling consumes.

## What you get

Catching mistakes before they reach a docassemble server is the core value.
The schema knows every documented top-level key, so a misspelled
`subquestion`, an illegal `datatype`, a `table` block missing its `columns`,
or an attachment with no content source all become immediate, precisely
located errors instead of runtime surprises:

```
interview.yml:5: block 1, at (block root): unknown key 'sub question' (did you mean 'subquestion'?)
interview.yml:17: block 3, at fields[0].datatype: 'integr' is not one of ['text', 'area', …]
interview.yml:29: block 6, at attachment: must include one of the keys: 'content', 'content file', …
```

In VS Code (with the Red Hat YAML extension) the same schema powers live
validation, hover documentation, and autocomplete while you type.

Beyond structural checking, every string value in the schema is annotated
with a **content kind** (`x-da-kind`) saying how docassemble processes it —
`markdown-mako` (Markdown rendered, Mako executed), `mako-text`,
`python-code`, `python-expression`, `variable-name`, `plain-text`, `html`,
`javascript`, and so on. Bare `type: string` is banned by convention, so
hover docs and the generated reference always tell you whether a value is
executed, rendered, or inert. The full taxonomy is in
`docs/onboarding.md` and at the top of `docs/reference.md`.

## Layout

```
DA_schema/
├── schema/
│   ├── block.schema.yaml     # root schema: every top-level key, documented
│   └── defs/                 # shared definitions, one file per concern
│       ├── common.yaml       #   Mako text, expressions, variable names, …
│       ├── fields.yaml       #   `fields` items, datatypes, input types
│       ├── question.yaml     #   choices/buttons, review screens
│       ├── attachment.yaml   #   document assembly
│       └── initial.yaml      #   metadata, features, sections, tables, …
├── dist/
│   └── docassemble-block.schema.json   # bundled output (generated)
├── tools/
│   ├── bundle.py             # compiles schema/ → dist/
│   ├── validate.py           # CLI validator + self-test runner
│   └── gen_docs.py           # generates docs/reference.md from the schema
├── examples/
│   ├── valid/                # interviews that must validate cleanly
│   ├── forms/                # realistic full-form examples (also must validate):
│   │                         #   Alaska protective order petition (trauma-informed
│   │                         #   ordering), Louisiana delegation of parental authority
│   └── invalid/              # deliberate mistakes that must be caught
├── tests/
│   ├── corpus/               # vendored YAML from the docassemble project's
│   │                         #   own documentation examples (see PROVENANCE.md)
│   ├── known-exceptions.yaml # corpus files exempted, each with a reason
│   └── PROVENANCE.md         # where the corpus came from, how to refresh it
├── docs/
│   ├── reference.md          # generated key-by-key reference
│   └── onboarding.md         # how to use, extend, and maintain all this
└── .vscode/settings.json     # live validation in VS Code
```

## Quick start

Requires Python 3.9+ with `pyyaml` and `jsonschema`:

```bash
pip3 install pyyaml jsonschema

# validate an interview file (multi-document YAML handled automatically)
python3 tools/validate.py path/to/interview.yml

# run the example suite (valid files must pass, invalid must fail)
python3 tools/validate.py --self-test

# run the full internal test suite, including the vendored corpus of
# docassemble's own documentation examples
python3 tools/run_tests.py            # add --verbose to list every file
python3 tools/refresh_corpus.py       # re-pull the corpus from GitHub

# rebuild dist/ after editing anything under schema/
python3 tools/bundle.py

# regenerate docs/reference.md from the schema
python3 tools/gen_docs.py
```

For editor support, open this folder in VS Code with the
[YAML extension](https://marketplace.visualstudio.com/items?itemName=redhat.vscode-yaml)
installed — `.vscode/settings.json` already maps the schema to `examples/**`
and `interviews/**`. To attach the schema to any other file, add this as its
first line:

```yaml
# yaml-language-server: $schema=path/to/dist/docassemble-block.schema.json
```

## How it validates

A docassemble interview file is a stream of YAML documents separated by
`---`; each document is one *block*. The schema describes a single block,
and both the CLI and yaml-language-server apply it to every document in the
stream. The root schema declares every recognized top-level key with a
description, sets `additionalProperties: false` so unknown keys are errors,
requires each block to contain at least one block-defining key, and adds
structural rules for blocks that need companions (`table` → `rows` +
`columns`, `def` → `mako`, `data` → `variable name`, templates and
attachments → a content source).

## Design decisions

*Why JSON Schema?* It is the one schema language that simultaneously feeds
a CLI validator, live editor tooling (autocomplete, hover docs,
squiggles), and documentation generation — with no custom code binding the
three together. Alternatives considered: Pydantic (excellent errors, but
Python-only and no editor story without exporting JSON Schema anyway) and
Zod (ties the project to a JS toolchain).

*Why author in YAML?* Comments and readable multi-line descriptions. JSON
allows neither, and this project's stated priorities are human readability
and maintainability. The bundler is ~100 lines and keeps `dist/` mechanical.

*Why one schema per block rather than per file?* It matches how docassemble
itself parses interviews (document by document), it is what
yaml-language-server natively supports for multi-document files, and it
keeps every rule local to a block.

*Strictness philosophy:* unknown *keys* are errors (they are almost always
typos), but *values* are typed permissively where docassemble accepts many
forms (e.g. Python expressions in place of booleans). When the schema and
reality disagree, loosen the schema — see `docs/onboarding.md`.

## Status

Version 0.1. Coverage is based on the docassemble documentation as of July
2026 (initial blocks, question blocks, fields, modifiers, documents). Keys
that exist in docassemble but not yet here will surface as
`unknown key` errors — adding one is a two-line change described in
`docs/onboarding.md`.
