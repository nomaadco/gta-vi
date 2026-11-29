"""Build the tracker page: puts the catalog and progress data inside one HTML file.

Run:  python build.py          (writes build/index.html)
The publish workflow then locks build/index.html with the site password.
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent


def load(name):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


def as_script(obj):
    # Safe to drop inside <script>: no "</" can close the tag early.
    return json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")


def build():
    html = (ROOT / "site" / "template.html").read_text(encoding="utf-8")
    for marker, data in (("/*@CATALOG@*/null", load("catalog.json")),
                         ("/*@PROGRESS@*/null", load("progress.json"))):
        if marker not in html:
            raise SystemExit(f"Template is missing {marker}")
        html = html.replace(marker, as_script(data))
    out = ROOT / "build" / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(html, encoding="utf-8")
    return out


if __name__ == "__main__":
    print(f"Wrote {build()}")
