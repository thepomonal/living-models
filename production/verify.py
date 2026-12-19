#!/usr/bin/env python3
"""Initial static preflight. Does not certify browser behavior."""
import argparse
from html.parser import HTMLParser
from pathlib import Path
import sys

class Audit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.errors = []
        self.ids = set()
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            if a["id"] in self.ids:
                self.errors.append("Duplicate ID: " + a["id"])
            self.ids.add(a["id"])
        if tag == "input" and a.get("type", "").lower() == "range":
            self.errors.append("Range input requires explicit approval")
        for key in ("src", "poster"):
            value = a.get(key) or ""
            if value and not value.startswith(("data:", "#")):
                self.errors.append("External asset: " + value)
        if tag == "link" and "stylesheet" in (a.get("rel") or "").lower():
            self.errors.append("External stylesheet")
    handle_startendtag = handle_starttag

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html", nargs="+", type=Path)
    args = parser.parse_args()
    failed = False
    for path in args.html:
        audit = Audit()
        audit.feed(path.read_text(encoding="utf-8"))
        for error in audit.errors:
            print(f"{path}: FAIL: {error}")
        failed |= bool(audit.errors)
        if not audit.errors:
            print(f"{path}: static preflight passed")
    print("Browser regression, offline execution, audio consent and independent review: NOT VERIFIED")
    return 1 if failed else 0

if __name__ == "__main__":
    sys.exit(main())
