#!/usr/bin/env python3
"""List every document by language and flag stale translations."""
import re
import sys
from pathlib import Path

NAME = re.compile(r"^(?P<base>.+)\.(?P<lang>[a-z]{2}(?:-[A-Z]{2})?)\.md$")
REQUIRED = ("title", "lang", "version", "updated", "status")
STATUSES = {"draft", "review", "published"}


def read_header(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        return {}
    header = {}
    for line in lines[1 : lines.index("---", 1)]:
        key, sep, value = line.partition(":")
        if sep:
            header[key.strip()] = value.strip().strip("\"'")
    return header


def check(path, lang):
    header = read_header(path)
    problems = [f"missing {key}" for key in REQUIRED if not header.get(key)]
    if header.get("lang") and header["lang"] != lang:
        problems.append(f"lang {header['lang']} does not match the file name")
    if header.get("status") and header["status"] not in STATUSES:
        problems.append(f"unknown status {header['status']}")
    if header.get("source"):
        source = path.parent / header["source"]
        if not source.is_file():
            problems.append(f"source {header['source']} not found")
        else:
            current = read_header(source).get("version")
            if header.get("source_version") != current:
                problems.append(
                    f"stale: translated from {header.get('source_version') or '?'}, "
                    f"source is {current}"
                )
    return header, problems


def main(root):
    failed = False
    for path in sorted(root.rglob("*.md")):
        match = NAME.match(path.name)
        if not match or ".git" in path.parts:
            continue
        header, problems = check(path, match["lang"])
        failed = failed or bool(problems)
        kind = "translation" if header.get("source") else "original"
        print(
            f"{path.relative_to(root)} | {match['lang']} | {kind} | "
            f"v{header.get('version', '?')} | {header.get('status', '?')} | "
            f"{'; '.join(problems) or 'ok'}"
        )
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()))
