# AT_abc456_f [ABC456F] Plan Holidays

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 线段树, 分治, 矩阵乘法, 分块, 线性 DP, 二区间合并（猫树分治）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc456_f

## 题目描述

Takahashi 正在为接下来的 $N$ 天制定日程安排。起初，没有任何一天是假期。

他可以无限次重复以下任一操作：

- 选择一个整数 $i$，其中 $1 \leq i \leq N$，并将第 $i$ 天设为假期。该操作的花费为 $A_i$。
- 选择一个整数 $i$，其中 $2 \leq i \leq N-1$，且第 $i-1$ 天和第 $i+1$ 天都已经是假期，将第 $i$ 天设为假期。该操作免费。

请你计算，要创建一段长度至少为 $K$ 的连续假期区块，所需的最小总花费。

给定 $T$ 个测试用例；请依次求解每个用例。

## 输入格式

输入从标准输入获取，格式如下：

> $T$  
> $\mathrm{case}_1$  
> $\mathrm{case}_2$  
> $\vdots$  
> $\mathrm{case}_T$

其中，$\mathrm{case}_i$ 表示第 $i$ 个测试用例的输入，具体格式如下：

> $N\ K$  
> $A_1\ A_2\ \dots\ A_N$

## 输出格式

输出 $T$ 行。第 $i$ 行输出第 $i$ 个测试用例的答案。

## 样例

### 样例输入 #1

```text
3
5 2
3 1 4 1 5
6 4
24 3 22 39 4 29
15 7
220651272 302798780 874479994 657822311 613294668 479624013 241168404 610547619 762548286 256160531 823041612 951553052 226556081 649525901 153805947
```

### 样例输出 #1

```text
2
29
1902064780
```

## 提示

### 样例解释 1

对于第一个测试用例，可以如下操作以创建一个长度至少为 $2$ 的连续假期区块：

- 使用第一种操作，将第 $2$ 天设为假期。花费 $1$。
- 使用第一种操作，将第 $4$ 天设为假期。花费 $1$。
- 使用第二种操作，将第 $3$ 天设为假期。免费。

这组操作的总花费为 $2$。无法以小于 $2$ 的代价得到长度大于等于 $2$ 的连续假期，因此应输出 $2$。

### 数据范围

- $1 \leq T \leq 2 \times 10^5$
- $1 \leq K \leq N \leq 2 \times 10^5$
- $1 \leq A_i \leq 10^9$
- 所有输入均为整数。
- 所有测试用例中 $N$ 的总和不超过 $2 \times 10^5$。

由 ChatGPT 5 翻译

## 题解（共 14 篇，已抓取 14 篇）

### 题解 1：AT_abc456_f题解

- 作者：Kevin_Mu（UID 1088617）
- 发布时间：2026-05-02 23:31
- 点赞：15
- 原文链接：https://www.luogu.com.cn/article/1rdkpsbg

目前最优解，不使用矩阵乘法/线段树。

::::info[一句话概括]
均匀选取 $n/k$ 组点，每组两个，进行 $2 \times n/k$ 次 $O(k)$ 的 DP。

个人认为选点的 ad_hoc 难度为绿， $O(k)$ 的 DP 难度为黄。

::::

首先我们要明白，题目可以转化成：选择区间 $[l,r]$，在区间里选择一些点，花费代价成为节假日。其余点通过操作二形成节假日。

然后，我们思考答案区间的特征：

1. 答案区间的长度为 $k$ 或 $k+1$，且左右端点必须花代价购买
2. 设答案区间为 $[l,r]$，在区间里任选两个点 $m$，$m+1$，则这两点至少有一个是花代价购买的。

对于特征二，我们考虑反证：若 $m$，$m+1$都不购买，那么无法通过操作二形成连续区间 $[l,r]$，矛盾。

由特征二可以证明：如果区间长度大于等于 $k+2$，那么可以删去左端点，或者删去左侧两个连续点。

于是，我们得到如下做法：

将 $[1,n]$ 划分为若干个长度为 $k$ 的区间，每个区间选择前两个点，那么一定能找到答案序列选择的点。

也就是说，如果我们选择 $1$，$2$，$k+1$，$k+2$，$2k+1$，$2k+2 \dots$，这 $2 \times n/k$个点，至少有一个点是答案序列选择的点。

所以，我们对这些点进行 $O(k)$ 的 DP，就可以得到答案了。

::::info[如何DP]
假设我们选择点 $m$ 进行 DP。

设 $L_{i,0/1}$ 从 $m$ 开始向左拓展选 $i$ 个点，点 $m-i$ 选/不选的最小代价。

状态转移方程如下：

$$
L_{i,0} = L_{i-1,1}
$$

$$
L_{i,1} = \min(L_{i-1,0},L_{i-1,1}) + a_{m-i}
$$

向右拓展同理。

然后我们 $O(k)$ 枚举左边拓展的点数，保证左右拓展点数之和为 $k-1$ 即可。

这样可以得到必须选择该点，长度为 $k$ 的最小代价。
::::

枚举点时间复杂度 $O(n/k)$，DP 时间复杂度 $O(k)$， 整体时间复杂度 $O(n)$

