# -*- coding: utf-8 -*-
"""
Luogu difficulty-4 (提高+/省选-) full problem + solution scraper.
Requires cookies.json exported from a logged-in browser session.
Usage:
  python luogu_scrape.py --workers 8
  python luogu_scrape.py --refresh-index --workers 8
  python luogu_scrape.py --retry-errors --workers 6
"""
import argparse
import gzip
import json
import os
import random
import re
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone, timedelta

import requests

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

BASE = "https://www.luogu.com.cn"
SUB_DIR = os.path.dirname(os.path.abspath(__file__))
DIFFICULTY = 4
DATA_DIR = os.path.join(SUB_DIR, "luogu_data")
LIST_DIR = os.path.join(DATA_DIR, "problems")
MD_DIR = os.path.join(DATA_DIR, "markdown")
os.makedirs(LIST_DIR, exist_ok=True)
os.makedirs(MD_DIR, exist_ok=True)

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36 Edg/143.0.0.0")
try:
    COOKIES = json.load(open(os.path.join(SUB_DIR, "cookies.json"), encoding="utf-8"))
except Exception:
    COOKIES = []
TZ = timezone(timedelta(hours=8))
CTX_RE = re.compile(r'<script id="lentille-context" type="application/json">(.*?)</script>', re.S)
_local = threading.local()
STATS_LOCK = threading.Lock()
RATE_LOCK = threading.Lock()
NEXT_SLOT = 0.0
PAUSE_UNTIL = 0.0
MIN_INTERVAL = 0.28
COOLDOWN = 180.0

DIFF_NAMES = {0: "暂无评定", 1: "入门", 2: "普及−", 3: "普及/提高−", 4: "普及+/提高",
              5: "提高+/省选−", 6: "省选/NOI−", 7: "NOI/NOI+/CTSC", 8: "暂无评定"}


def log(msg):
    line = f"[{datetime.now(TZ).strftime('%H:%M:%S')}] {msg}"
    print(line, flush=True)


def rate_gate():
    """Global request pacing plus a shared cooldown pause when WAF blocks us."""
    global NEXT_SLOT
    while True:
        with RATE_LOCK:
            now = time.time()
            start = max(now, NEXT_SLOT, PAUSE_UNTIL)
            if start <= now:
                NEXT_SLOT = now + MIN_INTERVAL
                return
            # Reserve this thread's slot exactly once.
            NEXT_SLOT = start + MIN_INTERVAL
            wait = start - now
        time.sleep(wait)
        with RATE_LOCK:
            if PAUSE_UNTIL <= time.time():
                return


def trigger_cooldown():
    global PAUSE_UNTIL, MIN_INTERVAL
    with RATE_LOCK:
        PAUSE_UNTIL = max(PAUSE_UNTIL, time.time() + COOLDOWN)
        MIN_INTERVAL = min(2.0, MIN_INTERVAL * 1.3)


TAG_NAMES = {}
_tags_path = os.path.join(DATA_DIR, "tags.json")
if os.path.exists(_tags_path):
    try:
        TAG_NAMES = {t["id"]: t["name"] for t in json.load(open(_tags_path, encoding="utf-8")).get("tags", [])}
    except Exception:
        TAG_NAMES = {}


def _load_open_problemset(difficulty=None):
    """Official open dataset: statements for P/B problems, updated daily by Luogu CDN."""
    path = os.path.join(DATA_DIR, "problemset-open.ndjson.gz")
    out = {}
    if not os.path.exists(path):
        return out
    try:
        with gzip.open(path, "rt", encoding="utf-8") as f:
            for line in f:
                try:
                    o = json.loads(line)
                except Exception:
                    continue
                if o.get("difficulty") == (DIFFICULTY if difficulty is None else difficulty):
                    out[o["pid"]] = o
    except Exception as e:
        log(f"open dataset load failed: {e}")
    return out


OPEN_PROBLEMS = _load_open_problemset()


