# Onboarding — working on DA_schema

This guide is for anyone (including future-you) picking up this project:
how the pieces fit, the everyday workflows, and the conventions that keep
the schema maintainable.

## The mental model

One sentence: **`schema/` is the source of truth, everything else is
generated from it or tests it.**

A docassemble interview file is a stream of YAML documents separated by
`---`. Each document is a *block*. The schema (`schema/block.schema.yaml`)
describes what one block may contain. `tools/bundle.py` merges the root
schema with the shared definitions in `schema/defs/*.yaml` and writes
`dist/docassemble-block.schema.json` — the artifact that the validator,
VS Code, and the doc generator all consume.

```
schema/*.yaml ──bundle.py──▶ dist/*.json ──▶ validate.py   (CLI errors)
                                        ├──▶ VS Code       (live squiggles)
                                        └──▶ gen_docs.py   (reference.md)
```

The split into `defs/` files is purely organizational — every definition
lands in the same `$defs` namespace, and references are always written
`#/$defs/name` regardless of which file the definition lives in. That means
you can move definitions between files freely; nothing breaks.

## Everyday workflows

### Validate an interview

```bash
python tools/validate.py my-interview.yml
```

Errors are reported as `file:line: block N, at path: message`. Exit code 0
means clean.

### Add a key the schema doesn't know yet

Docassemble evolves; when you hit a false positive like
`unknown key 'foo bar'` on a key that is actually legal:

1. Find the right home. Top-level keys go in `schema/block.schema.yaml`
   under `properties`; keys inside a field item, attachment, metadata,
   or features block go in the matching `schema/defs/*.yaml` definition.
2. Add the key with a one-sentence `description` (it becomes hover text in
   VS Code and a row in the generated reference) and the most specific type
   you're confident about. When docassemble accepts several forms, list them:
   `type: [boolean, string]`. When unsure, start permissive — no `type` at
   all is valid and just documents the key.
3. If the key can define a block *on its own* (like `question` or
   `metadata` do), also add `- required: [your key]` to the `anyOf` list at
   the bottom of the root schema.
4. Rebuild and test:

   ```bash
   python tools/bundle.py && python tools/validate.py --self-test
   ```

5. Regenerate the reference: `python tools/gen_docs.py`.

Quoting gotcha: if a `description` contains a colon followed by a space
(common when quoting YAML like `` `variable: ClassName` ``), wrap the whole
description in double quotes, or YAML will refuse to parse it.

### Add a validation rule

Cross-key rules (e.g. "a `table` block needs `rows` and `columns`") live in
the `allOf` list at the bottom of the root schema as `if`/`then` pairs.
Before adding one, make sure the docassemble docs are unambiguous that the
combination is required — a false error is worse than a missed one.

### Add test coverage

Drop files into `examples/`:

* `examples/valid/*.yml` — realistic interviews that must validate cleanly.
* `examples/invalid/*.yml` — one deliberate mistake per block, with a
  comment saying what the mistake is. The self-test only asserts that
  *some* error is reported for the file, so keep mistakes isolated
  per-block and eyeball the messages when you run it.

`python tools/validate.py --self-test` runs both directions.

### Run the full internal test suite

```bash
python tools/run_tests.py
```

This validates the hand-written examples AND `tests/corpus/` — a vendored
snapshot of the docassemble project's own documentation example interviews
(see `tests/PROVENANCE.md`). Every corpus file must validate cleanly unless
it has an entry in `tests/known-exceptions.yaml` explaining why not
(upstream typo, deliberately unsupported key). When a corpus failure is a
real schema gap, fix the schema; when it's an upstream quirk, add a
baseline entry — `python tools/run_tests.py --suggest-baseline` prints
ready-to-paste stanzas. Refresh the snapshot with
`python tools/refresh_corpus.py` (needs normal network access).

## Value kinds — what a string *means*

