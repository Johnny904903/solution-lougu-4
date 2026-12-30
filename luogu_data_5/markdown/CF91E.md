# CF91E Igloo Skyscraper

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF91E

## 题目描述

今天，北极在一名为“玩具冰屋摩天大楼”的运动中举办奥林匹克运动会！

有 $n$ 个海象（编号为 $1$ 到 $n$ ）参加比赛建造自己的摩天大楼 。在 $t=0$ 时，第 $i$ 个海象的摩天大楼的高度为 $a_i$ 。每一时刻，编号为 $i$ 的海象会完成 $b_i$ 层楼的建造。

在奥运会现场报道的记者向活动组织者提出了 $q$ 次询问。每次询问给出三个数字 $l_i,r_i,t_i$。活动组织者用数字 $x$ 回答每个查询，其中 $x$ 满足：

1. 数字 $x$ 位于从 $l_i$ 到 $r_i$ 的区间，即 $l_i \leq x \leq r_i$ 。

2. 编号为 $x$ 的海象的摩天大楼在 $t_i$ 时刻拥有编号在 $[l_i,r_i]$ 中所有海象的摩天大楼中的最大高度。

对于每位记者的查询，输出符合上述标准的海象的编号 $x$ 。**如果有多个可能的答案，请输出其中任何一个。**

## 输入格式

第一行包含两个正整数 $n$ 和 $q$（ $1 \le n,q \le 10^5$）。

接下来的 $n$ 行为海牛建造的摩天大楼的情况，每行两个整数 $a_i$，$b_i$（ $1\le a_i,b_i \le 10^9$ ）。

接下来 $q$ 行为询问，每行三个整数：$l_i,r_i,t_i$（ $1\le l_i \le r_i \le n,0 \le t_i \le 10^6$ ）。

## 输出格式

对于每个询问，输出符合标准的海象 $x$ 的编号。

**如果有多个符合条件的答案，你可以输出其中任意一个。**

## 样例

### 样例输入 #1

```text
5 4
4 1
3 5
6 2
3 5
6 5
1 5 2
1 3 5
1 1 0
1 5 0
```

### 样例输出 #1

```text
5
2
1
5
```

### 样例输入 #2

```text
5 4
6 1
5 1
2 5
4 3
6 1
2 4 1
3 4 5
1 4 5
1 2 0
```

### 样例输出 #2

```text
3
3
3
1
```

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：题解：CF91E Igloo Skyscraper

- 作者：New_Username（UID 1376362）
- 发布时间：2025-08-31 11:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ovwksevy

###### 第一次打回 on：`2025/9/04`。

###### 第二次打回 on：`2025/9/09`。

花了两天终于战胜了 CF 2500，必须写个题解纪念一下。

题意大致就是：给定一个数组，每个元素的值是时间 $T$ 的线性函数：$val_i = a_i + b_i \times T$。我们需要处理多个查询，每个查询给出一个时间 $T$ 和一个区间 $\left[L,\ R\right]$，要求找出该区间内在时间 $T$ 时值最大的那个元素（及其值）。

算法步骤如下：

1. 分块：
   - 将原数组划分为若干个大小为 $d \approx \sqrt{n}$ 的块。例如，块 0 包含索引 $\left[0,\ d-1\right]$，块 1 包含 $\left[d,\ 2d-1\right],\ \dots\ $，最后一块可能小于 $d$。

2. 块内预处理：
   - 目标： 对于每个块，预处理出在其内部，“最大值元素”发生变化的关键时间点以及变化后的新最大值元素。

   - 方法： 每个元素 $i$ 对应一条直线 $f_i(T) = a_i + b_i \times T$。一个块内的最大值随时间 $T$ 的变化表现为一个上凸包或最大值线的序列。寻找这些关键时间点等价于求这些直线构成的凸包，或者通过半平面交 / 直线求交来确定支配关系变化的时刻。

   - 复杂度： 对一个大小为 $d$ 的块进行凸包构建或直线求交，时间复杂度为 $O(d\ \log \ d)$。总块数约为 $n/d \approx \sqrt{n}$，因此所有块的预处理总时间为 $O( (n/d) \times (d\ \log \ d) ) = O(n\ \log \ d) = O(n\ \log \ n)$。

