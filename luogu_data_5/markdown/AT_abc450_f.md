# AT_abc450_f [ABC450F] Strongly Connected 2

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 图论, 线段树
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc450_f

## 题目描述

有一个有向图，包含 $N$ 个顶点和 $N-1+M$ 条边，其中边和顶点均从 1 开始编号。  
对于 $1 \leq i \leq M$，第 $i$ 条边是从顶点 $X_i$ 指向顶点 $Y_i$ 的有向边；对于 $1 \leq i \leq N-1$，第 $M+i$ 条边是从顶点 $i+1$ 指向顶点 $i$ 的有向边。

从 $1,2,\dots, M$ 这 $M$ 条边中任选一些（可以不选），共有 $2^M$ 种选择方式。对于每一种选择方式，如果从图中删除选中的边后，图依然是强连通的，请问这样的选择方式有多少种？请输出方案数对 $998244353$ 取模后的结果。

## 输入格式

输入从标准输入读入，格式如下：

> $N$ $M\\$ $X_1$ $Y_1\\$ $X_2$ $Y_2\\$ $\vdots\\$ $X_M$ $Y_M$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
4 3
1 4
1 3
2 4
```

### 样例输出 #1

```text
5
```

### 样例输入 #2

```text
10 11
1 4
1 4
3 9
2 5
3 4
9 10
6 9
4 10
1 3
8 10
4 7
```

### 样例输出 #2

```text
1297
```

## 提示

### 样例解释 1

当选中的边编号集合为 $\{\}, \{1\}, \{2\}, \{3\}, \{2,3\}$ 时，删除这些边后图仍然为强连通，总共有五种方式。

### 样例解释 2

给定的有向图可能包含重边。

### 数据范围

- $2 \leq N \leq 2\times 10^5$
- $1 \leq M \leq 2\times 10^5$
- $1 \leq X_i < Y_i \leq N$
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 21 篇，已抓取 21 篇）

### 题解 1：题解：AT_abc450_f [ABC450F] Strongly Connected 2

- 作者：Jasonbenji（UID 1431917）
- 发布时间：2026-03-22 07:39
- 点赞：17
- 原文链接：https://www.luogu.com.cn/article/fy3abq2a

# ABC450F 题解

什么？图论题？好难啊！

现将问题进行转化。当且仅当能够从 $1$ 走到 $n$，这个图是强连通的。

:::success[证明]
如果从 $1$ 走不到 $n$，显然是不行的。

如果从 $1$ 能走到 $n$，对于 $u<v$ 两个点：

从 $v$ 到 $u$，沿着 $v\to v-1\to v-2\to\dots\to u$ 走即可；

从 $u$ 到 $v$，先从 $u$ 走到 $1$，再从 $1$ 走到 $n$，最后从 $n$ 走到 $v$。
:::

于是这个题就一点都不图论了。记 $l$ 为起点、$r$ 为终点，则它合法就当且仅当存在一组边 $e_1,e_2,\dots,e_k$ 使得 $l_{e_1}=1,r_{e_k}=n,l_{e_i}\leq l_{e_{i+1}}\leq r_{e_i}\leq r_{e_{i+1}}$。其实就类似于线段覆盖问题。

## 方法一：直接 DP + 线段树优化

现在我们要按照一定顺序考虑这些边，使得每一条这种通路都能按照顺序被考虑每条边。显然按照起点排序即可。

:::warning[如何排序]
其实你只需要保证 $l_{u}\leq l_{v}\leq r_{u}\leq r_{v}$ 的 $u$ 排在 $v$ 前就行。

除了按照起点排序、终点排序，你甚至可以按照 $k_1l+k_2r$ 排序，其中 $k_1,k_2\geq0$。
:::

所以说，在考虑过前 $i$ 条边后，我们只关心从 $1$ 最远能走到谁。就算后面有不相邻的边也不影响，因为再选择能够从 $1$ 走过来的边之后，能到的最往后的点一定是新选的这个终点（否则与排序条件矛盾）。

于是考虑设计状态 $f_{i,j}$：考虑了前 $i$ 条边，从 $1$ 最远能够到达 $j$，总有有多少种方案。初始：$f_{0,1}=1$；答案：$f_{m,n}$。仔细刻画转移（$i\to i+1$）如下：

对于 $j<l_i$，这个边选不选都不影响，因为走不过来，等走过来了就不是最远的了，所以 $f_{i,j}=2f_{i-1,j}$；

对于 $j>r_i$，这个边选不选都不影响，因为它这个终点就不是最远能到的，因此 $f_{i,j}=2f_{i-1,j}$；

对于 $l_i\leq j<r_i$，这个边不能选，否则会到达 $r_i$，因此 $f_{i,j}=f_{i-1,j}$；

对于 $j=r_i$，若这个边选了则上一步只需 $j'\in[l_i,r_i]$，否则上一步必须 $j'=r_i$，即 $f_{i,j}=f_{i-1,j}+\sum_{j'=l_i}^{r_i}f_{i-1,j'}$。

发现实际上由 $f_{i-1}$ 到 $f_i$ 的变化只是两个区间内整体乘以 $2$，一个点的单点赋值，直接用一棵线段树整体维护每个时刻的 $f_i$ 即可。时间复杂度 $\operatorname{O}(n\log n)$。

:::success[code]
```cpp
#include <bits/stdc++.h>

using namespace std;

constexpr int N = 2e5;
constexpr int M = 2e5;
constexpr int P = 998244353;

int n, m, x[M + 1], y[M + 1];
int id[M + 1];
int sum[N * 4 + 1], tag[N * 4 + 1];

inline void set_tag(int id, int tg) {
	sum[id] = sum[id] * 1LL * tg % P;
	tag[id] = tag[id] * 1LL * tg % P;
}

inline void push_down(int id) {
	if (tag[id] == 1)
		return;
	set_tag(id * 2, tag[id]);
	set_tag(id * 2 + 1, tag[id]);
	tag[id] = 1;
}

inline void update(int id) {
	sum[id] = (sum[id * 2] + sum[id * 2 + 1]) % P;
}

inline void build(int id, int l, int r) {
	tag[id] = 1;
	if (l == r)
		sum[id] = l == 1 ? 1 : 0;
	else {
		int mid = l + r >> 1;
		build(id * 2, l, mid);
		build(id * 2 + 1, mid + 1, r);
		update(id);
	}
}

inline void change(int id, int l, int r, int q, int to) {
	if (l == r)
		sum[id] = to;
	else {
		int mid = l + r >> 1;
		push_down(id);
		if (q <= mid)
			change(id * 2, l, mid, q, to);
		else
			change(id * 2 + 1, mid + 1, r, q, to);
		update(id);
	}
}

inline void modify(int id, int l, int r, int ql, int qr, int tg) {
	if (ql > qr)
		return;
	else if (l == ql && r == qr)
		set_tag(id, tg);
	else {
		int mid = l + r >> 1;
		push_down(id);
		if (qr <= mid)
			modify(id * 2, l, mid, ql, qr, tg);
		else if (ql > mid)
			modify(id * 2 + 1, mid + 1, r, ql, qr, tg);
		else {
			modify(id * 2, l, mid, ql, mid, tg);
			modify(id * 2 + 1, mid + 1, r, mid + 1, qr, tg);
		}
		update(id);
	}
}

int query(int id, int l, int r, int ql, int qr) {
	if (ql > qr)
		return 0;
	else if (l == ql && r == qr)
		return sum[id];
	else {
		int mid = l + r >> 1;
		push_down(id);
		if (qr <= mid)
			return query(id * 2, l, mid, ql, qr);
		else if (ql > mid)
			return query(id * 2 + 1, mid + 1, r, ql, qr);
		else
			return (query(id * 2, l, mid, ql, mid) + query(id * 2 + 1, mid + 1, r, mid + 1, qr)) % P;
	}
}

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	cin >> n >> m;
	for (int i = 1; i <= m; i++)
		cin >> x[i] >> y[i];
	iota(id + 1, id + 1 + m, 1);
	sort(id + 1, id + 1 + m, [](int u, int v) {
		return x[u] < x[v];
	});
	build(1, 1, n);
	for (int i = 1; i <= m; i++) {
		int l = x[id[i]], r = y[id[i]];
		modify(1, 1, n, 1, l - 1, 2);
		modify(1, 1, n, r + 1, n, 2);
		change(1, 1, n, r, (query(1, 1, n, r, r) + query(1, 1, n, l, r)) % P);
		// cerr << i << ": " << l << ' ' << r << '\n';
		// for (int j = 1; j <= n; j++)
		// 	cerr << query(1, 1, n, j, j) << " \n"[j == n];
	}
	cout << query(1, 1, n, n, n) << '\n';
	return 0;
}
```
:::

## 方法二：容斥 DP

先转化成线段问题。对于每个线段，我们先将 $r_i$ 减小 $1$，则原问题就变成了在 $m$ 个线段里，有几种从中选择若干个的方式，使得选择的这些线段能够覆盖 $1,2,\dots,n-1$ 所有点。

那正难则反，记 $\operatorname{f}(S)$ 表示能够覆盖 $S$ 内所有点的方案数，$\operatorname{g}(S)$ 表示一定不覆盖 $S$ 内所有点的方案数，则根据容斥原理，我们有 $\operatorname{f}(\{1,2,3,\dots,n\})=\sum_{S\subseteq‌\{1,2,3,\dots,n\}}\operatorname{g}(S)\cdot(-1)^{|S|}$。

考虑如何计算 $\operatorname{g}(S)$。显然是 $2^{cnt}$，其中 $cnt$ 表示不包含 $S$ 中点的线段的数量，于是有了如下暴力代码。

:::error[暴力 code]
```cpp
#include <bits/stdc++.h>

using namespace std;

constexpr int N = 2e5;
constexpr int M = 2e5;
constexpr int P = 998244353;

int n, m, x[M + 1], y[M + 1];

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	cin >> n >> m;
	for (int i = 1; i <= m; i++) {
		cin >> x[i] >> y[i];
		y[i]--;
	}
	int ans = 0;
	for (int i = 0; i < (1 << n - 1); i++) {
		int cnt = 0;
		for (int j = 1; j <= m; j++) {
			bool flag = true;
			for (int k = 1; k < n; k++)
				if (i >> k - 1 & 1)
					flag &= !(x[j] <= k && k <= y[j]);
			cnt += flag;
		}
		int ret = 1;
		for (int j = 1; j <= cnt; j++)
			ret = (ret + ret) % P;
		if (__builtin_popcount(i) & 1)
			ans = (ans + P - ret) % P;
		else
			ans = (ans + ret) % P;
	}
	cout << ans << '\n';
	return 0;
}
```
:::

之后考虑用容斥 DP 优化。我们走到哪里算到哪里，考虑 $f_i$ 表示只考虑 $[1,i]$ 内部的点和线段，$i$ 被选中不能覆盖的所有情况的容斥值之和，则 $f_i=-\sum_{j=0}^{i-1}f_j\cdot2^{cnt}$，其中 $cnt$ 表示完全在 $[j+1,i-1]$ 内的线段个数。于是有了正常 DP。

:::warning[DP code]
```cpp
#include <bits/stdc++.h>

using namespace std;

constexpr int N = 2e5;
constexpr int M = 2e5;
constexpr int P = 998244353;

int n, m, x[M + 1], y[M + 1];
int dp[N + 1 + 1];

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	cin >> n >> m;
	for (int i = 1; i <= m; i++) {
		cin >> x[i] >> y[i];
		y[i]--;
	}
	dp[0] = 1;
	for (int i = 1; i <= n; i++) {
		for (int j = 0; j < i; j++) {
			int cnt = 1;
			for (int k = 1; k <= m; k++)
				if (j < x[k] && y[k] < i)
					cnt = (cnt + cnt) % P;
			dp[i] = (dp[i] + dp[j] * 1LL * cnt % P * (P - 1) % P) % P;
		}
	}
	cout << (P - dp[n]) % P << '\n';
	return 0;
}
```
:::

然后是最后的优化。显然随着 $i$ 的变大，$cnt$ 需要考虑的线段会增多，于是在算完 $f_i$ 后就把所有右端点为 $i$ 的线段考虑进去。

我们用一棵线段树，记录在每个 $i$ 时考虑了 $[1,i-1]$ 内的所有线段，$f_j$ 对 $f_i$ 的贡献即 $f_j\cdot2^{cnt}$ 是多少，并支持区间求和，显然在加入一个线段 $[l,i]$ 时就会对 $[0,l-1]$ 做区间乘 $2$，算完 $f_i$ 相当于对 $i$ 点要做单点赋值，用类似于上一个方法的一颗线段树就能搞定，同样 $\operatorname{O}(n\log n)$。

:::success[code]
```cpp
#include <bits/stdc++.h>

