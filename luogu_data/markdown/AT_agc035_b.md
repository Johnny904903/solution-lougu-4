# AT_agc035_b [AGC035B] Even Degrees

- 难度：提高+/省选−（difficulty=4）
- 标签：图论, 构造, 差分
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc035_b

## 题目描述

给定一个有 $N$ 个顶点 $M$ 条边的简单连通无向图。顶点编号为 $1$ 到 $N$，第 $i$ 条边连接顶点 $A_i$ 和顶点 $B_i$。高桥君想要为给定的图的每一条边指定一个方向，得到一个有向图。请判断是否存在一种方案，使得每个顶点的出边数都是偶数。如果存在，请构造出一种满足条件的方案。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $M$  
> $A_1$ $B_1$  
> $A_2$ $B_2$  
> $\vdots$  
> $A_M$ $B_M$

## 输出格式

如果不存在满足条件的定向方案，输出 $-1$。  
否则，请输出所有边的定向，每行输出一条边的方向，格式如下：

> $C_1$ $D_1$  
> $C_2$ $D_2$  
> $\vdots$  
> $C_M$ $D_M$

其中，$(C_i, D_i)$ 表示将第 $i$ 条边定向为从 $C_i$ 指向 $D_i$。边的输出顺序可以任意。

## 样例

### 样例输入 #1

```text
4 4
1 2
2 3
3 4
4 1
```

### 样例输出 #1

```text
1 2
1 4
3 2
3 4
```

### 样例输入 #2

```text
5 5
1 2
2 3
3 4
2 5
4 5
```

### 样例输出 #2

```text
-1
```

## 提示

### 说明

简单图指的是不包含自环和重边的图。

### 数据范围

- $2 \leq N \leq 10^5$
- $N-1 \leq M \leq 10^5$
- $1 \leq A_i, B_i \leq N\ (1 \leq i \leq M)$
- 给定的图保证是简单且连通的。

### 样例解释 1

如下定向后，顶点 $1,3$ 的出边数为 $2$，顶点 $2,4$ 的出边数为 $0$。

由 ChatGPT 4.1 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：题解 AT5139 【[AGC035B] Even Degrees】

- 作者：ForgotMe（UID 154560）
- 发布时间：2021-01-12 22:18
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/663sn1oh

一道很好的构造题目。

首先边数为奇数肯定无解，输出 $-1$ 即可。

然后怎么办？

考虑 dfs 出原图的一棵生成树，除了生成树上的边先直接定个向（随便定向），然后来考虑生成树上的边。

设 $\operatorname{solve(u)}$ 表示使子树 $u$ 中的节点度数都变为偶数。

对于一个点 $u$，先递归执行 $\operatorname{solve(v)}$，其中 $v\in son(u)$。然后考虑怎么解决点 $u$ 的问题，如果当前点 $u$ 的度数为奇数，就将点 $u$ 向父亲的边定为 $u\to fa_{u}$，否则 $fa_{u}\to u$。注意定向后要修改保存度数的数组（最开始随便定向时也要统计）。

这样 dfs 一遍后只有根结点没有保证为偶数度，但是总度数为偶数，除了根节点外的度数和也为偶数，所以根结点度数为偶数，所以满足条件，时间复杂度 $\mathcal{O(n)}$。

```cpp
#include <cstdio>
#include <map>
#include <iostream>
#include <algorithm>
#include<queue>
#include <cstring>
#include <cmath>
using namespace std;
int n,m,u[100005],v[100005],du[100005],dep[100005],f[100005];
bool vis[100005],used[100005];
struct node{
	int to,id;
};
vector<node>G[100005];
vector<int>g[100005];
void dfs(int u,int fa){
	dep[u]=dep[fa]+1;
	f[u]=fa;
	vis[u]=1;
	for(int i=0;i<G[u].size();i++){
		int to=G[u][i].to;
		if(vis[to])continue;
		g[u].push_back(to);
		used[G[u][i].id]=1;
		dfs(to,u);
	}
}
void solve(int u){
	for(int i=0;i<g[u].size();i++){
		int v=g[u][i];
		solve(v);
	}
	if(u!=1){
		if(du[u]%2==1)printf("%d %d\n",u,f[u]);
		else printf("%d %d\n",f[u],u),du[f[u]]++;
	} 
}
int main() {
	scanf("%d %d",&n,&m);
	if(m%2==1){
		puts("-1");
		return 0;
	}
	for(int i=1;i<=m;i++){
		scanf("%d %d",&u[i],&v[i]);
		G[u[i]].push_back(node{v[i],i});
		G[v[i]].push_back(node{u[i],i});
	}
	dfs(1,0);
	for(int i=1;i<=m;i++){
		if(used[i])continue;
		du[u[i]]++;
		printf("%d %d\n",u[i],v[i]);
	}
	solve(1);
    return 0;
}
```

