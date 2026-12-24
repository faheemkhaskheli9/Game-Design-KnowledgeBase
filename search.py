"""Rank topics for a question:  python search.py "players quit after ten minutes" [-n 5] [--json]

Stdlib only; reads index.json (run build_index.py if it is missing). Prints the best
matches with their path, so an agent can open the right file without reading the index.
"""
import argparse
import json
import math
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).parent
WEIGHTS = {"title": 5, "tags": 4, "use_cases": 3, "summary": 1, "body": 0.5}
STOP = set("a an and are as at be but by can do does for from game games get have how i in is it its me my "
           "of on or our players player should so that the their them they this to too we what when which "
           "with you your make not no".split())


def words(text):
    """Lowercase words without stop words, with common endings cut so 'rewards' matches 'reward'."""
    out = []
    for w in re.findall(r"[a-z0-9]+", text.lower()):
        if w not in STOP:
            out.append(re.sub(r"(ing|ies|ed|es|s|y)$", "", w) if len(w) > 4 else w)
    return out


def search(query, limit=5):
    topics = json.loads((ROOT / "index.json").read_text(encoding="utf-8"))["topics"]
    fields = []
    for t in topics:
        text = {k: " ".join(t[k]) if isinstance(t[k], list) else t[k] for k in WEIGHTS if k != "body"}
        text["body"] = (ROOT / t["path"]).read_text(encoding="utf-8")
        fields.append({k: Counter(words(v)) for k, v in text.items()})
    found = []
    terms = set(words(query))
    seen_in = {w: sum(w in f["body"] for f in fields) for w in terms}
    for t, f in zip(topics, fields):
        score = sum(weight * math.log(1 + len(topics) / seen_in[w]) * min(f[k][w], 3)
                    for w in terms if seen_in[w] for k, weight in WEIGHTS.items())
        if score:
            found.append((round(score, 1), t))
    found.sort(key=lambda r: -r[0])
    return found[:limit]


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Find the topics that answer a question.")
    ap.add_argument("query", nargs="+")
    ap.add_argument("-n", type=int, default=5, help="number of results")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    args = ap.parse_args()
    results = search(" ".join(args.query), args.n)
    if args.json:
        print(json.dumps([{"score": s, **t} for s, t in results], indent=1, ensure_ascii=False))
    elif not results:
        print("no match; try scenarios/scenario-chooser.md")
    else:
        for s, t in results:
            print(f"{s:6.1f}  {t['path']}\n        {t['title']}: {t['summary'][:150]}")
