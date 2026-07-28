#!/usr/bin/env python3
"""Validate docassemble interview YAML files against the bundled schema.

A docassemble interview file is a stream of YAML documents separated by
`---`; each document (block) is validated independently, and errors are
reported with file, block number, line number, and a YAML-path to the
offending key.

Usage:
    python tools/validate.py interview.yml [more.yml ...]
    python tools/validate.py --self-test          # run against examples/
    python tools/validate.py --schema custom.json interview.yml

Exit status: 0 if everything validates, 1 otherwise.
"""

import argparse
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator
from jsonschema.exceptions import best_match

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_SCHEMA = ROOT / "dist" / "docassemble-block.schema.json"


class InterviewLoader(yaml.SafeLoader):
    """SafeLoader that keeps dates/timestamps as plain strings.

    JSON Schema has no date type; yaml-language-server also validates
    dates as strings, so the CLI matches editor behavior for values like
    `revision_date: 2026-07-13`.
    """


InterviewLoader.add_constructor(
    "tag:yaml.org,2002:timestamp",
    lambda loader, node: node.value)


# --------------------------------------------------------------------------
# Line-number lookup: walk the YAML node tree along a jsonschema error path.
# --------------------------------------------------------------------------
def node_for_path(node, path):
    """Follow a jsonschema error path (keys / list indices) into a YAML node."""
    for step in path:
        if isinstance(node, yaml.MappingNode):
            for key_node, value_node in node.value:
                if key_node.value == step:
                    node = value_node
                    break
            else:
                return node
        elif isinstance(node, yaml.SequenceNode) and isinstance(step, int):
            if step < len(node.value):
                node = node.value[step]
            else:
                return node
        else:
            return node
    return node


def line_of(node, path):
    target = node_for_path(node, list(path))
    return target.start_mark.line + 1 if target is not None else None


def format_path(path):
    if not path:
        return "(block root)"
    parts = []
    for step in path:
        parts.append(f"[{step}]" if isinstance(step, int) else ("." if parts else "") + str(step))
    return "".join(parts)


# --------------------------------------------------------------------------
# Validation
# --------------------------------------------------------------------------
def load_schema(path: Path) -> Draft202012Validator:
    import json
    try:
        schema = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        sys.exit(f"error: schema not found at {path} — run: python tools/bundle.py")
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema)


def validate_file(path: Path, validator: Draft202012Validator, expected: str = 'valid') -> list:
    """Return a list of human-readable error strings for one interview file.
    We want to know which blocks were valid and which blocks were invalid.
    We want the location, path, etc. data of the block.
    We want a block's error messages (could be mutliple.)
    Expected values should be handled elsewhere."""
    problems = []
    text = path.read_text(encoding="utf-8")

    # Parse twice: compose_all for line numbers, safe_load_all for data.
    try:
        nodes = list(yaml.compose_all(text))
        blocks = list(yaml.load_all(text, Loader=InterviewLoader))
    except yaml.YAMLError as err:
        return [f"{path}: YAML parse error: {err}"]

    block_no = 0
    for node, block in zip(nodes, blocks):
        block_no += 1
        if block is None:  # empty blockument between separators
            continue
        start_line = node.start_mark.line + 1
        # TODO: An empty block, or one with just comments, should be valid
        if not isinstance(block, dict):
            problems.append(
                f"{path}:{start_line}: block {block_no} is not a mapping "
                f"(got {type(block).__name__}) — every docassemble block is a "
                f"set of `key: value` entries")
            continue
        errors = sorted(validator.iter_errors(block), key=lambda e: list(e.absolute_path))
        pruned_errors = prune_errors(errors)
        # TODO: Check for specific types of errors/failures
        if expected == 'valid' and len(pruned_errors) > 0:
            for err in pruned_errors:
                line = line_of(node, err.absolute_path) or start_line
                problems.append(
                    f"{path}:{line}: block {block_no}, at {format_path(err.absolute_path)}: "
                    f"{friendly_message(err)}")
        if expected == 'invalid' and len(pruned_errors) == 0:
            problems.append(
                f"{path}:{line}: block {block_no}: Should be an invalid block, but is instead valid"
            )
    return problems

class BlockError:
    def __init__( self, *args,
        path:str='unknown',
        line:int=1,
        block_no:int=0,
        absolute_path:str='unknown',
        block:any=None,
        node:any=None
    ):
        # TODO: Choose whether to store just `block`, `node`, and `block_no` or each attr separately
        self.path = path
        self.line = line
        self.block_no = block_no
        self.absolute_path = absolute_path