---

### 题解 2：题解 AT5139 【[AGC035B] Even Degrees】

- 作者：Azazеl（UID 160701）
- 发布时间：2021-01-12 16:11
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/vlkbmppb

#### 题意

> $~~~~$ 给出一张 $n$ 个点 $m$ 条边的无向简单连通图，给每一条边定向，使得每一个点出度为偶数，输出任意一种方案，或者说明无解。

---

#### 题解

$~~~~$ 不难想到，当 $m$ 为奇数时，由于每条边都会有 $1$ 的出度贡献，故一定会有一个点其出度为奇数，此时无解。

$~~~~$ 然后，我们只关心每个点出度的奇偶性，不妨按输入的方向先将图转化为有向图，然后进行调整。将所有出度为奇数的点提出来。

$~~~~$ 此时，改变原图的某一条边 $(u_i,v_i)$ 的方向，就相当于让 $u_i$ 的度 $-1$ ，$v_i$ 的度 $+1$ 。如上所述，我们只关心每个点出度的**奇偶性**，因此 $-1$ 和 $+1$ 相对于奇偶性是等价的，不妨把操作都转化为 $\operatorname{xor} 1$ 。因此改变某条边的方向就是将这条边两个端点的权值 $\operatorname{xor} 1$ 。不难发现，这样的操作进行偶数次是无意义的，也就是说进行偶数次就相当于不调整方向。

$~~~~$ 现在来考虑如何调整，我们发现对于一条路径，改变路径上所有的边，只会影响这条路径的两个端点的权值，因此直接将任意两个权值为 $1$ 的点路径上的所有边全部进行一次操作即可。由于奇数权值的点在合法的前提下一定只有偶数个，因此不存在剩余单独一个点的情况。

$~~~~$ 当然进行上述的操作时，如果用 DFS/BFS 会达到 $\Theta(n^2)$ 的复杂度，因此考虑建出原图的一个生成树，然后对于每次操作进行**树上差分**。最后对于每条边，若为树边，根据操作次数进行判断；若为非树边，由于原图联通，故我们生成的一定是树而不是森林，那么非树边一定不会被经过，按原序输出即可。

---

#### 代码

```cpp
#include <queue>
#include <cstdio>
#include <vector>
#include <cstring>
#include <algorithm>
#define mp(a,b) make_pair(a,b)
using namespace std;
struct Edge{
	int u,v,On;
}E[100005];
bool vis[100005];
int cf[100005],lg[100005],dep[100005],f[100005][25],arr[100005],pre[100005];
vector < pair<int,int> > G[100005];
void dfs(int u,int fa)
{
	vis[u]=true;
	f[u][0]=fa;
	dep[u]=dep[fa]+1;
	for(int i=1;i<=21;i++) f[u][i]=f[f[u][i-1]][i-1];
	for(int i=0;i<G[u].size();i++)
	{
		int v=G[u][i].first;
		if(vis[v]) continue;
		E[G[u][i].second].On=1;
		dfs(v,u);
	}
}
int LCA(int x,int y)
{
	if(dep[x]<dep[y]) swap(x,y);
	while(dep[x]>dep[y]) x=f[x][lg[dep[x]-dep[y]]-1];
	if(x==y) return x;
	for(int k=lg[dep[x]]-1;k>=0;k--)
	{
		if(f[x][k]!=f[y][k]) x=f[x][k],y=f[y][k];
	}
	return f[x][0];
}
void dfs2(int u)
{
	vis[u]=true;
	for(int i=0;i<G[u].size();i++)
	{
		int v=G[u][i].first;
		if(vis[v]) continue;
		dfs2(v);
		cf[u]+=cf[v];
	}
}
int main() {
	int n,m;
	scanf("%d %d",&n,&m);
	if(m&1) return puts("-1")&0;
	for(int i=1;i<=m;i++)
	{
		scanf("%d %d",&E[i].u,&E[i].v);
		arr[E[i].u]^=1;
		G[E[i].u].push_back(mp(E[i].v,i));
		G[E[i].v].push_back(mp(E[i].u,i));
	}
	int cnt=0,Last=0;
	for(int i=1;i<=n;i++)
	{
		if(arr[i]) cnt++;
		lg[i]=lg[i>>1]+1;	
	}
	if(cnt&1) return puts("-1")&0;
	dfs(1,0);
	for(int i=1;i<=n;i++)
	{
		if(arr[i])
		{
			if(!Last) Last=i;
			else
			{
				int anc=LCA(Last,i);
				cf[anc]-=2;cf[Last]++;cf[i]++;
				Last=0;
			}
		}
	}
	memset(vis,0,sizeof(vis));dfs2(1);
	for(int i=1;i<=m;i++)
	{
		int u=E[i].u,v=E[i].v;
		if(!E[i].On) printf("%d %d\n",u,v);
		else if(dep[u]<dep[v])
		{
			if(cf[v]&1) printf("%d %d\n",v,u);
			else printf("%d %d\n",u,v);
		}
		else
		{
			if(cf[u]&1) printf("%d %d\n",v,u);
			else printf("%d %d\n",u,v);
		}
	}
	return 0;
}
```