using namespace std;

constexpr int N = 2e5;
constexpr int M = 2e5;
constexpr int P = 998244353;

int n, m, x[M + 1], y[M + 1];
vector<int> vec[N + 1];
int sum[N * 4 + 1], tag[N * 4 + 1], dp[N + 1];

inline void set_tag(int id, int tg) {
	sum[id] = sum[id] * 1LL * tg % P;
	tag[id] = tag[id] * 1LL * tg % P;
}

inline void push_down(int id) {
	if (tag[id] == 1)
		return;
	set_tag(id * 2, tag[id]);
	set_tag(id * 2 + 1, tag[id]);
	tag[id] = 1;
}

inline void update(int id) {
	sum[id] = (sum[id * 2] + sum[id * 2 + 1]) % P;
}

inline void build(int id, int l, int r) {
	tag[id] = 1;
	if (l == r)
		sum[id] = l == 1 ? 1 : 0;
	else {
		int mid = l + r >> 1;
		build(id * 2, l, mid);
		build(id * 2 + 1, mid + 1, r);
		update(id);
	}
}

inline void change(int id, int l, int r, int q, int to) {
	if (l == r)
		sum[id] = to;
	else {
		int mid = l + r >> 1;
		push_down(id);
		if (q <= mid)
			change(id * 2, l, mid, q, to);
		else
			change(id * 2 + 1, mid + 1, r, q, to);
		update(id);
	}
}

inline void modify(int id, int l, int r, int ql, int qr, int tg) {
	if (ql > qr)
		return;
	else if (l == ql && r == qr)
		set_tag(id, tg);
	else {
		int mid = l + r >> 1;
		push_down(id);
		if (qr <= mid)
			modify(id * 2, l, mid, ql, qr, tg);
		else if (ql > mid)
			modify(id * 2 + 1, mid + 1, r, ql, qr, tg);
		else {
			modify(id * 2, l, mid, ql, mid, tg);
			modify(id * 2 + 1, mid + 1, r, mid + 1, qr, tg);
		}
		update(id);
	}
}

int query(int id, int l, int r, int ql, int qr) {
	if (ql > qr)
		return 0;
	else if (l == ql && r == qr)
		return sum[id];
	else {
		int mid = l + r >> 1;
		push_down(id);
		if (qr <= mid)
			return query(id * 2, l, mid, ql, qr);
		else if (ql > mid)
			return query(id * 2 + 1, mid + 1, r, ql, qr);
		else
			return (query(id * 2, l, mid, ql, mid) + query(id * 2 + 1, mid + 1, r, mid + 1, qr)) % P;
	}
}

int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	cin >> n >> m;
	for (int i = 1; i <= m; i++) {
		cin >> x[i] >> y[i];
		vec[--y[i]].push_back(x[i]);
	}
	build(1, 1, n);
	for (int i = 1; i <= n; i++) {
		dp[i] = (P - query(1, 1, n, 1, i)) % P;
		if (i < n) {
			change(1, 1, n, i + 1, dp[i]);
			for (int j : vec[i])
				modify(1, 1, n, 1, j, 2);
		}
	}
	cout << (P - dp[n]) % P << '\n';
	return 0;
}
```
:::

## 总结

本题中方法一无疑是最好的方法，但是大多数题，如果 DP 的状态就是 $\operatorname{O}(n^2)$ 的，实际上能够优化到 $\operatorname{O}(n)$ 左右的可能性不大。此题实际上是借用了线段树整体转移状态，而不将每个状态一一算出（十分类似于 CSP-S2024C）。如果想要在都算完之后迅速求出过程中某个状态的值，可以用可持久化线段树来实现。

对于方法二，实际上在此题中有些大材小用。线段覆盖相关问题正着做其实是很困难的，因为在每个时刻需要记录大于 $\operatorname{O}(n)$ 种信息，不好直接计数，但如果通过容斥，正难则反，直接转化成十分简约的统计问题，虽然有 $\operatorname{O}(2^n)$ 规模的子问题，但是可以在 DP 的过程中进行合并，并且每个子问题的处理模式非常单一，也是可做的。可以说容斥 DP 有很广泛的应用。

（于 $2026$ 年 $6$ 月 $6$ 日修改了错误的容斥系数）

---

### 题解 2：题解：AT_abc450_f [ABC450F] Strongly Connected 2

- 作者：yedalong（UID 1237680）
- 发布时间：2026-03-23 14:02
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/fasuitjo

居然不会写这道题？！我真是个败犬！

由于已经有了一条向下的链，因此我们只要判断最后是否满足能够从 $1$ 到 $n$ 即可。

再转化一下，有一堆线段 $[l_i,r_i]$，我们要选出其中的一些线段，是的覆盖满 $1\sim n$ 的所有点。求方案数。

显然动态规划。我们来思考一下状态设计。$dp_i$ 表示到第 $i$ 个点的方案数，答案显然就是 $dp_n$。  
对于一条线段 $[l_1,r_1]$，若其包含另一线段 $[l_2,r_2]$，那么对于 $[l_1,r_1]$ 来说选不选 $[l_2,r_2]$ 都是一样的，因为不会造成贡献。  
对于两条有交集的线段，$[l_1,r_1]$ 和 $[l_2,r_2]$，其中 $r_1\ge l_2$，但是 $l_1<l_2$。这样前者会给后者产生贡献，即可以通过前者到达 $l_2$，进而到达 $r_2$。

故得状态转移方程：对于线段 $[l,r]$，$dp_r=dp_r+\sum_{i=l}^{r-1}dp_i$，且对于所有的 $dp_i$，若 $i$ 满足 $i\ge r$，$dp_i=2dp_i$。

最重要的前提：线段的枚举顺序显然不是乱枚举的。在我前面写的转移方程的及转移思路的前提下，应该是按照 $l$ 从小到达排序。这里大家可以自己停下来思考一下为什么。

然后这个 dp 显然是用线段树来优化的。
:::success[code]
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
#define mid (l+r>>1)
#define int long long
const int N=2e5+5,mod=998244353;
struct node{int l,r;}a[N];
bool cmp(node a,node b){return a.l<b.l;}
int n,m,tree[4*N],tag[4*N];
inline int lc(int x){return x<<1;}
inline int rc(int x){return x<<1|1;}
inline void f(int now,int k){(tree[now]*=k)%=mod;(tag[now]*=k)%=mod;}
inline void push_down(int now){
	f(lc(now),tag[now]);
	f(rc(now),tag[now]);
	tag[now]=1;
}
inline void push_up(int now){tree[now]=(tree[lc(now)]+tree[rc(now)])%mod;}
inline void build(int now,int l,int r){
    tag[now]=1;
	if(l==r){
		if(l==1) tree[now]=1;
		return;
	}
	build(lc(now),l,mid);
	build(rc(now),mid+1,r);
	push_up(now);
}
inline void update1(int now,int l,int r,int x,int y){
	if(l>x||r<x) return;
	if(l==r){
		tree[now]+=y;
		return;
	}
	push_down(now);
	update1(lc(now),l,mid,x,y);
	update1(rc(now),mid+1,r,x,y);
	push_up(now);
}
inline void update2(int now,int l,int r,int nl,int nr){
	if(l>nr||r<nl) return;
	if(l>=nl&&r<=nr){
		f(now,2);
		return;
	}
	push_down(now);
	update2(lc(now),l,mid,nl,nr);
	update2(rc(now),mid+1,r,nl,nr);
	push_up(now);
}
inline int query(int now,int l,int r,int ql,int qr){
	if(l>qr||r<ql) return 0;
	if(l>=ql&&r<=qr) return tree[now];
	push_down(now);
	return (query(lc(now),l,mid,ql,qr)+query(rc(now),mid+1,r,ql,qr))%mod; 
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n>>m;
	for(int i = 1;i<=m;i++) cin>>a[i].l>>a[i].r;
	sort(a+1,a+1+m,cmp);
	build(1,1,n);
	for(int i = 1;i<=m;i++){
		update2(1,1,n,a[i].r,n);
		update1(1,1,n,a[i].r,query(1,1,n,a[i].l,a[i].r-1));
	}
	cout<<query(1,1,n,n,n);
	return 0;
}

---

### 题解 3：题解：AT_abc450_f [ABC450F] Strongly Connected 2

- 作者：CarlC137（UID 1360027）
- 发布时间：2026-03-22 13:16
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/g8tyk0od

# 思路

这道题的图有一个非常好的性质：存在一条反向链使得一个点可以到达所有比它编号小的点。于是我们只要能让点 $1$ 能到达点 $n$，则图就是强连通的。

于是问题转化为了在原来的图中加边使得点 $1$ 能到达点 $n$ 的方案数，

用 $dp_{i,id}$ 表示在前 $i$ 条边中选且点 $1$ 能到达的编号最大的点为 $id$ 的方案数。则对于每条边 $X_i,Y_i$ 有两种情况：选或不选。对 $id$ 和 $X_i,Y_i$ 的关系进行分类讨论：

1. $id<X_i$，这种情况下点 $1$ 永远无法到达点 $n$，可以不管。
2. $X_i≤id<Y_i$，此时不选则继承 $dp_{i-1,id}$，选的话点 $1$ 能到的编号最大的点就变为了 $Y_i$，矛盾，所以只能不选。
3. $id=Y_i$，此时不选则继承 $dp_{i-1,id}$，选的话方案数为 $\displaystyle\sum_{j=X_i}^{Y_i}dp_{i-1,j}$
4. $id>Y_i$，此时不选还是继承 $dp_{i-1,id}$，选的话也不影响，继承 $dp_{i-1,id}$。

可以发现 $i$ 条边里面选的情况只与 $i-1$ 的状态有关，于是可以直接优化掉第一维：

$
dp_{id}=\begin{cases}
  dp_{id} & X_i≤id<Y_i \\
  dp_{id}+\sum_{j=X_i}^{Y_i}dp_{j} & id=Y_i \\
  2dp_{id} & id>Y_i
\end{cases}
$

进一步发现，这就是区间乘、区间求和、单点修改的操作，于是可以用线段树来维护。

# 代码

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;

const int N = 2e5 + 10, MOD = 998244353;
int n, m;

struct Edge{
    int x, y;
    bool operator<(const Edge &b) const{
        return x < b.x;
    }
}e[N];

struct SegT{
    #define ls u << 1
    #define rs u << 1 | 1

    int sum[N << 2], mul[N << 2];

    void pushup(int u){
        sum[u] = (sum[ls] + sum[rs]) % MOD;
    }

    void build(int u, int l, int r){
        mul[u] = 1;
        if(l == r){
            sum[u] = 0;
            return;
        }
        int mid = (l + r) >> 1;
        build(ls, l, mid);
        build(rs, mid + 1, r);
        pushup(u);
    }

    void modify(int u, int l, int r, int x, int k){
        if(l == r){
            sum[u] = k % MOD;
            return;
        }
        int mid = (l + r) >> 1;
        if(x <= mid) modify(ls, l, mid, x, k);
        else modify(rs, mid + 1, r, x, k);
        pushup(u);
    }

    void pushtag(int u, int k){
        sum[u] = (sum[u] * k) % MOD;
        mul[u] = (mul[u] * k) % MOD;
    }

    void pushdown(int u, int l, int r){
        if(mul[u] != 1){
            int mid = (l + r) >> 1;
            pushtag(ls, mul[u]);
            pushtag(rs, mul[u]);
            mul[u] = 1;
        }
    }

    void update(int u, int l, int r, int x, int y, int k){
        if(l >= x && r <= y){
            pushtag(u, k);
            return;
        }
        pushdown(u, l, r);
        int mid = (l + r) >> 1;
        if(x <= mid) update(ls, l, mid, x, y, k);
        if(y > mid) update(rs, mid + 1, r, x, y, k);
        pushup(u);
    }

    int query(int u, int l, int r, int x, int y){
        if(l >= x && r <= y)
            return sum[u];
        pushdown(u, l, r);
        int mid = (l + r) >> 1, ans = 0;
        if(x <= mid) ans = (ans + query(ls, l, mid, x, y)) % MOD;
        if(y > mid) ans = (ans + query(rs, mid + 1, r, x, y)) % MOD;
        return ans;
    }

    #undef ls
    #undef rs
}tr;


signed main(){
    cin >> n >> m;
    for(int i = 1; i <= m; i++)
        cin >> e[i].x >> e[i].y;
    tr.build(1, 1, n);
    sort(e + 1, e + 1 + m);
    tr.modify(1, 1, n, 1, 1);
    for(int i = 1; i <= m; i++){
        int x = e[i].x, y = e[i].y;
        int s = tr.query(1, 1, n, x, y), yy = tr.query(1, 1, n, y, y);
        if(y + 1 <= n)
            tr.update(1, 1, n, y + 1, n, 2);
        tr.modify(1, 1, n, y, (yy + s) % MOD);
    }
    cout << tr.query(1, 1, n, n, n);
    return 0;
}
```

