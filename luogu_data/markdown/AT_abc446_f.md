# AT_abc446_f [ABC446F] Reachable Set 2

- 难度：提高+/省选−（difficulty=4）
- 标签：搜索, 图论, 广度优先搜索 BFS
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc446_f

## 题目描述

给定一个有向图 $G$，包含 $N$ 个顶点和 $M$ 条边。顶点编号为 $1,2,\ldots,N$，第 $i$ 条边（$1\leq i\leq M$）从顶点 $U_i$ 指向顶点 $V_i$。

需要你分别对 $k=1,2,\ldots,N$ 依次解决以下问题：

> 高桥的目标是从 $G$ 中删去一些（可以为零个）顶点，并一并移除所有以这些顶点为端点的边，使得下述条件得到满足。
>
> - 从顶点 $1$ 出发，通过若干条边（可为零条）可达的所有顶点，恰好为顶点 $1,2,\ldots,k$。
>
> 判断他是否可以实现这一目标，如果可以，求最少需要删去多少个顶点才能实现。

## 输入格式

输入从标准输入读入，格式如下：

> $N\ M\ U_1\ V_1\ U_2\ V_2\ \vdots\ U_M\ V_M$

## 输出格式

输出 $N$ 行。  
第 $i$ 行（$1\leq i\leq N$）输出针对 $k=i$ 时问题的答案。如果高桥无法实现目标，输出 $-1$；否则输出实现目标所需删去的最小顶点数。

## 样例

### 样例输入 #1

```text
5 5
1 2
2 4
2 5
4 3
4 5
```

### 样例输出 #1

```text
1
2
-1
1
0
```

### 样例输入 #2

```text
5 5
1 1
1 2
3 1
3 1
3 5
```

### 样例输出 #2

```text
1
0
-1
-1
-1
```

## 提示

### 样例说明 1

- 当 $k=1$ 时，可以通过删除顶点 $2$ 实现目标。注意，顶点 $3,4,5$ 即使不删除也已不可达。不能做到不删顶点，因此第 $1$ 行输出 $1$。
- 当 $k=2$ 时，可以通过删除顶点 $4$ 和 $5$ 实现目标。无法只删一个或更少顶点实现，因此第 $2$ 行输出 $2$。
- 当 $k=3$ 时，无论如何删除顶点都无法实现目标，因此第 $3$ 行输出 $-1$。
- 当 $k=4$ 时，可以通过删除顶点 $5$ 实现目标，需要删去至少一个顶点，因此第 $4$ 行输出 $1$。
- 当 $k=5$ 时，无需删除任何顶点就可实现目标，因此第 $5$ 行输出 $0$。

### 样例说明 2

$G$ 不一定连通，且可能含有重边或自环。

### 数据范围

- $2\leq N\leq 3\times 10^5$
- $1\leq M\leq 3\times 10^5$
- $1\leq U_i, V_i\leq N$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：ABC 446 F 题解

- 作者：#SUSPENDED#（UID 1124371）
- 发布时间：2026-02-22 12:48
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/u9k2pv7e

## 前言
五年级蒟蒻第二次切 F（虽然是赛后）。这道题不难吧，这么简单的。没有场切可惜了。

## 题目大意

给定一个有向图，有 $n$ 个顶点和 $m$ 条边。对于每个 $k=1,2,\ldots,n$，我们需要判断：

能否删除一些顶点（同时删除与之相连的边），使得从 $1$ 出发能到达的顶点集合恰好是 ${1,2,\ldots,k}$。

如果能，输出最少需要删除多少个顶点。

如果不能，输出 $-1$。

## 解题思路

对于固定的 $k$，要求从 $1$ 出发能到达的顶点恰好是 $1 \sim k$，这也就说明：

- 所有 $1 \sim k$ 内的顶点必须能从 $1$ 到达。
- 所有 $>k$ 的顶点必须不能从 $1$ 到达。

因此，我们需要删除那些会让我们到达 $>k$ 的顶点的关键顶点，这些顶点一旦保留，就会导致从 $1$ 能到达不该到达的顶点。

同时我们发现，如果我们从小到大处理 $k$，会发现一些性质：

