# AT_kupc2019_d Maximin Game

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_kupc2019_d

## 题目描述

有 $2N$ 张卡片。第 $i$ 张卡片上写有整数 $i$，其中 $1 \leq i \leq 2N$。

千咲和月乃瀬用这些卡片进行如下游戏：

1. 将所有卡片充分洗牌后，平均分成两份，每人各取 $N$ 张作为初始手牌。
2. 游戏共进行 $N$ 轮。在每一轮中，两位玩家各自从手牌中选出数值最小的卡片进行展示。展示的卡片中，数值较大者获胜。展示过的卡片会从各自手牌中移除，后续回合不再使用。

千咲和月乃瀬已经进行了一次这样的游戏。

游戏结果以长度为 $N$ 的只包含 `0` 和 `1` 的字符串 $S$ 给出。对于任意整数 $i\ (1 \leq i \leq N)$，若 $S_i$ 为 `1`，表示千咲赢得了第 $i$ 轮；若 $S_i$ 为 `0`，则表示千咲没有赢得第 $i$ 轮。

请问，作为千咲初始手牌的可能方案有多少种？由于答案可能很大，请输出对 $998244353$ 取模的结果。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $S$

## 输出格式

输出作为千咲初始手牌的可能方案数，对 $998244353$ 取模。

## 样例

### 样例输入 #1

```text
2
01
```

### 样例输出 #1

```text
1
```

### 样例输入 #2

```text
15
111110001011100
```

### 样例输出 #2

```text
2100
```

## 提示

## 限制条件

- $1 \leq N \leq 10^5$
- $S$ 是长度为 $N$ 的仅包含 `0` 和 `1` 的字符串。

## 样例解释 1

假设千咲的初始手牌为 $1$ 和 $4$，月乃瀬的初始手牌为 $2$ 和 $3$。此时：

- 第 1 轮，千咲出 $1$，月乃瀬出 $2$，月乃瀬获胜。
- 第 2 轮，千咲出 $4$，月乃瀬出 $3$，千咲获胜。

因此，这种初始手牌分配满足给定的游戏结果。

由 ChatGPT 4.1 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：题解：AT_kupc2019_d Maximin Game

- 作者：喵仔牛奶（UID 560516）
- 发布时间：2024-11-14 17:46
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/a6o0u2be

# Solution

问题即为将 $1\sim 2n$ 划分为 $\{a_n\},\{b_n\}$，使得 $a_i<a_{i+1}$，$b_i<b_{i+1}$，并且根据 $S_i$ 的值，还有 $a_i<b_i$ 或 $a_i>b_i$ 的限制，让你求方案数。

考虑相邻的限制不同的位置，设其为 $\begin{cases}a_i<b_i\\a_{i+1}>b_{i+1}\end{cases}$，那么 $a_i<b_i<b_{i+1}<a_{i+1}$，也就是说所有 $\forall j\in[1,i]\land k\in(i,n],a_j<a_k,b_j<b_k$。那么这两部分就是独立的了。容易发现另一种情况（不等号）也是两边独立的。

那么所有连续段都是独立的。对于一个长度为 $n$ 的连续段，将败者的牌看着左括号，问题变为计数长度为 $n$ 的合法括号序列数。容易发现这就是卡特兰数 $\binom{2n}{n}-\binom{2n}{n-1}$。

> 不会求卡特兰数？建立平面直角坐标系，将左括号看着向 $x$ 轴正方向走，将右括号看着向 $y$ 轴正方向走，问题变化不经过 $y=x+1$ 这条直线，从 $(0,0)$ 到 $(n,n)$ 的路径数。
>
> 不考虑第一个限制，方案是 $\binom{2n}{n}$。将第一次触碰直线后的路径翻转，所有不合法路径可以对应 $(0,0)\to(n-1,n+1)$ 的路径，它的方案数是 $\binom{2n}{n-1}$。
> 
> 故方案数为 $\binom{2n}{n}-\binom{2n}{n-1}$。

把所有连续段的方案乘起来即为答案。复杂度线性。

# Code

```cpp
#define REP(i, l, r) for (int i = (l); i <= (r); ++ i)
#define DEP(i, r, l) for (int i = (r); i >= (l); -- i)
#define fi first
#define se second
#define pb emplace_back
#define mems(x, v) memset((x), (v), sizeof(x))
#define SZ(x) (int)(x).size()
#define ALL(x) (x).begin(), (x).end()
using namespace std;
...
namespace Milkcat {
	using namespace math;
	typedef long long LL;
	typedef pair<LL, LL> pii;
	const int N = 1e6 + 5, mod = 998244353;
	typedef mint<mod> MI;
	int n, ct; char s[N]; MI rs; Comb<MI> C;
	int main() {
		cin >> n, C.init(n * 2), rs = 1;
		REP(i, 1, n) cin >> s[i];
		REP(i, 1, n + 1) {
			if (i > 1 && s[i] != s[i - 1])
				rs *= C(ct * 2, ct) - C(ct * 2, ct - 1), ct = 0;
			ct ++;
		}
		cout << rs << '\n';
		return 0;
	}
}
```

---

