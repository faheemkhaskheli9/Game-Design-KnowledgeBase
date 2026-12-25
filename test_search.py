"""Self-test for search.py: search quality, abstention, read and export.

Run:  python test_search.py [-v]   (stdlib only, also in CI)
search_eval.json holds questions in a user's words with the topics that answer them;
an empty list means out of scope, so search must return no strong match. Use the score
to catch regressions, not as a claim about quality: the questions were written with the
topics in view.
"""
import contextlib
import io
import json
import sys
from datetime import date, timedelta

from build_index import ROOT
from search import STRONG_COVERAGE, main, records, search

MIN_RECALL_AT_5, MIN_MRR = 0.9, 0.7


def run(*argv):
    """(exit code, stdout, stderr) of one command line."""
    out, err = io.TextIOWrapper(io.BytesIO(), encoding="utf-8"), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = main(list(argv))
    out.flush()
    return code, out.buffer.getvalue().decode("utf-8"), err.getvalue()


def test_search_quality(recs):
    cases = json.loads((ROOT / "search_eval.json").read_text(encoding="utf-8"))
    topics = {r["topic"] for r in recs}
    reciprocal, abstained, out_of_scope = [], 0, 0
    for case in cases:
        assert set(case["expect"]) <= topics, f"unknown topic in {case}"
        hits = search(case["q"], recs)
        got = [r["topic"] for _, _, r in hits]
        if case["expect"]:
            rank = next((i for i, t in enumerate(got, 1) if t in case["expect"]), 0)
            reciprocal.append(1 / rank if rank else 0)
            good = rank == 1
        else:
            out_of_scope += 1
            good = all(coverage < STRONG_COVERAGE for _, coverage, _ in hits)
            abstained += good
        if "-v" in sys.argv and not good:
            print(f"{case['q']}\n    want {case['expect']}\n    got  {got}")
    recall, mrr = sum(r > 0 for r in reciprocal) / len(reciprocal), sum(reciprocal) / len(reciprocal)
    print(f"{len(cases)} questions: recall@5 {recall:.2f}, MRR {mrr:.2f}, "
          f"no strong match for {abstained}/{out_of_scope} out of scope")
    assert recall >= MIN_RECALL_AT_5 and mrr >= MIN_MRR and abstained == out_of_scope


def test_export(recs):
    assert records() == recs, "export is not deterministic"
    assert len({r["id"] for r in recs}) == len(recs), "record ids are not unique"
    assert all(r["text"] and r["sources"] for r in recs)
    assert all(r["stale"] for r in records(date.today() + timedelta(days=3650))), "old records must be stale"
    code, out, _ = run("--export")
    assert code == 0 and [json.loads(line)["id"] for line in out.splitlines()] == [r["id"] for r in recs]
    _, out, _ = run("--export", "--trusted")
    trusted = [json.loads(line) for line in out.splitlines()]
    assert all(r["status"] == "stable" and not r["stale"] for r in trusted)


def test_command_line():
    code, out, _ = run("core gameplay loop")
    assert code == 0 and "fundamentals/core-gameplay-loop.md#" in out and "WEAK" not in out.splitlines()[0]
    code, out, _ = run("core gameplay loop", "--json", "-n", "2")
    hits = json.loads(out)
    assert code == 0 and len(hits) == 2 and hits[0]["match"] == "strong"
    # one known word among several unknown ones: a hit, but marked
    code, out, _ = run("loot xylophonist zirconium")
    assert "strong" not in out and (code == 1 or out.startswith("WEAK "))
    code, out, err = run("xylophonist zirconium")
    assert (code, out) == (1, "") and "no topic" in err
    code, out, _ = run("xylophonist", "--json")
    assert code == 1 and json.loads(out) == []

    code, whole, _ = run("--read", "core-gameplay-loop")
    assert code == 0 and "\n## Summary\n" in whole and "\n## Gotchas\n" in whole
    code, one, _ = run("--read", "core-gameplay-loop", "how", "it", "works", "/", "example")
    assert code == 0 and one.count("\n## ") == 1 and len(one) < len(whole)
    assert run("--read", "fundamentals/core-gameplay-loop.md#gotchas")[1].count("\n## ") == 1
    assert run("--read", "no-such-topic")[0] == 1
    assert run("--read", "core-gameplay-loop", "no such section")[0] == 1


if __name__ == "__main__":
    all_records = records()
    test_search_quality(all_records)
    test_export(all_records)
    test_command_line()
    print(f"search self-test passed: {len(all_records)} records")