- 当 $k$ 增加时，允许到达的顶点集合在扩大。
- 之前不能到达的顶点，现在可能变得可以到达。
- 但一旦某个顶点可以到达，它就永远可以到达（因为我们只删除顶点，不增加）。

## 解决流程
我们可以使用 BFS 加上优先队列来一起模拟解决这道题目：

1. 从顶点 $1$ 开始搜索，并用优先队列（这里使用小根堆）来存储当前可以到达的顶点。
2. 我们可以维护一个变量 $ans$ 表示已经确定可以到达的顶点中，编号 $\le i$ 的有多少个。
3. 对于每个 $i$ 从 $1$ 到 $n$：
   - 弹出所有编号 $\le i$ 的可以到达的顶点。（这些顶点现在确定一定可以到达）
   - 每弹出一个顶点，$ans+1$，并把它能到达的未访问的相邻结点加入优先队列。
   - 检查：如果 $ans < i$，说明有某个 $j \le i$ 的顶点无法到达，则直接输出 $-1$。
   - 否则，优先队列中剩下的就是编号 $>i$ 但可以到达的顶点，这些顶点就需要删除，因此所以输出队列大小。

这样我们整个题目就做完了。不过这里我来解释一下为什么队列大小就是最少删除数？

## 为什么队列大小就是最少删除数？
因为优先队列中存储的是当前可以到达的、编号 $>i$ 的顶点。这里也应该看得出来了。因此我们需要删除的结点数就是我们优先队列的大小。

## AC 代码
代码十分简单，上面也讲得十分详细了，则不写注释。
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=3e5+10;
vector<int> g[N];
int n,m;
bool vis[N];
int ans;
priority_queue<int,vector<int>,greater<int>> q;
int main()
{
	cin>>n>>m;
	for(int i=1;i<=m;i++)
	{
		int u,v;
		cin>>u>>v;
		g[u].push_back(v);
	}
	q.push(1);
	vis[1]=1;
	for(int i=1;i<=n;i++)
	{
		while(q.size()&&q.top()<=i)
		{
			int p=q.top();
			q.pop();
			ans++;
			for(int x:g[p])
			{
				if(vis[x])continue;
				q.push(x);
				vis[x]=1;
			}
		}
		if(ans<i) cout<<"-1\n";
		else cout<<q.size()<<"\n";
	}
	return 0;
}
```

[AC 记录](https://atcoder.jp/contests/abc446/submissions/73524594)

最后我们的这道题也是成功的 AC 了

---

### 题解 2：题解：AT_abc446_f [ABC446F] Reachable Set 2

- 作者：tallnut（UID 1037586）
- 发布时间：2026-02-22 20:42
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/4cvgs38l

直接对 $1\sim n$ 依次求解。考虑如何从 $k=i-1$ 的答案转移到 $k=i$，发现是把原本必须不能到达的 $i$ 点改成必须到达，也就是 $i$ 必须不能被删除。

维护一个当前 $1$ 点可以访问的点的集合，那存在解当且仅当这个集合恰好含有所有 $\le i$ 的元素。从该集合每次向外扩张，用**小根堆存储当前集合可以一步扩张到的点**。从 $i-1$ 扩张到 $i$ 时，不断地从堆中取 $\le i$ 的最小元素并加入当前维护的集合中，然后再向外扩张，直到堆中所有元素全部 $>i$。

此时，如果集合大小 $<i$ 则显然无解，因为无法访问到所有 $\le i$ 的点。否则一定有解，因为我们的扩张过程全程保证了集合内点 $\le i$，又因为集合大小满了，所以一定恰好覆盖了 $1\sim i$ 的所有点。最小删除点数就是小根堆的大小，因为里面存的都是一步扩张到的点，要是不删就会导致这些 $>i$ 的点中有的能被 $1$ 访问到。

于是做完了，时间复杂度 $O((n+m)\log n)$，比官解劣一只 $\log$ 但是更好想好写。~~那我赛时为何没写出来？~~

:::success[代码]
[提交记录](https://atcoder.jp/contests/abc446/submissions/73513669)。

```cpp
#include <bits/stdc++.h>
//#define MULTITEST
using namespace std;
typedef long long ll;
#define int ll
#define rep1(i,x,y) for (int i = (x);i <= (y);i++)
#define rep2(i,x,y) for (int i = (x);i >= (y);i--)
#define rep3(i,x,y,z) for (int i = (x);i <= (y);i += (z))
#define rep4(i,x,y,z) for (int i = (x);i >= (y);i -= (z))
#define cl(a) memset(a,0,sizeof(a))
const int N = 3e5 + 10;
int n,m,u,v,ok;
bool vis[N];
vector<int> g[N];
priority_queue<int,vector<int>,greater<int>> q;
void solve()
{
	cin >> n >> m;
	rep1(i,1,m)
	{
		cin >> u >> v;
		g[u].push_back(v);
	}
	vis[1] = true;
	q.push(1);
	rep1(i,1,n)
	{
		while (q.size())
		{
			int u = q.top();
			if (u > i)
				break;
			q.pop();
			ok++;
			for (auto v : g[u])
				if (!vis[v])
				{
					vis[v] = true;
					q.push(v);
				}
		}
		if (ok != i)
			cout << "-1\n";
		else
			cout << q.size() << '\n';
	}
}
signed main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);
    int t;
