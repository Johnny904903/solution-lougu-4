# -*- coding: utf-8 -*-
"""Post-process scraped Luogu data: enrich tags, rebuild markdown, build summary/CSV/JSONL."""
import argparse
import csv
import glob
import json
import os
import sys
from collections import Counter

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)
import luogu_scrape as ls  # noqa: E402

DATA = ls.DATA_DIR
PROB = ls.LIST_DIR
MD = ls.MD_DIR


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jsonl", action="store_true", help="also build all_problems.jsonl")
    ap.add_argument("--no-markdown", action="store_true")
    ap.add_argument("--no-rewrite", action="store_true")
    ap.add_argument("--difficulty", type=int, default=4)
    ap.add_argument("--data-dir", default="")
    args = ap.parse_args()

    global DATA, PROB, MD
    ls.DIFFICULTY = args.difficulty
    if args.data_dir:
        DATA = os.path.abspath(args.data_dir)
    elif args.difficulty == 4:
        DATA = os.path.join(BASE_DIR, "luogu_data")
    else:
        DATA = os.path.join(BASE_DIR, f"luogu_data_{args.difficulty}")
    ls.DATA_DIR = DATA
    ls.LIST_DIR = os.path.join(DATA, "problems")
    ls.MD_DIR = os.path.join(DATA, "markdown")
    PROB, MD = ls.LIST_DIR, ls.MD_DIR

    tags = {}
    tp = os.path.join(DATA, "tags.json")
    if os.path.exists(tp):
        tags = {t["id"]: t["name"] for t in load_json(tp).get("tags", [])}
    ls.TAG_NAMES = tags

    files = sorted(glob.glob(os.path.join(PROB, "*.json")))
    recs = []
    for f in files:
        try:
            recs.append(load_json(f))
        except Exception as e:
            print("bad json", f, e)

    total_sols = 0
    zero = []
    incomplete = []
    types = Counter()
    for rec in recs:
        if not rec.get("tagNames") or not all(rec.get("tagNames")):
            rec["tagNames"] = [tags.get(x) for x in rec.get("tags", [])]
        rec["difficultyName"] = ls.DIFF_NAMES.get(rec.get("difficulty"))
        if not args.no_rewrite:
            with open(os.path.join(PROB, f"{rec['pid']}.json"), "w", encoding="utf-8") as f:
                json.dump(rec, f, ensure_ascii=False, indent=1)
        if not args.no_markdown:
            p2 = dict(rec)
            p2["contenu"] = rec.get("content") or {}
            p2["provider"] = {"name": rec.get("provider") or ""}
            md = ls.render_problem_md(p2, rec.get("solutions", []), rec.get("solution_total", 0))
            with open(os.path.join(MD, f"{rec['pid']}.md"), "w", encoding="utf-8") as f:
                f.write(md)
        n = rec.get("solutions_fetched", len(rec.get("solutions", [])))
        total_sols += n
        types[rec.get("type", "?")] += 1
        if rec.get("solution_total", 0) == 0:
            zero.append(rec["pid"])
        if n < rec.get("solution_total", 0) or not rec.get("complete"):
            incomplete.append(rec["pid"])

    index = []
    ip = os.path.join(DATA, "index.json")
    if os.path.exists(ip):
        index = load_json(ip)
    have = {r["pid"] for r in recs}
    missing = [p["pid"] for p in index if p["pid"] not in have]

    summary = {
        "scrapedAt": ls.now_iso(),
        "target": {"site": "luogu.com.cn", "difficulty": ls.DIFFICULTY,
                   "difficultyName": ls.DIFF_NAMES.get(ls.DIFFICULTY), "type": "all"},
        "indexTotal": len(index),
        "scrapedProblems": len(recs),
        "missingProblems": len(missing),
        "missingPids": missing,
        "incompleteProblems": incomplete,
        "totalSolutions": total_sols,
        "zeroSolutionProblems": len(zero),
        "byType": dict(sorted(types.items(), key=lambda kv: (-kv[1], kv[0]))),
    }
    with open(os.path.join(DATA, "summary.json"), "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=1)

    # CSV index
    csv_path = os.path.join(DATA, "problem_index.csv")
    with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["pid", "type", "name", "difficulty", "tags", "solution_total", "solutions_fetched",
                    "complete", "totalSubmit", "totalAccepted", "url", "local_json", "local_markdown"])
        for rec in sorted(recs, key=lambda r: (r.get("type") or "", r["pid"])):
            w.writerow([
                rec["pid"], rec.get("type", ""), rec.get("name", ""), rec.get("difficulty", ""),
                "|".join(rec.get("tagNames") or [str(x) for x in rec.get("tags", [])]),
                rec.get("solution_total", 0), rec.get("solutions_fetched", len(rec.get("solutions", []))),
                rec.get("complete", False), rec.get("totalSubmit", ""), rec.get("totalAccepted", ""),
                rec.get("url", ""), f"problems/{rec['pid']}.json", f"markdown/{rec['pid']}.md",
            ])

    if args.jsonl:
        with open(os.path.join(DATA, "all_problems.jsonl"), "w", encoding="utf-8") as f:
            for rec in recs:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")

    print(json.dumps({k: v for k, v in summary.items() if k not in ("missingPids",)}, ensure_ascii=False, indent=2))
    print("index.csv:", csv_path)


if __name__ == "__main__":
    main()
