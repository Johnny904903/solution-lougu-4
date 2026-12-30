# solution-lougu-4

洛谷「提高+/省选−」（`difficulty=4`）全量题目与题解离线归档。

## 数据规模

- 题目：**5798 / 5798**（来源：P、B、CF、AT、UVA、SP）
- 题解：**53864 篇**（无重复 `lid`、无空正文）
- 抓取不完整题目：**0**
- 洛谷页面本身无题面的题目：2（`SP11050`、`SP9889`）
- 无题解的题目：95

| 来源 | 题目数 |
| --- | ---: |
| P（洛谷题库） | 2678 |
| B | 53 |
| CF（Codeforces） | 1817 |
| AT（AtCoder） | 839 |
| UVA | 246 |
| SP（SPOJ） | 165 |
| **合计** | **5798** |

其中洛谷原生 P+B 共 **2731** 道，题解 **27063** 篇。

## 目录

| 路径 | 内容 |
| --- | --- |
| `luogu_data/problems/{pid}.json` | 单题完整数据：题面、限制、样例、标签、全部题解（Markdown 原文）、作者、点赞、发布时间 |
| `luogu_data/markdown/{pid}.md` | 可读版：题面 + 全部题解合并 Markdown |
| `luogu_data/index.json` | 难度 4 全部题目元数据清单 |
| `luogu_data/problem_index.csv` | 抓取结果索引（可直接 Excel 打开） |
| `luogu_data/summary.json` | 统计、缺失与不完整清单 |
| `luogu_data/tags.json` | 洛谷标签 ID → 名称映射 |
| `luogu_data/luogu.db.gz` | SQLite 数据库压缩包（`problems` / `solutions` 两张表） |
| `luogu_data/all_problems.jsonl.gz` | 全量 JSONL 压缩包（一行一题） |
| `luogu_data/problemset-open.ndjson.gz` | 洛谷官方开放题库数据集（P/B 题面来源） |
| `luogu_scrape.py` | 抓取脚本（需自行准备登录 Cookie） |
| `luogu_postprocess.py` | 汇总、导出 CSV/JSONL、重建 Markdown |
| `build_sqlite.py` | 由单题 JSON 重建 SQLite |
| `get_open_dataset.py` | 下载官方开放题库数据集 |
| `validate_all.py` | 数据完整性校验 |

## 使用

压缩包需自行解压（GitHub 不支持直接预览大二进制）：

```powershell
# 解压 SQLite 数据库
python -c "import gzip,shutil; shutil.copyfileobj(gzip.open('luogu_data/luogu.db.gz','rb'), open('luogu_data/luogu.db','wb'))"

# 解压全量 JSONL
python -c "import gzip,shutil; shutil.copyfileobj(gzip.open('luogu_data/all_problems.jsonl.gz','rb'), open('luogu_data/all_problems.jsonl','wb'))"
```

### SQLite 查询示例

```sql
SELECT COUNT(*) FROM problems;   -- 5798
SELECT COUNT(*) FROM solutions;  -- 53864

SELECT title, author_name, upvote
FROM solutions WHERE pid = 'P1004' ORDER BY upvote DESC;

SELECT pid, name, solution_total
FROM problems ORDER BY solution_total DESC LIMIT 20;
```

### 重新抓取

```powershell
python -m pip install requests

# 全量抓取（需将已登录浏览器导出的 Cookie 保存为 cookies.json）
python luogu_scrape.py --workers 4 --interval 0.22 --cooldown 180

# 仅 P/B（题面来自官方开放数据集）
python luogu_scrape.py --types P,B --workers 4 --interval 0.22

# 汇总、导出、重建 SQLite
python luogu_postprocess.py --jsonl
python build_sqlite.py
```

## 说明

- 题解列表来自登录后的 `/problem/solution/{pid}?_contentOnly=1&page=N`，每页 10 篇，正文为完整 Markdown。
- P/B 题面优先使用洛谷官方 CDN 开放题库；远程题库取题目页 `contenu`，为空时取英文 `content`。
- 题解正文不完整时回退到 `/article/{lid}` 与 `luogu.me/api/article/query/{lid}`。
- 抓取全局限速，遇到 403 冷却重试；支持断点续爬。
- 图片保留原始远程链接，未下载到本地。
- 题解版权归原作者所有，仅供个人学习与离线备份使用。
