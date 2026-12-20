"""Assemble trusted local model sources into one offline HTML document."""
import argparse
from hashlib import sha256
from html import escape
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
PINS = {
    "morphogenesis": "590ef86cedd8b969ea9f0a45b743bda65413edd8cc24ff9ab37679999cc279cd",
    "diesel": "7929f8df6a279de89d7dfd153a850df537c304a5e081e112ad4e3e2965b76038",
}


def pinned(name, path):
    data = path.read_bytes()
    if sha256(data).hexdigest() != PINS[name]:
        raise ValueError(f"Unexpected {name} reference at {path}")
    return data.decode()


def reference():
    source = pinned("morphogenesis", HERE.parent / "morphogenesis.html")
    model = "const ctx=" + source.split(",ctx=", 1)[1].split("const slides=")[0]
    model = model.replace(",live=document.querySelector('#live')", "")
    model += "build();requestAnimationFrame(loop);" + source.split(
        "build();requestAnimationFrame(loop);")[1].split("})();</script>")[0]
    return dict(family="etude", title="Morphogenesis", model=model,
                instructions=source.split('aria-label="')[1].split('"')[0],
                slides=source.split("const slides=")[1].split(";\nconst deck=")[0])


def literal(value):
    return json.dumps(value, ensure_ascii=False).replace("<", r"\u003c")


def project(folder):
    data = json.loads((folder / "model.json").read_text())
    for name in ("slides", "units", "operation"):
        if name in data:
            data[name] = literal(data[name])
    for name in ("model.js", "extensions.js", "exhibit.html", "style.css"):
        path = folder / name
        if path.exists():
            data[{"style": "css"}.get(path.stem, path.stem)] = path.read_text()
    return data


def render(data):
    family = data["family"]
    if family not in ("etude", "study-aid"):
        raise ValueError(family)
    values = dict(css="", extensions="") | data
    values["heading"] = data["title"].upper()
    for key in ("title", "heading", "instructions", "atlasTitle", "forward", "back"):
        if key in values:
            values[key] = escape(values[key])
    values["core"] = (HERE / "interaction-core.js").read_text()
    values["tokens"] = (HERE / "design-tokens.css").read_text()
    template = (HERE / f"{family}-template.html").read_text()
    return re.sub(r"@@(\w+)@@", lambda m: values[m[1]], template)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", help="morphogenesis or a project folder")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    data = reference() if args.source == "morphogenesis" else project(Path(args.source))
    html = render(data)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("x", encoding="utf-8", newline="\n") as file:
        file.write(html)
