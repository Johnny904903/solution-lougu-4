# AT_ttpc2019_m Inversion Numbers of Tree

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_ttpc2019_m

## 题目描述

有一棵包含 $N$ 个顶点的树，顶点编号为 $1$ 到 $N$。这棵树的第 $i$ 条边连接顶点 $A_i$ 和顶点 $B_i$。

对于这棵树，定义以顶点 $r$ 作为根时的“转倒数”如下：

- 满足如下条件的有序对 $(u, v)\ (u < v)$ 的个数：从顶点 $r$ 到顶点 $u$ 的简单路径的端点或路径上的边包含顶点 $v$。

请你对于所有 $1$ 到 $N$ 的整数 $r$，分别求出以顶点 $r$ 为根时的转倒数。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$  
> $A_1$ $B_1$  
> $\vdots$  
> $A_{N-1}$ $B_{N-1}$

## 输出格式

输出共 $N$ 行。第 $i$ 行输出以顶点 $i$ 为根时的转倒数。

## 样例

### 样例输入 #1

```text
3
1 3
2 3
```

### 样例输出 #1

```text
1
2
2
```

### 样例输入 #2

```text
7
1 4
1 6
2 4
2 5
3 4
4 7
```

### 样例输出 #2

```text
2
3
4
3
7
7
9
```

## 提示

### 限制条件

- 所有输入均为整数。
- $2 \leq N \leq 10^{5}$
- $1 \leq A_i, B_i \leq N$
- 给定的图一定是一棵树。

### 样例解释 1

- 以顶点 $1$ 为根时，转倒数为 $1$，对应的 $(u, v) = (2, 3)$。
- 以顶点 $2$ 为根时，转倒数为 $2$，对应的 $(u, v) = (1, 2),\ (1, 3)$。
- 以顶点 $3$ 为根时，转倒数为 $2$，对应的 $(u, v) = (1, 3),\ (2, 3)$。

由 ChatGPT 4.1 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：题解：AT_ttpc2019_m Inversion Numbers of Tree

- 作者：OldDriverTree（UID 681036）
- 发布时间：2024-01-20 22:21
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/advai9w5

双倍经验：ABC337G。

# Solution

换根 $\texttt{DP}$，设 $f_x$ 表示以 $x$ 为根的逆序对个数。

先求出 $f_1$ 的值，枚举路径的另一个端点 $u$，$u$ 对 $f_1$ 的贡献就是 $u$ 到 $1$ 的路径上大于 $u$ 的节点个数，$\texttt{DFS}$ 一遍，拿树状数组搞一下就行了。

再考虑求出 $f_{fa_u}$ 后，怎么求出 $f_u$ 的值。

先考虑对于在 $u$ 子树内的节点 $x$ 对 $f_u$ 贡献的变化，由于到 $u$ 的路径上都少了一个节点 $fa_u$，答案就减少了 $\sum_{x\in tree_u} [y<fa_x]$。

再考虑子树外的节点 $x$ 对 $f_u$ 贡献的变化，由于到 $u$ 的路径上都多了一个节点 $u$，答案就增加了 $\sum_{x\not\in tree_u} [x<u]$。考虑补集转化，用整棵树的个数减去子树内的个数，就是 $u-1-\sum_{x\in tree_u} [x<u]$。

那么只需要维护 $u$ 子树内的所有数构成的树状数组就能求出 $f_u$，$\texttt{DSU on tree}$ 即可，时间复杂度 $O(n\log^2 n)$。

# Code
```c++
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=1e5+1;
int siz[N],son[N];
vector<int> g[N];
long long f[N];
int n,Son,T[N];
int w[N];

int read() {
	int x=0; char c=0; while (!isdigit(c) ) c=getchar();
	while (isdigit(c) ) x=(x<<3)+(x<<1)+(c&15),c=getchar();
	return x;
}
void add(int x,int v) { while (x<=n) T[x]+=v,x+=x&-x; }
int query(int x,int sum=0) { while (x) sum+=T[x],x&=x-1; return sum; }

void dfs1(int u,int fa)
{
	siz[u]=1,add(u,1);
	f[1]+=query(n)-query(u);
	for (int v:g[u]) if (v^fa) {
		dfs1(v,u),siz[u]+=siz[v];
		if (siz[v]>siz[son[u] ]) son[u]=v;
	}
	add(u,-1);
}
void add(int u,int fa,int w) {
	add(u,w); for (int v:g[u])
	if (v^fa&&v^Son) add(v,u,w);
}
void dfs(int u,int fa) {
	for (int v:g[u]) if (v^fa&&v^son[u]) dfs(v,u),add(v,u,-1);
	if (son[u]) dfs(son[u],u),Son=son[u]; add(u,fa,1),Son=0;
	if (fa) w[u]=-query(fa-1)+u-1-query(u-1);
}
void solve(int u,int fa) {
	for (int v:g[u]) if (v^fa)
	f[v]=f[u]+w[v],solve(v,u);
}
main()
{
	n=read();
	for (int i=1,x,y;i<n;i++)
	{
		x=read(),y=read();
		g[x].push_back(y);
		g[y].push_back(x);
	}
	dfs1(1,0),dfs(1,0),solve(1,0);
	for (int i=1;i<=n;i++) printf("%lld\n",f[i]);
	return 0;
}
```

---

