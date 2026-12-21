#!/usr/bin/env python3
"""Make a customer-safe copy of a deck, or check one, and fail if internal detail remains.

What it changes in the copy:
  - Presenter notes: removes everything from "[Demo Ref:" to the end of each note.
  - Links: drops the project= query parameter from cloud console URLs.

What it then checks (exit code 1 if any hit remains, with line context):
  - leftover "[Demo Ref:" markers, cloud storage URIs (gs://, s3://, az://),
    project= params, projects/<id> paths, private/internal hostnames, local
    filesystem paths, and common API/cloud key prefixes
  - every --deny term you pass: project IDs, account IDs, resource IDs, repo names

Embedded data: URIs are ignored by the checks, since base64 produces false hits.

Usage:
  sanitise_external.py deck.html deck_external.html --deny my-project-id --deny 123456789012
  sanitise_external.py deck_external.html --check-only --deny my-project-id
"""

import argparse
import json
import pathlib
import re
import sys

MARKER = "[Demo Ref:"
NOTES_RE = re.compile(r'(<script[^>]*id="speaker-notes"[^>]*>)(.*?)(</script>)', re.S)
CONSOLE_URL_RE = re.compile(r'https://console\.cloud\.google\.com/[^"\'\s<>]*')
DATA_URI_RE = re.compile(r'data:[a-zA-Z0-9.+/-]+;base64,[A-Za-z0-9+/=]+')

BUILT_IN_CHECKS = {
    "Demo Ref marker": re.compile(re.escape(MARKER), re.I),
    "Cloud storage URI": re.compile(r"(?:gs|s3|az)://[\w./-]+"),
    "project= query param": re.compile(r"[?&]project=[\w:.-]+"),
    "Cloud project path": re.compile(r"\bprojects/[\w:.-]+"),
    "Private/internal host": re.compile(r"[\w.-]*\.(?:internal|corp|local|lan)\b[^\s\"'<>]*", re.I),
    "Local filesystem path": re.compile(r"(?:/Users/|/home/|/tmp/|[A-Z]:\\Users\\)[\w./\\-]+"),
    "API/cloud key prefix": re.compile(r"\b(?:AIza[0-9A-Za-z_-]{35}|AKIA[0-9A-Z]{16})\b"),
}


def strip_demo_refs(text: str) -> tuple[str, int]:
    match = NOTES_RE.search(text)
    if not match:
        return text, 0
    try:
        notes = json.loads(match.group(2))
    except json.JSONDecodeError as err:
        sys.exit(f"speaker-notes is not valid JSON ({err}). Fix the deck before exporting.")
    if not isinstance(notes, list):
        sys.exit("speaker-notes must be a JSON array with one string per slide.")
    removed = 0
    cleaned = []
    for note in notes:
        if isinstance(note, str) and MARKER.lower() in note.lower():
            note = note[: note.lower().index(MARKER.lower())].rstrip()
            removed += 1
        cleaned.append(note)
    body = json.dumps(cleaned, ensure_ascii=False, indent=2).replace("</", "<\\/")
    return text[: match.start(2)] + body + text[match.end(2):], removed


def strip_console_project(text: str) -> tuple[str, int]:
    count = 0

    def clean(match: re.Match) -> str:
        nonlocal count
        url = match.group(0)
        new = re.sub(r"(?:(?<=\?)|&(?:amp;)?)project=[^&#]*", "", url)
        new = new.replace("?&amp;", "?").replace("?&", "?")
        new = re.sub(r"\?(?=#|$)", "", new)
        count += new != url
        return new

    return CONSOLE_URL_RE.sub(clean, text), count


def find_leaks(text: str, deny: list[str]) -> list[tuple[str, int, str]]:
    visible = DATA_URI_RE.sub("data:...", text)
    checks = dict(BUILT_IN_CHECKS)
    for term in deny:
        checks[f"denied term {term!r}"] = re.compile(re.escape(term), re.I)
    hits = []
    for line_no, line in enumerate(visible.splitlines(), 1):
        for label, pattern in checks.items():
            for match in pattern.finditer(line):
                start = max(0, match.start() - 40)
                hits.append((label, line_no, line[start: match.end() + 40].strip()))
    return hits


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("src", type=pathlib.Path)
    parser.add_argument("dst", type=pathlib.Path, nargs="?")
    parser.add_argument("--deny", action="append", default=[], metavar="TERM",
                        help="Internal string that must not appear (repeatable)")
    parser.add_argument("--check-only", action="store_true", help="Check src without writing a copy")
    args = parser.parse_args()
    if not args.check_only and not args.dst:
        parser.error("dst is required unless --check-only is set")
    if args.dst and args.dst.resolve() == args.src.resolve():
        parser.error("dst must differ from src, so the internal deck keeps its Demo Refs")

    text = args.src.read_text(encoding="utf-8")
    if not args.check_only:
        text, notes_cleaned = strip_demo_refs(text)
        text, links_cleaned = strip_console_project(text)
        print(f"Removed Demo Refs from {notes_cleaned} notes, project= from {links_cleaned} console links")

    if not args.deny:
        print("WARNING: no --deny terms given. Project IDs and resource IDs are only caught "
              "if you pass them, so this run checked the generic patterns only.")
    hits = find_leaks(text, args.deny)
    if hits:
        print(f"FAIL: {len(hits)} internal references remain. Nothing was written.")
        for label, line_no, context in hits[:60]:
            print(f"  line {line_no}: {label}: ...{context}...")
        if len(hits) > 60:
            print(f"  ... and {len(hits) - 60} more")
        sys.exit(1)
    if not args.check_only:
        args.dst.write_text(text, encoding="utf-8")
        print(f"Wrote {args.dst}")
    print("PASS: no internal references found")


if __name__ == "__main__":
    main()