---

### 题解 4：[Solution] 「ABC450-F」Strongly Connected 2

- 作者：MindOnFeet_（UID 1784986）
- 发布时间：2026-03-22 10:09
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/e1wli64c

难度：绿到蓝

考点：线段树优化 DP

注意到从 $u+1$ 一定能到点 $u$（我们不妨把这些边称为“基础边”，不是“基础边”的称为“额外边”）。所以，如果点 $1$ 能到达点 $u$，那么就可以通过基础边到达所有 $\le u$ 的节点，此时这个图就是强连通的。

故问题转化为：选择哪些“额外边”，使得从 $1$ 出发能到达所有点。

考虑 DP。令 $f_i$ 为仅考虑部分“额外边”时，使得子图 $[1,i]$ 强连通的方案数。显然有初始状态：$f_1=1$。

我们按顺序处理所有额外边。对于一条边 $u,v$ 和 $f_i$，我们分以下情况讨论：

- 当 $i\ge v$ 时，即子图 $[1,i]$ 已经强连通。又 $u\le v \le i$，所以一定能从点 $1$ 到达点 $u,v$。所以，此时选择这条边，或者不选择，对是否强连通没有影响。故：
  $$f_i=f_i\times 2$$
- 当 $u\le i < v$ 时，此时 $[1,i]$ 已经强连通，且 $1$ 能到达点 $u$。$v$ 可以通过基础边到达 $v-1, v-2, \cdots, i+1$，从而覆盖 $[i+1, v]$ 的所有点，结合原有的 $[1,i]$，最终 $[1,v]$ 强连通。有：
  $$f_v=f_v+\sum_{k=u}^{v-1} f_k$$
- 当 $i<u$ 时，无法利用这条边。

我们需要维护：
- 区间乘法
- 区间求和
- 单点加法

所以需要用线段树优化这个 DP。

参考代码：

```cpp
void pushup(int p){tree[p].sum=(tree[p<<1].sum+tree[p<<1|1].sum)%mod;}
void addtag_add(int p,int l,int r,int k){
    tree[p].tag_add=(tree[p].tag_add+k)%mod;
    tree[p].sum=(tree[p].sum+(r-l+1)*k%mod)%mod;
}
void addtag_mul(int p,int l,int r,int k){
    tree[p].sum=(tree[p].sum*k)%mod;
    tree[p].tag_mul=(tree[p].tag_mul*k)%mod;
    tree[p].tag_add=(tree[p].tag_add*k)%mod;
}
void pushdown(int p,int l,int r){
    // 注意，下传懒惰标记时要先传乘法，再传加法
    int mid=(l+r)>>1;
    if(tree[p].tag_mul!=1){
        addtag_mul(p<<1,l,mid,tree[p].tag_mul);
        addtag_mul(p<<1|1,mid+1,r,tree[p].tag_mul);
        tree[p].tag_mul=1;
    }
    if(tree[p].tag_add){
        addtag_add(p<<1,l,mid,tree[p].tag_add);
        addtag_add(p<<1|1,mid+1,r,tree[p].tag_add);
        tree[p].tag_add=0;
    }
}
void build(int p,int l,int r){
    tree[p].tag_mul=1;
    if(l==r) return;
    int mid=(l+r)>>1;
    build(p<<1,l,mid),build(p<<1|1,mid+1,r);
    pushup(p);
}
void update_add(int p,int l,int r,int L,int R,int k){
    if(L<=l&&r<=R){
        addtag_add(p,l,r,k);
        return;
    }
    pushdown(p,l,r);
    int mid=(l+r)>>1;
    if(L<=mid) update_add(p<<1,l,mid,L,R,k);
    if(mid<R) update_add(p<<1|1,mid+1,r,L,R,k);
    pushup(p);
}
void update_mul(int p,int l,int r,int L,int R,int k){
    if(L<=l&&r<=R){
        addtag_mul(p,l,r,k);
        return;
    }
    pushdown(p,l,r);
    int mid=(l+r)>>1;
    if(L<=mid) update_mul(p<<1,l,mid,L,R,k);
    if(mid<R) update_mul(p<<1|1,mid+1,r,L,R,k);
    pushup(p);
}
int query(int p,int l,int r,int L,int R){
    if(L<=l&&r<=R) return tree[p].sum;
    pushdown(p,l,r);
    int mid=(l+r)>>1,res=0;
    if(L<=mid) res=(res+query(p<<1,l,mid,L,R))%mod;
    if(mid<R) res=(res+query(p<<1|1,mid+1,r,L,R))%mod;
    return res;
}
bool cmp(edge x,edge y){
    if(x.u!=y.u) return x.u<y.u;
    return x.v<y.v;
}
signed main(){
    ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
    cin>>n>>m;
    for(int i=1;i<=m;i++) cin>>e[i].u>>e[i].v;
    sort(e+1,e+m+1,cmp);
    build(1,1,n),update_add(1,1,n,1,1,1);
    for(int i=1;i<=m;i++){
        int tmp=query(1,1,n,e[i].u,e[i].v-1);
        update_mul(1,1,n,e[i].v,n,2);
        update_add(1,1,n,e[i].v,e[i].v,tmp);
    }
    cout<<query(1,1,n,n,n);
    return 0;
}
```

---

### 题解 5：题解：AT_abc450_f [ABC450F] Strongly Connected 2

- 作者：Ado_qwq（UID 2122762）
- 发布时间：2026-03-22 15:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/o14m2rdj

