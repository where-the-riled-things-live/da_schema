#!/usr/bin/env python3
"""DA_schema internal test suite.

Validates three groups of files against the bundled schema:

  1. examples/valid/ and examples/forms/  — must validate cleanly
  2. examples/invalid/                    — must produce errors
  3. tests/corpus/                        — real YAML from the docassemble
     project's own documentation examples; must validate cleanly unless
     listed in tests/known-exceptions.yaml

Usage:
    python tools/run_tests.py                 # run everything
    python tools/run_tests.py --verbose       # show every file, not just failures
    python tools/run_tests.py --suggest-baseline
        # print ready-to-paste known-exceptions.yaml stanzas for any
        # corpus files that currently fail (for triage)

Exit status: 0 when the suite passes, 1 otherwise.
Requires only pyyaml and jsonschema (same as the validator).
"""

import argparse
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate import DEFAULT_SCHEMA, load_schema, validate_file  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
EXCEPTIONS_FILE = ROOT / "tests" / "known-exceptions.yaml"

GREEN, RED, YELLOW, DIM, BOLD, END = (
    ("\033[32m", "\033[31m", "\033[33m", "\033[2m", "\033[1m", "\033[0m")
    if sys.stdout.isatty() else ("",) * 6)


def ok(msg):
    return f"{GREEN}✓{END} {msg}"


def bad(msg):
    return f"{RED}✗{END} {msg}"


def skip(msg):
    return f"{YELLOW}–{END} {msg}"


def load_exceptions() -> dict:
    if not EXCEPTIONS_FILE.exists():
        return {}
    data = yaml.safe_load(EXCEPTIONS_FILE.read_text(encoding="utf-8")) or {}
    return data.get("corpus", {}) or {}


def run_group(title, files, validator, expect_valid, verbose, exceptions=None):
    """Validate one group of files. Returns (passed, failed, skipped, details)."""
    exceptions = exceptions or {}
    passed = failed = skipped = 0
    details = []
    print(f"\n{BOLD}{title}{END} ({len(files)} files)")
    for path in files:
        name = path.name
        exc = exceptions.get(name)
        if exc and exc.get("expect", "skip") == "skip":
            skipped += 1
            if verbose:
                print("  " + skip(f"{name} — skipped: {exc.get('reason', 'no reason given')}"))
            continue
        expect = expect_valid
        note = ""
        if exc and exc.get("expect") == "invalid":
            expect = False
            note = f" (expected invalid: {exc.get('reason', '')})"
        problems = validate_file(path, validator, expected=expect)
        good = (not problems) if expect else bool(problems)
        if good:
            passed += 1
            if verbose:
                print("  " + ok(f"{name}{note}"))
        else:
            failed += 1
            print("  " + bad(f"{name}{note}"))
            shown = problems if expect else ["validated cleanly but was expected to fail"]
            for p in shown[:4]:
                print(f"      {DIM}{str(p).replace(str(ROOT) + '/', '')}{END}")
            if expect and len(problems) > 4:
                print(f"      {DIM}… and {len(problems) - 4} more{END}")
            details.append((path, problems))
    return passed, failed, skipped, details


def suggest_baseline(details):
    print("\n# --- suggested stanzas for tests/known-exceptions.yaml ---")
    print("corpus:")
    for path, problems in details:
        first = str(problems[0]) if problems else ""
        # keep the message part only
        msg = first.split(": ", 3)[-1][:100]
        print(f"  {path.name}:")
        print("    expect: skip   # or 'invalid' if the file is genuinely wrong")
        print(f"    reason: \"TRIAGE: {msg}\"")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verbose", action="store_true", help="show passing files too")
    parser.add_argument("--suggest-baseline", action="store_true",
                        help="print known-exceptions stanzas for failing corpus files")
    parser.add_argument("--schema", type=Path, default=DEFAULT_SCHEMA)
    args = parser.parse_args()

    validator = load_schema(args.schema)

    groups = []
    valid_files = [p for d in ("valid", "forms")
                   for p in sorted((ROOT / "examples" / d).glob("*.yml"))]
    groups.append(("Hand-written examples (expect valid)", valid_files, True, {}))

    invalid_files = sorted((ROOT / "examples" / "invalid").glob("*.yml"))
    groups.append(("Deliberate mistakes (expect errors)", invalid_files, False, {}))

    corpus_files = sorted((ROOT / "tests" / "corpus").rglob("*.yml"))
    exceptions = load_exceptions()
    groups.append(("docassemble documentation corpus (expect valid)",
                   corpus_files, True, exceptions))

    total_pass = total_fail = total_skip = 0
    corpus_details = []
    for title, files, expect_valid, excs in groups:
        p, f, s, details = run_group(title, files, validator, expect_valid,
                                     args.verbose, excs)
        total_pass += p
        total_fail += f
        total_skip += s
        if "corpus" in title:
            corpus_details = details

    unused = [n for n in exceptions
              if n not in {p.name for p in corpus_files}]
    if unused:
        print(f"\n{YELLOW}note:{END} known-exceptions entries with no matching "
              f"corpus file: {', '.join(unused)}")

    total = total_pass + total_fail
    rate = (100.0 * total_pass / total) if total else 100.0
    print(f"\n{BOLD}{'─' * 60}{END}")
    color = GREEN if total_fail == 0 else RED
    print(f"{BOLD}Result:{END} {color}{total_pass}/{total} passed "
          f"({rate:.1f}%){END}"
          + (f", {total_skip} skipped via baseline" if total_skip else "")
          + (f", {RED}{total_fail} FAILED{END}" if total_fail else ""))

    if args.suggest_baseline and corpus_details:
        suggest_baseline(corpus_details)

    sys.exit(0 if total_fail == 0 else 1)


if __name__ == "__main__":
    main()