3. 处理查询：
   - 将所有查询按时间参数 $T_i$ 升序排列。
   - 按顺序处理每个查询 ($T_i,\ L_i,\ R_i$)：
     - $a)$ 处理完整块： 找出所有完全包含在查询区间 $\left[L_i,\ R_i\right]$ 内的块。对于每个这样的块：

       - 维护该块的“当前状态”（当前是哪个元素是最大值，以及下一个关键变化点）。
       - 由于查询按时间 $T$ 排序，我们可以按时间顺序推进每个块的“当前状态”，即处理掉所有小于等于当前查询时间 $T_i$ 的关键变化点，从而更新该块在当前时间 $T_i$ 的最大值元素。处理过的关键点可以被丢弃（因为后续查询的时间更大）。
     - $b)$ 处理边界元素： 查询区间 $\left[L_i,\ R_i\right]$ 的起点和终点可能不在块的边界上，这意味着区间可能只覆盖了某块的一部分。对于这些未被完整块覆盖的边界元素，直接逐个计算它们在时间 $T_i$ 的值 $a_j + b_j \times T_i$，并与当前找到的最大值进行比较。
   - 复杂度分析：
     - 每个查询涉及的完整块数量为 $O(\sqrt{n})$。
     - 每个查询需要检查的边界元素数量也是 $O(\sqrt{n})$。
     - 维护块状态（处理关键点）的总开销分摊下来是 $O(n)$，因为每个关键点最多被处理一次。
     - 因此，处理所有 $m$ 个查询的总时间复杂度为 $O(n\ \log \ n + m \sqrt{n})$。

### 总结：

本算法通过分块和块内预处理（构建凸包 / 求关键点），将问题转化成了：

- $O(n\ \log \ n)$ 的预处理时间。
- 每次查询 $O(\sqrt{n})$ 的时间。

#### 替代方案（区间树）：

由于本蒟蒻十分懒，所以不多说了 QwQ。

### Code：

