#!/usr/bin/env python3
"""Static preflight. Does not certify browser behavior."""
import argparse
from html.parser import HTMLParser
from pathlib import Path
import sys
import re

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
        resources = ("src", "poster", "srcset")
        if tag == "object":
            resources += ("data",)
        for key in resources:
            value = a.get(key) or ""
            if value and not value.startswith(("data:", "#")):
                self.errors.append("External asset: " + value)
        if tag == "link" and "stylesheet" in (a.get("rel") or "").lower():
            self.errors.append("External stylesheet")
        if tag in ("iframe", "embed", "base") or "autoplay" in a:
            self.errors.append(f"Unexpected embedded or automatic content: {tag}")
        if tag in ("image", "use", "link"):
            for key in ("href", "xlink:href"):
                if a.get(key) and not a[key].startswith(("#", "data:")):
                    self.errors.append(f"External resource in {tag}")
    handle_startendtag = handle_starttag

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html", nargs="+", type=Path)
    args = parser.parse_args()
    failed = False
    for path in args.html:
        audit = Audit()
        source = path.read_text(encoding="utf-8")
        audit.feed(source)
        audit.close()
        for key in ("editorial", "info", "deck", "close"):
            if key not in audit.ids:
                audit.errors.append("Missing #" + key)
        if re.search(r"""@@\w+@@|@import\s|url\(\s*["']?(?![#\s"']|data:)""", source, re.I):
            audit.errors.append("Unresolved template or external style dependency")
        for error in audit.errors:
            print(f"{path}: FAIL: {error}")
        failed |= bool(audit.errors)
        if not audit.errors:
            print(f"{path}: static preflight passed")
    print("Static checks only. Run browser checks and record independent review separately.")
    return 1 if failed else 0

if __name__ == "__main__":
    sys.exit(main())