def validate_block(node: list, block: list, block_no: int):
    """Validate 1 block. Return block information and list of error data objects. Errors tell us valid or invalid."""
    problems = []
    if block is None:  # empty block between separators
        continue
    start_line = node.start_mark.line + 1
    # TODO: An block with just comments, should be valid
    if not isinstance(block, dict):
        err = ErrorLog()
        problems.append(
            f"{path}:{start_line}: block {block_no} is not a mapping "
            f"(got {type(block).__name__}) — every docassemble block is a "
            f"set of `key: value` entries")
        continue
    errors = sorted(validator.iter_errors(block), key=lambda e: list(e.absolute_path))
    pruned_errors = prune_errors(errors)
    # TODO: Check for specific types of errors/failures
    if expected == 'valid' and len(pruned_errors) > 0:
        for err in pruned_errors:
            line = line_of(node, err.absolute_path) or start_line
            problems.append(
                f"{path}:{line}: block {block_no}, at {format_path(err.absolute_path)}: "
                f"{friendly_message(err)}")
    if expected == 'invalid' and len(pruned_errors) == 0:
        problems.append(
            f"{path}:{line}: block {block_no}: Should be an invalid block, but is instead valid"
        )


def refine(err):
    """Reduce a oneOf/anyOf error tree to its most informative leaf error."""
    if err.validator in ("anyOf", "oneOf"):
        # The block-level "needs a defining key" rule: keep as-is so
        # friendly_message() can phrase it.
        if err.schema.get("title") == "docassemble interview block":
            return err
        # anyOf over pure `required` alternatives (e.g. attachment content
        # sources): phrase it as "one of these keys".
        branches = err.validator_value
        if branches and all(set(b) == {"required"} for b in branches):
            keys = [k for b in branches for k in b["required"]]
            err.message = ("must include one of the keys: "
                           + ", ".join(f"'{k}'" for k in keys))
            return err
    if err.context:
        # Ignore branches that failed only because the value has a different
        # basic type — the author almost certainly meant one of the others.
        groups = {}
        for sub in err.context:
            groups.setdefault(sub.schema_path[0], []).append(sub)
        candidates = [
            errs for errs in groups.values()
            if not all(e.validator == "type" and not list(e.path) for e in errs)
        ]
        pool = candidates[0] if len(candidates) == 1 else err.context
        match = best_match(pool)
        return refine(match) if match is not None else err
    return err


def prune_errors(errors):
    """Collapse jsonschema's noisy anyOf/oneOf trees into their best matches."""
    pruned = [refine(err) for err in errors]
    # Deduplicate identical messages at the same path.
    seen, result = set(), []
    for err in pruned:
        key = (tuple(err.absolute_path), err.message)
        if key not in seen:
            seen.add(key)
            result.append(err)
    return result


def friendly_message(err) -> str:
    if err.validator == "additionalProperties":
        # Extract the unknown key name(s) for a clearer message.
        import re
        unexpected = re.findall(r"'([^']+)'", err.message)
        allowed = err.schema.get("properties", {})
        hints = []
        for name in unexpected:
            close = closest(name, allowed)
            hints.append(f"'{name}'" + (f" (did you mean '{close}'?)" if close else ""))
        if hints:
            return "unknown key " + ", ".join(hints)
    if (err.validator == "anyOf"
            and err.schema.get("title") == "docassemble interview block"):
        return ("block has no block-defining key (question, code, metadata, "
                "fields, event, template, …) — is a key misspelled or missing?")
    return err.message


def closest(name: str, candidates) -> str:
    import difflib
    matches = difflib.get_close_matches(name, list(candidates), n=1, cutoff=0.6)
    return matches[0] if matches else ""


# --------------------------------------------------------------------------
# Self-test mode: valid examples must pass, invalid examples must fail.
# --------------------------------------------------------------------------
def self_test(validator) -> int:
    ok = True
    valid_dirs = [ROOT / "examples" / "valid", ROOT / "examples" / "forms", ROOT / "tests" / "corpus" / "examples"]
    invalid_dir = ROOT / "examples" / "invalid"

    valid_files = [p for d in valid_dirs for p in sorted(d.glob("*.yml")) if d.exists()]
    for path in valid_files:
        problems = validate_file(path, validator, expected = "valid")
        status = "PASS" if not problems else "FAIL"
        print(f"[{status}] {path.relative_to(ROOT)} (expected valid)")
        for p in problems:
            print(f"    {p}")
            ok = False

    for path in sorted(invalid_dir.glob("*.yml")):
        problems = validate_file(path, validator, expected = "invalid")
        status = "PASS" if not problems else "FAIL"
        print(f"[{status}] {path.relative_to(ROOT)} (expected invalid, "
              f"{len(problems)} valid block(s) reported)")
        for p in problems:
            print(f"    {p}")
            ok = False

    print("\nself-test:", "OK" if ok else "FAILED")
    return 0 if ok else 1


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="*", type=Path, help="interview YAML file(s)")
    parser.add_argument("--schema", type=Path, default=DEFAULT_SCHEMA,
                        help="path to the bundled JSON schema")
    parser.add_argument("--self-test", action="store_true",
                        help="validate the examples/ folder as a test suite")
    args = parser.parse_args()

    validator = load_schema(args.schema)

    if args.self_test:
        sys.exit(self_test(validator))

    if not args.files:
        parser.error("no files given (or use --self-test)")

    total = 0
    for path in args.files:
        problems = validate_file(path, validator)
        total += len(problems)
        if problems:
            print("\n".join(problems))
        else:
            print(f"{path}: OK")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
