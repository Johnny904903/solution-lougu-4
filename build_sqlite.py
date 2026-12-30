# -*- coding: utf-8 -*-
"""Build luogu_data/luogu.db (SQLite) from per-problem JSON files."""
import glob
import argparse
import json
import os
import sqlite3
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, "luogu_data")
DB = os.path.join(DATA, "luogu.db")

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass


def main():
    global DATA, DB
    ap = argparse.ArgumentParser()
    ap.add_argument("--difficulty", type=int, default=4)
    ap.add_argument("--data-dir", default="")
    args = ap.parse_args()
    if args.data_dir:
        DATA = os.path.abspath(args.data_dir)
    elif args.difficulty != 4:
        DATA = os.path.join(BASE, f"luogu_data_{args.difficulty}")
    DB = os.path.join(DATA, "luogu.db")
    if os.path.exists(DB):
        os.remove(DB)
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.executescript("""
    CREATE TABLE problems (
        pid TEXT PRIMARY KEY, type TEXT, name TEXT, difficulty INTEGER, difficulty_name TEXT,
        tags TEXT, tag_names TEXT, time_limit INTEGER, memory_limit INTEGER,
        solution_total INTEGER, solutions_fetched INTEGER, complete INTEGER,
        background TEXT, description TEXT, input_format TEXT, output_format TEXT, hint TEXT,
        samples_json TEXT, limits_json TEXT, url TEXT, fetched_at TEXT
    );
    CREATE TABLE solutions (
        lid TEXT PRIMARY KEY, pid TEXT, seq INTEGER, title TEXT, author_uid INTEGER,
        author_name TEXT, upvote INTEGER, reply_count INTEGER, favor_count INTEGER,
        publish_time INTEGER, content TEXT, content_full INTEGER, url TEXT
    );
    CREATE INDEX idx_sol_pid ON solutions(pid);
    CREATE INDEX idx_prob_type ON problems(type);
    """)
    files = sorted(glob.glob(os.path.join(DATA, "problems", "*.json")))
    np = ns = 0
    for f in files:
        try:
            d = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        c = d.get("content") or {}
        lim = d.get("limits") or {}
        cur.execute("INSERT OR REPLACE INTO problems VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)", (
            d.get("pid"), d.get("type"), d.get("name"), d.get("difficulty"), d.get("difficultyName"),
            json.dumps(d.get("tags"), ensure_ascii=False),
            json.dumps(d.get("tagNames"), ensure_ascii=False),
            (lim.get("time") or [None])[0], (lim.get("memory") or [None])[0],
            d.get("solution_total"), d.get("solutions_fetched"), int(bool(d.get("complete"))),
            c.get("background"), c.get("description"), c.get("formatI"), c.get("formatO"), c.get("hint"),
            json.dumps(d.get("samples"), ensure_ascii=False), json.dumps(d.get("limits"), ensure_ascii=False),
            d.get("url"), d.get("fetched_at"),
        ))
        np += 1
        for i, s in enumerate(d.get("solutions") or [], 1):
            au = s.get("author") or {}
            cur.execute("INSERT OR REPLACE INTO solutions VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)", (
                s.get("lid"), d.get("pid"), i, s.get("title"), au.get("uid"), au.get("name"),
                s.get("upvote"), s.get("replyCount"), s.get("favorCount"), s.get("time"),
                s.get("content"), int(bool(s.get("contentFull"))), s.get("url"),
            ))
            ns += 1
    con.commit()
    cur.execute("VACUUM")
    con.close()
    print(f"built {DB}: problems={np}, solutions={ns}, size={os.path.getsize(DB)} bytes")


if __name__ == "__main__":
    main()
