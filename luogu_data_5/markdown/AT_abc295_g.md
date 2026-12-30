# AT_abc295_g [ABC295G] Minimum Reachable City

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc295_g

## 题目描述

有一个包含 $N$ 个顶点的有向图 $G_S$，顶点编号为 $1$ 到 $N$。$G_S$ 有 $N-1$ 条边，第 $i$ 条边（$1\leq i\leq N-1$）是从顶点 $p_i$（$1\leq p_i\leq i$）指向顶点 $i+1$。

有一个包含 $N$ 个顶点的有向图 $G$，顶点编号为 $1$ 到 $N$。最初，$G$ 与 $G_S$ 完全相同。现在有 $Q$ 个关于 $G$ 的操作，请按给定顺序依次处理。操作有以下两种类型：

- `1 u v` ：在 $G$ 中添加一条从顶点 $u$ 到顶点 $v$ 的有向边。保证满足以下条件：
  - $u\neq v$
  - 在 $G_S$ 上，从顶点 $v$ 沿若干条边可以到达顶点 $u$
- `2 x` ：输出在 $G$ 上，从顶点 $x$ 沿若干条边可以到达的所有顶点（包括 $x$）中，编号最小的顶点编号。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$
> 
> $p_1$ $p_2$ $\dots$ $p_{N-1}$
> 
> $Q$
> 
> $\mathrm{query}_1$
>
> $\mathrm{query}_2$
>
> $\vdots$
>
> $\mathrm{query}_Q$

其中，$\mathrm{query}_i$ 表示第 $i$ 个操作，格式如下之一：

> $1$ $u$ $v$

> $2$ $x$

## 输出格式

设第 $2$ 类操作的次数为 $q$，请输出 $q$ 行。第 $j$ 行（$1\leq j\leq q$）输出第 $j$ 个 $2$ 类操作的答案。

## 样例

### 样例输入 #1

```text
5
1 2 3 3
5
2 4
1 4 2
2 4
1 5 1
2 4
```

### 样例输出 #1

```text
4
2
1
```

### 样例输入 #2

```text
7
1 1 2 2 3 3
10
2 5
1 5 2
2 5
1 2 1
1 7 1
1 6 3
2 5
2 6
2 1
1 7 1
```

### 样例输出 #2

```text
5
2
1
1
1
```

## 提示

## 限制条件

- $2\leq N\leq 2\times 10^5$
- $1\leq Q\leq 2\times 10^5$
- $1\leq p_i\leq i$
- 对于第 $1$ 类操作：
  - $1\leq u,v\leq N$
  - $u\neq v$
  - 在 $G_S$ 上，从顶点 $v$ 沿若干条边可以到达顶点 $u$
- 对于第 $2$ 类操作，$1\leq x\leq N$
- 所有输入均为整数

## 样例解释 1

- 在第 $1$ 个操作时，从顶点 $4$ 出发在 $G$ 上能够到达的顶点只有 $4$。
- 在第 $3$ 个操作时，从顶点 $4$ 出发在 $G$ 上能够到达的顶点为 $2,3,4,5$。
- 在第 $5$ 个操作时，从顶点 $4$ 出发在 $G$ 上能够到达的顶点为 $1,2,3,4,5$。

由 ChatGPT 4.1 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：小清新并查集应用

- 作者：EnofTaiPeople（UID 502410）
- 发布时间：2023-03-27 15:10
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/ee4r7j91

题意给定一棵外向树，每次修改为连一条有向边 $(u,v)$ 保证 $v$ 可以到达 $u$，查询某一个节点能到达的编号最小的点。

发现每次连边是缩点的过程，而且**一定**是将 $u,v$ 路径上强连通分量合并，显然可以用并查集维护。

当然，$u,v$ 路径中的点也会一同合并，具体地，用编号最小点表示一个强连通分量，每次只需要将 $v$ 往上跳并将沿途的所有强连通分量的父亲指向 $u$ 就可以了。

时间复杂度 $O(q\alpha(n)+n)$，空间 $O(n)$。

