# AT_aising2020_e Camel Train

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_aising2020_e

## 题目描述

有 $N$ 头编号为 $1,2,\ldots,N$ 的骆驼。すぬけ君打算将这些骆驼排成一列。

当第 $i$ 头骆驼排在队列的前 $K_i$ 个位置时，它的快乐值为 $L_i$。否则，它的快乐值为 $R_i$。

すぬけ君想要让所有骆驼的快乐值之和最大。请你求出所有可能的快乐值总和中的最大值。

有 $T$ 组测试数据，请分别输出每组的答案。

## 输入格式

输入按以下格式从标准输入给出。

> $T$  
> $\mathrm{case}_1$  
> $\vdots$  
> $\mathrm{case}_T$

每组测试数据按以下格式给出。

> $N$  
> $K_1\ L_1\ R_1$  
> $\vdots$  
> $K_N\ L_N\ R_N$

## 输出格式

输出 $T$ 行。第 $i$ 行输出第 $i$ 组测试数据的答案。

## 样例

### 样例输入 #1

```text
3
2
1 5 10
2 15 5
3
2 93 78
1 71 59
3 57 96
19
19 23 16
5 90 13
12 85 70
19 67 78
12 16 60
18 48 28
5 4 24
12 97 97
4 57 87
19 91 74
18 100 76
7 86 46
9 100 57
3 76 73
6 84 93
1 6 84
11 75 94
19 15 3
12 11 34
```

### 样例输出 #1

```text
25
221
1354
```

## 提示

### 限制条件

- 所有输入均为整数。
- $1 \leq T \leq 10^5$
- $1 \leq N \leq 2 \times 10^5$
- $1 \leq K_i \leq N$
- $1 \leq L_i, R_i \leq 10^9$
- 所有测试数据中 $N$ 的总和不超过 $2 \times 10^5$。

### 样例解释 1

- 在第 $1$ 组测试数据中，将骆驼按 $2,1$ 的顺序排列最优。
  - 骆驼 $1$ 不在前 $1$ 个位置，所以快乐值为 $10$。
  - 骆驼 $2$ 在前 $2$ 个位置，所以快乐值为 $15$。
- 在第 $2$ 组测试数据中，将骆驼按 $2,1,3$ 的顺序排列最优。
  - 骆驼 $1$ 在前 $2$ 个位置，所以快乐值为 $93$。
  - 骆驼 $2$ 在前 $1$ 个位置，所以快乐值为 $71$。
  - 骆驼 $3$ 在前 $3$ 个位置，所以快乐值为 $57$。

由 ChatGPT 4.1 翻译

## 题解（共 3 篇，已抓取 3 篇）

### 题解 1：题解：AT_aising2020_e Camel Train

- 作者：highkj（UID 381053）
- 发布时间：2024-09-02 08:57
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/5ktcwy4e

# 思路
看到这种题就应该往反悔贪心上想吧，我们考虑一个最基础的贪心假设每一根香蕉都不考虑是否与其他香蕉冲突那么对于没一根香蕉一定会放取 $\max(l_i,r_i)$ 然后我们去考虑反悔。

- 如果 $l_i>r_i$  那么会优先放在前 $k_i$ 个，就在数组中存入一个 $k_i,r_i-l_i$ 因为如果改了会加上 $r_i-l_i$ 的贡献，并将答案加上 $l_i$。
- 如果 $r_i>l_i$ 那么会优先放在后 $n-k_i$ 个，就在另一个数组中存入 $n-k_i,l_i-r_i$，这与上面同理，并将答案加上 $r_i$。
- 如果 $l_i=r_i$ 那么无论如何房都没有区别不用考虑。

然后我们去进行反悔，我们先对于第一个数组按第一维排序，然后用一个大根堆维护当前能替换的中换之后最优的，如果当前大根堆中的数的个数大于了当前能支持的就一直踢出堆头知道合法，并将答案加上变化值。

