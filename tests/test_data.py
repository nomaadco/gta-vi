import json
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import build  # noqa: E402

CAT = json.loads((ROOT / "data" / "catalog.json").read_text(encoding="utf-8"))
PROG = json.loads((ROOT / "data" / "progress.json").read_text(encoding="utf-8"))


def checkable_ids():
    ids = []
    for ch in CAT["story"]:
        ids += [m["id"] for m in ch["missions"] + ch.get("side", [])]
    for g in CAT["missables"]:
        ids += [i["id"] for i in g["items"]]
    ids += [p["id"] for p in CAT["pins"]]
    ids += [g["id"] for g in CAT.get("goBack", [])]
    ids += [x["id"] for x in CAT["tattoos"] + CAT["clothing"] + CAT["hundred"] + CAT.get("parlors", []) + CAT.get("stores", []) + [e for m in CAT.get("money", []) for e in m["earn"]]]
    return ids


class CatalogTests(unittest.TestCase):
    def test_ids_are_unique(self):
        ids = checkable_ids() + [c["id"] for c in CAT["collectibles"]]
        dupes = {i for i in ids if ids.count(i) > 1}
        self.assertFalse(dupes, f"Duplicate ids: {dupes}")

    def test_pins_use_known_types(self):
        for p in CAT["pins"]:
            self.assertIn(p["type"], CAT["pinTypes"], p["id"])

    def test_alerts_point_at_real_items(self):
        ids = set(checkable_ids())
        for a in CAT["alerts"]:
            self.assertIn(a["until"], ids, a["id"])
            if "after" in a:
                self.assertIn(a["after"], ids, a["id"])


class ProgressTests(unittest.TestCase):
    def test_not_yet_points_at_missions(self):
        ids = set(checkable_ids())
        for n in CAT.get("notYet", []):
            self.assertIn(n["after"], ids, n["name"])

    def test_sources_are_links(self):
        self.assertTrue(CAT.get("sources"))
        for s in CAT["sources"]:
            self.assertTrue(s["url"].startswith("https://"), s["name"])
            self.assertTrue(s["name"] and s["group"] and s["for"])

    def test_done_ids_exist(self):
        mine = {p["id"] for p in PROG.get("pins", [])}
        unknown = set(PROG["done"]) - set(checkable_ids()) - mine
        self.assertFalse(unknown, f"Progress has ids not in the catalog: {unknown}")

    def test_counts_in_range(self):
        totals = {c["id"]: c["total"] for c in CAT["collectibles"]}
        for k, v in PROG["counts"].items():
            self.assertIn(k, totals)
            self.assertTrue(0 <= v <= totals[k], k)


class BuildTests(unittest.TestCase):
    def test_build_inlines_data(self):
        html = build.build().read_text(encoding="utf-8")
        self.assertNotIn("/*@CATALOG@*/", html)
        self.assertIn("Kenton", html)


if __name__ == "__main__":
    unittest.main()
