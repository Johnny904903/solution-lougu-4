# solution-lougu-4

洛谷题库全量题目与题解离线归档，目前包含三个难度：

| 目录 | 难度 ID | 难度名称 | 题目数 | 题解数 | 无题解 | 页面无题面 |
| --- | ---: | --- | ---: | ---: | ---: | ---: |
| `luogu_data/` | 4 | 普及+/提高 | 5798 | 53864 | 95 | 2 |
| `luogu_data_5/` | 5 | 提高+/省选− | 5927 | 50090 | 172 | 1 |
| `luogu_data_6/` | 6 | 省选/NOI− | 1673 | 16866 | 15 | 0 |
| **合计** | | | **13398** | **120820** | **282** | **3** |

> 洛谷难度编号：1=入门，2=普及−，3=普及/提高−，4=普及+/提高，5=提高+/省选−，6=省选/NOI−，7=NOI/NOI+/CTSC。

## 来源分布

| 来源 | 难度 4 | 难度 5 | 难度 6 | 合计 |
| --- | ---: | ---: | ---: | ---: |
| P（洛谷题库） | 2678 | 2909 | 981 | 6568 |
| B | 53 | 18 | 3 | 74 |
| CF（Codeforces） | 1817 | 1786 | 416 | 4019 |
| AT（AtCoder） | 839 | 730 | 160 | 1729 |
| UVA | 246 | 302 | 79 | 627 |
| SP（SPOJ） | 165 | 182 | 34 | 381 |
| **合计** | **5798** | **5927** | **1673** | **13398** |

洛谷原生 P+B 题目合计 **6642** 道。

## 每个难度目录的内容

以 `luogu_data_5/` 为例，另外两个目录结构相同：

| 路径 | 内容 |
| --- | --- |
| `luogu_data_5/problems/{pid}.json` | 单题完整数据：题面、限制、样例、标签、全部题解（Markdown 原文）、作者、点赞、发布时间 |
| `luogu_data_5/markdown/{pid}.md` | 可读版：题面 + 全部题解合并 Markdown |
| `luogu_data_5/index.json` | 该难度全部题目元数据清单 |
| `luogu_data_5/problem_index.csv` | 抓取结果索引（可直接 Excel 打开） |
| `luogu_data_5/summary.json` | 统计、缺失与不完整清单 |
| `luogu_data_5/tags.json` | 洛谷标签 ID → 名称映射 |
| `luogu_data_5/luogu.db.gz` | SQLite 数据库压缩包（`problems` / `solutions` 两张表） |
| `luogu_data_5/all_problems.jsonl.gz` | 全量 JSONL 压缩包（一行一题） |

难度 4 目录还包含 `luogu_data/problemset-open.ndjson.gz`（官方开放题库数据集，脚本可复用）。

## 使用

压缩包需自行解压：

```powershell
# 解压指定难度的 SQLite 数据库（以 5 为例）
python -c "import gzip,shutil; shutil.copyfileobj(gzip.open('luogu_data_5/luogu.db.gz','rb'), open('luogu_data_5/luogu.db','wb'))"

# 解压指定难度的全量 JSONL（以 5 为例）
python -c "import gzip,shutil; shutil.copyfileobj(gzip.open('luogu_data_5/all_problems.jsonl.gz','rb'), open('luogu_data_5/all_problems.jsonl','wb'))"
```

### SQLite 查询示例

```sql
SELECT COUNT(*) FROM problems;
SELECT COUNT(*) FROM solutions;

SELECT title, author_name, upvote
FROM solutions WHERE pid = 'P1004' ORDER BY upvote DESC;

SELECT pid, name, solution_total
FROM problems ORDER BY solution_total DESC LIMIT 20;
```

### 重新抓取 / 重建

```powershell
python -m pip install requests

# 抓取指定难度（需将已登录浏览器导出的 Cookie 保存为 cookies.json）
python luogu_scrape.py --difficulty 5 --workers 4 --interval 0.25
python luogu_scrape.py --difficulty 6 --workers 4 --interval 0.25

# 汇总、导出 JSONL、重建 Markdown
python luogu_postprocess.py --difficulty 5 --jsonl
python luogu_postprocess.py --difficulty 6 --jsonl

# 重建 SQLite
python build_sqlite.py --difficulty 5
python build_sqlite.py --difficulty 6
```

## 说明

- 题目清单按 `difficulty` 抓取全部来源（P/B/CF/AT/UVA/SP）。
- P/B 题面优先使用洛谷官方 CDN 开放题库，缺失时回退题目页；远程题库取题目页 `contenu`，为空时取英文 `content`。
- 题解列表来自登录后的 `/problem/solution/{pid}?_contentOnly=1&page=N`，每页 10 篇，正文为完整 Markdown。
- 题解正文不完整时回退到 `/article/{lid}` 与 `luogu.me/api/article/query/{lid}`。
- 抓取全局限速，遇到 403 冷却重试；支持断点续爬。
- 图片保留原始远程链接，未下载到本地。
- 题解版权归原作者所有，仅供个人学习与离线备份使用。
