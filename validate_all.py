import argparse
import glob
import json
import os
import sqlite3

ap = argparse.ArgumentParser()
ap.add_argument("--data-dir", default="luogu_data")
args = ap.parse_args()
data = args.data_dir
fs = glob.glob(os.path.join(data, "problems", "*.json"))
no_stmt = []
empty_sol = []
notfull = []
short = []
mism = []
no_name = []
total_sol = 0
sol_lids = set()
dups = 0
for f in fs:
    d = json.load(open(f, encoding="utf-8"))
    total_sol += d["solutions_fetched"]
    if not d["complete"] or d["solutions_fetched"] != d["solution_total"]:
        mism.append((d["pid"], d["solutions_fetched"], d["solution_total"]))
    c = d.get("content") or {}
    if not (c.get("description") or c.get("background") or c.get("formatI")):
        no_stmt.append(d["pid"])
    if not d.get("name"):
        no_name.append(d["pid"])
    for s in d["solutions"]:
        if s["lid"] in sol_lids:
            dups += 1
        sol_lids.add(s["lid"])
        txt = s.get("content") or ""
        if not txt.strip():
            empty_sol.append((d["pid"], s["lid"]))
        elif len(txt) < 20:
            short.append((d["pid"], s["lid"], len(txt)))
        if not s.get("contentFull"):
            notfull.append((d["pid"], s["lid"]))
print("data_dir", data, "files", len(fs), "total_solutions", total_sol, "unique lids", len(sol_lids), "dups", dups)
print("mismatch", len(mism), mism[:5])
print("no statement", len(no_stmt), no_stmt[:10])
print("no name", len(no_name), no_name[:5])
print("empty sols", len(empty_sol), empty_sol[:5])
print("short", len(short), short[:5])
print("not full", len(notfull), notfull[:5])
db = os.path.join(data, "luogu.db")
if os.path.exists(db):
    con = sqlite3.connect(db)
    print("db", con.execute("select count(*) from problems").fetchone(), con.execute("select count(*) from solutions").fetchone())
    con.close()