在不加编译头的代码中，目前是最优解。[提交记录](https://atcoder.jp/contests/abc456/submissions/75464168)

::::success[代码]
```cpp
#include <bits/stdc++.h>
using namespace std;
const int maxn = 200010;
const long long INF = 1e16;
int a[maxn], n, k;
long long ans, l[maxn][2], r[maxn][2];
void check(int m)
{
	for(int i=0;i<=k;i++)
		l[i][0] = l[i][1] = r[i][0] = r[i][1] = INF;
	l[0][1] = r[0][1] = a[m];
	for(int i=1;i<=k && m-i>=1;i++)
	{
		l[i][0] = l[i-1][1];
		l[i][1] = min(l[i-1][1], l[i-1][0]) + a[m-i];
	}
	for(int i=1;i<=k && m+i<=n;i++)
	{
		r[i][0] = r[i-1][1];
		r[i][1] = min(r[i-1][1], r[i-1][0]) + a[m+i];
	}
	for(int i=0;i<=k-1;i++)
		ans = min(ans, l[i][1]+r[k-i-1][1]-a[m]);
}
int read()
{
	char c = getchar();
	int res = 0;
	while(c<'0' || c>'9')
		c = getchar();
	while(c>='0' && c<='9')
	{
		res = res*10+c-'0';
		c = getchar();
	}
	return res;
}
void write(long long x)
{
	if(x>9) write(x/10);
	putchar('0'+x%10);
}
signed main()
{
	
	int T;
	T = read();
	while(T--)
	{
		ans = INF;
		n = read();k = read();
		for(int i=1;i<=n;i++)
			a[i] = read();
		for(int i=1;i<=n;i+=k)
		{
			check(i);
			if(i+1<=n) check(i+1);
		}
		k++;
		for(int i=1;i<=n;i+=k)
		{
			check(i);
			if(i+1<=n) check(i+1);
		}
		write(ans);
		puts("");
	}
	return 0;
}
```

::::

---

### 题解 2：【#ABC456】F题题解

- 作者：flywen（UID 939027）
- 发布时间：2026-05-02 21:33
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/1f72lyhr

虽然这是矩阵乘法，但是数据结构好啊，我最喜欢可爱的线段树了。

### 题面

有 $n$ 个数 $p_i$，初始为 $0$。

可以花 $a_i$ 元将 $p_i$ 变为 $1$。  
如果 $p_{i-1}$ 和 $p_{i+1}$ 都是 $1$ 那么 $p_i$ 会免费变成 $1$。

求至少要花多少元才能让至少连续 $k$ 个数都是 $1$。

有 $T$ 组数据，$\sum n\le2\times 10^5$。

### 题解

注意到区间长度要么是恰好为 $k$，要么是 $k+1$。所以考虑枚举区间，快速计算代价。

每个线段树节点维护一下信息：
* $l$：左端点。
* $r$：右端点
* $ans$：区间 $[l,r]$ 全为 $1$ 的最小代价。
* $lft$：区间 $[l+1,r]$ 全为 $1$ 的最小代价。
* $rgt$：区间 $[l,r-1]$ 全为 $1$ 的最小代价。
* $mid$：区间 $[l+1,r-1]$ 全为 $1$ 的最小代价。

通过画图，我们就可以知道如何合并左右两个区间，要么是左边区间最右侧少一个，要么是右边区间最左侧少一个，要么都是满的。故得出区间合并代码：

```cpp
node merge(node x,node y){ //x是左侧节点,y是右侧节点
	node r;
	r.l = x.l,r.r = y.r;
	r.lft = min(x.lft + y.ans,min(x.mid + y.ans,x.lft + y.lft)); 
	r.rgt = min(y.rgt + x.ans,min(y.mid + x.ans,y.rgt + x.rgt)); 
	r.mid = min(x.lft + y.rgt,min(x.lft + y.mid,x.mid + y.rgt));
	r.ans = min(x.ans + y.ans,min(x.rgt + y.ans,x.ans + y.lft));
	return r;
}
```


剩下都是模板，时间复杂度 $O(n\log n)$。
::::success[代码]
```cpp
#define N 200010
#define inf 114514100861919
#define md ((seg[x].l+seg[x].r)>>1)
#define ls (x<<1)
#define rs (x<<1|1)

struct node{ 
	int l,r;
	long long lft; //[l+1,r]
	long long rgt; //[l,r-1]
	long long mid; //[l+1,r-1]
	long long ans; //[l,r]
}seg[N * 4];

int n,k;
long long a[N];

node merge(node x,node y){
	node r;
	r.l = x.l,r.r = y.r;
	r.lft = min(x.lft + y.ans,min(x.mid + y.ans,x.lft + y.lft)); 
	r.rgt = min(y.rgt + x.ans,min(y.mid + x.ans,y.rgt + x.rgt)); 
	r.mid = min(x.lft + y.rgt,min(x.lft + y.mid,x.mid + y.rgt));
	r.ans = min(x.ans + y.ans,min(x.rgt + y.ans,x.ans + y.lft));
	return r;
}

void build(int x,int l,int r){
	seg[x].l = l,seg[x].r = r;
	if(l == r){
		seg[x].ans = a[l];
		seg[x].lft = seg[x].rgt = inf,seg[x].mid = 0;
	}
	else{
		build(ls,l,md);
		build(rs,md + 1,r);
		seg[x] = merge(seg[ls],seg[rs]);
	}
}

node query(int x,int ql,int qr){
	if(ql <= seg[x].l && seg[x].r <= qr)return seg[x];
	if(qr <= md)return query(ls,ql,qr);
	if(ql > md)return query(rs,ql,qr);
	return merge(query(ls,ql,qr),query(rs,ql,qr));
}

long long solve(){
	n = in(),k = in();
	for(int i = 1;i <= n;++i)a[i] = in();
	build(1,1,n);
	long long ans = inf;
	for(int i = 1;i <= n - k + 1;++i){
		ans = min(ans,query(1,i,i + k - 1).ans);
		if(i != n - k + 1)ans = min(ans,query(1,i,i + k).ans);
	}
	return ans;
}

int main(){
	int T = in();
	while(T--)printf("%lld\n",solve());
	I love mika
}
```
::::

---

### 题解 3：ABC456F

- 作者：云浅知处（UID 307453）
- 发布时间：2026-05-04 18:39
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/5a3gulhw

不妨先考虑 $K=N$ 的情况，即，如果要把整个序列都设为节假日，求所需的最小代价是多少。

考虑钦定某些位置 $1 \le p_1 \le \cdots \le p_k \le N$ 是用操作 1 来设为节假日的，那么需要满足以下的条件：

- $p_1=1,\ p_k=N$
- $p_{i+1}-p_i \le 2$

需要最小化 $\sum A_{p_i}$，那么直接 DP 就好了。

---

现在回到原问题，那么相当于需要选择一些位置 $p_1 \le \cdots \le p_k$ 满足 $p_k-p_1+1 \ge K$，且 $p_{i+1}-p_i \le 2$，最小化 $\sum A_{p_i}$。

可以发现，最优解一定满足 $p_k-p_1+1=K$ 或者 $K+1$，否则我们总可以删去 $p_1$。

考虑对一个区间 $[l,r]$ 怎么计算 $p_1=l,\ p_k=r$ 的最优解，一种方法是用线段树：每个区间维护一个 $\text{ans}[c][d]$ 表示 $p_1=l+c,\ p_k=r-d$（其中 $0 \le c,d \le 1$）的最优解，合并的时候形如

$$
\text{left.ans}[c][x] + \text{right.ans}[y][d] \to \text{ans}[c][d]
$$

其中要求 $x,y$ 不能同时是 $1$。

那么对每个 $[i,i+K-1]$ 和 $[i,i+K]$ 在线段树上查询一下就可以做到 $O(N \log N)$。

---

实际上我们可以做到 $O(N)$。

比如我们考虑区间长度为 $K$ 的情况（长度为 $K+1$ 是类似的），可以双指针维护区间 $[i,i+K-1]$ 的答案（即维护一个 $2 \times 2$ 的数组），但问题在于右移左端点的时候需要删除，这个结构不能直接删除。

这个时候有一个技巧是双栈维护队列，具体来说，假如当前两个指针位于 $l,r$，我们取一个中间点 $p$ 满足 $l \le p \le r$，然后对每个 $l \le i \le p$ 维护 $[i,p]$ 的答案（是一个 $2 \times 2$ 的数组，只需要 $O(1)$ 信息量），对每个 $p < i \le r$ 维护 $[p+1,i]$ 的答案。

那么对于双指针的操作：

- 要查询 $[l,r]$ 的答案：直接做一次 $O(1)$ 的合并 $[l,p] + [p+1,r]$。
- 右移 $r \to r+1$：从 $[p+1,r]$ 的答案 $O(1)$ 计算出 $[p+1,r+1]$ 的答案。
- 左移 $l \to l+1$：如果 $l+1 \le p$ 那么什么都不需要做，否则我们暴力重构，重新 $p = (l+r)/2$ 并 $O(r-l)$ 计算所有信息。

可以证明这是均摊 $O(1)$ 的：定义势能 $\Phi(l,r,p) = (r-p) - (p-l+1)$，那么每次移动端点会让 $\Phi \to \Phi+1$，每次重构花费 $\Phi$ 代价把 $\Phi$ 变为 $0$，所以均摊是 $O(1)$ 的。

---

注意到这个题查询的区间实际上有更强的性质：长度都是一样的。那么这其实导出了另一种 $O(N)$ 的做法。

如果你做过类似的 DS 题，可以想到定长分块：例如要计算长度为 $K$ 的所有区间的答案，我们可以直接把整个序列按照长度 $K$ 分块，这样每个长度为 $K$ 的区间都必定是某个块的前缀以及另一个块的后缀拼起来。

那么我们对每个块预处理每个前后缀的答案就可以 $O(1)$ 查询一个长为 $K$ 的区间的答案了，这样也是 $N/K \times K = O(N)$ 的。

代码链接：<https://www.luogu.com.cn/paste/sibq8fyy>

---

### 题解 4：题解：AT_abc456_f [ABC456F] Plan Holidays

- 作者：xuan_never（UID 1017253）
- 发布时间：2026-05-04 07:53
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/g6zzwwi5

好题，多解的。

下面分享一种 序列分治+DP 做法。

## 做法
要求计算最小花费，而所有位置花费都为正，所以可以想到最终答案区间一定是尽量短的，那就恰好为 $k$ 吗？

第二种操作与样例 1 否定了这个猜想，稍加分析不难发现：最终答案区间长度一定为 $k$ 或 $k+1$。

于是我们确定了区间长度，这时我们会想到，可能作为答案的区间有 $\mathcal O(n)$ 个，似乎可以直接枚举？

然而直接计算一个区间的答案也不容易，就拿加入一个数到区间末尾来说，新的答案与上一个数选或没选有直接关系，这启发我们进行动态规划，可以以 $f_{i,1/0}$ 为状态，表示到位置 $i$ 为止，位置 $i$ 选/不选的最小答案。

然而动态规划了也只能快速计算前后缀，但我们注意到：如果计算了以位置 $i$ 为右端点的 DP 值与以位置 $i+1$ 为左端点的 DP 值，就可以直接枚举合并，算出包含位置 $i,i+1$ 的区间的答案。  
我承认上述的并不正确，因为直接用 DP 值是必定选择了左/右端点的，而事实上 $i,i+1$ 可以有一个不选，所以我们要往 DP 再加点东西——起始端点选/不选。

现在，我们可以容易地维护区间前后缀信息、算出包含某两个点的答案了，但区间数量还是不允许我们一个个算，这启发我们做序列分治。

在处理区间 $[l,r]$ 时：若区间长度小于 $k$，就不继续分治；否则令 $mid=\lfloor\frac{l+r}2\rfloor$，先处理 $[l,mid]$ 与 $[mid+1,r]$，再按上面的方法计算 $[l,r]$ 内以 $mid$ 为右端点的 DP 与以 $mid+1$ 为左端点的 DP，最后枚举合并即可。

时间复杂度 $\mathcal O(n\log n)$。

[参考实现](https://atcoder.jp/contests/abc456/submissions/75469474)。

---

### 题解 5：题解：AT_abc456_f [ABC456F] Plan Holidays

- 作者：Gary0（UID 1202669）
- 发布时间：2026-05-04 09:29
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/cdwjbohm

本篇题解的矩乘思路完全由最直接的 dp 推导而来~~其实是我太菜了赛时一直在想 dp 优化完全没有发现可以换一种方式 dp~~

先写出朴素的 dp 式子。  
$dp_{i, j}$ 表示已经有了以第 $i$ 天结尾的至少 $j$ 天连续假期的最小总费用。  
于是有以下转移：

$$
\begin{cases}
dp_{i, j} + A_{i + 1} \to dp_{i + 1, j + 1}
\\
dp_{i, j} + A_{i + 2} \to dp_{i + 2, j + 2}
\end{cases}
$$

不好优化，所以对第二维加上 $-i$ 的偏移量：

$$
\begin{cases}
g_{i, j - i} + A_{i + 1} \to g_{i + 1, j - i} 
\\
g_{i, j - i} + A_{i + 2} \to g_{i + 2, j - i}
\end{cases}
$$

现在转移好看了许多，再把两维调转一下：

$$
\begin{cases}
f_{x, i} + A_{i + 1} \to f_{x, i + 1}
\\
f_{x, i} + A_{i + 2} \to f_{x, i + 2}
\end{cases}
$$

~~好的那你为什么不直接改 dp 的定义。~~

即 $f_{x, i} = \min(f_{x, i - 1}, f_{x, i - 2}) + A_i$，且 $f_{x, x + 1} = A_{x + 1}$。

而我们要求的东西 $dp_{i, K} = f_{x, x + K}$，注意多取一个可能更优，即还要算 $dp_{i, K + 1} = f_{x, x + K + 1}$。

注意到所有转移中 $x$ 都不变，遂将所有 $f_x$ 独立考虑。  
每一行 $f_i$ 中只有初始值及赋初始值的位置不同，于是考虑使用“加 $\min$”矩阵乘法优化：

$$
\begin{bmatrix}
f_{x, i} & f_{x, i - 1}
\end{bmatrix}
\times
\begin{bmatrix}
A_{i + 1} & 0
\\
A_{i + 1} & \infty
\end{bmatrix}
=
\begin{bmatrix}
f_{x, i + 1} & f_{x, i}
\end{bmatrix}
$$

$$
\begin{bmatrix}
f_{x, x + 1} & \infty
\end{bmatrix}
\times
\prod_{i = x + 2}^{x + K + 1} 
\begin{bmatrix}
A_{i} & 0
\\
A_{i} & \infty
\end{bmatrix}
=
\begin{bmatrix}
f_{x, x + K + 1} & f_{x, x + K}
\end{bmatrix}
$$

对于 $\prod$ 内的东西，我们可以把所有转移用的矩阵预处理出来，扔到线段树里，做区间查询就能求出来了。

最后

$$
\min_{x = 0 \sim N - K}{(\min(f_{x, x + K + 1}, f_{x, x + K}))}
$$

就是答案了。

:::info[代码]
```cpp
// Copyright 2026 (C) Gary0
// All rights reserved
#define debug
#include <bits/stdc++.h>
#define inf 0x3f3f3f3f3f3f3f3fLL
#define ls (u << 1)
#define rs (u << 1 | 1)
#define pa (u >> 1)
#define mid (l + r >> 1)
typedef long long LL;
using namespace std;

int t;

int n, k;
LL a[200005];

struct mat
{
	LL num[2][2];
	mat() { memset(num, 0x3f, sizeof(num)); }
	LL* operator[](int i) { return num[i]; }
};
struct vec
{
	LL num[2];
	vec() { memset(num, 0x3f, sizeof(num)); }
	LL& operator[](int i) { return num[i]; }
};
mat operator*(mat a, mat b)
{
	mat ans;
	for (int i = 0; i <= 1; i++)
		for (int j = 0; j <= 1; j++)
			for (int k = 0; k <= 1; k++)
				ans[i][j] = min(ans[i][j], a[i][k] + b[k][j]);
	return ans;
}
vec operator*(vec a, mat b)
{
	vec ans;
	for (int i = 0; i <= 1; i++)
		for (int j = 0; j <= 1; j++)
				ans[j] = min(ans[j], a[i] + b[i][j]);
	return ans;
}

struct node { mat x; } tree[800005];
void pushnum(int u)
{
	tree[u].x = tree[ls].x * tree[rs].x;
}
void build(int u = 1, int l = 1, int r = n + 1)
{
	if (l + 1 == r)
	{
		tree[u].x[0][0] = a[l], tree[u].x[0][1] = 0;
		tree[u].x[1][0] = a[l], tree[u].x[1][1] = inf;
	}
	else build(ls, l, mid), build(rs, mid, r), pushnum(u);
}
mat query(int al, int ar, int u = 1, int l = 1, int r = n + 1)
{
	mat ans;
	ans[0][0] = ans[1][1] = 0;
	if (al >= ar) return ans;
	if (al <= l && r <= ar) ans = tree[u].x;
	else
	{
		if (al < mid) ans = ans * query(al, ar, ls, l, mid);
		if (ar > mid) ans = ans * query(al, ar, rs, mid, r);
	}
	return ans;
}

int main()
{
	ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
	a[0] = inf;
	cin >> t;
	while (t--)
	{
		cin >> n >> k;
		for (int i = 1; i <= n; i++) cin >> a[i];
		build();
		LL ans = inf;
		for (int j = 0; j + k <= n; j++)
		{
			vec dp;
			dp[0] = a[j + 1];
			mat zy = query(j + 2, j + k + 1);
			vec nans = dp * zy;
			ans = min(ans, nans[0]);
		}
		k++;
		for (int j = 0; j + k <= n; j++)
		{
			vec dp;
			dp[0] = a[j + 1];
			mat zy = query(j + 2, j + k + 1);
			vec nans = dp * zy;
			ans = min(ans, nans[0]);
		}
		cout << ans << "\n";
	}
	return 0;
}
```
:::

---

矩阵横纵行弄反了赛时没调出来。

---

### 题解 6：题解：AT_abc456_f [ABC456F] Plan Holidays

- 作者：nbhs23a28（UID 1271868）
- 发布时间：2026-05-04 11:36
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/1l7hxksz

依旧 AtCoder Banzi Contest，本题可以直接序列动态 DP 水过，且非常好写。

考虑 $k=n$ 怎么做。显然有一种 DP 想法，记到 $i$ 位置状态为 $f_i$，对 $i>2$ 有转移方程 $f_i=\min(f_{i-2}+a_i,f_{i-1}+a_{i+1})$。本题 $k\le n$ 则可视作滑动窗口，做线性次 DP。这样复杂度是爆炸的，但考虑这个 DP 的递推形式是二元、简单的，容易用 $(\min,+)$ 矩阵表示出，于是考虑上线段树动态 DP。具体地，对每个位置构建矩阵 $
\begin{bmatrix} a_{i+1} & 0 \\ a_i & +\infty\end{bmatrix}
$，则 $\begin{bmatrix} f_{i-1} & f_{i-2}\end{bmatrix} \begin{bmatrix} a_{i+1} & 0 \\ a_i & +\infty\end{bmatrix}=\begin{bmatrix} f_i & f_{i-1}\end{bmatrix}$，于是可以用线段树进行每个位置 $(\min,+)$ 矩阵（乘法）的维护。做 $n-k$ 次区间查询即可，复杂度 $O(n\log n)$，跑得飞快。

---

### 题解 7：题解：AT_abc456_f [ABC456F] Plan Holidays

- 作者：lfh2024（UID 768551）
- 发布时间：2026-05-04 10:00
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/buh7vvve

## 前置知识

线段树。

## 题意

给定长度为 $N$ 的序列 $A_1,A_2,\cdots A_n$。有 $N$ 天，初始都不是休息日，可以进行以下的操作任意次：

- 直接把第 $i$ 天变成休息日，花费 $A_i$。
- 如果第 $i$ 天存在前一天与后一天，且这两天均为休息日，直接免费将这一天变为休息日。

需要形成一个**至少**连续 $K$ 天的休息日，求最小花费。

## 题解

::::info[问题转化]{open}

假设已经选好了要把哪些天变为休息日，那么可以先把这个问题转化成：

一开始全部用操作 1，产生 $\sum A$ 的花费。

再选择出来某些天，放到序列 $v$ 中（序列 $v$ 升序排列），把这些天改为使用操作 2 变为休息日，此时花费减少 $\sum_i A_{v_i}$。

::::

注意在刚才的题意中，我们没有考虑到一个点：这一天的前一天和后一天必须是休息日，才可以进行操作 2。

也就是：刚才选出的某些天中，不能选择第一个和最后一个，还需要满足：两个选择的天之间，必须**至少存在一个**未选择的天，即 $\forall_{1\le i<|v|} v_{i+1}-v_i \ge 2$。又因为 $v$ 两两不同且升序，因此条件转化为 $\forall_{1\le i<|v|} v_i+1\ne v_{i+1}$。

此时，问题就变成了不能选择两边的**最大不相邻子序列和**问题，不能选择两边容易处理，先考虑如何求一个区间的最大不相邻子序列和。

---

考虑使用线段树维护。

注意到区间合并时只需要考虑左右端点是否选择，因此维护每个区间**是否选择左端点与右端点**时的最大不相邻子序列和，具体状态如下：

- $max_{0,0}$：左右端点都不选择的最大不相邻子序列和。
- $max_{1,0}$：选择左端点，不选择右端点的最大不相邻子序列和。
- $max_{0,1}$：选右端点，不选择左端点的最大不相邻子序列和。
- $max_{1,1}$：左右端点都选择的最大不相邻子序列和。

接下来考虑区间合并，只需要把左端点的状态指定给左儿子的左端点状态，右端点的状态指定给右儿子的右端点状态。

剩下的左儿子的右端点与右儿子的左端点按照定义选其中一个或都不选即可。

::::info[区间合并代码]
```cpp
    void pushup(node &x,node ls,node rs)
    {
        x.max00=max({ls.max01+rs.max00,ls.max00+rs.max10,ls.max00+rs.max00});
        x.max10=max({ls.max10+rs.max10,ls.max11+rs.max00,ls.max10+rs.max00});
        x.max01=max({ls.max00+rs.max11,ls.max01+rs.max01,ls.max00+rs.max01});
        x.max11=max({ls.max10+rs.max11,ls.max11+rs.max01,ls.max10+rs.max01});
    }
```
::::

此时前面提到的不能选择两边的条件也满足了，可以直接取 $max_{0,0}$。

---
最后，我们还面临一个问题：选择哪些区间。

显然，至少存在一个最优区间，使得其的区间长度在 $K$ 与 $K+1$ 之间。因为将这个区间比 $K+1$ 多出去的部分删除，不会对原来的 $K$ 个数的答案产生影响。

因此，我们只需要考虑长度为 $K$ 或 $K+1$ 的区间。

## 代码

::::success[完整代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
long long b[200010],s[200010];
struct segment_tree//线段树
{
    struct node
    {
        long long l,r;
        long long lson,rson;
        long long max01,max10,max11,max00;
    }t[600010];
    long long cnt;
    segment_tree():cnt(0){}
    void pushup(node &x,node ls,node rs)//合并
    {
        x.max00=max({ls.max01+rs.max00,ls.max00+rs.max10,ls.max00+rs.max00});
        x.max10=max({ls.max10+rs.max10,ls.max11+rs.max00,ls.max10+rs.max00});
        x.max01=max({ls.max00+rs.max11,ls.max01+rs.max01,ls.max00+rs.max01});
        x.max11=max({ls.max10+rs.max11,ls.max11+rs.max01,ls.max10+rs.max01});
    }
    void pushup(long long x)
    {
        pushup(t[x],t[t[x].lson],t[t[x].rson]);
    }
    long long init(long long l,long long r)//建线段树
    {
        long long x=++cnt;
        t[x].l=l;
        t[x].r=r;
        t[x].lson=t[x].rson=0;
        if(l==r)
        {
            t[x].max11=b[l];
            t[x].max10=t[x].max01=t[x].max00=0;
            return x;
        }
        long long mid=(l+r)>>1;
        t[x].lson=init(l,mid);
        t[x].rson=init(mid+1,r);
        pushup(x);
        return x;
    }
    node query(long long x,long long l,long long r)//区间查询
    {
        if(l>r)
        {
            node tmp;
            tmp.max00=tmp.max01=tmp.max10=tmp.max11=0;
            return tmp;
        }
        if(l<=t[x].l&&t[x].r<=r)
        {
            return t[x];//整个节点
        }
        long long mid=(t[x].l+t[x].r)>>1;
        if(l<=mid&&r>mid)
        {
            node ans=t[x];
            pushup(ans,query(t[x].lson,l,r),query(t[x].rson,l,r));//合并
            return ans;
        }
        else if(l<=mid)
        {
            return query(t[x].lson,l,r);
        }
        else
        {
            return query(t[x].rson,l,r);
        }
    }
}t;
int main()
{
    int T;
    scanf("%d",&T);
    while(T--)
    {
        long long n,k;
        scanf("%lld%lld",&n,&k);
        for(long long i=1;i<=n;i++)
        {
            scanf("%lld",&b[i]);
            s[i]=s[i-1]+b[i];//前缀和
        }
        t.cnt=0;//不要忘了清空
        t.init(1,n);
        long long ans=LLONG_MAX;
        for(long long i=1;i+k-1<=n;i++)
        {
            ans=min(ans,s[i+k-1]-s[i-1]-t.query(1,i,i+k-1).max00);
            if(i+k<=n)
            {
                ans=min(ans,s[i+k]-s[i-1]-t.query(1,i,i+k).max00);
            }
        }
        printf("%lld\n",ans);
    }
    return 0;
}
```
::::

---

### 题解 8：题解：AT_abc456_f [ABC456F] Plan Holidays

- 作者：Hsl_Beat（UID 816987）
- 发布时间：2026-05-03 12:22
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/hle6gd3s

好像很简单，为什么我不会。

首先考虑怎么 DP，记 $dp_{i,0}$ 表示第 $i$ 个位置不是节假日，$dp_{i,1}$ 表示是节假日。

那我们的转移也很容易：
$$ dp_{i,0} = dp_{i - 1, 1} $$
（如果连着两个都不是节假日，那么这两天就不可能通过在两个节假日之间变成节假日，不符合题意）

$$ dp_{i, 1} = \min(dp_{i - 1, 0}, dp_{i - 1, 1}) + A_i $$

初始化就是区间往前一个位置的值了，按照定义就是 $dp_{l - 1, 0} = 0$ 和 $dp_{l - 1, 1} = A_{l - 1}$。由于 $A_{0}$ 根本不存在，所以我们直接把它设置成 $\infty$，可以避免在不存在的位置放节假日。

我赛时做到这里的时候就不知道该怎么搞了，实际上这个转移可以转化为 $\min$ 和 $+$ 运算的矩阵乘法。转移式子相当于：
$$ dp_{i,0} = \min(dp_{i - 1, 0} + \infty, dp_{i - 1, 1} + 0) $$
$$ dp_{i, 1} = \min(dp_{i - 1, 0} + A_i, dp_{i - 1, 1} + A_i) $$

于是我们得到：

$$
\begin{pmatrix} 
dp_{i, 0} \\
dp_{i, 1}
\end{pmatrix}

=

\begin{pmatrix}
\infty & 0 \\
A_i & A_i \\
\end{pmatrix}

\begin{pmatrix}
dp_{i - 1, 0} \\
dp_{i - 1, 1}
\end{pmatrix}
$$

这里就相当于用开头的 DP 数组不断乘上中间一堆矩阵得到的结果，所以用线段树维护即可，时间复杂度 $O(n \log n)$。

注意按照上面的转移，线段树里合并顺序应该是**从右到左**。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
struct node {
    vector<vector<int>> m;
    node(int n) : m() {
        m.assign(n, vector<int>(n, 0));
    };
    node(vector<vector<int>> _m) : m(_m) {};
    node operator*(node b) {
        vector<vector<int>> res(m.size(), vector<int>(b.m[0].size(), 1e18));
        for (int i = 0; i < m.size(); i++) {
            for (int k = 0; k < m[0].size(); k++) {
                for (int j = 0; j < b.m[k].size(); j++) {
                    res[i][j] = min(res[i][j], m[i][k] + b.m[k][j]);
                }
            }
        }
        return node(res);
    }
};
struct tag
{
    tag() {}
    void apply(tag t) {
    }
};
struct dat
{
    node val;
    int len;
    dat() : val({}) {}
    dat(node _val) : val(_val) {}
    friend dat operator + (dat x, dat y) {
        dat tp;
        tp.val = y.val * x.val;
        tp.len = x.len + y.len;
        return tp;
    }
    void apply(tag t) {
    }
};
template<class dat, class tag>
struct LazySegtree
{
    int n;
    vector<dat> bit1;
    vector<tag> bit2;
    void init(int n, dat k = dat()) {
        init(vector<dat>(n + 1, k));
    }
    void init(vector<dat> v) {
        n = v.size() - 1;
        bit1.assign((n << 2) + 3, dat());
        bit2.assign((n << 2) + 3, tag());
        function<void(int, int, int)> build = [&](int x, int l, int r) {
            if (l == r) {
                bit1[x] = v[l];
                bit2[x] = tag();
                return;
            }
            int mid = (l + r) / 2;
            build(x << 1, l, mid);
            build(x << 1 | 1, mid + 1, r);
            pushup(x);
        };
        build(1, 1, n);
    }
    LazySegtree() : n(0) {}
    LazySegtree(int n, dat k = dat()) {
        init(n, k);
    }
    template<class T>
    LazySegtree(vector<T> v) {
        init(v);
    }
    void pushup(int x) {
        bit1[x] = bit1[x << 1] + bit1[x << 1 | 1];
    }
    void apply(int x, tag t) {
        bit1[x].apply(t);
        bit2[x].apply(t);
    }
    void pushdown(int x) {
        apply(x << 1, bit2[x]);
        apply(x << 1 | 1, bit2[x]);
        bit2[x] = tag();
    }
    void update(int x, int l, int r, int L, int R, tag t) {
        if (l <= L && R <= r) {
            apply(x, t);
            return;
        }
        pushdown(x);
        int mid = (L + R) / 2;
        if (l <= mid) {
            update(x << 1, l, r, L, mid, t);
        }
        if (r > mid) {
            update(x << 1 | 1, l, r, mid + 1, R, t);
        }
        pushup(x);
    }
    void update(int l, int r, tag t) {
        if (l > r) return;
        update(1, l, r, 1, n, t);
    }
    void update(int x, int pos, int L, int R, dat t) {
        if (L == R) {
            bit1[x] = bit1[x] + t;
            return;
        }
        pushdown(x);
        int mid = (L + R) / 2;
        if (pos <= mid) {
            update(x << 1, pos, L, mid, t);
        } else {
            update(x << 1 | 1, pos, mid + 1, R, t);
        }
        pushup(x);
    }
    void update(int pos, dat t) {
        update(1, pos, 1, n, t);
    }
    dat query(int x, int l, int r, int L, int R) {
        if (l <= L && R <= r) {
            return bit1[x];
        }
        int mid = (L + R) / 2;
        dat tp;
        bool flag = 0;
        if (l <= mid) {
            tp = query(x << 1, l, r, L, mid);
            flag = 1;
        }
        if (r > mid) {
            tp = (flag ? tp + query(x << 1 | 1, l, r, mid + 1, R) : query(x << 1 | 1, l, r, mid + 1, R));
        }
        return tp;
    }
    dat query(int l, int r) {
        if (l > r) return dat();
        return query(1, l, r, 1, n);
    }
};
void solve()
{
    int n, k;
    cin >> n >> k;
    vector<int> a(n + 1);
    vector<dat> init(n + 1, dat(node({})));
    for (int i = 1; i <= n; i++) {
        cin >> a[i];
        init[i] = dat(node({{(int)1e18, 0}, {a[i], a[i]}}));
    }
    a[0] = 1e18;
    LazySegtree<dat, tag> seg(init);
    int ans = LLONG_MAX;
    for (int i = 1; i + k - 1 <= n; i++) {
        auto tp = seg.query(i, i + k - 1);
        ans = min(ans, min(tp.val.m[1][0], tp.val.m[1][1] + a[i - 1]));
    }
    cout << ans << '\n';
}
signed main()
{
    int T;
    cin >> T;
    while (T--) {
        solve();
    }
    return 0;
}

---

### 题解 9：【序列分治、DP】ABC456F

- 作者：WanderOvO（UID 158879）
- 发布时间：2026-05-03 11:46
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/j1q30z6s

# 【序列分治、DP】ABC456F

:::info[前言]
赛时没出，赛后补题时群友说可以序列分治，遂严肃学习轮椅做法并写题解记录一下。
:::

## 简要题意

一共有 $N$ 天，初始都不是节假日。你可以：

1. 花费 $A_i$ 将第 $i$ 天定为节假日。
2. 若 $i-1$ 和 $i+1$ 已经是节假日，则 $i$ 可以**免费**变为节假日。

求创建一段长度至少为 $K$ 的**连续**节假日所需的最小总成本。

## 思路分析

观察免费操作的定义：$i$ 免费变成节假日的前提是 $i-1$ 和 $i+1$ 已经是节假日。如果我们要让一段区间 $[L, R]$ 全部变成节假日，那么在该区间内**不能有两个相邻的天数都是免费的**。

同时，如果 $[L, R]$ 是一段极大连续的节假日区间，那么两端 $L$ 和 $R$ **必须是付费的**。

对于一个确定的区间 $[L, R]$，其最小付费成本可以用 DP 解决：

设 $dp[i]$ 为使 $[L, i]$ 成为假期且 $i$ 是付费假期的最小成本：

- 转移方程：$$dp[i] = A_i + \min(dp[i-1], dp[i-2])$$

- 初始化 $dp[L] = A_L, dp[L + 1] = A_L + A_{L + 1}$，前提是 $L + 1 \le R$

- 最终成本即为 $dp[R]$

这样把所有长度 $\ge K$ 的区间都算一遍，时间复杂度是 $O(N^2)$ 的，并不能通过。

上述做法的问题在于重复算了很多区间的代价，我们采用**序列分治**的思想去算：

- 第一步，分别求解完全落在 $[l, mid]$ 和 $[mid+1, r]$ 中的长度至少为 $K$ 的连续节假日区间的最小代价。
- 第二步，计算将所有跨越 $mid$ 且长度 $\ge K$ 的区间 $[i, j]$ 变成节假日的最小代价。 

第一步是容易的，只需要递归下去做即可。

第二步的关键在于两边分别需要预处理什么信息，以及如何将信息快速合并计算结果。

首先，为了保证 $mid$ 和 $mid+1$ 处能连续，这两个位置至少有一个是要手动花费变成节假日的，所以我们每边需要至少分两类去预处理信息：

- $dpl[i][0/1]$：从 $mid$ 向左扩展到 $i$ 都是节假日，且 $i$ 必须付费的最小代价。$0$ 表示 $mid$ 付费，$1$ 表示 $mid$ 免费。
- $dpr[i][0/1]$：从 $mid+1$ 向右扩展到 $i$ 都是节假日，且 $i$ 必须付费的最小代价。$0$ 表示 $mid+1$ 付费，$1$ 表示 $mid+1$ 免费。

在合并时，我们考虑先固定左端点 $i$，然后和合法右端点 $j$ 的结果合并。

对于左端点 $i \in [L, mid]$，对应的最小右端点 $j_{min} = \max(mid+1, i+k-1)$。

我们枚举 $j \in [j_{min}, R]$，则 $[i, j]$ 变成连续的节假日的最小代价的计算逻辑如下：

- 若 $mid$ 付费，则 $min + 1$ 可付费可免费，这种情况下最小代价为 $dpl[i][0] + \min(dpr[j][0], dpr[j][1])$。
- 若 $mid$ 免费，则 $mid+1$ 必须付费，这种情况下最小代价为 $dpl[i][1] + dpr[j][0]$。

由于合法的 $j$ 其实是一个连续的后缀，所以我们把 $dpr[i][0/1]$ 预处理出一个后缀最小值，就能省去对 $j$ 的循环，这样合并部分的复杂度就是 $O(N)$ 的。

总的复杂度 $T(N) = 2 T(\frac{N}{2}) + O(N)$，根据主定理，复杂度为 $O(N \log N)$。

## 代码

在实现时，需要注意 DP 的初始化，以及递归边界，相关细节已在代码中用注释标注出。

```cpp
#include <bits/stdc++.h>

using namespace std;

typedef long long LL;
typedef unsigned long long ULL;
typedef pair<int, int> PII;
typedef pair<LL, LL> PLL;

const int N = 1e6 + 10;
const LL INFLL = 1e18;

LL n, k, a[N], ans;
LL dpl[N][2], dpr[N][2], suf_min[N][2];

void calc(int l, int r) {
    // 注意递归边界
    if (l == r) {
        if (k <= 1) {
            ans = min(ans, a[l]);
        }
        return;
    }

    int mid = (l + r) / 2;
    
    // 递归解决左右段各自的最小代价
    calc(l, mid);
    calc(mid + 1, r);

    // 求解跨段的最小代价
    dpl[mid][0] = a[mid];
    dpl[mid][1] = INFLL; // 如果只让 [mid, mid] 变成节假日, 且不能花费让 mid 变成节假日，那么应该初始化为 INF
    if (mid - 1 >= l) {
        dpl[mid - 1][0] = a[mid] + a[mid - 1];
        dpl[mid - 1][1] = a[mid - 1];
    }
    for (int i = mid - 2; i >= l; i--) {
        dpl[i][0] = min(dpl[i + 1][0], dpl[i + 2][0]) + a[i];
        dpl[i][1] = min(dpl[i + 1][1], dpl[i + 2][1]) + a[i];
    }

    dpr[mid + 1][0] = a[mid + 1];
    dpr[mid + 1][1] = INFLL; // 如果只让 [mid + 1, mid + 1] 变成节假日, 且不能花费让 mid + 1 变成节假日，那么应该初始化为 INF
    if (mid + 2 <= r) {
        dpr[mid + 2][0] = a[mid + 1] + a[mid + 2];
        dpr[mid + 2][1] = a[mid + 2];
    }
    for (int i = mid + 3; i <= r; i++) {
        dpr[i][0] = min(dpr[i - 1][0], dpr[i - 2][0]) + a[i];
        dpr[i][1] = min(dpr[i - 1][1], dpr[i - 2][1]) + a[i];
    }

    suf_min[r + 1][0] = suf_min[r + 1][1] = INFLL;
    for (int i = r; i > mid; i--) {
        suf_min[i][0] = min(suf_min[i + 1][0], dpr[i][0]);
        suf_min[i][1] = min(suf_min[i + 1][1], dpr[i][1]);
    }

    for (int i = mid; i >= l; i--){
        int j = i + k - 1;
        j = max(j, mid + 1); // 保证必须是跨左右段的
        if (j <= r) {
            ans = min(ans, dpl[i][0] + min(suf_min[j][0], suf_min[j][1]));
            ans = min(ans, dpl[i][1] + suf_min[j][0]);
        }
    }
}

void solve() {
    cin >> n >> k;
    for (int i = 1; i <= n; i++) {
        cin >> a[i];
    }

    ans = INFLL;
    calc(1, n);

    cout << ans << "\n";
}

int main() {
    #ifdef LOCAL_TEST
    freopen("in.txt", "r", stdin);
    freopen("out.txt", "w", stdout);
    #endif

    ios::sync_with_stdio(false);
    cin.tie(0);
    
    int T = 1;
    cin >> T;
    while (T--) {
        solve();
    }
    
    return 0;
}
```

---

### 题解 10：abc456_f

- 作者：small_lemon_qwq（UID 715948）
- 发布时间：2026-05-03 14:36
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/mxysvebz

转化题意，要选一个长度为 $k$ 的连续段，使得每相邻两个数必须选一个，问最小代价。这里注意：如果选出连续段 $[l,r]$ 且 $l$ 没选，会有一个额外的 $a_{l-1}$ 的代价，$r$ 同理。

另一个状态 $f_{0/1,0/1}$ 表示一个区间的左端点选或不选，且右端点选或不选的最小代价，显然可以直接合并，用线段树就做完了。

但这不够乱搞，我们考虑上 ST 表，一样可以做，跑得还挺快？

实现时，当我们强制一个状态的左右端点不选择时，也允许其被选择，也可以转移。

补充一下线性做法：按 $k$ 分块，块内维护前缀信息和与后缀信息和即可，官解要用什么“Sliding Window Aggregation (SWAG)”，不懂。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int T,n,k,a[200005];
struct node{
	int f[2][2];
	void operator+=(const node&t){
		int s[2][2];
		memset(s,0x3f,sizeof(s));
		for(int i=0;i<2;i++){
			for(int j=0;j<2;j++){
				s[i][j]=min(f[i][0]+t.f[1][j],f[i][1]+t.f[0][j]);
			}
		}
		memcpy(f,s,sizeof(f));
	}
};
node f[18][200005];
node query(int l,int r){
	int k=__lg(r-l+1);
	node ans=f[k][l];
	if(l+(1<<k)-1!=r)ans+=query(l+(1<<k),r);
	return ans;
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>T;
	while(T--){
		cin>>n>>k;
		for(int i=1;i<=n;i++){
			cin>>a[i];
			f[0][i].f[0][0]=0;
			f[0][i].f[0][1]=f[0][i].f[1][0]=f[0][i].f[1][1]=a[i];
		}
		for(int i=1;i<=17;i++){
			for(int j=1;j+(1<<i)-1<=n;j++){
				f[i][j]=f[i-1][j];
				f[i][j]+=f[i-1][j+(1<<i-1)];
			}
		}
		int ans=1e15;
		for(int i=1;i+k-1<=n;i++){
			auto t=query(i,i+k-1);
			ans=min(ans,t.f[1][1]);
			if(i>1)ans=min(ans,a[i-1]+t.f[0][1]);
			if(i+k<=n)ans=min(ans,a[i+k]+t.f[1][0]);
			if(i>1&&i+k<=n)ans=min(ans,a[i-1]+a[i+k]+t.f[0][0]);
		}
		cout<<ans<<'\n';
	}
	return 0;
}
```

---

### 题解 11：题解：AT_abc456_f [ABC456F] Plan Holidays

- 作者：eXquisite_crYstalZ（UID 551673）
- 发布时间：2026-05-02 23:28
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/iwz4lkly

居然一下就想出来了，但没想到这个位置会放 DDP 诶。

显然可以考虑枚举所有长度为 $K$ 的区间，用 DP 计算将这个区间染色的最小代价。

设 $f_{i, 0}$ 表示将从左到右考虑到第 $i$ 个位置，位置 $i$ 免费染色的最小代价，$f_{i, 1}$ 表示将从左到右考虑到第 $i$ 个位置，位置 $i$ 付费染色的最小代价，显然不允许出现连续两个免费染色的位置，所以转移如下：

$$f_{i,0} \gets f_{i-1,1}$$
$$f_{i,1} \gets \min(f_{i-1,0},f_{i-1,1})+A_i$$

有一个特殊情况就是在区间端点处，有可能额外付费染区间外的第一个位置，让区间端点处能免费染色，因此初值是这样：

$$f_{l,0}=A_{l-1}, f_{l,1}=A_{l}$$

取答案是这样：

$$ans=\min(f_{r,0}+A_{r+1},f_{r,1})$$

现在直接做的复杂度是平方级别，枚举区间看起来不太好省，考虑加速转移。

注意到用行向量表示状态时，转移可以写成这样的一个矩阵形式，其中乘法运算被定义为加法，加法运算定义为取 $\min$。

$$
\begin{bmatrix}
\infin & A_i\\
0 & A_i
\end{bmatrix}
$$

有：

$$
\begin{bmatrix}
f_{i-1,0} & f_{i-1,1}
\end{bmatrix}
\times
\begin{bmatrix}
\infin & A_i\\
0 & A_i
\end{bmatrix}
=
\begin{bmatrix}
f_{i,0} & f_{i,1}
\end{bmatrix}
$$

因为可以证明这样的矩阵乘法依旧满足结合律，所以可以用线段树维护一段区间内的转移矩阵的乘积，总复杂度 $O(N \log N)$。

代码：
```cpp
#include <cstdio>
#include <iostream>
#include <cstring>
#include <algorithm>

using namespace std;

typedef long long LL;

const int N = 200010;
const LL INF = 0x3f3f3f3f3f3f3f3f;

int T;
int n, k;
LL a[N];

struct Matrix{
    int len, wid;
    LL a[2][2];
    Matrix operator* (const Matrix &B) const {
        Matrix C;
        C.a[0][0] = min(a[0][0] + B.a[0][0], a[0][1] + B.a[1][0]);
        C.a[0][1] = min(a[0][0] + B.a[0][1], a[0][1] + B.a[1][1]);
        C.a[1][0] = min(a[1][0] + B.a[0][0], a[1][1] + B.a[1][0]);
        C.a[1][1] = min(a[1][0] + B.a[0][1], a[1][1] + B.a[1][1]);
        return C;
    }
}unit;

struct Node{
    int l, r;
    Matrix val;
}tr[N * 4];

void pushup(int u){
    tr[u].val = tr[u << 1].val * tr[u << 1 | 1].val;
}

void build(int u, int l, int r){
    tr[u].l = l, tr[u].r = r;
    if(l == r){
        tr[u].val.a[0][0] = INF;
        tr[u].val.a[0][1] = a[l];
        tr[u].val.a[1][0] = 0;
        tr[u].val.a[1][1] = a[l];
        return;
    }
    int mid = l + r >> 1;
    build(u << 1, l, mid);
    build(u << 1 | 1, mid + 1, r);
    pushup(u);
}

Matrix query(int u, int l, int r){
    if(l > r) return unit;
    if(l <= tr[u].l && r >= tr[u].r) return tr[u].val;
    int mid = tr[u].l + tr[u].r >> 1;
    if(r <= mid) return query(u << 1, l, r);
    else if(l > mid) return query(u << 1 | 1, l, r);
    else{
        Matrix left = query(u << 1, l, r), right = query(u << 1 | 1, l, r);
        return left * right;
    }
}

void solve(){
    scanf("%d%d", &n, &k);
    for(int i = 1; i <= n; i++)
        scanf("%lld", &a[i]);
    a[0] = a[n + 1] = INF;
    build(1, 1, n);
    LL ans = INF;
    for(int l = 1; l + k - 1 <= n; l++){
        int r = l + k - 1;
        Matrix base;
        base.len = 1, base.wid = 2;
        base.a[0][0] = a[l - 1];
        base.a[0][1] = a[l];
        base.a[1][0] = INF;
        base.a[1][1] = INF;
        base = base * query(1, l + 1, r);
        ans = min(ans, min(base.a[0][0] + a[r + 1], base.a[0][1]));
    }
    printf("%lld\n", ans);
}

int main(){
    unit.len = 2, unit.wid = 2;
    unit.a[0][0] = 0;
    unit.a[0][1] = INF;
    unit.a[1][0] = INF;
    unit.a[1][1] = 0;
    scanf("%d", &T);
    while(T--)
        solve();
    return 0;
}
```

---

### 题解 12：题解：AT_abc456_f [ABC456F]  Plan Holidays

- 作者：Exscallop64_（UID 732034）
- 发布时间：2026-05-03 10:26
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/yleb6c65

## 题目简述

高桥想在 $n$ 天中安排自己的日程。最初，没有一天是节假日。

他可以重复以下任意一种操作，次数不限：

- 选择一个整数 $i$（$1 \le i \le n$），将第 $i$ 天设为节假日。该操作花费 $a_i$。  
- 选择一个整数 $i$（$2 \le i < n$），要求第 $i-1$ 天和第 $i+1$ 天都已经是节假日，然后将第 $i$ 天设为节假日。该操作免费。

求要制造出连续 $k$ 天或更长的节假日段所需的最小总花费。多测。

## 思路

显然考虑 DP，令 $f_{i,j,x}$ 表示考虑完前 $i$ 天，连续了 $j$ 天假期，$x$ 若为 $0$ 表示第 $i$ 天采用第一种方式变为假期，$1$ 表示采用第二种方式。

那么我们不难有以下转移：

$$
f_{i,j,0} \gets f_{i-1,j-1,1}\\
f_{i,j,1} \gets \min(f_{i-1,j-1,1}, f_{i-1,j-1,0}) + a_i
$$

初始 $f_{i,0,0} = 0$，$f_{i,0,1}=+\infty$。最后的答案为 $\min\limits_{i=1}^{n} \min(f_{i,k,1},f_{i,k+1,1})$。需要注意最后的假期长度可能为 $k$ 或 $k+1$。

直接做 DP 是 $O(nk)$ 的，第一反应感觉是整体 DP，但是不可做。注意到我们只要 $f_{i,k,1}$ 和 $f_{i,k+1,1}$ 的值，而不关心过程中其他 $f$ 值。考虑把转移形式写成 $(\min, +)$ 矩乘。

$$
\begin{bmatrix} +\infty & 0 \\ a_i & a_i\end{bmatrix}\begin{bmatrix} f_{i-1,j-1,0}\\ f_{i-1,j-1,1}\end{bmatrix} = \begin{bmatrix} f_{i,j,0}\\ f_{i,j,1}\end{bmatrix}
$$

我们还可以照猫画虎地把 $\begin{bmatrix} f_{i-1,j-1,0}\\ f_{i-1,j-1,1}\end{bmatrix}$ 替换掉，不用递推了。令 $\Alpha_i = \begin{bmatrix} +\infty & 0 \\ a_i & a_i\end{bmatrix}$，则展开后有：

$$
\begin{bmatrix} f_{i,j,0}\\ f_{i,j,1}\end{bmatrix} = \Alpha_i\Alpha_{i-1}\dots\Alpha_{i-j+1}\begin{bmatrix} f_{i-j,0,0}\\ f_{i-j,0,1}\end{bmatrix}=\Alpha_i\Alpha_{i-1}\dots\Alpha_{i-j+1}\begin{bmatrix} 0\\ +\infty\end{bmatrix}
$$

可以发现是一段区间乘，直接无脑使用线段树维护。于是我们可以对于每个 $i$ 在 $O(\log n)$ 的时间内快速计算 $f_{i,k,1}$ 和 $f_{i,k+1,1}$。

时间复杂度 $O(n \log n)$。空间复杂度 $O(n)$。

```cpp
#include<bits/stdc++.h>

using namespace std;

using ll = long long;

const int MAXN = 2e5 + 5;
const ll INF = 1e16;

int n, k, a[MAXN];

struct Matrix{
  ll a00, a01, a10, a11;

  Matrix operator * (const Matrix &x){
    Matrix res;
    res.a00 = min(a00 + x.a00, a01 + x.a10);
    res.a01 = min(a00 + x.a01, a01 + x.a11);
    res.a10 = min(a10 + x.a00, a11 + x.a10);
    res.a11 = min(a10 + x.a01, a11 + x.a11);
    return res;
  }
}tr[MAXN << 2];

const Matrix I = {0, INF, INF, 0};

void Build(int i, int l, int r){
  if(l == r) return tr[i] = {INF, 0, a[l], a[l]}, void();
  int mid = (l + r) >> 1;
  Build(i << 1, l, mid);
  Build(i << 1 |1, mid + 1, r);
  tr[i] = tr[i << 1 | 1] * tr[i << 1];
}

Matrix Query(int i, int l, int r, int ql, int qr){
  if(qr < ql || r < ql || qr < l) return I;
  if(ql <= l && r <= qr) return tr[i];
  int mid = (l + r) >> 1;
  return Query(i << 1 | 1, mid + 1, r, ql, qr) * Query(i << 1, l, mid, ql, qr);
}

void Solve(){
  cin >> n >> k;
  for(int i = 1; i <= n; i++) cin >> a[i];
  ll ans = INF;
  Build(1, 1, n);
  for(int i = k; i <= n; i++){
    ans = min(ans, Query(1, 1, n, i - k + 1, i).a10);
    if(i > k) ans = min(ans, Query(1, 1, n, i - k, i).a10);
  }
  cout << ans << '\n';
}

int main(){
  ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
  int T; for(cin >> T; T; Solve(), T--);
  return 0;
}
``````

---

### 题解 13：题解：AT_abc456_f [ABC456F] Plan Holidays

- 作者：ExoplanetaryMigrate（UID 1424067）
- 发布时间：2026-05-04 09:11
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/jqy0luld

分享一种线段树维护区间矩阵乘法做动态 DP 的做法。

首先显然，最优解的区间长度一定是 $k$ 或 $k+1$ 的。那么我们就把问题转化为“给定一个序列，你需要将一些点染色使得区间里所有未染色的格子左右都染了色”。

考虑 DP，设 $f_i$ 为 $i$ 作为右端点染色的最小花费，$l$ 为当前区间左端点，易得 $f_l=a_l,f_{l+1}=a_l+a_{l+1},f_i=\min(f_{i-1},f_{i-2})+a_i$。这种暴力 dp 显然过不了。考虑优化，我们发现这就是 $(\min,+) $ 矩阵乘法形式（就是正常矩阵乘法 $\times$ 换成 $+$，$+$ 换成 $\min$）。列出矩阵乘法形式：

$$ \begin{bmatrix}  f_{i-1}\\ f_{i}   \end{bmatrix} = \begin{bmatrix} \infty & 0 \\ a_{i} & a_{i}  \end{bmatrix} \times \begin{bmatrix}  f_{i-2}\\ f_{i-1}   \end{bmatrix}$$

单位矩阵为 $$\begin{bmatrix} \infty & 0 \\ 0 & \infty  \end{bmatrix}$$。

对于区间 $[l,r]$，$$\begin{bmatrix} f_r \\ f_{r-1}  \end{bmatrix}= \begin{bmatrix} \infty & 0 \\ a_{r} & a_{r}  \end{bmatrix} \times \begin{bmatrix} \infty & 0 \\ a_{r-1} & a_{r-1}  \end{bmatrix} \times \cdots \times \begin{bmatrix} \infty & 0 \\ a_{l+1} & a_{l+1}  \end{bmatrix} \times \begin{bmatrix} \infty \\ a_l \end{bmatrix}$$。

由于这种矩阵乘法满足结合律，可以用线段树维护。



```cpp
#include<bits/stdc++.h>
#define int long long

using namespace std;
void debug(int u){
	cerr<<u<<"-\n";
}
inline int read(){
	int x=0,f=0;char ch=getchar();
	while(ch<'0'||ch>'9'){
		f|=ch=='-';
		ch=getchar();
	}
	while(ch>='0'&&ch<='9'){
		x=(x<<1)+(x<<3)+(ch^48);
		ch=getchar();
	}
	return f?-x:x;
}
constexpr int N=200007,inf=1e18;
struct mat{
	int a[4][4];
	int nn;
	mat(){
//		memset(a,0x3f,sizeof a);
		nn=2;
		a[1][1]=0;a[1][2]=inf;a[2][1]=inf;a[2][2]=0;
	}
	mat(int a11,int a12,int a21,int a22){
		nn=2;
		a[1][1]=a11;a[1][2]=a12;a[2][1]=a21;a[2][2]=a22;
	}
	mat operator*(const mat&b)const{
		mat res(inf,inf,inf,inf);
		res.nn=nn;
		for(int i=1;i<=nn;i++){
			for(int k=1;k<=nn;k++){
//				if(a[i][k]==inf) continue;
				for(int j=1;j<=nn;j++){
//					if(b.a[k][j]==inf) continue;
					res.a[i][j]=min(res.a[i][j],a[i][k]+b.a[k][j]);
				}
			}
		}
		return res;
	}
};
mat seg[N*5];
int a[N],n,k;
#define lc(u) (u<<1)
#define rc(u) (u<<1|1)
#define mid (l+r>>1)
void pushup(int u){
	seg[u]=seg[rc(u)]*seg[lc(u)];
}
void build(int u,int l,int r){
	if(l==r){
		seg[u]=mat(inf,0,a[l],a[l]);return;
	}
	build(lc(u),l,mid);
	build(rc(u),mid+1,r);
	pushup(u);
}
mat qry(int u,int l,int r,int ql,int qr){
	if(ql>r||qr<l)return mat();
	if(ql<=l&&r<=qr)return seg[u];
	return qry(rc(u),mid+1,r,ql,qr)*qry(lc(u),l,mid,ql,qr);
}
int solve(int K){
	if(k>n)return inf;
	int ans=inf;
	for(int l=1;l+K-1<=n;l++){
		int r=l+K-1;
		if(K==1)ans=min(ans,a[l]);
		else{
			mat u=qry(1,1,n,l+1,r);
			int v=u.a[2][2]+a[l];
			ans=min(ans,v);
		} 
	}
	return ans;
}
signed main(){
//	freopen("T.in","r",stdin);
//	freopen("T.out","w",stdout);
	int T=read();
	while(T--){
		n=read(),k=read();
		for(int i=1;i<=n;i++)a[i]=read();
		build(1,1,n);
		printf("%lld\n",min(solve(k),solve(k+1)));
	}
	return 0;
}

```

---

### 题解 14：ABC456F

- 作者：Hamburger999（UID 1045301）
- 发布时间：2026-05-03 14:16
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/84ugpc5y

考虑 $O(nk)$ 做法怎么做。

将区间 $[l,r]$ 全部变为假期可以使用以下操作：

1. 选择 $l=p_1,p_2,\cdots,p_{|p|}=r$，满足 $\forall 1 \le i < k,1 \le p_{i+1}-p_i \le 2$。
2. 耗费 $\sum_{i=1}^{|p|} A_{p_i}$ 的代价，将 $p_1,p_2,\cdots,p_k$ 变为假期。
3. 将 $[l,r]$ 中剩下的未变成假期的天变为假期。由于 $p_1=l,p_k=r,1 \le p_{i+1}-p_i \le 2$，这是可行的。

考虑一个 DP：设 $f_i$ 表示：已经确定了 $[l,i]$ 内的 $p$ 的选法，且 $p_{|p|}=i$ 的最小代价。

则有 $f_i=\min\{f_{i-1},f_{i-2}\}+A_i$。初值 $f_{l}=A_{l},f_{l-1}=+\infin$。

显然我们只需要考虑长度为 $k$ 或者 $k+1$ 的区间 $[l,r]$ 即可，时间复杂度 $O(nk)$。

看到这个式子适合 DDP，设 $*$ 为 $(\min,+)$ 矩阵乘法。将转移写为以下形式：

$$
\begin{bmatrix}
f_{i} & f_{i-1}
\end{bmatrix}
*
\begin{bmatrix}
A_i & 0 \\
A_i & +\infin
\end{bmatrix}
=
\begin{bmatrix}
f_{i+1} & f_{i}
\end{bmatrix}
$$

设 $F(l,r)$ 为区间 $[l,r]$ 的 $\begin{bmatrix}
A_i & 0 \\
A_i & +\infin
\end{bmatrix}
$ 连乘积，将区间 $[l,r]$ 全部变为假期的最小代价为 $A_l+F(l+1,r)_{0,0}$。

特别地，认为当 $l>r$ 时 $F(l,r)=
\begin{bmatrix}
0 & +\infin \\
+\infin & 0
\end{bmatrix}
$（单位矩阵）。

使用线段树维护 $F(l,r)$，时间复杂度为 $O(n \log n)$。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=200100,inf=0x3f3f3f3f3f3f3f3f; int x[N],t,n,k,ans;
struct mat{
	int a[2][2];
	mat(){a[0][0]=a[1][1]=0,a[0][1]=a[1][0]=inf;}
	mat(int x1,int x2,int x3,int x4){a[0][0]=x1,a[0][1]=x2,a[1][0]=x3,a[1][1]=x4;}
	int* operator[](int x){return a[x];}
}g[N];
mat operator*(mat a,mat b){ mat res;
	res[0][0]=min(a[0][0]+b[0][0],a[0][1]+b[1][0]);
	res[0][1]=min(a[0][0]+b[0][1],a[0][1]+b[1][1]);
	res[1][0]=min(a[1][0]+b[0][0],a[1][1]+b[1][0]);
	res[1][1]=min(a[1][0]+b[0][1],a[1][1]+b[1][1]);
	return res;
}
void operator*=(mat &a,mat b){a=a*b;}
struct Segtree{
	struct Node{int l,r; mat sum;}tr[N<<2];
	void pushup(int u){tr[u].sum=tr[u<<1].sum*tr[u<<1|1].sum;}
	void build(int u,int l,int r){
		tr[u].l=l,tr[u].r=r; if(l==r) return tr[u].sum=g[l],void();
		int mid=(l+r)>>1; build(u<<1,l,mid),build(u<<1|1,mid+1,r); pushup(u);
	}
	void modify(int u,int p,mat v){ int mid=(tr[u].l+tr[u].r)>>1;
		if(tr[u].l==tr[u].r) return tr[u].sum=v,void();
		if(p<=mid) modify(u<<1,p,v); if(mid<p) modify(u<<1|1,p,v); pushup(u);
	}
	mat query(int u,int l,int r){ int mid=(tr[u].l+tr[u].r)>>1;
		if(l>r) return mat();
		if(l<=tr[u].l&&tr[u].r<=r) return tr[u].sum; mat res;
		if(l<=mid) res*=query(u<<1,l,r); if(mid<r) res*=query(u<<1|1,l,r); return res;
	}
}T;
signed main(){
	cin>>t; while(t--){
		cin>>n>>k;
		for(int i=1;i<=n;i++) cin>>x[i],g[i]=mat(x[i],0,x[i],inf); T.build(1,1,n);
		ans=inf; for(int i=1;i<=n-k+1;i++) ans=min(ans,x[i]+T.query(1,i+1,i+k-1)[0][0]);
		for(int i=1;i<=n-k;i++) ans=min(ans,x[i]+T.query(1,i+1,i+k)[0][0]);
		cout<<ans<<endl;
	}
}
```

---