处理另一个数组也与上述方法一样。
# 代码
```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
#include <ext/rope>
using namespace __gnu_pbds;
using namespace std;
#define pb push_back
#define rep(i,x,y) for(register int i=x;i<=y;i++)
#define rep1(i,x,y) for(register int i=x;i>=y;--i)
#define in(x) scanf("%lld",&x)
#define int long long
#define fire signed
#define il inline
il void print(int x) {
	if(x<0) putchar('-'),x=-x;
	if(x>=10) print(x/10);
	putchar(x%10+'0');
}
int T=1;
int n;
const int N=2e5+10;
vector<pair<int,int>>le,ri;
int res;
void sum(vector<pair<int,int>>a) {
	sort(a.begin(),a.end());
	priority_queue<int>q;
	for(auto x:a) {
		q.push(x.second);
		while(q.size()>x.first) {
			res+=q.top();
			q.pop();
		}
	}
}
void solve() {
	in(n);
	res=0;
	le.clear(),ri.clear();
	rep(i,1,n) {
		int k,l,r;
		in(k),in(l),in(r);
		if(l>r) le.push_back({k,r-l}),res+=l;
		else if(l<r) ri.push_back({n-k,l-r}),res+=r;
		else res+=l; 
	}	
	sum(le),sum(ri);
	printf("%lld\n",res);
}
fire main() {
	in(T);
	while(T--) {
		solve();
	}
	return false;
}
```

---

### 题解 2：题解：AT_aising2020_e Camel Train

- 作者：liangbowen（UID 367488）
- 发布时间：2024-08-06 12:21
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/csqx8kvj

[blog](https://www.cnblogs.com/liangbowen/p/18344885)。没题解就来写一篇捏。

---

显然 $L_i>R_i$ 的人都想去左边（记为 LFT 人），$L_i<R_i$ 的人都想去右边（记为 RHT 人），$L_i=R_i$ 的人可以摆烂。

（LFT 人与 RHT 人互相干扰，很难刻画。于是找性质。）

**存在最优方案，使得所有 LFT 人都在 RHT 人的左边**。证明：如果有 RHT 人在 LFT 人的左边，交换两人不会使答案更劣。

即：假设有 $x$ 个 LFT 人，那么 $1\sim x$ 的位置全是 LFT 人，$x+1\sim N$ 的位置全是 RHT 人。

于是可以分开考虑 LFT 人与 RHT 人了！下文将只考虑 LFT 人。

---

先令初始答案为 $\sum R_i$，然后再看有多少个 LFT 人能从 $R_i$ 调整成 $L_i$。记 $v_i=L_i-R_i$，只需解决如下问题：

> 如果第 $i$ 个元素在前 $K_i$ 个元素中，那么会获得 $v_i$ 的价值。求出最大价值。

这个就是入门贪心了，按 $v_i$ 排序后贪心放置即可，可以用 set / priority_queue 模拟。当然也可以反悔贪心（

[code](https://atcoder.jp/contests/aising2020/submissions/56399359)，时间复杂度 $O(n\log n)$。

---

### 题解 3：题解：AT_aising2020_e Camel Train

- 作者：Heldivis（UID 732379）
- 发布时间：2025-01-10 13:13
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/d04xkhcb

## Camel Train

前置知识：[反悔贪心](https://www.luogu.com.cn/problem/P2949)

一句话来说，就是：按时间升序，如果之前时间内最小价值小于当前元素的价值，则替换。

```cpp
inline ll Calc(vector<pair<int, int> > vec) {
  ll sum = 0;
  sort(vec.begin(), vec.end());
  priority_queue<int, vector<int>, greater<int>> q;
  for (const auto &[k, v] : vec) {
    q.push(v), sum += v;
    if (q.size() > k) sum -= q.top(), q.pop();
  }
  return sum;
}
```

然后回到本题，第一反应是先默认没有满足前 $k$ 个这一条件，有一个基础的 $\sum r_i$ 的价值，然后对 $X_i = (k_i, l_i - r_i)$ 计算上述方案。

然后第一组样例 $X = \{(1, -5), (2, 10)\}$ 就错了。显然第二个元素放在第一个位置更优。

原因是这个贪心要求的的是每个价值非负。于是考虑如何让价值非负。

把这个序列分为 $l>r$、$l=r$ 和 $l<r$ 三部分，假设分别有 $a,b,c$ 个，显然最后序列一定是前 $a$ 个 $l>r$、后 $c$ 个 $l<r$ ，否则可以交换。

于是把这 $a$ 个和这 $c$ 个分开贪心，因为两部分在最后序列的位置，没有交集。所以一定是合法的。

```cpp
inline void Main() {
  int n = read();
  ll sum = 0;
  vector<pair<int, int>> a, b;
  for (int i = 1, k, l, r; i <= n; ++i) {
    k = read(), l = read(), r = read();
    if (l > r) sum += r, a.push_back({k, l - r});
    if (l == r) sum += l;
    if (l < r) sum += l, b.push_back({n - k, r - l});
  }
  printf("%lld\n", sum + Calc(a) + Calc(b));
}
```

多测记得清空。

---