JSON Schema's `type: string` says nothing about whether Mako runs in the
value, Python evaluates it, or it's inert text — and in docassemble that
difference is everything. So this schema bans bare `type: string`: every
string value must reference a named kind definition in
`schema/defs/common.yaml`, and each kind carries an `x-da-kind` annotation
naming how docassemble processes the content:

| x-da-kind | meaning | example carrier |
|---|---|---|
| `markdown-mako` | rendered Markdown, Mako executed | `subquestion`, `content` |
| `mako-text` | inline text, Mako executed | button labels, `hint` |
| `plain-text` | literal — nothing executed | `password`, date formats |
| `python-code` | Python statements | `code`, `validation code` |
| `python-expression` | one evaluated expression | `rows`, `if`, `show if` code |
| `variable-name` | an interview variable name | `yesno`, `field`, `event` |
| `identifier` | internal name | `id`, `section`, `supersedes` |
| `action-name` | action/event to invoke | `error action`, button `action` |
| `module-name` / `class-name` | Python module / class | `modules`, `generic object` |
| `file-path` | package file or URL | `include`, template files |
| `url` | URL, Mako executed | `redirect url`, `exit url` |
| `html` / `javascript` / `css-classes` | browser content | `css`, `js`, `css class` |
| `icon-name` / `bootstrap-color` / `mime-type` / `language-code` | small vocabularies | `decoration`, button colors |

`x-da-kind` is a custom annotation keyword: JSON Schema validators and
yaml-language-server ignore it (unknown keywords are legal annotations), but
`gen_docs.py` surfaces it as the "Content kind" column in the reference, and
future tooling — say, a Mako syntax checker or a Python expression linter —
can dispatch on it to know which strings to parse and how.

When adding a new key, never write `type: string`. Pick the kind definition
that matches how docassemble treats the value and `$ref` it; if no kind
fits, add a new one to `common.yaml` with an `x-da-kind` and a description.
The `booleanOrExpression` definition covers the very common "true/false or
a Python expression" pattern. Enums (`datatype`, `exit link`, …) are the
one exception — the enum itself is the semantics (kind `keyword`).

## Conventions

Keys are strict, values are lenient. `additionalProperties: false` at the
block level catches typos, which is the single most useful thing this
project does. But value types are deliberately permissive wherever
docassemble accepts multiple forms (many booleans also accept a Python
expression string — that's what the `booleanOrExpression` definition is
for). When the schema and a working interview disagree, the schema is
wrong: loosen it.

Every key gets a `description`. It is the hover documentation in VS Code
and the generated reference — an undocumented key is a bug even if it
validates correctly.

`dist/` is generated; never edit it by hand. If you use git, a CI step (or
pre-commit hook) can run `python tools/bundle.py --check` to catch a stale
bundle, then `python tools/validate.py --self-test`.

Definitions are named in camelCase (`fieldItem`, `attachmentSpec`) and get
a `title`; block-level YAML keys keep docassemble's own spelling, spaces
and all (`continue button field`).

## Known limitations (v0.1)

The schema validates structure, not semantics: it does not check that
Python expressions parse, that Mako/Jinja syntax is well-formed, that
referenced files exist, or that variable names are consistent across
blocks. Those would be natural next layers on top of `validate.py` (which
already walks every block with line numbers — see `validate_file()`).

The `fields` item definition allows unknown keys, because docassemble's
`Label: variable` shorthand makes arbitrary keys legal there. Typos inside
field items therefore slip through more easily than at the block level —
the recognized keys still get type-checked.

Multiple-choice items, `review` items, and `data` payloads are typed
loosely (`object`) because their shapes are open-ended.

## Useful references

* Initial blocks: https://docassemble.org/docs/initial.html
* Question blocks: https://docassemble.org/docs/questions.html
* Fields: https://docassemble.org/docs/fields.html
* Question modifiers: https://docassemble.org/docs/modifiers.html
* Documents/attachments: https://docassemble.org/docs/documents.html
* JSON Schema 2020-12: https://json-schema.org/draft/2020-12/release-notes
* yaml-language-server: https://github.com/redhat-developer/yaml-language-server