def make_session():
    s = requests.Session()
    s.headers.update({
        "User-Agent": UA,
        "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
        "Referer": "https://www.luogu.com.cn/",
    })
    for c in COOKIES:
        s.cookies.set(c["name"], c["value"], domain=c["domain"], path=c.get("path", "/"))
    return s


def session():
    s = getattr(_local, "s", None)
    if s is None:
        s = make_session()
        _local.s = s
    return s


class FetchError(Exception):
    pass


def parse_context(html):
    m = CTX_RE.search(html)
    if not m:
        return None
    try:
        return json.loads(m.group(1))
    except Exception:
        return None


def fetch_ctx(url, tries=5, timeout=30, allow_status=(200,)):
    """Fetch a page and return its lentille-context dict (with data/status)."""
    last = None
    for attempt in range(tries):
        rate_gate()
        try:
            r = session().get(url, timeout=timeout)
            html = r.content.decode("utf-8", "replace")
            c = parse_context(html)
            if c is None and r.status_code == 403 and ("403 Forbidden" in html or "Ws-Action" in str(r.headers)):
                # WAF / CC protection: pause every worker, then retry
                trigger_cooldown()
                last = f"WAF 403, cooldown {COOLDOWN:.0f}s"
                log(last)
                continue
            if c is not None:
                status = c.get("status")
                if status in allow_status or status == 200:
                    return c
                # API-level error
                err = c.get("data", {})
                msg = f"api status {status}: {err.get('errorType')} {err.get('errorMessage')}"
                if status == 429 or status >= 500:
                    raise FetchError(msg + " (retryable)")
                if status == 401:
                    raise FetchError("UNAUTHORIZED: " + msg)
                last = msg
                # e.g. deleted article / no solution: return anyway for caller
                if status in (403, 404):
                    return c
                raise FetchError(msg)
            # HTML without context: challenge page or empty
            snippet = re.sub(r"\s+", " ", html[:160])
            last = f"no context (http {r.status_code}, len {len(html)}): {snippet}"
            if r.status_code in (401, 403):
                # let the caller decide; retry a few times with delay
                pass
        except FetchError as e:
            last = str(e)
            if "UNAUTHORIZED" in last:
                raise
        except Exception as e:
            last = f"{type(e).__name__}: {e}"
        time.sleep(min(20, (1.2 ** attempt) + random.random() * 0.8))
    raise FetchError(last or "unknown error")


def now_iso():
    return datetime.now(TZ).isoformat(timespec="seconds")