```cpp
/*
Problem: CF91E Igloo Skyscraper
Author: Lmz
Time: O(n log n + q sqrt(n))
*/
#include <bits/stdc++.h>
using namespace std;
#define __MADE return
#define IN 0
#define CHINA__ ;
#define cinvec(x, y, vec) cin>>x>>y;vec[y].push_back(x),vec[x].push_back(y);
#define coutvec(vec) for(auto i:vec)cout<<i<<' ';
#define endl '\n'
#define int long long
#define fi first
#define se second
#define pb emplace_back
#define filein(s) freopen(s,"r",stdin);
#define fileout(s) freopen(s,"w",stdout);
#define x1 x114514
#define x0 x1919810
#define y1 y114514
#define y0 y1919810
#define SIZE(s) (int)s.size()
#define rep(i, m, n, x) for (int i = m; i < n; i += x)
#define REP(i, m, n, x) for (int i = m; i >= n; i -= x)
typedef string ST;
typedef char CH;
typedef double DOU;
typedef bool BO;
typedef vector<int> VI;
typedef vector<CH> VC;
typedef vector<ST> VS;
typedef pair<ST, int> PSI;
typedef pair<int, int> PII;
typedef pair<ST, ST> PSS;
typedef pair<BO, BO> PBB;
typedef map<int, int> MII;
typedef map<ST, int> MSI;
typedef map<ST, ST> MSS;
typedef map<CH, int> MCI;
typedef map<int, BO> MIB;
typedef set<int> SI;
typedef set<ST> SS;
typedef set<CH> SC;
typedef stack<int> STI;
typedef stack<CH> STC;
typedef stack<ST> STS;
typedef queue<int> QUI;
typedef queue<CH> QUC;
typedef queue<ST> QUS;
typedef priority_queue<int, VI, greater<int>> PQ;
const int N = 1e5+5;
const int B = 300;
const int M = (N + B - 1) / B;
struct L
{
	int a, b, id;
};
struct BL
{
	VI h;
	VI l;
	int p;
	BL() : p(0) {}
};
int n, q;
int a[N], b[N];
BL bl[M];
int nb;
bool cmp(int i, int j)
{
	if (b[i] != b[j]) return b[i] < b[j];
	return a[i] > a[j];
}
void build(int bid)
{
	BL &blk = bl[bid];
	sort(blk.l.begin(), blk.l.end(), cmp);
	VI ul;
	ul.pb(blk.l[0]);
	rep(i, 1, SIZE(blk.l), 1)
	{
		if (b[blk.l[i]] != b[blk.l[i - 1]]) ul.pb(blk.l[i]);
	}
	VI &h = blk.h;
	for (int i : ul)
	{
		while (SIZE(h) >= 2)
		{
			int l1 = h.back();
			int l2 = h[SIZE(h) - 2];
			if (b[i] == b[l1]) break;
			DOU t1 = (a[l1] - a[l2]) / (DOU)(b[l2] - b[l1]);
			DOU t2 = (a[i] - a[l2]) / (DOU)(b[l2] - b[i]);
			if (t2 <= t1) h.pop_back();
			else break;
		}
		h.pb(i);
	}
}
void pre()
{
	nb = (n + B - 1) / B;
	rep(i, 0, n, 1)
	{
		int bid = i / B;
		bl[bid].l.pb(i);
	}
	rep(i, 0, nb, 1) build(i);
}
void sol()
{
	vector<tuple<int, int, int, int>> qs;
	rep(i, 0, q, 1)
	{
		int l, r, t;
		cin >> l >> r >> t;
		qs.pb(t, l - 1, r - 1, i);
	}
	sort(qs.begin(), qs.end());
	VI ans(q);
	rep(i, 0, nb, 1) bl[i].p = 0;
	for (auto qry : qs)
	{
		auto [t, l, r, idx] = qry;
		int mx = -1e18, idd = -1;
		int sb = l / B;
		int eb = r / B;
		rep(bid, sb, eb + 1, 1)
		{
			int bs = bid * B;
			int be = min(n - 1, (bid + 1) * B - 1);
			if (l <= bs && be <= r)
			{
				BL &blk = bl[bid];
				while (blk.p < SIZE(blk.h) - 1)
				{
					int l1 = blk.h[blk.p];
					int l2 = blk.h[blk.p + 1];
					if (t * (b[l2] - b[l1]) >= (a[l1] - a[l2])) blk.p++;
					else break;
				}
				int ln = blk.h[blk.p];
				int val = a[ln] + b[ln] * t;
				if (val > mx)
				{
					mx = val;
					idd = ln + 1;
				}
			}
			else
			{
				rep(i, max(l, bs), min(r, be) + 1, 1)
				{
					int val = a[i] + b[i] * t;
					if (val > mx)
					{
						mx = val;
						idd = i + 1;
					}
				}
			}
		}
		ans[idx] = idd;
	}
	rep(i, 0, q, 1) cout << ans[i] << endl;
	return ;
}
void solve()
{
	cin >> n >> q;
	rep(i, 0, n, 1) cin >> a[i] >> b[i];
	pre();
	sol();
	return ;
}
signed main()
{
	ios::sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
	int T = 1;
	// cin >> T;
	while (T--) solve();
	__MADE IN CHINA__
}
```

顺便提一句：这份程序仅用时 $343ms$，在 CF 里并列第五。（而且内存使用也比同为 $343ms$ 的程序使用的少，只用了 $7100KB$）

---

