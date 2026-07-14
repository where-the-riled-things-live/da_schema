# Test corpus provenance

`tests/corpus/` is a vendored snapshot of YAML from the
[docassemble repository](https://github.com/jhpyle/docassemble)
(jhpyle/docassemble, `master` branch), retrieved **2026-07-13**.

**Snapshot status:** partial — 96 of the 242 documentation examples plus
`default-interview.yml` (the build sandbox rate-limited bulk retrieval).
Run `python tools/refresh_corpus.py` on a normally-networked machine to
complete the set; the test suite automatically covers whatever is present.

## What's in it

* `corpus/examples/` — the interview files behind the examples shown in the
  docassemble documentation. The file list comes from the project's own
  docs index,
  `docassemble_base/docassemble/base/data/questions/example-list.yml`,
  and the files live in
  `docassemble_base/docassemble/base/data/questions/examples/`.
* `corpus/base/` — core interview files bundled with docassemble.base
  (e.g. `default-interview.yml`).

These files are © their upstream authors, MIT-licensed as part of the
docassemble project, and are vendored unmodified for testing only.

## How it was retrieved

This snapshot was fetched file-by-file over HTTPS from
`raw.githubusercontent.com` (the sandbox this project was built in did not
allow `git clone`). On a machine with normal network access, refresh the
snapshot with:

```bash
python tools/refresh_corpus.py
python tools/run_tests.py
```

Then update the date above. Files that fail to download are reported, not
silently skipped.

## Caveats

* A retrieval step passed file contents through an HTTP-fetch tool that can
  in rare cases mangle whitespace; every vendored file was YAML-parsed as a
  gate before inclusion, and validation failures during test triage were
  double-checked against upstream before being blamed on the schema.
* Upstream examples occasionally contain deliberate errors or deprecated
  usage. Those files are listed with reasons in
  `tests/known-exceptions.yaml` rather than silently dropped.