def fetch_list(force=False, workers=4):
    idx_path = os.path.join(DATA_DIR, "index.json")
    if os.path.exists(idx_path) and not force:
        data = json.load(open(idx_path, encoding="utf-8"))
        log(f"index exists: {len(data)} problems")
        return data
    first = fetch_ctx(f"{BASE}/problem/list?difficulty={DIFFICULTY}&type=all&page=1&_contentOnly=1")
    pr = first["data"]["problems"]
    count, per_page = pr["count"], pr["perPage"]
    pages = (count + per_page - 1) // per_page
    results = {p["pid"]: p for p in pr["result"]}
    log(f"list count={count}, pages={pages}")

    def one(page):
        c = fetch_ctx(f"{BASE}/problem/list?difficulty={DIFFICULTY}&type=all&page={page}&_contentOnly=1", tries=6)
        return c["data"]["problems"]["result"]

    done = 1
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = {ex.submit(one, page): page for page in range(2, pages + 1)}
        for f in as_completed(futs):
            page = futs[f]
            try:
                for p in f.result():
                    results[p["pid"]] = p
            except Exception as e:
                log(f"LIST PAGE {page} FAILED: {e}")
            done += 1
            if done % 20 == 0:
                log(f"list pages {done}/{pages}, problems={len(results)}")
    # If a few pages failed, retry missing count
    metas = list(results.values())
    metas.sort(key=lambda p: (p["type"], p["pid"]))
    missing = count - len(metas)
    if missing > 0:
        log(f"WARNING: list missing {missing} of {count}; retrying all pages once")
        with ThreadPoolExecutor(max_workers=workers) as ex:
            futs = {ex.submit(one, page): page for page in range(1, pages + 1)}
            for f in as_completed(futs):
                try:
                    for p in f.result():
                        results[p["pid"]] = p
                except Exception as e:
                    log(f"LIST RETRY FAILED: {e}")
        metas = sorted(results.values(), key=lambda p: (p["type"], p["pid"]))
    json.dump(metas, open(idx_path + ".tmp", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    os.replace(idx_path + ".tmp", idx_path)
    log(f"index saved: {len(metas)} problems")
    return metas


def md_escape_heading(s):
    return (s or "").replace("\n", " ").strip()


def fmt_time(ts):
    try:
        return datetime.fromtimestamp(int(ts), TZ).strftime("%Y-%m-%d %H:%M")
    except Exception:
        return ""


def solution_url(lid):
    return f"https://www.luogu.com.cn/article/{lid}"


def fetch_article_me(lid):
    """Fallback content source: luogu.me archive API (no login needed)."""
    try:
        r = requests.get(f"https://www.luogu.me/api/article/query/{lid}",
                         headers={"User-Agent": UA, "Referer": "https://www.luogu.me/"},
                         timeout=25)
        if r.status_code == 200:
            j = r.json()
            if j.get("code") == 200 and isinstance(j.get("data"), dict):
                return j["data"].get("content")
    except Exception:
        pass
    return None


def render_problem_md(p, sols, total):
    cont = p.get("contenu") or p.get("content") or {}
    lines = []
    diff = DIFF_NAMES.get(p.get("difficulty"), str(p.get("difficulty")))
    lines.append(f"# {p.get('pid')} {md_escape_heading(p.get('name'))}")
    lines.append("")
    lines.append(f"- 难度：{diff}（difficulty={p.get('difficulty')}）")
    if p.get("tags") or p.get("tagNames"):
        names = p.get("tagNames") or [TAG_NAMES.get(x) for x in p.get("tags", [])]
        if all(names):
            lines.append(f"- 标签：{', '.join(names)}")
        else:
            lines.append(f"- 标签 ID：{', '.join(str(x) for x in p.get('tags', []))}")
    if p.get("provider"):
        lines.append(f"- 提供者：{md_escape_heading(p['provider'].get('name', ''))}")
    lim = p.get("limits") or {}
    if lim.get("time"):
        lines.append(f"- 时间限制：{lim['time'][0]} ms")
    if lim.get("memory"):
        lines.append(f"- 内存限制：{lim['memory'][0]} KB")
    lines.append(f"- 题目链接：https://www.luogu.com.cn/problem/{p.get('pid')}")
    lines.append("")
    for key, title in (("background", "题目背景"), ("description", "题目描述"),
                       ("formatI", "输入格式"), ("formatO", "输出格式")):
        val = cont.get(key)
        if val:
            lines.append(f"## {title}")
            lines.append("")
            lines.append(str(val).strip())
            lines.append("")
    samples = p.get("samples") or []
    if samples:
        lines.append("## 样例")
        lines.append("")
        for i, pair in enumerate(samples, 1):
            if not isinstance(pair, (list, tuple)) or len(pair) < 2:
                continue
            lines.append(f"### 样例输入 #{i}")
            lines.append("")
            lines.append("```text")
            lines.append(str(pair[0]).rstrip("\n"))
            lines.append("```")
            lines.append("")
            lines.append(f"### 样例输出 #{i}")
            lines.append("")
            lines.append("```text")
            lines.append(str(pair[1]).rstrip("\n"))
            lines.append("```")
            lines.append("")
    if cont.get("hint"):
        lines.append("## 提示")
        lines.append("")
        lines.append(str(cont["hint"]).strip())
        lines.append("")
    lines.append(f"## 题解（共 {total} 篇，已抓取 {len(sols)} 篇）")
    lines.append("")
    for i, s in enumerate(sols, 1):
        lines.append(f"### 题解 {i}：{md_escape_heading(s.get('title'))}")
        lines.append("")
        au = s.get("author") or {}
        lines.append(f"- 作者：{au.get('name', '')}（UID {au.get('uid', '')}）")
        lines.append(f"- 发布时间：{fmt_time(s.get('time'))}")
        lines.append(f"- 点赞：{s.get('upvote', 0)}")
        lines.append(f"- 原文链接：{solution_url(s.get('lid'))}")
        lines.append("")
        lines.append(str(s.get("content") or "").strip())
        lines.append("")
        lines.append("---")
        lines.append("")
    return "\n".join(lines) + "\n"


def fetch_problem(meta):
    pid = meta["pid"]
    open_rec = OPEN_PROBLEMS.get(pid) if meta.get("type") in ("P", "B") else None
    if open_rec:
        p = {
            "pid": pid, "type": meta.get("type"), "name": open_rec.get("title"),
            "difficulty": open_rec.get("difficulty", 4), "tags": meta.get("tags", []),
            "tagNames": open_rec.get("tags", []), "totalSubmit": meta.get("totalSubmit"),
            "totalAccepted": meta.get("totalAccepted"),
            "provider": meta.get("provider"),
            "limits": open_rec.get("limits") or meta.get("limits"),
            "samples": open_rec.get("samples") or meta.get("samples"),
            "contenu": {
                "name": open_rec.get("title"),
                "background": open_rec.get("background"),
                "description": open_rec.get("description"),
                "formatI": open_rec.get("inputFormat"),
                "formatO": open_rec.get("outputFormat"),
                "hint": open_rec.get("hint"),
                "locale": open_rec.get("locale"),
            },
            "translations": open_rec.get("translations"),
        }
    else:
        c = fetch_ctx(f"{BASE}/problem/{pid}?_contentOnly=1", tries=10)
        if c.get("status") != 200:
            d = c.get("data", {})
            raise FetchError(f"problem {pid} api error {c.get('status')}: {d.get('errorMessage')}")
        p = c["data"]["problem"]
    # Chinese statement may be missing (empty string) while the English
    # `content` dict is populated; use it so the problem is not blank.
    cont0 = p.get("contenu") or {}
    alt0 = p.get("content") or {}
    if not (cont0.get("description") or cont0.get("formatI") or "").strip() and \
            (alt0.get("description") or alt0.get("formatI") or "").strip():
        p["contenu"] = alt0
    # Solution list, page 1
    sc = fetch_ctx(f"{BASE}/problem/solution/{pid}?_contentOnly=1&page=1", tries=10)
    if sc.get("status") != 200:
        d = sc.get("data") or {}
        ec = d.get("errorCode")
        if ec == 401:
            raise FetchError("UNAUTHORIZED solutions: " + str(d.get("errorMessage")))
        # Some problems have no solutions endpoint; treat as zero if not login
        if sc.get("status") in (403, 404):
            total, per, sols = 0, 10, []
            pages = 1
        else:
            raise FetchError(f"solutions {pid} api error {sc.get('status')}: {d.get('errorMessage')} {d.get('errorType')}")
    else:
        sd = sc["data"]["solutions"]
        total, per = sd.get("count", 0), sd.get("perPage", 10) or 10
        sols = sd.get("result", [])
        pages = (total + per - 1) // per if total else 1
        for page in range(2, pages + 1):
            pc = fetch_ctx(f"{BASE}/problem/solution/{pid}?_contentOnly=1&page={page}", tries=10)
            if pc.get("status") != 200:
                raise FetchError(f"solutions {pid} page {page} api error {pc.get('status')}")
            sols.extend(pc["data"]["solutions"].get("result", []))
    # Dedupe by lid, keep order
    seen = set()
    uniq = []
    for s in sols:
        lid = s.get("lid")
        if lid and lid not in seen:
            seen.add(lid)
            uniq.append(s)
    sols = uniq
    # Fallback for any truncated / non-full content: fetch article
    for s in sols:
        content = s.get("content") or ""
        if (not s.get("contentFull")) or (not content.strip()):
            try:
                ac = fetch_ctx(f"{BASE}/article/{s.get('lid')}?_contentOnly=1", tries=4)
                if ac.get("status") == 200:
                    art = ac["data"]["article"]
                    if art.get("content"):
                        s["content"] = art["content"]
                        s["contentFull"] = True
            except Exception:
                pass
        if (not s.get("contentFull")) or not (s.get("content") or "").strip():
            me_content = fetch_article_me(s.get("lid"))
            if me_content:
                s["content"] = me_content
                s["contentFull"] = True
    out_sols = []
    for s in sols:
        au = s.get("author") or {}
        out_sols.append({
            "lid": s.get("lid"),
            "title": s.get("title"),
            "category": s.get("category"),
            "time": s.get("time"),
            "upvote": s.get("upvote"),
            "replyCount": s.get("replyCount"),
            "favorCount": s.get("favorCount"),
            "author": {"uid": au.get("uid"), "name": au.get("name")},
            "content": s.get("content") or "",
            "contentFull": s.get("contentFull"),
            "url": solution_url(s.get("lid")),
        })
    record = {
        "pid": pid,
        "type": p.get("type"),
        "name": p.get("name"),
        "difficulty": p.get("difficulty"),
        "difficultyName": DIFF_NAMES.get(p.get("difficulty")),
        "tags": p.get("tags", []),
        "tagNames": p.get("tagNames") or [TAG_NAMES.get(x) for x in p.get("tags", [])],
        "totalSubmit": p.get("totalSubmit"),
        "totalAccepted": p.get("totalAccepted"),
        "provider": (p.get("provider") or {}).get("name"),
        "limits": p.get("limits"),
        "samples": p.get("samples"),
        "content": {k: (p.get("contenu") or p.get("content") or {}).get(k) for k in
                    ("name", "background", "description", "formatI", "formatO", "hint", "locale")},
        "translations": p.get("translations"),
        "solution_total": total,
        "solutions_fetched": len(out_sols),
        "complete": (len(out_sols) >= total and total > 0) or (total == 0 and pages == 1),
        "solutions": out_sols,
        "url": f"https://www.luogu.com.cn/problem/{pid}",
        "fetched_at": now_iso(),
        "source": "luogu.com.cn",
    }
    json_path = os.path.join(LIST_DIR, f"{pid}.json")
    tmp = json_path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(record, f, ensure_ascii=False, indent=1)
    os.replace(tmp, json_path)
    md_path = os.path.join(MD_DIR, f"{pid}.md")
    with open(md_path + ".tmp", "w", encoding="utf-8") as f:
        f.write(render_problem_md(p, out_sols, total))
    os.replace(md_path + ".tmp", md_path)
    return record


def already_done(pid):
    rp = os.path.join(LIST_DIR, f"{pid}.json")
    if not os.path.exists(rp):
        return False
    try:
        d = json.load(open(rp, encoding="utf-8"))
        return bool(d.get("complete")) and len(d.get("solutions", [])) >= d.get("solution_total", 0)
    except Exception:
        return False


def append_error(err):
    with STATS_LOCK:
        with open(os.path.join(DATA_DIR, "errors.jsonl"), "a", encoding="utf-8") as f:
            f.write(json.dumps(err, ensure_ascii=False) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--interval", type=float, default=0.25, help="minimum seconds between request starts (global)")
    ap.add_argument("--cooldown", type=float, default=180.0, help="seconds to pause all workers after a WAF 403")
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--refresh-index", action="store_true")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--retry-errors", action="store_true")
    ap.add_argument("--pids", default="")
    ap.add_argument("--types", default="", help="comma-separated problem types to include, e.g. P,B")
    ap.add_argument("--difficulty", type=int, default=4, help="Luogu difficulty id: 5=提高+/省选−, 6=省选/NOI−")
    ap.add_argument("--data-dir", default="", help="output data directory (default: luogu_data for 4, luogu_data_<d> otherwise)")
    args = ap.parse_args()
    global MIN_INTERVAL, COOLDOWN, DIFFICULTY, DATA_DIR, LIST_DIR, MD_DIR, TAG_NAMES, OPEN_PROBLEMS
    MIN_INTERVAL = args.interval
    COOLDOWN = args.cooldown
    DIFFICULTY = args.difficulty
    if args.data_dir:
        DATA_DIR = os.path.abspath(args.data_dir)
    elif DIFFICULTY == 4:
        DATA_DIR = os.path.join(SUB_DIR, "luogu_data")
    else:
        DATA_DIR = os.path.join(SUB_DIR, f"luogu_data_{DIFFICULTY}")
    LIST_DIR = os.path.join(DATA_DIR, "problems")
    MD_DIR = os.path.join(DATA_DIR, "markdown")
    os.makedirs(LIST_DIR, exist_ok=True)
    os.makedirs(MD_DIR, exist_ok=True)
    base_data = os.path.join(SUB_DIR, "luogu_data")
    for fn in ("tags.json", "problemset-open.ndjson.gz"):
        srcf = os.path.join(base_data, fn)
        dstf = os.path.join(DATA_DIR, fn)
        if os.path.exists(srcf) and not os.path.exists(dstf):
            import shutil
            shutil.copy2(srcf, dstf)
    _tags_path2 = os.path.join(DATA_DIR, "tags.json")
    if os.path.exists(_tags_path2):
        try:
            TAG_NAMES = {t["id"]: t["name"] for t in json.load(open(_tags_path2, encoding="utf-8")).get("tags", [])}
        except Exception:
            TAG_NAMES = {}
    OPEN_PROBLEMS = _load_open_problemset(DIFFICULTY)
    log(f"difficulty={DIFFICULTY} ({DIFF_NAMES.get(DIFFICULTY)}) data_dir={DATA_DIR} open_statements={len(OPEN_PROBLEMS)}")
    metas = fetch_list(force=args.refresh_index, workers=min(6, max(2, args.workers)))
    by_pid = {p["pid"]: p for p in metas}
    if args.pids:
        todo = [by_pid[x.strip()] for x in args.pids.split(",") if x.strip() in by_pid]
    elif args.retry_errors:
        ep = os.path.join(DATA_DIR, "errors.jsonl")
        failed = []
        if os.path.exists(ep):
            for line in open(ep, encoding="utf-8"):
                try:
                    e = json.loads(line)
                    if e.get("pid") in by_pid:
                        failed.append(e["pid"])
                except Exception:
                    pass
        todo = [by_pid[x] for x in dict.fromkeys(failed)]
    else:
        todo = [p for p in metas if args.force or not already_done(p["pid"])]
    if args.types:
        allowed = {x.strip() for x in args.types.split(",") if x.strip()}
        todo = [p for p in todo if p.get("type") in allowed]
    if args.limit:
        todo = todo[:args.limit]
    # Always finish Luogu-native problems (P/B) before remote-judge problems.
    todo.sort(key=lambda p: (0 if p.get("type") in ("P", "B") else 1,
                             p.get("type") or "", p.get("pid") or ""))
    total_all = len(metas)
    log(f"difficulty={DIFFICULTY} total={total_all}; todo={len(todo)}; workers={args.workers}")
    if not todo:
        log("nothing to do")
        return
    counter = {"done": 0, "ok": 0, "fail": 0, "sols": 0}
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = {ex.submit(fetch_problem, m): m for m in todo}
        for fut in as_completed(futs):
            m = futs[fut]
            counter["done"] += 1
            try:
                rec = fut.result()
                counter["ok"] += 1
                counter["sols"] += rec["solutions_fetched"]
                if counter["done"] % 25 == 0 or counter["done"] == len(todo):
                    el = time.time() - t0
                    log(f"{counter['done']}/{len(todo)} ok={counter['ok']} fail={counter['fail']} "
                        f"solutions={counter['sols']} elapsed={el:.0f}s "
                        f"({counter['done']/max(el,0.01):.2f} problems/s)")
            except Exception as e:
                counter["fail"] += 1
                append_error({"pid": m["pid"], "error": str(e), "time": now_iso()})
                log(f"FAIL {m['pid']}: {str(e)[:250]}")
    log(f"FINISHED ok={counter['ok']} fail={counter['fail']} solutions={counter['sols']} elapsed={time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