[题目传送门](https://atcoder.jp/contests/abc450/tasks/abc450_f/)

稍微转化一下题面，变为选出一些区间 $[X_i,Y_i]$，从 $1$ 开始往右走，如果存在一个区间覆盖 $i$ 和 $i+1$ 就可以走，问有多少种方案使得 $1$ 能到 $n$。

考虑按照 $Y_i$ 从小到大选择区间，维护 $f_i$ 代表当前有多少从 $1$ 向右走，最靠右能走到 $i$ 的方案。

假设当前区间为 $[l,r]$，因为按照右端点给区间排了序，只需要考虑 $i\in[1,r]$。

对于 $i\in [l,r]$ 选上当前这条边就可以走到 $r$ 来，因此 $f'_r \gets f_r+\sum_{j=l}^r f_j$。

对于 $i\in [1,l)$，选不选这条边都不能往右走。且由于我们按照右端点排序过，之后也会直接接到 $\ge r$ 的位置，那么这条边无论选不选都没有用，$f'_i=2f_i$。

现在要维护的是前缀乘，单点修改，区间求和，线段树即可。

时间复杂度 $O(n+m \log n)$。

---

### 题解 6：题解：AT_abc450_f [ABC450F] Strongly Connected 2

- 作者：OTn53（UID 658198）
- 发布时间：2026-03-22 13:19
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ytwt0gyf

参考了官方题解。

首先这个题目可以转化成能覆盖 $[1,n]$ 的区间的选择的方案数。

将区间按照左端点为第一关键字右端点为第二关键字排序，排序后按顺序设为 $l_i,r_i$。

设 $f_{i,j}$ 表示前 $i$ 个区间覆盖了 $[1,j]$ 的方案数。

转移的话分讨 $[l_i,r_i]$ 对 $j$ 是否有影响。

$$
f_{i,j} = 
\begin{cases}
2f_{i-1,j} & r_i < j \vee l_i >j \\

f_{i-1,j} & l_i \le j < r_i \\

f_{i-1,j} + \sum_{k=l_i}^{r_i} f_{i-1,k} & j=r_i

\end{cases}
$$

初始 $f_{0,1}=1$，使用一颗支持区间乘，单点加，求区间和的线段树优化即可。

```cpp
#include<bits/stdc++.h>
#define int long long
#define double long double
using namespace std;
const int N=2e5+10,mod=998244353;
int n,m,l[N],r[N];
inline int read(){
	char c=getchar();
	int f=1,ans=0;
	while(c<48||c>57) f=(c==45?f=-1:1),c=getchar();
	while(c>=48&&c<=57) ans=(ans<<1)+(ans<<3)+(c^48),c=getchar();
	return ans*f;
}
struct node{
	int l,r;
	bool operator <(const node &x){if (l==x.l) return r<x.r;return l<x.l;}
}a[N];
inline void add(int &x,int y){x=(x+y)%mod;}
int t[N<<2],mul[N<<2];
#define lc k<<1
#define rc k<<1|1
inline void pushdown(int k){
	if (mul[k]^1){
		int x=mul[k];
		t[lc]=t[lc]*x%mod;
		t[rc]=t[rc]*x%mod;
		mul[lc]=mul[lc]*x%mod;
		mul[rc]=mul[rc]*x%mod;
		mul[k]=1;
	}
} 
inline void pushup(int k){t[k]=(t[lc]+t[rc])%mod;}
void change(int k,int l,int r,int l1,int r1,int x){
	if (l1>r1) return ;
	if (l1<=l&&r1>=r){t[k]=t[k]*x%mod,mul[k]=mul[k]*x%mod;return ;}
	int mid=l+r>>1;pushdown(k);
	if (l1<=mid) change(lc,l,mid,l1,r1,x);if (r1>mid) change(rc,mid+1,r,l1,r1,x);
	pushup(k);
}
void change(int k,int l,int r,int x,int p){
	if (l==r){add(t[k],p);return ;}
	int mid=l+r>>1;pushdown(k);
	if (x<=mid) change(lc,l,mid,x,p);else change(rc,mid+1,r,x,p);
	pushup(k);
}
int ask(int k,int l,int r,int l1,int r1){
	if (l1<=l&&r1>=r) return t[k];
	int mid=l+r>>1,ans=0;pushdown(k);
	if (l1<=mid) add(ans,ask(lc,l,mid,l1,r1));if (r1>mid) add(ans,ask(rc,mid+1,r,l1,r1));
	return ans;
}
main(){
	n=read(),m=read();
	for (int i=1;i<=4*n;i++) mul[i]=1;
	for (int i=1;i<=m;i++) a[i]={read(),read()};
	sort(a+1,a+m+1);for (int i=1;i<=m;i++) l[i]=a[i].l,r[i]=a[i].r;
	change(1,1,n,1,1);
	for (int i=1;i<=m;i++){
		change(1,1,n,1,l[i]-1,2);
		change(1,1,n,r[i]+1,n,2);
		change(1,1,n,r[i],ask(1,1,n,l[i],r[i]));
	}
	cout <<ask(1,1,n,n,n)<<endl;
    return 0;
}
```

---

### 题解 7：AT_abc450_f Strongly Connected 2 题解

- 作者：Mr_RedStone（UID 766436）
- 发布时间：2026-03-22 09:00
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/5httkruv

## 思路

:::info[简要题意]
有一条有向边构成的从 $n$ 到 $1$ 的链，还有 $m$ 条**额外边**。从 $m$ 条边中删除若干条，求有多少不同的删除方案使得删除后的图仍是一张强连通图。
:::

显然本题中使图强连通等价于 $1$ 号点可以到达 $n$。对于边 $(u,v)$，若 $u<v$ 则称其为正向边，否则称为反向边。

观察数据范围发现 $X_i<Y_i$，说明**所有的 $m$ 条额外边都是正向边**，考虑进行 dp。原问题等价于计算有多少种合法选边方案，下文中统一称作**选边方案**。

令 $f_i$ 表示前 $i$ 个点，只考虑**两端点**都在 $[1,i]$ 中的所有**正向边和反向边**，只统计集合 $A_i$ 中的正向边的情况下，有多少种选边方案使得 $1$ 可以到达 $i$，其中 $A_i$ 表示两端点都在 $[1,i]$ 中的所有**正向边**。

根据定义可以得出如下转移，其中 $B_{j+1,1}$ 表示两端都在 $[j+1,i]$ 中的所有正向边：

$$
\begin{aligned}
f_1&=1
\\
f_i&=2^{|A_i|}-\sum_{j=1}^{i-1}f_j\cdot 2^{|B_{j+1,i}|}
\end{aligned}
$$

这个转移的含义是：用 $A_i$ 中的所有选边方案 $2^{|A_i|}$ 减去所有不能从 $1$ 到 $i$ 的选边方案。

:::info[为什么不合法方案数是这个]
假设仅考虑 $A_j$ 中的边，$1$ 所能到达的编号最大的节点是 $x$，则考虑反向边后，$1$ 一定能到达 $[1,x]$ 中所有的节点，但是不能到达 $x+1$ 或其他。

则原来的状态 $f_j$ 可以理解为：$x$ 恰好为 $j$ 时的合法方案数。此时 $[j+1,i]$ 中的边可以任意选，因为 $[1,j]$ 必定不可能到达 $[j+1,i]$，因此乘以 $2^{|B_{j+1,i}|}$。

再来看为什么不会算重，由于 $j\rightarrow j+1$，若希望 $x$ 为 $j+1$ 则至少需要添加一条从 $[1,j]$ 中能到达 $j+1$ 的边，因此这里的选边方案必定与之前 $f_j$ 中的所有方案都不同。
:::

直接处理显然是 $O(n^2)$ 的。

考虑如何维护 $A_i$，不难想到使用一个**优先队列**：当枚举到 $i$ 时将所有从 $i$ 出发的正向边扔进优先队列中，按终点编号大小升序排序，再取出优先队列中所有终点编号不超过 $i$ 的边加入 $A_i$。

对于一条加入 $A_i$ 的边 $(u,v)$，它会对所有满足 $1 \le j < u$ 的 $f_j$ 产生影响，使得其在被减去的时候值乘以 $2$。因此用线段树维护 $f$，支持区间和查询，区间乘法以及单点值修改即可。

## 代码

### [AC 记录](https://atcoder.jp/contests/abc450/submissions/74319840)

```cpp
#include<bits/stdc++.h>
using namespace std;
const int NR=2e5+5;
const int mod=998244353;
int n,m;
vector<int> g[NR];
int f2[NR];
struct Edge{
	int u,v;
	friend bool operator <(const Edge& a,const Edge& b){
		return a.v>b.v;
	}
};
struct Node{
	int l,r;
	int s=0,mul=1;
	friend Node operator +(const Node& a,const Node& b){
		Node c;
		c.l=min(a.l,b.l);
		c.r=max(a.r,b.r);
		c.s=(a.s+b.s)%mod;
		return c;
	}
}tr[4*NR];
void pushdown(int x){
	if(tr[x].mul==1) return;
	int l=x<<1,r=(x<<1)+1;
	tr[l].s=1ll*tr[l].s*tr[x].mul%mod;
	tr[l].mul=1ll*tr[l].mul*tr[x].mul%mod;
	tr[r].s=1ll*tr[r].s*tr[x].mul%mod;
	tr[r].mul=1ll*tr[r].mul*tr[x].mul%mod;
	tr[x].mul=1;
}
void build(int x,int l,int r){
	if(l==r){
		tr[x]={l,r,0,1};
		return;
	}
	int mid=(l+r)>>1;
	build(x<<1,l,mid);
	build((x<<1)+1,mid+1,r);
	tr[x]=tr[x<<1]+tr[(x<<1)+1];
}
void mul(int x,int l,int r,int k){
	if(r<tr[x].l||l>tr[x].r) return;
	if(l<=tr[x].l&&tr[x].r<=r){
		tr[x].s=1ll*tr[x].s*k%mod;
		tr[x].mul=1ll*tr[x].mul*k%mod;
		return;
	}
	pushdown(x);
	mul(x<<1,l,r,k);
	mul((x<<1)+1,l,r,k);
	tr[x]=tr[x<<1]+tr[(x<<1)+1];
}
void update(int x,int p,int k){
	if(tr[x].l==tr[x].r){
		tr[x].s=k;
		return;
	}
	pushdown(x);
	int mid=(tr[x].l+tr[x].r)>>1;
	if(p<=mid) update(x<<1,p,k);
	else update((x<<1)+1,p,k);
	tr[x]=tr[x<<1]+tr[(x<<1)+1];
}
Node query(int x,int l,int r){
	if(r<tr[x].l||l>tr[x].r) return {r,l,0,0};
	if(l<=tr[x].l&&tr[x].r<=r) return tr[x];
	pushdown(x);
	return query(x<<1,l,r)+query((x<<1)+1,l,r);
}

int main(){
	scanf("%d %d",&n,&m);
	f2[0]=1;
	for(int i=1;i<=m;i++){
		int u,v;
		scanf("%d %d",&u,&v);
		g[u].push_back(v);
		f2[i]=(f2[i-1]<<1)%mod;
	}
	priority_queue<Edge> q;
	int sum=0;
	build(1,1,n);
	for(int i=1;i<=n;i++){
		for(auto j:g[i]){
			q.push({i,j});
		}
		while(!q.empty()&&q.top().v<=i){
			if(q.top().u!=1) mul(1,1,q.top().u-1,2);
			sum++;
			q.pop();
		}
		if(i==1) update(1,i,1);
		else update(1,i,(f2[sum]+mod-query(1,1,i-1).s)%mod);
	}
	printf("%d",query(1,n,n).s);
	return 0;
}
```

---

### 题解 8：题解：AT_abc450_f [ABC450F] Strongly Connected 2

- 作者：hsy8116（UID 555056）
- 发布时间：2026-03-22 09:16
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/d6lefkek

首先考虑转化问题, 初始存在的边是 $i + 1 \rarr i$, 然后给定的边是 $x \rarr y \ (x \lt y)$. 

那么我们需要考虑整个图是一个强连通分量的条件是什么, 

初始边保证了我们可以从任意大编号的点走到比它编号小的点, 

那么我们的核心就是, 只要能够从 $1$ 点走到最大编号的点 $n$, 则可以从 $n$ 走回所有比它编号小的点, 图强连通. 

所以得到问题的转化, 从给定区间中选择几个, 使得被选择的区间的并为 $[1, n]$, 求选择方案数. 

所以, 我们令 `f[i][j]` 表示考虑前 $i$ 条边, 连续覆盖了 $[1, j]$ (即最远可达点为 $j$), 此时的方案数. 

然后意识到了, $f$ 需要在能够覆盖的最远点逐渐增大的过程中转移, 所以将边按照右端点从小到大排序. 

我们现在考虑转移, 要对当前边 $e_i = [l, r]$ 做转移: 

- 对 $j \lt l$, 这个边选不选不影响其最远可达点, $\displaystyle f_{i, j} = 2 \times f_{i - 1, j}$. 

- 对 $l \leqslant j \lt r$, 想要保持 $j$ 不向后, 只有一种可能, 不选 $i$, $\displaystyle f_{i, j} = f_{i - 1, j}$. 

- 对 $j = r$, 之前到达了 $[l, r]$ 的, 都可以通过选择 $i$ 到达 $r$, 或之前在 $r$ 的也可以不选, $\displaystyle f_{i, j} = \sum_{k = l}^{r} f_{i - 1, k} + f_{i - 1, j}$. 

- 对 $j \gt r$, 因为排序, 不会出现这种情况, 严谨考虑的话, $i$ 选不选, 不会影响这里的 $j$, $\displaystyle f_{i, j} = 2 \times f_{i - 1, j}$. 

所以我们就可以得到下面的暴力. 

```cpp
#include <iostream>
#include <cstdio>
#include <algorithm>
#include <cstring>
#include <cmath>
using namespace std;

const int NR = 2e5 + 10;
const long long mod = 998244353;

struct node
{
    int l, r;

    bool operator < (const node &b) const
    {
        return r < b.r;
    }
} a[NR];

long long f[1010][1010];

int main()
{
    int n, m;
    scanf("%d%d", &n, &m);
    for (int i = 1; i <= m; i ++)
    {
        scanf("%d%d", &a[i].l, &a[i].r);
    }
    sort(a + 1, a + m + 1);
    f[0][1] = 1;
    for (int i = 1; i <= m; i ++)
    {
        int l = a[i].l, r = a[i].r;
        long long sum = 0;
        for (int j = 1; j <= n; j ++)
        {
            if (j < l || j > r) f[i][j] = f[i - 1][j] * 2 % mod;
            else f[i][j] = f[i - 1][j];
            if (l <= j && j <= r) sum = (sum + f[i - 1][j]) % mod;
            if (j == r) f[i][j] = (f[i - 1][j] + sum) % mod;
        }
    }
    long long ans = f[m][n];
    printf("%lld\n", ans);
    return 0;
}
```

下一步, 我们再去考虑优化, 我们发现, 每次的转移是在相邻两个第一维之间发生的, 即 $i - 1 \rarr i$ 的转移. 

然后对于 $j \isin [1, l) \cup (r, n]$, 做 $f_{i - 1, j} \xrightarrow{\times 2} f_{i, j}$, 这是区间乘法. 

对于 $j \isin [l, r)$, 有 $f_{i - 1, j} \rarr f_{i, j}$, 不变. 

对于 $j = r$, 是 $\displaystyle \sum_{k = l}^{r} f_{i - 1, k} + f_{i - 1, j} \rarr f_{i, j}$, 这个是区间求和然后单点加. 

所以通过上面的分析, 我们可以使用线段树优化整体转移的方法, 

用线段树维护 $j$ 这维的值, 对每层在线段树上 $O(\log{n})$ 实现转移. 

总复杂度 $O(n \log{n})$. 

$Code$

```cpp
#include <iostream>
#include <cstdio>
#include <algorithm>
#include <cstring>
#include <cmath>
using namespace std;

const int NR = 2e5 + 10;
const long long mod = 998244353;

struct node
{
    int l, r;

    bool operator < (const node &b) const
    {
        return r < b.r;
    }
} a[NR];

long long f[NR];

struct Segment_Tree
{
    long long t[NR * 4];
    long long tag[NR * 4];

    int lc(int x) { return x << 1; }
    int rc(int x) { return x << 1 | 1; }

    void push_up(int x)
    {
        t[x] = (t[lc(x)] + t[rc(x)]) % mod;
    }

    void push_down(int x)
    {
        if (tag[x] != 1)
        {
            t[lc(x)] = (t[lc(x)] * tag[x]) % mod;
            tag[lc(x)] = (tag[lc(x)] * tag[x]) % mod;
            t[rc(x)] = (t[rc(x)] * tag[x]) % mod;
            tag[rc(x)] = (tag[rc(x)] * tag[x]) % mod;
            tag[x] = 1;
        }
    }

    void build(int x, int l, int r)
    {
        tag[x] = 1;
        if (l == r)
        {
            t[x] = f[l];
            return;
        }
        int mid = (l + r) >> 1;
        build(lc(x), l, mid);
        build(rc(x), mid + 1, r);
        push_up(x);
    }

    void multiply(int x, int l, int r, int ql, int qr, long long val)
    {
        if (ql > qr) return;
        if (ql <= l && r <= qr)
        {
            t[x] = (t[x] * val) % mod;
            tag[x] = (tag[x] * val) % mod;
            return;
        }
        int mid = (l + r) >> 1;
        push_down(x);
        if (ql <= mid) multiply(lc(x), l, mid, ql, qr, val);
        if (qr > mid) multiply(rc(x), mid + 1, r, ql, qr, val);
        push_up(x);
    }

    void modify(int x, int l, int r, int pos, long long val)
    {
        if (l == r)
        {
            t[x] = (t[x] + val) % mod;
            tag[x] = 1;
            return;
        }
        int mid = (l + r) >> 1;
        push_down(x);
        if (pos <= mid) modify(lc(x), l, mid, pos, val);
        else modify(rc(x), mid + 1, r, pos, val);
        push_up(x);
    }

    long long query(int x, int l, int r, int ql, int qr)
    {
        if (ql > qr) return 0;
        if (ql <= l && r <= qr)
        {
            return t[x];
        }
        int mid = (l + r) >> 1;
        push_down(x);
        long long res = 0;
        if (ql <= mid) res = (res + query(lc(x), l, mid, ql, qr)) % mod;
        if (qr > mid) res = (res + query(rc(x), mid + 1, r, ql, qr)) % mod;
        return res;
    }
} segt;

int main()
{
    int n, m;
    scanf("%d%d", &n, &m);
    for (int i = 1; i <= m; i ++)
    {
        scanf("%d%d", &a[i].l, &a[i].r);
    }
    sort(a + 1, a + m + 1);
    f[1] = 1;
    segt.build(1, 1, n);
    for (int i = 1; i <= m; i ++)
    {
        int l = a[i].l, r = a[i].r;
        long long sum = segt.query(1, 1, n, l, r);
        segt.modify(1, 1, n, r, sum);
        segt.multiply(1, 1, n, 1, l - 1, 2);
        segt.multiply(1, 1, n, r + 1, n, 2);
    }
    long long ans = segt.query(1, 1, n, n, n);
    printf("%lld\n", ans);
    return 0;
}
```

---

### 题解 9：题解：AT_abc450_f [ABC450F] Strongly Connected 2

- 作者：lw393（UID 1033990）
- 发布时间：2026-03-29 16:22
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/aaoh4k73

我们只需要考虑从 $1$ 号节点能走到的节点中编号最大的。

如果当前的走到的最远点为 $X$，一条边 $(U,V)$ 可以扩展走到的范围当且仅当 $X \in [U,V)$。

这样我们就可以对 $m$ 条可选边的起点排序，这样数数：

$f_{i,j}$ 表示前 $i$ 条边，最远点为 $j$ 的方案数。

那么有转移：

$$
f_{i,j} = \begin{cases}
  2f_{i-1,j} & j\notin [U,V] \\
  f_{i-1,j} & j\in [U,V)\\
  \sum_{k=U}^Vf_{i-1,j} & j=V
\end{cases}
$$

知道这是一个需要满足区间和区间乘单点赋值的数据结构，线段树简单实现。

---

### 题解 10：题解：AT_abc450_f [ABC450F] Strongly Connected 2

- 作者：A2_Zenith（UID 906856）
- 发布时间：2026-03-27 19:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gpqtksyy

设 $f_i$ 为保留 $1 \sim i$ 以及它们之间的边的答案。

对于 $f$ 的计算，我们考虑容斥。

总方案数就是由所有额外边选或不选而得来的。对于不合法方案数的计算，我们考虑第一条割边出现的位置。假设第一条割边是 $j \leftarrow j+1$，那么肯定要求 $1 \sim j$ 强联通，跨过这条边的不能选，包含在 $[j+1,i]$ 里面的边选或不选皆可。

于是我们考虑把 dp 式子写出来。

$$f_i=2^{\sum\limits[1 \le X_k < Y_k \le i]}-\sum\limits_{j=1}^{i-1}f_j2^{\sum[j < X_k < Y_k \le i]}$$

这里的限制类似二维数点。考虑实时维护一个 $x_i$，每次扫到一条额外边的终点，就将起点处的 $x_i$ 加一，并定义 $c$ 是 $x$ 的前缀和数组。这是一个扫描线状物。

然后我们发现，$Y_k \le i$ 的限制被自然满足了，限制变成了：

$$f_i=2^{c_i}-\sum\limits_{j=1}^{i-1}f_j2^{c_i-c_j}$$

亦即

$$f_i=2^{c_i}(1-\sum\limits_{j=1}^{i-1}f_j2^{-c_j})$$

维护 $f_j2^{-c_j}$，发现需要区间乘单点加。做完了。

```cpp
#include<bits/stdc++.h>
#define int long long
#define ull unsigned long long
#define i128 __int128_t
#define doub long double
#define PII pair<int,int>
#define fir first
#define sec second
#define lb(x) ((x)&(-(x)))
#define ctz __builtin_ctzll
#define clz __builtin_clzll
#define PC __builtin_popcountll
#define lc(p) ((p)<<1)
#define rc(p) ((p)<<1|1)
// #define endl '\n'
using namespace std;
const int N=2e5+7,mod=998244353;
int n,m;
vector<int> E[N];
struct SGT{
    struct Node{
        int Mul,Sum;
    }d[N<<2];
    inline void Calc(int p,int Mul){
        (d[p].Sum*=Mul)%=mod;
        (d[p].Mul*=Mul)%=mod;
    }
    inline void pd(int p){
        if(d[p].Mul==1)return;
        Calc(lc(p),d[p].Mul);Calc(rc(p),d[p].Mul);
        d[p].Mul=1;
    }
    inline void pu(int p){d[p].Sum=(d[lc(p)].Sum+d[rc(p)].Sum)%mod;}
    inline void Build(int p,int l,int r){
        d[p].Mul=1;
        if(l==r){
            d[p].Sum=(l==1?1:0);
            return;
        }
        int mid=l+r>>1;
        Build(lc(p),l,mid);Build(rc(p),mid+1,r);
        pu(p);
    }
    inline void M(int p,int l,int r,int L,int R,int Mul){
        if(L<=l&&r<=R)return void(Calc(p,Mul));
        int mid=l+r>>1;pd(p);
        if(L<=mid)M(lc(p),l,mid,L,R,Mul);
        if(R>mid)M(rc(p),mid+1,r,L,R,Mul);
        pu(p);
    }
    inline void Add(int p,int l,int r,int x,int dt){
        if(l==r)return void((d[p].Sum+=dt)%=mod);
        int mid=l+r>>1;pd(p);
        (x<=mid?Add(lc(p),l,mid,x,dt):Add(rc(p),mid+1,r,x,dt));
        pu(p);
    }
    inline int Qry(int p,int l,int r,int x){
        if(l==r)return d[p].Sum;
        int mid=l+r>>1;pd(p);
        return (x<=mid?Qry(lc(p),l,mid,x):Qry(rc(p),mid+1,r,x));
    }
}T;
inline int qpow(int a,int b){
    int Ans=1;
    while(b){
        if(b&1)Ans=Ans*a%mod;
        a=a*a%mod;b>>=1;
    }return Ans;
}
int f[N];
signed main(){ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
    #ifndef ONLINE_JUDGE
    freopen("1.in","r",stdin);
    freopen("1.out","w",stdout);
    #endif
    cin>>n>>m;
    for(int i=1;i<=m;i++){
        int x,y;
        cin>>x>>y;
        E[y].push_back(x);
    }
    f[1]=1;
    T.Build(1,1,n);
    int S=0;
    for(int i=2;i<=n;i++){
        S+=E[i].size();
        for(auto x:E[i])T.M(1,1,n,x,i,mod+1>>1);
        int P=T.d[1].Sum;
        f[i]=(mod+1-P)*qpow(2,S)%mod;
        T.Add(1,1,n,i,f[i]*qpow(2,mod-1-S)%mod);
    }
    cout<<f[n]<<endl;
    return 0;
}
```

---

### 题解 11：题解：AT_abc450_f [ABC450F] Strongly Connected 2

- 作者：liangliang517（UID 1005779）
- 发布时间：2026-03-23 22:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tvzseiq6

## 思路
由于对于 $i \in \left [ 1,n - 1 \right ]$，有 $i + 1$ 向 $i$ 的边。所以对于任意点，它一定可以到达编号比它小的点。那么我们就要保证每个点都可以到达所有编号比它大的点。那么只要当前点可以到达编号为 $n$ 的点，那么它一定就可以到达所有比它大的点。

那么我们要知道，只要每个点（除了编号为 $n$ 的点外）都可以到达一个编号比它大的点，那么所有点就一定可以到达编号为 $n$ 的点。那么对于一条从顶点 $l$ 指向顶点 $r$ 的边（$l < r$）。那么编号为 $l$ 到 $r - 1$ 的点都可以到达顶点 $r$。所以我们可以把一条从顶点 $l$ 指向顶点 $r$ 的边（$l < r$）看成一个左端点为 $l$ 右端点为 $r - 1$ 的区间，则我们就要输出有多少种选择区间的方案使得这些区间能覆盖 $1$ 到 $n - 1$ 中所有的点。

那么这个问题我们就可以用 dp 来解决。我们设 $a_i$ 代表有多少种选择区间的方案使得这些区间能覆盖 $1$ 到 $i$ 中所有的点。我们将这些区间按左端点从小到大排序。当我们枚举到一个区间时，我们设当前区间的左端点为 $l$，当前区间的右端点时 $r$。此时要分两种情况。1.当 $i < l - 1$或 $i > r$时，将 $a_i \times 2$。2.当 $i = r$时，$a_i + \sum_{i=l - 1}^{r - 1} a_i$。对于其他情况 $a_i$ 不变。（特别地 $a_0 = 1$）

那么我们发现这个 dp 可以用线段树进行优化，得以通过此题。
## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
struct interval{
	long long l,r;
}a[200010];
struct modifiedinterval{
	long long l,r,z,z2;
}b[800010];
long long n,m,mod=998244353,q,p,num;
void build(long long number,long long l,long long r){
	b[number].l=l,b[number].r=r,b[number].z=0,b[number].z2=1;
	if(l==r) return;
	long long u=(l+r)/2;
	build(number*2,l,u);
	build(number*2+1,u+1,r);
	return;
}
void modify1(long long number,long long l,long long r){
	if(b[number].l==l&&b[number].r==r){
		b[number].z=(b[number].z*2)%mod;
		b[number].z2=(b[number].z2*2)%mod;
		return;
	}
	b[number*2].z=(b[number*2].z*b[number].z2)%mod;
	b[number*2].z2=(b[number*2].z2*b[number].z2)%mod;
	b[number*2+1].z=(b[number*2+1].z*b[number].z2)%mod;
	b[number*2+1].z2=(b[number*2+1].z2*b[number].z2)%mod;
	b[number].z2=1;
	long long u=(b[number].l+b[number].r)/2;
	if(r<=u) modify1(number*2,l,r);
	else if(l>u) modify1(number*2+1,l,r);
	else{
		modify1(number*2,l,u);
		modify1(number*2+1,u+1,r);
	}
	b[number].z=(b[number*2].z+b[number*2+1].z)%mod;
	return;
}
void modify2(long long number,long long l,long long add){
	if(b[number].l==l&&b[number].r==l){
		b[number].z=(b[number].z+add)%mod;
		return;
	}
	b[number*2].z=(b[number*2].z*b[number].z2)%mod;
	b[number*2].z2=(b[number*2].z2*b[number].z2)%mod;
	b[number*2+1].z=(b[number*2+1].z*b[number].z2)%mod;
	b[number*2+1].z2=(b[number*2+1].z2*b[number].z2)%mod;
	b[number].z2=1;
	long long u=(b[number].l+b[number].r)/2;
	if(l<=u) modify2(number*2,l,add);
	else modify2(number*2+1,l,add);
	b[number].z=(b[number*2].z+b[number*2+1].z)%mod;
	return;
}
long long query(long long number,long long l,long long r){
	if(b[number].l==l&&b[number].r==r){
		return b[number].z;
	}
	b[number*2].z=(b[number*2].z*b[number].z2)%mod;
	b[number*2].z2=(b[number*2].z2*b[number].z2)%mod;
	b[number*2+1].z=(b[number*2+1].z*b[number].z2)%mod;
	b[number*2+1].z2=(b[number*2+1].z2*b[number].z2)%mod;
	b[number].z2=1;
	long long u=(b[number].l+b[number].r)/2;
	if(r<=u) return query(number*2,l,r);
	else if(l>u) return query(number*2+1,l,r);
	else return (query(number*2,l,u)+query(number*2+1,u+1,r))%mod;
}
bool cmp(interval shu1,interval shu2){
	return shu1.l<shu2.l;
}
int main(  ){
	cin>>n>>m;
	for(int i=1;i<=m;i++){
		cin>>q>>p;
		if(q>p) continue;
		a[++num].l=q+1,a[num].r=p;
	}
	sort(a+1,a+num+1,cmp);
	build(1,1,n);
	modify2(1,1,1);
	for(int i=1;i<=num;i++){
		modify2(1,a[i].r,query(1,a[i].l-1,a[i].r));
		if(a[i].l-2>=1) modify1(1,1,a[i].l-2);
		if(a[i].r+1<=n) modify1(1,a[i].r+1,n);
	}
	cout<<query(1,n,n)<<endl;
	return 0;
}
```

---

### 题解 12：题解：AT_abc450_f [ABC450F] Strongly Connected 2

- 作者：lzdll（UID 925129）
- 发布时间：2026-03-23 22:19
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/usz3srx0

## 问题转化

首先把图上的问题转化到序列上，然后就变成了求从 $m$ 条线段中选出一些来，使得他们能够覆盖 $[1,n]$ 的方案数。

## 做法

我赛时是这么想的：设计 $dp_i$ 表示 $[1,i]$ 全被覆盖的方案数，然后按照 $r$ 把线段排序，每次先将 $dp_r$ 乘 $2$ 表示不选这条线段。然后遍历 $j\in [l,r)$，把 $dp_j\times 2^{cnt}$ 加到 $dp_r$ 上。其中 $cnt$ 是左右端点都在 $[l+1,r]$ 的线段个数，这些线段可以随便选。从 $l+1$ 开始是为了不算重。

::::info[Code]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=200005,mod=998244353;
int n,m,dp[N];
struct node {
	int l,r;
} a[N];
bool cmp(node A,node B) {
	return A.r<B.r;
}
int ksm(int a,int b){
	int res=1;
	while(b){
		if(b&1) res=res*a%mod;
		a=a*a%mod;
		b>>=1;
	}
	return res;
}
signed main() {
	std::ios::sync_with_stdio(0),cin.tie(0);
	cin>>n>>m;
	for(int i=1; i<=m; ++i) {
		cin>>a[i].l>>a[i].r;
	}
	sort(a+1,a+1+m,cmp);
	dp[1]=1;
	for(int i=1; i<=m; ++i) {
		int l=a[i].l,r=a[i].r;
		dp[r]=dp[r]*2%mod;
		for(int j=l;j<r;++j){
			int cnt=0;
			for(int k=1;k<i;++k){
				if(a[k].l>j&&a[k].r<=r) ++cnt;
			}
			dp[r]=(dp[r]+dp[j]*ksm(2,cnt)%mod)%mod;
		}
	}
	cout<<dp[n];
	return 0;
}
```
::::

然后发现这是一个三次方的做法且不好优化。可能很多人都像我这样被卡住了。

然后我们考虑换一个思路，这里三次方是因为每个线段都要**往前**遍历，所以我们考虑按照 $l$ 排序然后刷表。

设计的状态是一样的，但是每一次遍历 $j\in[l,r]$，把这一部分的 $dp_j$ 加上 $dp_l$，表示使用这条线段，就多了 $dp_l$ 种方案。对于 $j\in[r+1,n]$，把 $dp_j$ 乘以二，因为该线段对这一部分没有影响，用不用都行。

然后我们写出这样一份代码：

::::info[code]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=200005,mod=998244353;
int n,m,dp[N];
struct node {
	int l,r;
} a[N];
bool cmp(node A,node B) {
	return A.l<B.l;
}
signed main() {
	std::ios::sync_with_stdio(0),cin.tie(0);
	cin>>n>>m;
	for(int i=1; i<=m; ++i) {
		cin>>a[i].l>>a[i].r;
	}
	sort(a+1,a+1+m,cmp);
	dp[1]=1;
	for(int i=1; i<=m; ++i) {
		int l=a[i].l,r=a[i].r,x=dp[l];
		for(int j=l;j<=r;++j){
			dp[j]=(dp[j]+x)%mod;
		}
		for(int j=r+1;j<=n;++j){
			dp[j]=dp[j]*2%mod;
		}
	}
	cout<<dp[n];
	return 0;
}
```
::::

注意到这个东西直接使用线段树优化即可，需要区间加，区间乘，单点查。

这样本题就完成了。

::::success[AC 代码]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=200005,mod=998244353;
int n,m,dp[N];
struct node {
	int l,r;
} a[N];
bool cmp(node A,node B) {
	return A.l<B.l;
}
#define lo (nw<<1)
#define ro (nw<<1|1)
#define md ((l+r)>>1)
struct Seg {
	int sum,siz,la,lm;
} t[N<<2];
void update(int nw) {
	t[nw].sum=(t[lo].sum+t[ro].sum)%mod;
}
void mkad(int nw,int k) {
	t[nw].la=(t[nw].la+k)%mod;
	t[nw].sum=(t[nw].sum+k)%mod;
}
void mkml(int nw,int k) {
	t[nw].lm=t[nw].lm*k%mod;
	t[nw].la=t[nw].la*k%mod;
	t[nw].sum=t[nw].sum*k%mod;
}
void pushdown(int nw) {
	if(t[nw].lm!=1) {
		mkml(lo,t[nw].lm);
		mkml(ro,t[nw].lm);
		t[nw].lm=1;
	}
	if(t[nw].la!=0) {
		mkad(lo,t[nw].la);
		mkad(ro,t[nw].la);
		t[nw].la=0;
	}
}
void build(int nw,int l,int r) {
	t[nw].lm=1;
	if(l==r) {
		t[nw].siz=1;
		t[nw].sum=(l==1);
		return ;
	}
	build(lo,l,md);
	build(ro,md+1,r);
	t[nw].siz=t[lo].siz+t[ro].siz;
	update(nw);
}
void add(int nw,int l,int r,int x,int y,int k) {
	if(x<=l&&r<=y) {
		mkad(nw,k);
		return ;
	}
	pushdown(nw);
	if(x<=md) add(lo,l,md,x,y,k);
	if(y>md) add(ro,md+1,r,x,y,k);
	update(nw);
}
void mul(int nw,int l,int r,int x,int y) {
	if(x<=l&&r<=y) {
		mkml(nw,2);
		return ;
	}
	pushdown(nw);
	if(x<=md) mul(lo,l,md,x,y);
	if(y>md) mul(ro,md+1,r,x,y);
	update(nw);
}
int ask(int nw,int l,int r,int x) {
	if(l==r) return t[nw].sum;
	pushdown(nw);
	if(x<=md) return ask(lo,l,md,x);
	else return ask(ro,md+1,r,x);
}
signed main() {
	std::ios::sync_with_stdio(0),cin.tie(0);
	cin>>n>>m;
	for(int i=1; i<=m; ++i) {
		cin>>a[i].l>>a[i].r;
	}
	sort(a+1,a+1+m,cmp);
	build(1,1,n);
	for(int i=1; i<=m; ++i) {
		int l=a[i].l,r=a[i].r,x=ask(1,1,n,l);
		add(1,1,n,l,r,x);
		if(r+1<=n) mul(1,1,n,r+1,n);
	}
	cout<<ask(1,1,n,n);
	return 0;
}
```
::::

---

### 题解 13：题解：AT_abc450_f [ABC450F] Strongly Connected 2

- 作者：hlb44（UID 1027430）
- 发布时间：2026-03-22 12:58
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2ag5rjxi

定义 $dp_i$ 表示从节点 $1$ 到达节点 $i$ 的合法路径总方案数。

我们设点 $i$ 有 $k$ 条入边，起点为 $x_1$ 到 $x_k$。

能够发现一条到达 $i$ 的路径，必须恰好选择一条入边进入 $i$，且其他入边可以任意选或者不选。

我们选 $x_j \to i$ 这条边，其余 $k-1$ 条入边任意选择，方案数为 $2^{k-1}$。但每条边独立，因此选 $x_j$ 时，剩下 $k-j$ 条边任意选。

因此得到转移方程：$dp_i = \sum_{j=1}^{k} dp_{x_j} \times 2^{k-j}$。

现在将所有入边起点排序得到 $ x_1 < x_2 < \dots < x_k $。

对于连续一段区间 $ [l,r] $，里面所有点的系数相同，我们可以用线段树进行区间求和与区间乘法，将暴力优化。

预处理 $ qp_i = 2^i \bmod 998244353 $，按分段处理区间贡献：
$dp_i = \sum_{l=1}^{i-1} dp_l \times ( qp_k - qp_{c_l} )$。
其中 $ c_l $ 表示值不超过 $ l $ 的入边数量。

答案为 $dp_n$。

代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define fo(i,begin,end) for(int i=begin;i<=end;i++)
#define ls u<<1
#define rs u<<1|1
#define mid ((l+r)>>1)
const int N=2e5+5,mod=998244353;
int n,m,qp[N*2],x,y,len,orz,cnt,sum,l,r,key;
vector<int> v[N];
struct tree {
	int tr[N*4],lz[N*4];
	void bd(int u,int l,int r) {lz[u]=1;if(l==r) return;bd(ls,l,mid),bd(rs,mid+1,r);}
	void pd(int u) {if(lz[u]!=1) {tr[ls]=tr[ls]*lz[u]%mod,tr[rs]=tr[rs]*lz[u]%mod;lz[ls]=lz[ls]*lz[u]%mod,lz[rs]=lz[rs]*lz[u]%mod;lz[u]=1;}}
	void upd(int u,int l,int r,int p,int x) {if(l==r) return tr[u]=x,void();pd(u);if(p<=mid) upd(ls,l,mid,p,x);else upd(rs,mid+1,r,p,x);tr[u]=(tr[ls]+tr[rs])%mod;}
	void mul(int u,int l,int r,int ql,int qr,int x) {if(ql<=l&&r<=qr) return tr[u]=tr[u]*x%mod,lz[u]=lz[u]*x%mod,void();pd(u);if(ql<=mid) mul(ls,l,mid,ql,qr,x);if(qr>mid) mul(rs,mid+1,r,ql,qr,x);tr[u]=(tr[ls]+tr[rs])%mod;}
	int qry(int u,int l,int r,int ql,int qr) {if(ql<=l&&r<=qr) return tr[u];pd(u);int res=0;if(ql<=mid) res+=qry(ls,l,mid,ql,qr);if(qr>mid) res+=qry(rs,mid+1,r,ql,qr);return res%mod;}
} T;
signed main() {
	cin>>n>>m,qp[0]=1;
	fo(i,1,m) cin>>x>>y,v[y].push_back(x),qp[i]=qp[i-1]*2%mod;
	T.bd(1,1,n),T.upd(1,1,n,1,1);
	fo(i,2,n) {
		auto &a=v[i];
		sort(a.begin(),a.end()),len=a.size(),orz=1,cnt=sum=0;
		for(int s:a) {
			if(s>orz) l=orz,r=s-1,key=T.qry(1,1,n,l,r),sum=(sum+key*(qp[len]-qp[len-cnt]+mod)%mod)%mod,T.mul(1,1,n,l,r,qp[len-cnt]);
			orz=s,cnt++;
		}
		if(orz<=i-1) l=orz,r=i-1,key=T.qry(1,1,n,l,r),sum=(sum+key*(qp[len]-qp[len-cnt]+mod)%mod)%mod,T.mul(1,1,n,l,r,qp[len-cnt]);
		T.upd(1,1,n,i,sum);
	}
	cout<<T.qry(1,1,n,n,n);
	return 0;
}
```

---

### 题解 14：题解：AT_abc450_f [ABC450F] Strongly Connected 2

- 作者：eXquisite_crYstalZ（UID 551673）
- 发布时间：2026-03-21 21:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/csjx74f1

名次终于进了一次一千了，感动。

但是 Perf 极限地没上金，愤怒。

以下部分为了更好描述，规定点 $1$ 在最左边，点 $n$ 在最右边。

这题可以随意从编号大的点到编号小的点，所以只需要记录从点 $1$ 开始最右侧能到哪个点即可。

显然我们可以列出来一个 $O(nm)$ 的动态规划，$f_{i,j}$ 表示处理完了前 $i$ 条边，点 $1$ 最远能到点 $j$ 的方案数。初值设为 $f_{0,1}=1$，转移是这样的：

$$f_{i,\max(j,Y_i)} \gets f_{i,\max(j,Y_i)}+[j\ge X_i]f_{i-1,j}$$

$$f_{i,j} \gets f_{i,j}+f_{i-1,j}$$

不过直接这么做有点问题，我们需要先对边排序，这里我们只需要按 $X_i$ 为第一关键字排序即可。因为任意一种选边方案，真正起作用的边，总可以按左端点 $X_i$ 非降的顺序使用。

可以这么想，这种顺序只会在以下情况下出现问题：$X_i \le X_j$ 且需要先选边 $j$ 才能选边 $i$。然而因为 $X_i \le X_j$，只要能选边 $j$ 则一定能选边 $i$。所以这种情况不存在。

现在需要优化复杂度。第二种转移很简单，相当于什么都没有改变，所以我们考虑在单个数组上不断对自己做第一种转移，即：

$$f_{\max(j,Y_i)} \gets f_{\max(j,Y_i)}+[j\ge X_i]f_{j}$$

这个式子可以拆成：

$$f_{Y_i} \gets f_{Y_i} + \sum_{j=X_i}^{Y_i} f_j$$

$$f_{j} \gets f_{j} \times 2 \quad \text{if } j>Y_i$$

这些操作（单点加，区间乘法，区间和）显然线段树都能实现，就是[P3373](https://www.luogu.com.cn/problem/P3373)支持的操作。

代码：

```cpp
#include <cstdio>
#include <iostream>
#include <cstring>
#include <algorithm>

using namespace std;

typedef long long LL;

const int N = 200010;
const int MOD = 998244353;

int n, m;
struct Seg{
    int l, r;
    bool operator< (const Seg &B) const {
        if(l == B.l) return r < B.r;
        return l < B.l;
    }
}a[N];
struct Node{
    int l, r;
    int sum, add, mul;
}tr[N * 4];

void pushup(int u){
    tr[u].sum = (tr[u << 1].sum + tr[u << 1 | 1].sum) % MOD;
}

void evaldown(Node &t, int add, int mul){
    t.sum = ((LL)t.sum * mul + (LL)(t.r - t.l + 1) * add) % MOD;
    t.mul = (LL)t.mul * mul % MOD;
    t.add = ((LL)t.add * mul + add) % MOD;
}

void pushdown(int u){
    evaldown(tr[u << 1], tr[u].add, tr[u].mul);
    evaldown(tr[u << 1 | 1], tr[u].add, tr[u].mul);
    tr[u].add = 0, tr[u].mul = 1;
}

void build(int u, int l, int r){
    if(l == r) tr[u] = {l, r, (l == 1), 0, 1};
    else{
        tr[u] = {l, r, 0, 0, 1};
        int mid = l + r >> 1;
        build(u << 1, l, mid), build(u << 1 | 1, mid + 1, r);
        pushup(u);
    }
}

void modify(int u, int l, int r, int add, int mul){
    if(tr[u].l >= l && tr[u].r <= r) evaldown(tr[u], add, mul);
    else{
        pushdown(u);
        int mid = tr[u].l + tr[u].r >> 1;
        if(l <= mid) modify(u << 1, l, r, add, mul);
        if(r > mid) modify(u << 1 | 1, l, r, add, mul);
        pushup(u);
    }
}

int query(int u, int l, int r){
    if(tr[u].l >= l && tr[u].r <= r) return tr[u].sum;
    pushdown(u);
    int mid = tr[u].l + tr[u].r >> 1;
    int sum = 0;
    if(l <= mid) sum = query(u << 1, l, r);
    if(r > mid) sum = (sum + query(u << 1 | 1, l, r)) % MOD;
    return sum;
}

int main(){
    scanf("%d%d", &n, &m);
    for(int i = 1; i <= m; i++)
        scanf("%d%d", &a[i].l, &a[i].r);
    sort(a + 1, a + m + 1);
    build(1, 1, n);
    for(int i = 1; i <= m; i++){
        int l = a[i].l, r = a[i].r;
        int add = query(1, l, r);
        modify(1, r, r, add, 1);
        if(r < n) modify(1, r + 1, n, 0, 2);
    }
    printf("%d\n", query(1, n, n));
    return 0;
}
```

---

### 题解 15：题解：AT_abc450_f [ABC450F] Strongly Connected 2

- 作者：Leicx（UID 536322）
- 发布时间：2026-03-22 13:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/a61bqdkd

### 简述题意

给你一个有 $n + m - 1$ 条边的有向图，其中有 $n - 1$ 条是 $(i, i - 1)(2 \le i \le n)$，其余 $m$ 条会给出，且满足这 $m$ 条边中的 $(u_i, v_i)$，有 $u_i < v_i$，问删去 $m$ 条边的 $2^m$ 中选法中，有多少满足删后的图是强连通的，答案对 $998244353$ 取模。

### 解题思路

由于存在一条从 $n$ 到 $1$ 的链，图强连通只需满足存在一条路径，从 $1$ 出发可以到达 $n$，题目就转化为了求有多少边集满足能从 $1$ 走到 $n$。

假设当前选的边可以覆盖点 $[1, k]$（覆盖可以理解为这些点强连通），若新加的一条边 $(u, v)$，若满足 $u \le k$ 和 $v > k$，则加入这条边后的覆盖范围变为 $[1, v]$，证明是显然的，不多赘述。

考虑 $dp$，设 $dp_i$ 表示只考虑 $v \le i$ 的边，能覆盖 $[1, i]$ 的方案数，记 $cnt_i$ 为 $v \le i$ 的总边数，$R_{i, j}$ 为 $u > i, v \le j$ 的边数，可以得到转移

$$
dp_i = 2 ^ {cnt_i} - \sum_{j = 1}^{i - 1}{dp_j \times 2 ^ {R_{j, i}}}
$$

我们再记 $L_{i, j}$ 表示 $u \le i, v \le j$ 的边数，不难发现 

$$
R_{i, j} = \frac{L_{i, j}}{2 ^ {cnt_j}} 
$$ 

于是原式子可写为

$$
dp_i = 2 ^ {cnt_i} \left(1 - \sum_{j = 1}^{i - 1}{\frac{dp_j}{2 ^ {L_{j, i}}}} \right)
$$

答案为 $dp_n$ ，时间复杂度 $O(n^2)$ ，考虑优化。

发现 $L_{i,j}$ 是 $L_{i, j - 1}$ 加上 $v = j, u \le i$ 的边数，记 $S = \sum_{j = 1}^{i - 1}{\frac{dp_j}{2 ^ {L_{j, i}}}}$，假设已知上一个 $S$，对于每条 $v = i$ 的边，我们只需把 $j \ge u$ 的项乘上 $\frac{1}{2}$ 即可更新贡献，计算 $dp_i$ 后再将 $dp_i$ 计入贡献。区间乘、单点加、求区间和，可以用线段树维护。

具体实现，先便利 $v = i$ 的每条边，对区间 $[u, i - 1] \times \frac{1}2$ ，然后查询 $[1, i - 1]$ 计算 $dp_i$，再加入 $dp_i$ 值到点 $i$ 即可。

由于每条边只会遍历一次，所以时间复杂度为 $O(n \log n)$。

---

### 题解 16：题解：AT_abc450_f [ABC450F] Strongly Connected 2

- 作者：Re_FYCCCCTA（UID 923403）
- 发布时间：2026-03-22 13:08
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ulx19ngf

[AT_abc450_f Strongly Connected 2](https://atcoder.jp/contests/abc450/tasks/abc450_f)

---

考虑边 $u\rightarrow v(u<v)$ 的贡献：会发现这条边实际上让 $[u,v]$ 内的所有点组成了一个强连通分量。于是题目就转化为给若干条线段，问选出若干条线段使得它覆盖区间的每个**空隙**的方案数。

考虑 dp，将线段按照左端点升序排序，设 $f_{i,r}$ 表示考虑前 $i$ 条线段且最大覆盖到点 $r$ 的方案数，则有转移

$$f_{i,r}=\begin{cases}
2f_{i-1,r} & r<u_i~\mathrm{or}~ r>v_i\\
f_{i-1,r} & u_i\le r<v_i\\
f_{i-1,r}+\sum_{j=u_i}^{v_i}f_{i-1,j} & r=v_i\\
\end{cases}$$

滚动数组，会发现每次转移需要区间 $\times 2$，区间求和，单点加，线段树维护即可。

---

:::success[代码]
```cpp
#include <bits/stdc++.h>
using namespace std;
using ll=long long;
#define FOR(i,a,b) for(int i=(a),EEE##i=(b); i<=EEE##i; i++)
#define REV(i,a,b) for(int i=(a),EEE##i=(b); i>=EEE##i; i--)
#define CLOSE_TIE ios::sync_with_stdio(0); cin.tie(0); cout.tie(0);
#define psbk push_back
#define endl '\n'
template <typename T>
void _outval(string s,int p,const T &t){cerr<<s.substr(p,s.length()-p)<<'='<<t<<endl; }
template <typename T, typename... Args>
void _outval(string s,int p,const T &t,const Args &...rest){
    string n; while(s[p]!=',') n+=s[p++]; cerr<<n<<'='<<t<<", ";
    _outval(s,p+1,rest...);}
#define outval(...) _outval(#__VA_ARGS__,0,__VA_ARGS__)
#define outarr(aaa,be,ed)\
{cerr<<(#aaa)<<": ";\
FOR(iii,be,ed)cerr<<'['<<iii<<"]="<<aaa[iii]<<", "; cerr<<endl;}
const int N=2e5+5;
const ll mod=998244353;
int n,m;
struct S{int l,r;}a[N];
struct SGT{
    #define ls (p<<1)
    #define rs (p<<1|1)
    #define mid ((l+r)>>1)
    ll t[N<<2],tag[N<<2];
    void init(){FOR(i,1,n<<2) tag[i]=1;}
    inline void pushUp(int p){t[p]=(t[ls]+t[rs])%mod;}
    inline void addTag(int p,ll d){t[p]=t[p]*d%mod; tag[p]=tag[p]*d%mod;}
    inline void pushDown(int p){
        if(tag[p]!=1){
            addTag(ls,tag[p]);
            addTag(rs,tag[p]);
            tag[p]=1;
        }
    }
    void update1(int p,int l,int r,int x,int y,ll k){
        if(x>y) return;
        if(x<=l&&r<=y) return addTag(p,k),void();
        pushDown(p);
        if(x<=mid) update1(ls,l,mid,x,y,k);
        if(y>mid) update1(rs,mid+1,r,x,y,k);
        pushUp(p);
    }
    void updateP(int p,int l,int r,int x,ll k){
        if(l==r) return t[p]=(t[p]+k)%mod,void();
        pushDown(p);
        if(x<=mid) updateP(ls,l,mid,x,k);
        else updateP(rs,mid+1,r,x,k);
        pushUp(p);
    }
    ll query(int p,int l,int r,int x,int y){
        if(x<=l&&r<=y) return t[p];
        ll res=0;
        pushDown(p);
        if(x<=mid) res=(res+query(ls,l,mid,x,y))%mod;
        if(y>mid) res=(res+query(rs,mid+1,r,x,y))%mod;
        return res;
    }
}T;
int main(){
    CLOSE_TIE
    cin>>n>>m;
    FOR(i,1,m) cin>>a[i].l>>a[i].r;
    sort(a+1,a+m+1,[](S a,S b){return a.l==b.l?a.r<b.r:a.l<b.l;});
    T.init();
    T.updateP(1,1,n,1,1ll);
    FOR(i,1,m){
        int L=a[i].l,R=a[i].r;
        ll cur=T.query(1,1,n,L,R);
        T.update1(1,1,n,1,L-1,2ll);
        T.updateP(1,1,n,R,cur);
        T.update1(1,1,n,R+1,n,2ll);
    }
    ll ans=T.query(1,1,n,n,n);
    cout<<ans<<endl;
    return 0;
}
```
:::

---

### 题解 17：题解：AT_abc450_f [ABC450F] Strongly Connected 2

- 作者：int4399（UID 977901）
- 发布时间：2026-03-22 08:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/fvbvho76

我被容斥假做法卡了 1h。

题目容易转化成用 $[x_i,y_i)$ 完全覆盖 $[1,n)$ 的方案。

我们设 $f_{i,j}$ 表示用前 $i$ 条线段覆盖 $[1,j]$ 的方案数，把线段按左端点排序，转移有：

对当前线段 $i$：

- 若 $j<x_i$，由于 $x$ 单增，始终有一段覆盖不了，对答案贡献为 $0$，不用管。
- 若 $j\in [x_i,y_i)$，当前想恰覆盖到 $j$ 不能选该线段，有 $f_{i,j}=f_{i-1,j}$。
- 若 $j=y_i$，选完该线段合法，有 $f_{i,j}=f_{i-1,j}+\sum\limits_{k=x_i}^{y_i} f_{i-1,k}$。
- 若 $j>y_i$，该线段无影响，随便，$f_{i,j}=2f_{i-1,j}$。

观察所有操作，维护区间乘 $2$，查区间和，单点改即可，复杂度 $O(n\log n)$。

---

### 题解 18：题解：AT_abc450_f [ABC450F] Strongly Connected 2

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-03-30 20:51
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/r07ly7a9

这个题赛时差点做出来了，可惜最后发现漏了个细节导致伪了。

## 思路
一眼感觉像个 DP，但是数据范围太大，考虑使用 ds 优化。

设 $dp_i$ 表示使得 $1$ 至 $i$ 这些点连通的方案数。一条边 $(u,v)$ 可以拓展 $[u,v)$ 区间内的任何数至 $v$，对于 $[1,u)$ 的部分选或不选没有影响，相当于方案数翻倍。

转移方程大概是这样的：
$$dp_i = \begin{cases}
2 \times olddp_i & i \in [1,u) \\
olddp_i & i \in [u,v) \\
\sum_{j=u}^{v} olddp_j & i = v \\
0 & i > v
\end{cases}$$

为了保证统计时不会统计到还没有计算的部分，要先将所有边按 $y$ 升序排序。

上面的 DP 直接用线段树维护就可以了。

## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
using ll = long long;
constexpr ll MOD = 998244353;
struct edge
{
	int x,y;
	bool operator<(const edge& oth) const
	{
		return y < oth.y;
	}
}g[200007];
int n,m;
struct SegTree
{
	ll tree[524295];
	ll lazy[524295];
	#define ls (p<<1)
	#define rs ((p<<1)|1)
	inline void push_up(int p)
	{
		tree[p] = (tree[ls] + tree[rs]) % MOD;
	}
	void build(int l,int r,int p)
	{
		lazy[p] = 1;//注意乘1相当于不变
		if(l==r)
		{
			tree[p] = (l == 1);
			return;
		}
		int mid = (l+r) >> 1;
		build(l,mid,ls);
		build(mid+1,r,rs);
		push_up(p);
	}
	inline void push_down(int l,int r,int p)
	{
		if(lazy[p]==1)
			return;
		tree[ls] = tree[ls] * lazy[p] % MOD;
		lazy[ls] = lazy[ls] * lazy[p] % MOD;
		tree[rs] = tree[rs] * lazy[p] % MOD;
		lazy[rs] = lazy[rs] * lazy[p] % MOD;
		lazy[p] = 1;
	}
	void mul(int s,int e,ll d,int l,int r,int p)
	{
		if(s<=l&&r<=e)
		{
			tree[p] = tree[p] * d % MOD;
			lazy[p] = lazy[p] * d % MOD;
			return;
		}
		push_down(l,r,p);
		int mid = (l+r) >> 1;
		if(s<=mid)
			mul(s,e,d,l,mid,ls);
		if(mid<e)
			mul(s,e,d,mid+1,r,rs);
		push_up(p);
	}
	void add(int pos,ll d,int l,int r,int p)//单点加
	{
		if(l==r)
		{
			tree[p] = (tree[p] + d) % MOD;
			return;
		}
		push_down(l,r,p);
		int mid = (l+r) >> 1;
		if(pos<=mid)
			add(pos,d,l,mid,ls);
		else add(pos,d,mid+1,r,rs);
		push_up(p);
	}
	ll query(int s,int e,int l,int r,int p)//区间乘
	{
		if(s<=l&&r<=e)
			return tree[p];
		push_down(l,r,p);
		int mid = (l+r) >> 1;
		ll ans = 0;
		if(s<=mid)
			ans = query(s,e,l,mid,ls);
		if(mid<e)
			ans = (ans + query(s,e,mid+1,r,rs)) % MOD;
		return ans;
	}
	#undef ls
	#undef rs 
}t;
ll ans;
signed main()
{
	cin.tie(nullptr);
	cout.tie(nullptr);
	ios::sync_with_stdio(false);
	cin>>n>>m;
	for(int i=1;i<=m;i++)
		cin>>g[i].x>>g[i].y;
	sort(g+1,g+m+1);
	t.build(1,n,1);
	for(int i=1;i<=m;i++)
	{
		ans = t.query(g[i].x,g[i].y,1,n,1);
		if(g[i].x>1)
			t.mul(1,g[i].x-1,2,1,n,1);
		t.add(g[i].y,ans,1,n,1);
	}
	cout<<t.query(n,n,1,n,1)<<'\n';
}
```

---

### 题解 19：题解：AT_abc450_f [ABC450F] Strongly Connected 2

- 作者：Hoshino_Echo（UID 547238）
- 发布时间：2026-03-28 17:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ifec09b8

这个题没场切。perf 青色了。掉大分。我还是不适合 OI。

考虑线段树优化 dp。我们假设 $dp_{i,j}$ 表示用了前 $i$ 条边，最远能到点 $j$ 的方案数。

我们考虑 dp 转移。

对于 $x_i \le i < y_i$ 的 $i$，$dp_{i,j}=dp_{i-1,j}$。

对于 $i = y_i$，加上 $\sum_{j=x_i}^{y_i}dp_{i-1,j}$。

对于 $i > y_i$ 直接乘 $2$。

维护是简单的。

做完了。

```cpp
#include <bits/stdc++.h>
using namespace std;

struct node{
	int l,r;
	long long s,lazy;
}tree[800005];
long long mod=998244353;
vector<pair<int,int> >p;
void pushup(int w){
	tree[w].s=(tree[w*2].s+tree[w*2+1].s)%mod;
}
void add(int w,long long x){
	tree[w].s=tree[w].s*x%mod;
	tree[w].lazy=tree[w].lazy*x%mod;
}
void pushdown(int w){
	if (tree[w].lazy>1){
		add(w*2,tree[w].lazy);
		add(w*2+1,tree[w].lazy);
		tree[w].lazy=1;
	}
}
void build(int w,int l,int r){
	tree[w].l=l,tree[w].r=r,tree[w].lazy=1; 
	if (l==r) return;
	int mid=(l+r)/2;
	build(w*2,l,mid);
	build(w*2+1,mid+1,r); 
} 
void update1(int w,int l,long long x){
	if (tree[w].l==tree[w].r){
		tree[w].s=(tree[w].s+x)%mod;
		return; 
	}
	pushdown(w);
	int mid=(tree[w].l+tree[w].r)/2;
	if (l<=mid) update1(w*2,l,x);
	else update1(w*2+1,l,x);
	pushup(w);
}
void update2(int w,int l,int r,long long x){
	if(l>r) return; 
	if (tree[w].l>=l&&tree[w].r<=r){
		tree[w].s=tree[w].s*x%mod;
		tree[w].lazy=tree[w].lazy*x%mod;
		return; 
	}
	pushdown(w);
	int mid=(tree[w].l+tree[w].r)/2;
	if (l<=mid) update2(w*2,l,r,x);
	if (mid<r) update2(w*2+1,l,r,x);
	pushup(w);
}
long long query(int w,int l,int r){
	if (l>r) return 0;
	if (tree[w].l>=l&&tree[w].r<=r) return tree[w].s;
	pushdown(w);
	int mid=(tree[w].l+tree[w].r)/2;
	long long ans=0;
	if (l<=mid) ans=(ans+query(w*2,l,r))%mod;
	if (mid<r) ans=(ans+query(w*2+1,l,r))%mod;
	return ans; 
}
int main(){
//	freopen(".in","r",stdin);
//	freopen(".out","w",stdout);
	int n,m;
	cin>>n>>m;
	build(1,1,n);
	for(int i=1;i<=m;i++){
		int u,v;
		cin>>u>>v;
		p.push_back({u,v});
	}
	sort(p.begin(),p.end());
	update1(1,1,1); 
	for(int i=0;i<m;i++){
		// x_i ~ y_i;
		update2(1,p[i].second+1,n,2); 
		long long g=query(1,p[i].first,p[i].second);
		update1(1,p[i].second,g); 
	}
	cout<<query(1,n,n)<<endl;
	return 0;
}

```

---

### 题解 20：题解：AT_abc450_f [ABC450F] Strongly Connected 2

- 作者：Route101（UID 262435）
- 发布时间：2026-03-26 09:23
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/r5rtipcc

# 官方题解做法：

相对于考虑删除哪些边让图保持强连通，我们选择将问题转化为：“将「边」添加到这个具有 $N$ 个顶点和 $N - 1$ 条边的图上使其保持强连通”。

首先将所有边按照 $X$ 升序排序。

令 $dp[i][r]$ 为从前 $i$ 条边中选择若干条边使得其能从 $1$ 到达的编号最大的顶点为 $r$ 的方案数。然后考虑添加边 $(X_i, Y_i)$ 会对答案产生的影响：

$$
\mathrm{dp}[i][r]=
\begin{cases} 
2\mathrm{dp}[i-1][r] & \text{if } r < X_i \\ 
\mathrm{dp}[i-1][r] & \text{if } X_i \leq r < Y_i \\
\mathrm{dp}[i-1][Y_i]+\sum_{r'=X_i}^{Y_i}\mathrm{dp}[i-1][r'] & \text{if } r=Y_i\\ 
2\mathrm{dp}[i-1][r] & \text{if } r>Y_i 
\end{cases}
$$

为了就地计算答案，我们可以使用懒惰线段树来执行上述的「区间求和」，「单点修改」，「区间乘法」的操作，整体时间复杂度为 $\mathrm{O}(M\log{N})$。

另外，由于所有边已经按照 $X$ 升序排序，$r < X_i$ 并不会对最终的答案 $dp[M][N]$ 产生影响，所以实际操作中可以省略更新。

::::success[AC 代码]
```cpp
#include <bits/stdc++.h>
#include <atcoder/all>

using mint = atcoder::modint998244353;

using S = mint;
S op(const S &a, const S &b) {
    return a + b;
};
S e() {return S();};

struct F {mint a, b;};
S mapping(const F &f, const S &x) {
    return x * f.a + f.b;
};
F composition(const F &f, const F &g) {
    return {g.a * f.a, g.b * f.a + f.b};
};
F id() {return {1, 0};};

int main() {
    std::cin.tie(nullptr)->sync_with_stdio(false);
    int n, m;
    std::cin >> n >> m;
    std::vector<std::pair<int, int>> es(m);
    for (auto &[u, v] : es)
        std::cin >> u >> v;
    std::ranges::sort(es);
    atcoder::lazy_segtree<S, op, e, F, mapping, composition, id> dp(n + 1);
    dp.set(1, 1);
    for (auto &[u, v] : es) {
        dp.set(v, dp.get(v) * 2 + dp.prod(u, v));
        dp.apply(v + 1, n + 1, F{2, 0});
    }
    std::println("{}", dp.get(n).val());
    return 0;
}
```
::::

---

### 题解 21：题解：AT_abc450_f [ABC450F] Strongly Connected 2

- 作者：Lcm_simida（UID 1077535）
- 发布时间：2026-03-25 16:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gx5tnxwh

~~这题有蓝？~~

最后只需要满足点 $1$ 可以到达点 $n$，原因如下：如果不满足该条件，那么一定不合法。如果满足该条件，那么可以通过 $M+1\le i\le M+N-1$ 的边和 $1$ 到 $n$ 的路径成为强连通。

题目转换成了初始区间为 $[1,1]$，对于每条 $x$ 到 $y$ 的边，如果可到达点 $x$，那么可到达 $[1,y]$。

考虑dp，令 $dp_i$ 表示可以到达 $[1,i]$。考虑按照 $l$ 对边排序，排序原因之后讲，对于边 $x$ 到 $y$，有如下转移。
- 把区间 $[x,y-1]$ 的值加到 $dp_y$ 上。
- 对于区间 $[y+1,n]$，因为选不选无所谓，$dp_i=2\times dp_i$。
- 而对于区间 $[1,x-1]$，因为我们已经按边的 $x$ 排序了，所以**不会出现这条边因为选得早而没用上的问题**，故不用考虑了（相当与这段区间已经没用了）。

发现这样是 $O(n^2)$ 的，但可以使用线段树优化。

---