#ifdef MULTITEST
    cin >> t;
#else
    t = 1;
#endif
    while (t--)
        solve();
}
```
:::

---

### 题解 3：ABC446F solution

- 作者：4C45（UID 1443133）
- 发布时间：2026-02-22 13:29
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/qdm35z36

何意味写法。

---

考虑 $1\sim k$ 全部可达当且仅当从 $1$ 到 $1\sim k$ 点路径上最大点编号不超过 $k$。转换为边权，令边 $e=(u,v)$ 的边权为 $\max\{u,v\}$，可达的条件变成所有路径中存在一条路径上边权最大边权值小于等于 $k$。这是个最小瓶颈路。

然后把 dijkstra 算法中 $+\rightarrow \max$ 操作，发现同样可以证明正确性。把 $\operatorname{dis}(1)\sim\operatorname{dis}(k)$ 的最小值求出来与 $k$ 作比较就能快速知道有无解。

接着就是考虑如何求出这个删点数量。考虑在将 $k$ 加入集合后枚举出边，这些出边对应的点必须被删掉，保留不优，打标记数点数即可。

复杂度 $\mathcal O(n\log n)$。

:::info[ABC446F]

```cpp
#include<bits/stdc++.h>
#define ll long long
#define ull unsigned long long
#define rep(i,a,b) for(int i=a;i<=b;i++)
#define ir(i,a,b) for(int i=b;i>=a;i--)
#define db double
#define ld long double
#define YES cout<<"YES\n"
#define Yes cout<<"Yes\n"
#define NO cout<<"NO\n"
#define No cout<<"No\n"
#define re return
#define len(str) (str.length())
#define inr(L,R,l,r) (l<=L and R<=r)
#define ofr(L,R,l,r) (L>r or l>R)
#define lowbit(x) (x&(-x))
#define tn2 tuple<node*,node*>
#define tn3 tuple<node*,node*,node*>
#define mt make_tuple
#define np nullptr
#define ioo cin.tie(0)->sync_with_stdio(0);cout.tie(0)->sync_with_stdio(0);
#define popc __builtin_popcount
using namespace std;
const int maxn=1e6+114;
int n,m;
int head[maxn],nxt[maxn],to[maxn],val[maxn];
int dis[maxn],tot;
void add(int u,int v)
{
	++tot;
	nxt[tot]=head[u];head[u]=tot;
	val[tot]=max(u,v);to[tot]=v;
}
struct node
{
	int u,w;
	friend bool operator<(node a,node b)
	{
		re a.w>b.w;
	}
};
void dij()
{
	priority_queue<node> pq;
	dis[1]=0;
	rep(i,2,n) dis[i]=n+1;
	node t;
	t.u=1;t.w=0;
	pq.push(t);
	while(!pq.empty())
	{
		t=pq.top();pq.pop();
		int d=t.w,u=t.u;
		for(int i=head[u];i;i=nxt[i])
		{
			int v=to[i],w=val[i];
			if(dis[v]>max(w,dis[u]))
			{
				dis[v]=max(w,dis[u]);
				t.u=v;
				t.w=max(w,dis[u]);
				pq.push(t);
			}
		}
	}
}
bool f[maxn];
int main()
{
	ioo;
	cin>>n>>m;
	rep(i,1,m)
	{
		int u,v;
		cin>>u>>v;
		add(u,v);
	}
	dij();
	rep(i,1,n) dis[i]=max(dis[i-1],dis[i]);
	int ans=0;
	rep(i,1,n)
	{
		if(f[i]) ans--;
		f[i]=0;
		for(auto j=head[i];j;j=nxt[j])
		{
			int v=to[j];
			if(v>i and (f[v]==0))
			{
				f[v]=1;
				ans++;
			}
		}
		if(dis[i]<=i) cout<<ans<<endl;
		else cout<<-1<<endl;
	}
}
```

:::

---

### 题解 4：【ABC#446】F题题解

- 作者：flywen（UID 939027）
- 发布时间：2026-02-22 14:24
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/eq6pqlt5

[个人比赛记录](https://www.luogu.me/article/n4qbc7ec)

可以用`dfs`秒杀的，但是我犯蠢了，`bfs`遍历还写错了。
#### 题面
给定一张 $N$ 个点，$M$ 条边的有向图，可以不连通，可以有自环，有重边。

对于 $k=1...n$，求最少删除多少个节点，才能满足从 $1$ 出发，**能抵达并且只能抵达** $1$ 到 $k$ 号节点。

$2\leq N\leq3\times10^5,1\leq M\leq3\times10^5$。

#### 题解
当 $k$ 从小到大时，考虑从 $1$ 出发的，**只包含 $1$ 到 $k$ 号节点**（可能缺少）的连通块 $A$，缺失的点集记作 $miss$。

每次从 $k$ 出发做一个遍历。在此过程中我们需要维护**所有 $A$ 再走一步可达的，并且不在 $A$ 中的**所有节点组成的点集 $S$。

显然每次往 $A$ 中加的点必须在 $S$ 中，我们在每次遍历到新点的时候根据它**编号是否大于** $k$ 来更新，小于 $k$ 则加入 $A$ ，即从 $miss$ 中移除；大于 $k$ 则加入 $S$。

遍历完记得把 $k$ 从 $S$ 中删掉。

这样答案就非常容易计算，如果 $A$ 大小为 $k$，即 $miss$ 非空，说明无解；否则答案就是 $S$ 的大小，因为不能让 $1$ 能够走到 $A$ 外面去就必须删掉所有 $A$ 的相邻点。

这样至多遍历每个点和每条边一次，时间复杂度 $O(N+M)$。赛时省事用`set`维护点集，带个 $\log {n}$ 也能过。
::::success[代码]
```cpp
int n,m;
int vst[N];
vector<int>e[N];
queue<int>q;