[考场上](https://atcoder.jp/contests/abc295/submissions/40040053)是暴力跳的，似乎并没有被卡？

---

### 题解 2：ABC295G题解

- 作者：Zimo_666（UID 911610）
- 发布时间：2023-07-20 20:04
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/zxrd5mvp

# [[ABC295G] Minimum Reachable City](https://www.luogu.com.cn/problem/AT_abc295_g)

### Description

给定一张点数为 $N$ 的有向图，初始 $p_i(1\leq p_i \leq i,1 \leq i < N)$ 连向 $i+1$。

$Q$ 次操作，有两种：

\- `1 u v`：$u$ 向 $v$ 连一条有向边，保证最开始时 $v$ 能到达 $u$，$u \ne v$。

\- `2 x`：询问 $x$ 能到达的点中编号最小的点。

### Solutions

- 操作一可以看作 $u \to v$ 路径上所有点向 $v$ 连边，我们可以优化为每个点向父节点连边。

- 操作二相当于从 $x$ 出发，沿我们添加的边向上走到最高点。

  我们考虑使用并查集实现，操作一暴力跳就可以。

### Code

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2e5+7;
int n,q,op,u,v;
int p[N],f[N];
int find(int x){return x==f[x]?x:f[x]=find(f[x]);}
void merge(int x,int y){
	x=find(x);y=find(y);
	if(x==y) return;
	f[y]=x;
}
int main(){
	scanf("%d",&n);
	for(int i=2;i<=n;++i) scanf("%d",&p[i]);
	for(int i=1;i<=n;++i) f[i]=i;
	scanf("%d",&q);
	while(q--){
		scanf("%d",&op);
		if(op==1){
			scanf("%d%d",&u,&v);
			u=find(u);
			while(u>v){
				merge(p[u],u);u=find(u);
			}
		}
		else scanf("%d",&u),printf("%d\n",find(u));
	}
	return 0;
}
```

---

### 题解 3：ABC295G 题解

- 作者：Alarm5854（UID 181378）
- 发布时间：2023-03-27 07:59
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/mnao1iho

题意：给定一张有向树，边从父亲走向儿子，然后加入一些边 $(u,v)$，满足在原先的有向树中 $v$ 可达 $u$，求出一个节点 $u$ 的所有可达点中编号最小的点是什么。

这道题目的核心就是在于父亲的编号一定小于儿子的编号，以及新加入的边可以马上构成一个简单环，有了这两点，其实就可以用并查集了。

观察 $(u,v)$ 一定是返祖边，于是在 $u$ 跳到深度不大于 $v$ 之前，可以暴力合并 $u$ 和最近一个不与 $u$ 在同一个并查集里的 $w$，然后合并 $u$ 和 $w$。查询操作就是查询与 $u$ 在同一个并查集的最小节点。由于每合并一次，总有效点的数量都会减一，因此，时间复杂度为 $O(n\alpha(n))$。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2e5+7;
int n,q,op,u,v,p[N],f[N];
int get(int x){
	return x==f[x]?x:f[x]=get(f[x]);
}
void merge(int x,int y){//注意，这里强制 x<y
	x=get(x);
	y=get(y);
	if(x==y)
		return;
	f[y]=x;
}
int main(){
	scanf("%d",&n);
	for(int i=2;i<=n;++i)
		scanf("%d",p+i);
	for(int i=1;i<=n;++i)
		f[i]=i;
	scanf("%d",&q);
	while(q--){
		scanf("%d",&op);
		if(op==1){
			scanf("%d%d",&u,&v);
			u=get(u);
			while(u>v){//直接暴力合并即可
				merge(p[u],u);//一定是 p[u] 在前
				u=get(u);
			}
		}
		else{
			scanf("%d",&u);
			printf("%d\n",get(u));
		}
	}
	return 0;
}
```

---

### 题解 4：AT_abc295_g题解

- 作者：HSY66666（UID 1015795）
- 发布时间：2024-01-06 15:24
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/vu5ll9cv

## Description
给定一张有向树，边从父亲走向儿子，子节点的权值严格大于父节点。有两种操作共 $Q$ 个：第一个是连一条从某个节点连到自己某个祖先的有向边。第二个是查询某节点可到达的最小权值。
## Solutions
核心就在于父亲的编号一定小于儿子的编号以及新加入的边可以马上构成一个简单环，且一定是强连通图，不难发现这题可以用并查集,操作一可以使用暴力跳算法就可以。
## Code
```cpp
#include<bits/stdc++.h>
using namespace std;
int cnt,q,u,n,v,x[200002],p[200002],f[200002];
int findd(int x)
{
	if(f[x]==x)
	{
		return x;
	}
	return f[x]=findd(f[x]);
}
int main()
{
	scanf("%d",&n);
	for(int i=1;i<=n;i++)
	{
		f[i]=i;
	}
	for(int i=2;i<=n;i++)
	{
		scanf("%d",&p[i]);
	}
	scanf("%d",&q);
	for(int i=1;i<=q;i++)
	{
		scanf("%d",&cnt);
		if(cnt==1)
		{
			scanf("%d%d",&u,&v);
			u=findd(u);
			while(u>v)
			{
				int fa=findd(p[u]);
				int fb=findd(u);
				if(fa!=fb)
				{
					f[fb]=p[u];
				}
				u=findd(u);
			}
		}
		else
		{
			scanf("%d",&u);
			printf("%d\n",findd(u));
		}
	}
	return 0;
}
```

---

### 题解 5：ABC295G 题解

- 作者：Register_int（UID 406941）
- 发布时间：2023-03-29 20:18
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3xjs9rn6

考虑动态将树上的 SCC 缩成一点。根据题目操作的条件，容易发现每次最多将一段链缩为一点。维护一个并查集，每个并查集表示一个 SCC。修改时，我们不断从 $u$ 所在的并查集往上跳，同时合并尚未被合并的 $p_u$ 与 $u$。容易发现，任意一个节点最多只会与他的父节点合并一次，因此时间复杂度为 $O(n\log n)$。

# AC 代码

```cpp
#include <bits/stdc++.h>

using namespace std;

typedef long long ll;

const int MAXN = 2e5 + 10;

int n, q, p[MAXN], fa[MAXN];

int find(int k) {
	return k == fa[k] ? k : fa[k] = find(fa[k]);
}

int merge(int u, int v) {
	return (u = find(u)) != (v = find(v)) ? fa[u] = v : 0;
}

int ans[MAXN];

inline 
int &get(int k) {
	return ans[find(k)];
}

int opt, u, v, k;

int main() {
	scanf("%d", &n);
	for (int i = 2; i <= n; i++) scanf("%d", &p[i]);
	for (int i = 1; i <= n; i++) fa[i] = i, ans[i] = i;
	for (scanf("%d", &q); q--;) {
		scanf("%d%d", &opt, &u);
		if (opt == 1) for (scanf("%d", &v); get(u) > v; k = get(u), get(merge(k, p[k])) = get(p[k]));
		else printf("%d\n", get(u));
	}
}
```

---

### 题解 6：[ABC295G] Minimum Reachable City 题解

- 作者：六楼溜刘（UID 537230）
- 发布时间：2023-03-27 16:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/v386znzo

## 题意
- 给你一棵有 $N$ 个节点的树，每条边是指向子节点的有向边，子节点的权值严格大于父节点。
- 有两种操作共 $Q$ 个：
	- 第一个是连一条从某个节点连到自己某个祖先的有向边。
   - 第二个是查询某节点可到达的最小权值。
- $0 \le N,Q \le 2\times 10^5$，节点权值互不相等。

## 题解
我感觉这题比 EF 都简单，但是我赛时卡 E 了没做 QAQ。

首先由于子节点权值严格大于父节点，所以每次查询结果必定是可达的深度最小的节点。

容易发现，当我们把节点 $u$ 和某个祖先 $v$ 连在一起，从 $v$ 到 $u$ 的这条链均可到达 $v$ 节点。

我们考虑并查集，最初每个集合只有一个节点，当我们修改时，就把 $u$ 到 $v$ 这条链所有节点加到集合 $v$ 里，查询时直接查询所在集合最小的权值即可。

注意到每次修改时，可以跳到当前集合中深度最小的节点再执行合并操作，故除了每次修改的点本身以外每个点至多被访问一次。故复杂度为 $O((n+m)\log n)$（如果只跑路径压缩不跑按秩合并）。

```cpp
#include<iostream>
#include<algorithm>
#include<string.h>
#define mem(a,b) memset(a,b,sizeof(a))
#include<vector>
#define pbk(a) emplace_back(a)
#define forup(i,s,e) for(register int i=(s);i<=(e);i++)
#define fordown(i,s,e) for(register int i=(s);i>=(e);i--)
#define gc getchar()
inline int read(){//快读
    int x=0,f=1;char c;
    while(!isdigit(c=gc)) if(c=='-') f=-1;
    while(isdigit(c)){x=(x<<3)+(x<<1)+(c^48);c=gc;}
    return x*f;
}
#undef gc
const int N=2e5+5,inf=0x3f3f3f3f;
int n,q,f[N];
int fa[N];
int getfa(int x){return x==fa[x]?x:fa[x]=getfa(fa[x]);}
signed main(){
	n=read();
	forup(i,1,n-1){
		f[i+1]=read();
		fa[i]=i;
	}
	fa[n]=n;
	q=read();
	while(q--){
		int op=read();
		if(op==1){
			int u=read(),v=read();
			int ll=getfa(u);
			while(ll>v){//只要跳到的地方比 v 小就说明已经跳出那条链了
				if(getfa(ll)!=getfa(f[ll])){
					fa[getfa(ll)]=getfa(f[ll]);
				}
				ll=getfa(ll);
			}
		}else{
			int x=read();
			printf("%d\n",getfa(x));
		}
	}
}
```

---

### 题解 7：AT_abc295_g 题解

- 作者：DaydreamWarrior（UID 407214）
- 发布时间：2023-03-27 08:04
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/l648d28j

[更坏的阅读体验](https://rainlycoris.github.io/#/post/20)

## 题意简述

给定一张点数为 $N$ 的有向图，初始 $p_i(1\leq p_i \leq i,1 \leq i < N)$ 连向 $i+1$。

$Q$ 次操作，有两种：
- `1 u v`：$u$ 向 $v$ 连一条有向边，保证最开始时 $v$ 能到达 $u$，$u \ne v$。
- `2 x`：询问 $x$ 能到达的点中编号最小的点。

## 分析

最开始时，$u$ 能到达的所有点都比 $u$ 大。而操作 $1$ 形成了一个强联通分量，走强联通分量内部的点才可能达到更小的点。

一个点 $x$ 能达到的最小的点在 $x$ 所在的强连通分量里，用并查集维护即可。

## 代码
```cpp
const int N = 200005;
int fa[N],p[N];
int n;

int find(int x){
    if(fa[x]==x)
        return fa[x];
    return fa[x]=find(fa[x]);
}

int main(){
    cin >> n;
    for(int k=2;k<=n;k++)
        cin >> p[k];
    for(int k=1;k<=n;k++)
        fa[k] = k;
    int q;
    cin >> q;
    while(q--){
        int t;
        cin >> t;
        if(t==1){
            int u,v;
            cin >> u >> v;
            u = find(u),v = find(v);
            while(find(u)!=v){
                fa[find(u)] = find(p[u]);
                u = p[u];
            }
            fa[find(u)] = v;
        }
        else{
            int x;
            cin >> x;
            cout << find(x) << endl;
        }
    }
    return 0;
}
```

## 闲话

警惕 abc 打普及 G 牌。

---

### 题解 8：ABC295G 题解

- 作者：bmatrix（UID 393767）
- 发布时间：2023-03-27 07:59
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/oynobnhv

[题面](https://www.luogu.com.cn/problem/AT_abc295_g)

不难发现初始图 $G_S$ 就是一棵树，边的方向由父亲到儿子。那么在进行连边操作之前，每个节点能到达的编号最小的节点就是其子树中编号最小的节点。又因为题目里的连边操作都是从小编号连到大编号的，所以每个节点子树中编号最小的节点就是它本身。

观察连边操作的限制：
1. $u\neq v$
2. 保证在连这条边之前，存在一条由 $v$ 到 $u$ 的路径。

显然由于第二条限制，每次连边必然出环，也就必然出现强连通分量。强连通分量里任意两点可以相互到达，所以询问时就找强连通分量里编号最小的点。由于连的一定是返租边，所以用并查集维护强连通，合并时暴力往上跳即可。感性理解或者势能分析一下都能发现均摊复杂度（应该）是 $O(n\alpha(n))$ 的。

代码：
```cpp
#include<bits/stdc++.h>
#define endl '\n'
#define rep(i, s, e) for(int i = s, i##E = e; i <= i##E; ++i)
#define per(i, s, e) for(int i = s, i##E = e; i >= i##E; --i)
#define F first
#define S second
//#define int ll
#define gmin(x, y) ((x > y) && (x = y))
#define gmax(x, y) ((x < y) && (x = y))
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
typedef long double f128;
typedef pair<int, int> pii;
constexpr int N = 2e5 + 5;
int n, q, pa[N], fa[N];
int find(int x) {
    return fa[x] == x ? x : fa[x] = find(fa[x]);
}
vector<int> to[N];
signed main() {
#ifdef ONLINE_JUDGE
    ios::sync_with_stdio(0);
    cin.tie(0), cout.tie(0);
#endif
    cin >> n;
    rep(i, 1, n - 1) {
        int x; cin >> x;
        pa[i + 1] = x;
        to[x].push_back(i + 1);
    }
    iota(fa + 1, fa + n + 1, 1);
    cin >> q;
    while(q--) {
        int op; cin >> op;
        if(op == 1) {
            int x, y; cin >> x >> y;
            y = find(y);
            for(int i = x; i != y; i = pa[i]) {
                i = find(i);
                if(i == y) break;
                fa[i] = y;
            }
        }
        else {
            int x; cin >> x;
            cout << find(x) << endl;
        }
    }
    return 0;
}
```

---