---

### 题解 3：题解：AT_agc035_b [AGC035B] Even Degrees

- 作者：ZHR100102（UID 947153）
- 发布时间：2025-10-23 20:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/666bkd9n

[Blog](https://www.cnblogs.com/zhr0102/p/18943906)


生成树用于图论的构造题。

首先考虑判断有无解。考虑调整法，先让原图随机定向，这样我们会得到一些奇数点、一些偶数点。我们只需要把奇数点消掉就可以了。再观察反转一条边的性质，发现他会让 $u, v$ 奇数点变偶数点，偶数点变奇数点。也就是等效于将 $u, v$ 的状态交换。

因此，我们只需要不断把奇数点向同一个点聚集，就能将所有奇数点消掉。同时可以得到一个结论：**奇数点个数为奇数时无解**，进一步可以得到 **$\bm m$ 为奇数时一定无解**的结论。

考虑构造。先套路地**随出一颗生成树**出来，然后在树上递归构造。具体地，从父节点 $u$ 开始遍历每个儿子 $v$，如果儿子当前出度为奇数，那么定向为 $v\to u$；否则定向为 $u\to v$。最后只有根节点没有保证度数的限制，但是容易发现**出度之和为偶数**，所以剩下的一个根出度也为偶数。

进一步考虑**非树边**的影响。容易发现非树边可以直接套用上述做法，直接构造即可。时间复杂度 $O(n)$。


```cpp
#include <bits/stdc++.h>
#define fi first
#define se second
#define eb(x) emplace_back(x)
#define pb(x) push_back(x)
#define lc(x) (tr[x].ls)
#define rc(x) (tr[x].rs)
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
typedef long double ldb;
using pi = pair<int, int>;
const int N = 100005, M = 200005;
int n, m, cd[N];
struct Edge{
    int u, v;
}e[M];
int fa[N];
void init()
{
    for(int i = 1; i <= n; i++) fa[i] = i;
}
int findf(int x)
{
    if(fa[x] != x) fa[x] = findf(fa[x]);
    return fa[x];
}
void combine(int x, int y)
{
    int fx = findf(x), fy = findf(y);
    fa[fx] = fy;
}
vector<Edge> ans;
vector<int> g[N];
void dfs(int u, int f)
{
    for(auto v : g[u])
    {
        if(v == f) continue;
        dfs(v, u);
        if(cd[v]) ans.push_back({v, u});
        else cd[u] ^= 1, ans.push_back({u, v});
    }
    if(f == 0) return;
}
int main()
{
    //freopen("sample.in", "r", stdin);
    //freopen("sample.out", "w", stdout);
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cin >> n >> m;
    if(m & 1)
    {
        cout << -1;
        return 0;
    }
    for(int i = 1; i <= m; i++)
    {
        int u, v;
        cin >> u >> v;
        e[i] = {u, v};
    }
    init();
    for(int i = 1; i <= m; i++)
    {
        int u = e[i].u, v = e[i].v;
        if(findf(u) == findf(v))
        {
            ans.push_back(e[i]);
            cd[u] ^= 1;
            continue;
        }
        combine(u, v);
        g[u].push_back(v);
        g[v].push_back(u);
    }
    dfs(1, 0);
    for(auto eg : ans) cout << eg.u << " " << eg.v << "\n";
    return 0;
}
```

---

### 题解 4：题解：AT_agc035_b [AGC035B] Even Degrees

- 作者：easy42（UID 1380111）
- 发布时间：2025-07-28 17:13
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/6piicsx8

首先注意到每一条边都会贡献一次，所以 $m$ 为奇数肯定无解。

考虑搜出一颗生成树，在生成树上做，其余边随机赋值。

然后我们假设 $dfs(x)$ 能自行求出它的子树内部点的安排，当回溯到点 $x$ 时，有两种情况：

1. 此时 $x$ 出度为偶数。将边改为 $y \to x$。
2. 此时 $y$ 出度为偶数。将边改为 $x \to y$。

这时我们发现除了根节点其他点都是偶数，但是总度数也是偶数，所以根节点也是偶数。

于是做完了。代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,m;
vector<int>v[100005];
int a[100005];
int u[100005],vv[100005];
int vis[100005],t[100005];
map<int,int>mp[100005];
void dfs(int x,int fa){
	vis[x]=1;
	for(int i=0;i<v[x].size();i++){
		if(fa==v[x][i]) continue;
		if(vis[v[x][i]]) continue;
		if(a[mp[x][v[x][i]]]==1) t[u[mp[x][v[x][i]]]]--;
		else t[vv[mp[x][v[x][i]]]]--;
		dfs(v[x][i],x);
		if(t[v[x][i]]%2==0){
			if(v[x][i]==u[mp[x][v[x][i]]]) a[mp[x][v[x][i]]]=0;
			else a[mp[x][v[x][i]]]=1;
		}
		else{
			if(v[x][i]==u[mp[x][v[x][i]]]) a[mp[x][v[x][i]]]=1;
			else a[mp[x][v[x][i]]]=0;			
		}
		if(a[mp[x][v[x][i]]]==1) t[u[mp[x][v[x][i]]]]++;
		else t[vv[mp[x][v[x][i]]]]++;
	}
}
int main(){
	srand(424242424242);
	cin>>n>>m;
	if(m%2==1) cout<<-1,exit(0);
	for(int i=1;i<=m;i++){
		cin>>u[i]>>vv[i];
		v[u[i]].push_back(vv[i]);
		v[vv[i]].push_back(u[i]);
		a[i]=0;
		if(a[i]==1) t[u[i]]++;
		else t[vv[i]]++;
		mp[u[i]][vv[i]]=i;
		mp[vv[i]][u[i]]=i;
	}
	dfs(1,0);
	for(int i=1;i<=m;i++){
		if(a[i]==1) cout<<u[i]<<" "<<vv[i]<<endl;
		else cout<<vv[i]<<" "<<u[i]<<endl;
	}
	return 0;
}
```

挂两个大佬：[A2527](https://www.luogu.com.cn/user/1773394) 和 [uou203](https://www.luogu.com.cn/user/1280919)，欢迎关注！

---

### 题解 5：题解 [AGC035B] Even Degrees

- 作者：251Sec（UID 363415）
- 发布时间：2023-10-23 17:11
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/e4oxvgs3

我们先随意给每条边定向，然后考虑调整使得点度合法。

我们称出度为偶数的点为白点，出度为奇数的点为黑点。

如果给一条边反向，我们发现，对于它连接的两个端点，它们都会被反色。而如果我们考虑将一条路径反向，我们发现它会使得路径的两个端点反色，而中间的点颜色不变。

因此，我们首先发现：无论如何操作，黑色点的奇偶性不变。也就是说如果黑点有奇数个那么无解。并且我们可以发现黑点如果有偶数个那么一定有解：我们将黑点两两配对，由于题目保证图连通，所以我们每一对配对的点之间都存在一条路径可以用来翻转，然后这两个黑点会一起变成白点。

具体实现时，我们求出原图的任意一棵生成树，然后随意选择一个根节点，将所有黑点到根节点的路径翻转。可以发现这和上一段的表述是等价的。这一算法可以用树上差分快速实现，于是本题完成。

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
int n, m;
struct Edge {
    int to, next;
} e[200005];
int head[100005], len;
void Insert(int u, int v) {
    if (!len) len = 1;
    e[++len] = { v, head[u] };
    head[u] = len;
}
int fa[100005];
int Find(int u) { return fa[u] == u ? u : fa[u] = Find(fa[u]); }
bool deg[100005], rev[100005];
int eU[100005], eV[100005], eC;
int dC;
void DFS(int u, int fa) {
    for (int i = head[u]; i; i = e[i].next) {
        int v = e[i].to;
        if (v == fa) continue;
        DFS(v, u);
        deg[u] ^= (rev[i >> 1] = deg[v]);
    }
}
int main() {
    scanf("%d%d", &n, &m);
    for (int i = 1; i <= n; i++) fa[i] = i;
    for (int i = 1; i <= m; i++) {
        int u, v;
        scanf("%d%d", &u, &v);
        int fu = Find(u), fv = Find(v);
        if (fu != fv) {
            fa[fu] = fv;
            Insert(u, v); Insert(v, u);
        }
        else {
            eU[++eC] = u; eV[eC] = v;
        }
        deg[u] ^= 1;
    }
    for (int i = 1; i <= n; i++) dC += deg[i];
    if (dC & 1) return puts("-1"), 0;
    DFS(1, 0);
    for (int u = 1; u <= n; u++) {
        for (int i = head[u]; i; i = e[i].next) {
            if (i & 1) continue;
            if (rev[i >> 1]) printf("%d %d\n", e[i].to, u);
            else printf("%d %d\n", u, e[i].to);
        }
    }
    for (int i = 1; i <= eC; i++) printf("%d %d\n", eU[i], eV[i]);
    return 0;
}
```

---

### 题解 6：题解：AT_agc035_b [AGC035B] Even Degrees

- 作者：sonny2011（UID 1438493）
- 发布时间：2025-12-28 15:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/j6xvma5o

[传送门](https://www.luogu.com.cn/problem/AT_agc035_b)  
## 题目大意  
给定一个 $n$ 个点 $m$ 条边的图，给每条边定向，使得定完向之后的图中每个点的出度为偶数，或判无解。  
## Solution  
先考虑无解。可以轻松发现，对于每一条边只能也肯定能为它连接的两个点之一提供 $1$ 的出度，也就是说所有点的出度之和一定等于 $m$。所以当这个题有解的时候，$m$ 一定为奇数。  
对于有解的情况，先考虑图为树的情况。  
我们可以发现对于每个叶子结点只能有它的父亲连向它的边，这样就能保证每一个节点在考虑完以这个节点为根的子树后，它的出度是确定的，而且它有一条连接它和它的父亲的边可以用来调整这个点的出度，所以这个点的所有连边的方向是确定的。  
而考虑完所有节点后，因为所有节点的出度均为偶数，$m$ 也是偶数，所以根节点的出度也是偶数，一定符合条件。  
在考虑把图为树的情况拓展到一般情况。我们发现上面的思路可以简化为先在考虑其它点的时候把这个点相连的边都确定方向，让这个点只剩下一条边来调整这个点的出度。于是我们只考虑这个图的任意一个生成树，不在生成树上的边随便乱连，在生成树上的边按上面的思路连接，于是就得到了这个题的正解。  
## AC Code  
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define ull unsigned long long
#define lll __int128
#define pb push_back
#define mk make_pair
#define ppcnt __builtin_popcount
struct Edge
{
    int u,v;
}edge[200010],edge2[100010];
int n,m;
int D[100010];
vector<int> g[100010];
int fa[100010];
int edgecnt=0;
int find(int x){return fa[x]==x?x:fa[x]=find(fa[x]);}
void merge(int x,int y){fa[find(x)]=find(y);}
void dfs(int x,int fat)
{
    for(int y:g[x])
    {
        if(y==fat)continue;
        dfs(y,x);
    }
    if(D[x]&1&&fat!=0)
    {
        cout<<x<<" "<<fat<<"\n";
        D[x]++;
    }
    else if(fat!=0)
    {
        cout<<fat<<" "<<x<<"\n";
        D[fat]++;
    }
}//dfs确定生成树上的边
void solve()
{
    for(int i=1;i<=n;++i)fa[i]=i;
    for(int i=1;i<=m;++i)
    {
        if(find(edge[i].u)!=find(edge[i].v))
        {
            edge2[++edgecnt]=edge[i];
            g[edge[i].u].pb(edge[i].v);
            g[edge[i].v].pb(edge[i].u);
            merge(edge[i].u,edge[i].v);
        }
        else
        {
            cout<<edge[i].u<<" "<<edge[i].v<<"\n";
            D[edge[i].u]++;
        }
    }//随便找一个生成树，这里使用的并查集
    dfs(1,0);
}
int main()
{
    //freopen("game.in","r",stdin);
    //freopen("game.out","w",stdout);
    std::ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
    cin>>n>>m;
    if(m&1)
    {
        cout<<-1;
        return 0;
    }//判无解
    for(int i=1,uu,vv;i<=m;++i)
    {
        cin>>uu>>vv;
        edge[i].u=uu,edge[i].v=vv;
    }
    solve();
    return 1;
}
*/

---

### 题解 7：题解：AT_agc035_b [AGC035B] Even Degrees

- 作者：liwenxuan220（UID 1345327）
- 发布时间：2025-11-08 09:51
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/50cqn5p1

## 题目大意

高桥君有一张无向图，他希望你为这张图的每条边确定一个方向，使得每个顶点都有偶数条出边。

首先你需要判断是否能完成任务。若可以完成任务，需给出一组满足要求的定向方案，否则输出 $ -1 $。

## 解题思路

图上的问题肯定不如树上的简单，所以考虑如果题目给的是棵树怎么做。

当边数为奇数时，显然无解，输出 $ -1 $ 即可。

否则就钦定一个节点为根搜一遍整棵树，找出所有叶子节点。由于每个叶子节点只有一条边，那么只能将其指向叶子，接下来一层一层自下而上考虑（假设当前在确定节点 $ u $ 与其父亲相连的边 $ e $ 的方向）：

 - 若 $ u $ 有偶数条边指向儿子，那么将边 $ e $ 指向 $ u $；
 - 若 $ u $ 有奇数条边指向儿子，那么将边 $ e $ 指向 $ u $ 的父亲；

而且我们可以证明根据这种方法构造一定是对的，因为无论如何，确定与父亲边的方向时的 $ u $ 的子树一定满足条件且消化了偶数条边。

这样就可以保证当 $ u $ 为根节点时，一定有偶数条出边，不需要额外的边来达成目标。

同时我们也证得了若有偶数条边则一定有解。

那么如果不是树呢？

我们还是一某个点为起点搜出一颗 dfs 树，对于每条非树边，随意（是的，真的很随意）定向，然后按照上面的方法做即可，证法相似。

## code

```cpp
int n, m, dfn[100010], f[100010], cur;
vector<int> edges[100010];

inline void dfs(int u, int fa){
	dfn[u] = ++cur;
	for(auto v : edges[u])
		if(!dfn[v])
			dfs(v, u);
	for(auto v : edges[u])
		if(dfn[v] < dfn[u] && v != fa)
			write(v), putchar(' '), write(u), puts(""), f[v] ^= 1;
	if(u == 1)
		return;
	if(f[u])
		write(u), putchar(' '), write(fa), puts(""), f[u] ^= 1;
	else
		write(fa), putchar(' '), write(u), puts(""), f[fa] ^= 1;
		
		
}

inline void solve() {
	read(n), read(m);
	if(m & 1){
		puts("-1");
		return;
	}
	for(int i = 1, u, v; i <= m; i++)
		read(u), read(v), edges[u].push_back(v), edges[v].push_back(u);
	dfs(1, 0);
}
```

---

### 题解 8：AT5139 [AGC035B] Even Degrees 题解

- 作者：听取MLE声一片（UID 253738）
- 发布时间：2022-08-13 15:26
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/b7bbgmqt

不难看出总边数为奇数时一定无解，因为一条边一定会贡献一个入度和一个出度。

一个有趣的想法是，把它扔到树上是可以做的，我们先考虑树的做法。

对于一棵树从根节点往下找，对于每个点先处理它的子树。如果儿子节点的出度为奇数则连一条儿子到父亲的边，否则连父亲到儿子的边。

这样除了根节点我们都可以处理了，而又因为总边数是偶数所以总出度为偶数，除了根节点所有点的出度也是偶数，所以保证根节点的出度是偶数。这就对应了我们开头所说的。

然后我们推广到图的情况，先随便找出一棵生成树，然后把其它边随便连上，最后按照上面方法处理即可。

证明就是往上面连边不影响处理树的方案，然后依然保证总边数为偶数。

---