struct SET{
	int sz;
	bool a[N];
	void ins(int x){
		if(!a[x])sz++;
		a[x] = 1;
	}
	void del(int x){
		if(a[x])sz--;
		a[x] = 0;
	}
}mi,S;

int main(){
	n = in(),m = in();
	for(int i = 1;i <= m;++i){
		int u = in(),v = in();
		e[u].push_back(v);
	}
	S.ins(1);
	vst[1] = 1;
	for(int i = 1;i <= n;++i){
		if(S.a[i]){ //i号节点相邻,即可在一步内抵达,则处理这个点
			q.push(i);
			while(!q.empty()){
				int u = q.front();
				q.pop();
				for(int j = 0;j < e[u].size();++j){
					int v = e[u][j];
					if(!vst[v]){ //未被遍历
						vst[v] = 1;
						if(v > i)S.ins(v); //编号比k大,则为相邻点,不加入A
						else if(mi.a[v]){ //编号比k小并且是缺失点,则加入A
							mi.del(v);
							q.push(v);
						}
					}
				}
			}
			S.del(i); //将i从相邻点中删掉
		}
		else mi.ins(i);
		if(!mi.sz)printf("%d\n",S.sz);
		else printf("-1\n");
	}
	I love mika
}
```
::::

---

### 题解 5：题解：AT_abc446_f [ABC446F] Reachable Set 2

- 作者：Aux_sky（UID 1096250）
- 发布时间：2026-02-22 11:49
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/8w53df8b

## 题意

给定**有向图** $G$，解决如下问题：

+ 对于 $k=1,2,...,N$ 判断 $1$ 是否能在不经过任何其余点的情况下到达编号 $\le k$ 的所有点，若能，求出邻域内点的数量。

## Solution

我们时刻维护 $1$ 能到达的点的集合 $T$ 以及邻域的点的集合 $S$，每次加入一个点，若与 $1$ 相连就拿它去 DFS 拓展更新两个集合就行了，容易发现每个点只需要进行一次更新答案，故时间复杂度为 $O(N+M)$。注意去重。

实现我用的 set 所以多个 $\log$，但只需要维护集合大小以及对每个点维护在不在集合内就能做到线性。

::::success[Code]
```cpp
const int N=3e5+5;
int n,m,ans,cnt;
set<int>S,T;
vector<int>e[N],g[N];
void dfs(int u,int nw){
	if(S.count(u)){
		S.erase(u);
		T.insert(u);
	}
	for(auto v : e[u])
		if(!T.count(v)&&!S.count(v))S.insert(v);
	for(auto v : e[u]){
		if(T.count(v)||v>nw)continue;
		dfs(v,nw);
	}
}
int main(){
	scanf("%d%d",&n,&m);
	for(int i=1,u,v;i<=m;++i){
		scanf("%d%d",&u,&v);
		e[u].push_back(v);
		g[v].push_back(u);
	}
	T.insert(1);
	for(auto v : e[1])
		if(!T.count(v)&&!S.count(v))S.insert(v);
	printf("%d\n",(int)S.size());
	for(int i=2;i<=n;++i){
		if(S.count(i))
			dfs(i,i);
		if((int)T.size()!=i)puts("-1");
		else printf("%d\n",(int)S.size());
	}
	return 0;
}
```

::::

---

### 题解 6：题解：AT_abc446_f [ABC446F] Reachable Set 2

- 作者：StarsIntoSea（UID 1121518）
- 发布时间：2026-02-22 08:24
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/xzgaanjk

重点是**只能**经过从 $1$ 到 $k$ 的点。

为了便于理解，假设你是一个矿场老板，你现在只在 $1$ 号矿场，你需要分别开采 $2,3,4,\dots$ 号矿场。假设你现在处理第 $i$ 问，那么有解的条件是已开采的矿场数恰好等于 $i$，每一个问题的答案（若有解）就是所有已开采的矿场能**直接**到达但没有开采的矿场的数量。

:::info[解释]
- 已开采的矿场：能直接走到的且合法的点。
- 能**直接**到达但没有开采的矿场：需要删除的点，可以发现这样删一定最小。
:::

也就是说你只会在乎眼前有什么矿场，以及接下来能直接走到哪个。

如果出现无解，也就是原本计划的开采矿场无法找到，就把这个矿场记录下来。如果后来开采时发现可以直接到达，那么顺便给它开采就行了。

也就是说，每次开采矿场永远是开采能直接到达的还没有开采的，并且新开一个矿场，要记录又可以直接到达的。

模拟这个过程即可。因为一个点最多开采一次，一个点的出边最多遍历一次，时间复杂度 $O(n+m)$。

```cpp
#include <bits/stdc++.h>
using namespace std;
int n,m,idx=0;
const int N=5e5+5;
struct edge{int to,ne;}e[N];
int h[N],vis[N],so[N];
void add(int a,int b){
	e[++idx]={b,h[a]}; h[a]=idx;
}
int cnt=0,ans=1;
void kaf(int x){
	for(int i=h[x];i;i=e[i].ne){
		int y=e[i].to;
		if(vis[y]==0){
			if(so[y]){ //如果遇到之前漏的就开采
				so[y]=0; --cnt;
				vis[y]=-1;
				kaf(y);
			}
			else{
				vis[y]=1; ++ans;
			}
		}
	}
}
int main(){
	scanf("%d%d",&n,&m);
	for(int i=1;i<=m;++i){
		int u,v; scanf("%d%d",&u,&v);
		add(u,v);
	}
	vis[1]=1;
	for(int now=1;now<=n;++now){
		int x=now,opt=vis[now];
		if(opt==1){ //如果可以直接开采
			ans--;
			kaf(x);
			printf("%d\n",cnt==0?ans:-1);
		}
		else{
			printf("-1\n");
			so[x]=1; ++cnt; // 记录待开采的矿场
		}
	}
}
```

---

### 题解 7：题解：AT_abc446_f [ABC446F] Reachable Set 2

- 作者：lzdll（UID 925129）
- 发布时间：2026-02-22 16:48
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/xkj68qps

带 $\log$ 的 dijkstra 做法。赛时到最后还剩五分钟时成功调出。

## 做法
首先如果没有无解那是简单的，每次在新点更新即可。具体地，设计 $vis_i=1$ 表示 $i$ 点被删除。然后在每一次 $k=i$ 的时候，遍历 $i$ 所有指向的点，如果某个指向的点 $v$，有 $v>i$ 且 $vis_v=0$，则此时应删除这个点。若有 $v\le i$ 且 $vis_v=1$，则此时应恢复这个点。然后如果 $i$ 被删除了，也应恢复。

然后就是判无解。考虑无解的情况，当前 $k=i$，如果存在某个 $u\le i$，使得 $1$ 到 $u$ 的所有路径必须经过一个编号大于 $i$ 的点，则无解。

整理一下，我们需要求出从 $1$ 到每个点路径上**点编号最大值**的最小值 $mi_i$。并对其求一遍前缀最大值。

这样，假设前缀最大值为 $mii_i$，如果 $mii_i>i$ 则在 $i$ 无解。

现在考虑求这个 $mi_i$。我们可以把 $\max(u,v)$ 作为 $u$ 到 $v$ 这条边的边权，然后跑一个类似最短路的东西就行了。对于一条边 $(u,v)$，有

$$mi_v=\min(mi_v,\max(w,mi_u))$$

然后这个东西使用 dijkstra 就能求出。

[赛时提交记录](https://atcoder.jp/contests/abc446/submissions/73508966)。

---

### 题解 8：题解：AT_abc446_f [ABC446F] Reachable Set 2

- 作者：yedalong（UID 1237680）
- 发布时间：2026-02-22 10:39
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/uxb7doaa

## 问题陈述

给你一个有向图 $G$ ，其中有 $N$ 个顶点和 $M$ 条边。  
$G$ 的顶点编号为顶点 $1$ 、顶点 $2$ 、 $\ldots$ 、顶点 $N$ ， $i$ （ $1\leq i\leq M$ ）边从顶点 $U_i$ 到顶点 $V_i$ 。

求解下面关于 $k=1,2,\ldots,N$ 的问题。

> 高桥的目标是从 $G$ 中删除一些顶点（可能为零），以及所有以这些顶点为端点的边，从而满足以下条件。
>
> - 从顶点 $1$ 通过遍历零条或更多条边可以到达的顶点只有顶点 $1,2,\ldots,k$ .
>
> 判断他是否能达到目标，如果能，找出他需要删除的最小顶点数。

## Solution

有一个思路，感觉挺好想到的。就是在遍历 $k=1,2,\ldots,N$ 时，顺便遍历所有小于等于 $k$ 的点的邻居，要切断的点的数量就是邻居的数量。

判断是否有解就是按照上述方法一层一层扩展出去时保证扩展到了所有小于等于 $k$ 的点。

由于每个点只会扩展一次，所以时间复杂度应该是 $O(n+m)$。

然后代码的实现也挺简单的。

:::success[code]
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
int n,m,u,v,maxn[300005],cnt;
bool pd[300005],vis[300005];
vector<int> edge[300005];
priority_queue<int,vector<int>,greater<int>> q;
int main(){
	cin>>n>>m;
	for(int i = 1;i<=m;i++) cin>>u>>v,edge[u].push_back(v);
	vis[1]=1,q.push(1);
	for(int i = 1;i<=n;i++){
		while(!q.empty()&&q.top()<=i){
			cnt++;
			int u=q.top();q.pop();
			for(auto v:edge[u])
				if(!vis[v]) q.push(v),vis[v]=1;
		}
		if(cnt==i) cout<<q.size()<<'\n';
		else cout<<"-1\n";
	}
	return 0;
}

---

### 题解 9：题解：AT_abc446_f [ABC446F] Reachable Set 2

- 作者：I_Love_DS（UID 1118614）
- 发布时间：2026-02-22 18:14
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2yttz8vs

考虑洪水填充。

考虑维护一个优先队列 $S$ 表示待更新节点，初始 $S = \{1\}$。对于 $i = 1,2,\dots,n$，每次看队头是否等于 $i$，如果不，说明当前必须跨过一个大于 $i$ 的数才能达到 $i$，显然不合法。（这种情况见样例 $1$）

然后每次删队头，直到队头大于 $i$，说明现在更新不动了。如果现在遍历到的点少于 $i$，说明可能是这种情况：

![](https://cdn.luogu.com.cn/upload/image_hosting/cm6zqf7z.png)

（如果你不判断，那么 $i=3$ 时你的程序也许会输出解）

注意写法，有重边自环，可以维护一个标记表示是否到过。

代码：https://atcoder.jp/contests/abc446/submissions/73499761

---

### 题解 10：[ABC446F] Reachable Set 2 的题解

- 作者：ANDER_（UID 1226854）
- 发布时间：2026-02-22 09:44
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/2ub9qpc9

有两个关键要求：

- $1$ 至 $k$ 所有的点必须都被经过。
- $k + 1$ 至 $n$ 所有的点均不可以被经过。

定义点集 $K$ 表示 $\{1,2,3,\dots,k\}$。

首先考虑第一种约束，可以发现，若某点 $u \not\isin K$，且存在某点 $v \isin K$ 与 $u$ 直接相连，那么 $u$ 是必然要被删除的，而其他的点不是必须删除的。可以考虑从 $1$ 出发的每一条路径，找到上面第一个不属于 $K$ 的点，则它的前一个点必然属于 $K$，且删除此点就可以截断这条路径。维护 $mn_u$ 表示直接连向 $u$ 的编号最小的点，通过差分即可得到必须删除的点数。

但是还需要考虑删除之后，是否可达。于是再考虑第二种约束，用 $dp_u$ 表示所有从 $1$ 到 $u$ 的路径中，最大值的最小值，若 $\displaystyle\max_{1 \le v \le u}dp_v \le u$，则 $u$ 可达。但显然 $dp_u \ge u$，因为必然经过点 $u$。故 $u$ 可达当且仅当 $\displaystyle\max_{1\le v \le u}dp_v = u$。若不可达，输出 $-1$。

关于 $dp$ 的计算，采用优先队列。每次取出 $dp$ 最小的 $u$，拓展至其他点。

时间复杂度 $\mathcal{O}(n\log n + m\log n)$。

::::success[代码]
```cpp line-numbers
#include<bits/stdc++.h>
#define endl '\n'
// #define MSOD

using namespace std;
using ll = long long;

constexpr ll N = 3e5 + 5;

int n, m;
int mn[N], dp[N], dif[N], ans[N];
vector<int> g[N];
priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> pq;
inline void solve()	{
	cin>>n>>m;
	memset(dp, 0x3f, sizeof dp);
	memset(mn, 0x3f, sizeof mn);
	for(int i = 1, u, v ; i <= m ; i ++) {
		cin>>u>>v;
		g[u].push_back(v);
		mn[v] = min(mn[v], u);
	}
	for(int i = 1 ; i <= n ; i ++) {
		if(mn[i] < i) {
			dif[mn[i]] ++, dif[i] --;
		}
	}
	for(int i = 1 ; i <= n ; i ++) {
		ans[i] = ans[i - 1] + dif[i];
	}
	dp[0] = 0, dp[1] = 1;
	pq.push(make_pair(1, 1));
	while(!pq.empty()) {
		int d = pq.top().first, u = pq.top().second;
		pq.pop();
		if(d != dp[u]) {continue;}
		for(auto v : g[u]) {
			if(max(d, v) < dp[v]) {
				dp[v] = max(d, v);
				pq.push(make_pair(max(d, v), v));
			}
		}
	}
	for(int i = 1 ; i <= n ; i ++) {
		dp[i] = max(dp[i - 1], dp[i]);
		cout<<(dp[i] == i ? ans[i] : -1)<<endl;
	}
	return;
}

signed main() {
	ios::sync_with_stdio(false), cout.tie(0), cin.tie(0);
	int TC = 1;
#ifdef MSOD
	cin>>TC;
#endif
	while(TC --) {
		solve();
	}
	return 0;
}
```
::::

---

