# AT_abc485_e [ABC485E] Colorful Route

- 难度：提高+/省选−（difficulty=4）
- 标签：图论, 广度优先搜索 BFS, 最短路
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc485_e

## 题目描述

有 $ N $ 座城市和 $ M $ 条**单向**道路。第 $ i $ 条道路从城市 $ U_i $ 通往城市 $ V_i $，颜色为 $ C_i $。

你想沿道路从城市 $ 1 $ 前往城市 $ N $，但连续经过的两条道路不能颜色相同。

请判断能否从城市 $ 1 $ 到达城市 $ N $。如果可以，求最少需要经过多少条道路。

## 输入格式

输入由标准输入给出，格式如下：

> $ N $ $ M $  
> $ U_1 $ $ V_1 $ $ C_1 $  
> $ U_2 $ $ V_2 $ $ C_2 $  
> $ \vdots $  
> $ U_M $ $ V_M $ $ C_M $

## 输出格式

如果无法从城市 $ 1 $ 到达城市 $ N $，输出 `-1`。否则，输出最少需要经过的道路条数。

## 样例

### 样例输入 #1

```text
6 10
1 2 1
2 4 2
2 5 2
3 6 5
4 3 3
5 2 3
5 3 2
5 6 2
6 1 3
6 5 3
```

### 样例输出 #1

```text
4
```

### 样例输入 #2

```text
3 5
1 2 1
1 2 1
1 2 2
1 2 2
1 2 3
```

### 样例输出 #2

```text
-1
```

### 样例输入 #3

```text
8 10
1 2 1
2 3 2
2 4 1
3 2 3
4 5 2
4 6 1
5 4 3
6 7 2
6 8 1
7 6 3
```

### 样例输出 #3

```text
10
```

## 提示

### 样例 1 解释

用 $ i $ 表示第 $ i $ 条道路。依次经过编号为 $ 1, 2, 5, 4 $ 的道路，即可到达城市 $ 6 $。

### 数据范围

- $ 2 \leq N \leq 2 \times 10^5 $。
- $ 1 \leq M \leq 2 \times 10^5 $。
- $ 1 \leq U_i, V_i \leq N $。
- $ U_i \neq V_i $。
- $ 1 \leq C_i \leq M $。
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：abc485e

- 作者：lcliruiyan（UID 1337506）
- 发布时间：2026-11-21 23:27
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/uz39lroh

[题目传送门](https://www.luogu.com.cn/problem/AT_abc485_e)

## 题目思路

这道题如果没有不能连续两次经过被涂成相同颜色的道路的限制，就是一道极其简单的最短路模板题。添加了一个条件后，又该怎么做呢？

我们都知道，在广度优先搜索时，若图没有边权，第一次搜到某个点时经过的步数就是最短路的长度。本题要计算的是经过道路的最少次数，不需要考虑边权。所以，我们只需要从 $1$ 号点开始进行广度优先搜索，在搜索时处理条件约束即可。

那么如何处理约束条件呢？可以利用广度优先搜索的队列，用结构体同时记录当前节点、上一条边的颜色和到当前点的最短步数，在遍历当前点的出边时跳过与上一条边颜色相同的即可。

要注意的是，图中每一个节点是允许重复经过的，所以不能用 $vis$ 数组防止多次访问节点，应该标记每一条边是否访问过，避免边的多次访问。

但是，这样又会有一个问题：虽然节点可以多次访问，但是当点的访问次数特别大时，效率会特别低。

![](https://cdn.luogu.com.cn/upload/image_hosting/wbm9amxy.webp)

如图，红色的数字是边的颜色。模拟一下会发现从 $1$ 到 $2$ 有 $5$ 条路，每一条路都要再枚举 $2$ 到 $3$ 的 $5$ 条路，一共要枚举 $5 \times 5 = 25$ 条路。当路径个数增长到 $10^5$ 条时，就会被卡到超时。

为了减少边的枚举次数，由于每条边只会访问一次，所以每次访问完之后直接删除这条边就能将时间复杂度降到 $O(m)$。如果使用邻接表存图，删边时让当前边的终点与最后一个元素交换，然后弹出即可。如果用了链式前向星，就复杂一点，需要将链式前向星改成双向链表，删边时按链表的删除方法删除，同时还不要忘了更新头数组。

## code

由于作者刚开始写的时候用了链式前向星，所以后来懒得改成邻接表。鉴于邻接表删边十分简单，这里就不再展示了。

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,m,u,v,w;
int head[300005],nxt[300005],pre[300005],to[300005],wei[300005],cnt;
void add(int u,int v,int w){
	nxt[++cnt]=head[u];
	pre[head[u]]=cnt;
	head[u]=cnt;
	to[cnt]=v;
	wei[cnt]=w;
}
struct node{
	int id,lst,step;
};
queue<node>q;
void bfs(int s){
	q.push({s,0,0});
	while(!q.empty()){
		int u=q.front().id,lst=q.front().lst,st=q.front().step;
		q.pop();
		if(u==n){
			cout<<st;
			exit(0);
		}
		for(int i=head[u];i;i=nxt[i]){
			int v=to[i];
			if(lst==wei[i])continue;
			if(head[u]==i)head[u]=nxt[i];
			nxt[pre[i]]=nxt[i],pre[nxt[i]]=pre[i];
			q.push({v,wei[i],st+1});
		}
	}
}
int main(){
	cin>>n>>m;
	for(int i=1;i<=m;i++)
		cin>>u>>v>>w,add(u,v,w);
	bfs(1);
	cout<<-1;
    return 0;
}
```

---

### 题解 2：题解：AT_abc485_e [ABC485E] Colorful Route

- 作者：couil（UID 1753157）
- 发布时间：2026-11-22 11:50
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/gd0yxg9w

## [AT_abc485_e](https://www.luogu.com.cn/problem/AT_abc485_e) 题解

### 前言

晚参加了半个小时，赛时没切出来，赛后才知道 BFS 细节写错了，真是好样的。

### 思路分析

很明显是一道带着限制的最短路，而且边权都为 $1$，能重复走，我们可以想到用 BFS 来做。但是如果直接记录全部的状态，那么状态数可能达到 $nm$，明显会炸。我们可以这样保存状态：

对于每个从点 $u$ 走到点 $v$，只保留两个最优状态：

- `dis[v]`：从 $u$ 到达 $v$ 的最短距离，颜色为 `s1[v]`。

- `dis2[v]`：从 $u$ 到达 $v$ 的，颜色与 `s1[v]` 不同的最短距离，颜色为 `s2[v]`。

因为题面中移动限制只和上一条边的颜色有关系，所以**如果我们有两条最短的颜色不同的可以到达 $v$ 的边，那么 $v$ 的所有出边就都能走**（如果颜色相同就走另一条路，它会被前两个状态之一支配，不会得到更优答案）。

综上所述，对于一条边 $(u, v, w)$，如果 $w$ 是当前颜色且没有其他颜色选择就不能走，反之就更新答案。

### 代码实现

队列中存 $(u, color)$，表示当前节点是 $u$，最后一条边颜色是 $color$，只走颜色不是 $color$ 的边。如果新颜色和已有的某个颜色相同，就尝试更新对应距离；如果是一个新颜色，就尝试插入并保持前两个最优。

队列中可能残留一些旧状态，取出时检查它的颜色是否仍然是该点当前记录的颜色，如果不是就跳过。每个点最多保留两个状态，每个状态最多入队一次，每条边最多被检查常数次，时间复杂度 $O(n + m)$。

### [AC](https://atcoder.jp/contests/abc485/submissions/81019615) 代码

```cpp
#include <iostream>
#include <vector>
#include <queue>
#include <cstring>
using namespace std;
const int MAXN = 2e5 + 5;
const int INF = 0x3f3f3f3f;
int n, m, dis[MAXN], dis2[MAXN], s1[MAXN], s2[MAXN];
struct Edge
{
	int v, w;
};
vector <Edge> adj[MAXN];
inline void bfs(int s)
{
	queue <pair <int, int> > q;
	dis[s] = 0;
	q.push({s, 0}); // 存节点和颜色
	while(!q.empty())
	{
		int u = q.front().first;
		int color = q.front().second;
		q.pop();
		int d;
		if(color == s1[u]) // 该颜色是 u 的最优颜色，距离用 dis[u]
		{
			d = dis[u];
		}
		else if(color == s2[u]) // 该颜色是 u 的次优颜色，距离用 dis2[u]
		{
			d = dis2[u];
		}
		else // 该颜色已经不是 u 的前两名了，过期状态，丢弃
		{
			continue;
		}
		for(auto [v, w] : adj[u])
		{
			if(w == color) // 如果颜色一样就跳过
			{
				continue;
			}
			if(s1[v] == w)
			{
				if(d + 1 < dis[v]) // 判断更短
				{
					dis[v] = d + 1;
					q.push({v, w});
				}
			}
			else if(s2[v] == w)
			{
				if(d + 1 < dis2[v])  // 同上
				{
					dis2[v] = d + 1;
					q.push({v, w});
				}
			}
			else if(d + 1 < dis[v]) // 如果有更优的出现
			{
				dis2[v] = dis[v];
				s2[v] = s1[v];
				dis[v] = d + 1; // 更新最优和次优
				s1[v] = w;
				q.push({v, w});
			}
			else if(d + 1 < dis2[v]) // 同上
			{
				dis2[v] = d + 1;
				s2[v] = w;
				q.push({v, w});
			}
		}
	}
	return ;
}
int main()
{
	scanf("%d%d", &n, &m);
	for(int i = 1, u, v, w; i <= m; i++)
	{
		scanf("%d%d%d", &u, &v, &w);
		adj[u].push_back({v, w}); // 单向建边
	}
	memset(dis, INF, sizeof(dis));
	memset(dis2, INF, sizeof(dis2));
	bfs(1);
	if(dis[n] == INF) // 判断无解
	{
		printf("%d\n", -1);
	}
	else
	{
		printf("%d\n", dis[n]);
	}
	return 0;
}
```

*The End.*

---

### 题解 3：题解：AT_abc485_e [ABC485E] Colorful Route

- 作者：sdtkwxt（UID 1033726）
- 发布时间：2026-11-22 14:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/02d6899s

# 竞选 E 最拉做法

![竞选 E 最拉做法.png](https://cdn.luogu.com.cn/upload/image_hosting/ljc12z2z.webp)

拆点法。

把每个原图点拆成三类点，对每个点，把入、出边颜色排序去重，每种入边颜色给一个“入点”，每种出边颜色给两个“出点”。

第一批出点往颜色后继（若有）对应的第一批出点连边，形成一条后继链。

第二批出点往颜色前驱（若有）对应的第二批出点连边，形成一条前驱链。

每个入点向第一批出点的对应后继（若存在）连边。

每个入点向第二批出点的对应前驱（若存在）连边。

这样每个入点能到达的出点，颜色都严格不等于它自己的颜色：走第一批只到更大颜色，走第二批只到更小颜色。

原图上的点拆出的称为内部点，同点的内部点之间的边称作内部边。以上即内部边，边权均为 $0$。

与之相反的是外部边，对于边权颜色，u 对应两个内部点，v 对应一个点，故要连两次，边权均为 $1$。

起点为 $1$ 的所有出点。终点为 $n$ 的所有入点。

跑 01-BFS 或 Dijkstra 即可。可以超源超汇，可以所有起点全入队，统计终点答案最小值。

新图中有如下等式：

![image.png](https://cdn.luogu.com.cn/upload/image_hosting/w3iowpjh.webp)

故时间复杂度：$O(N+M\log M)$（01-BFS）或 $((N+M)\log(N+M))$。

以下是赛时代码，使用 pb_ds 统计颜色、去重、找前驱和后继，跑 Dijkstra（对 deque 心有余悸），没用超源超汇。

```cpp
#include<bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
#define NOIP2026 using
#define RP namespace
#define PLUSPLUS std
NOIP2026 RP PLUSPLUS;
using namespace __gnu_pbds;
#define debug(x) cout<<"clock="<<clock()<<' '<<#x<<'='<<(x)<<'\n'
//#define getchar getchar_unlocked
using ll=long long;
using pii=pair<int,int>;
typedef tree<int,null_type,std::less<int>,rb_tree_tag, 
             tree_order_statistics_node_update>ordered_set;
inline int rd(){int x=0,f=1;char ch=getchar();for(;!isdigit(ch);ch=getchar())if(ch=='-')f=-1;for(;isdigit(ch);ch=getchar())x=(x<<3)+(x<<1)+(ch^48);return x*f;}
inline ll rdll(){ll x=0;int f=1;char ch=getchar();for(;!isdigit(ch);ch=getchar())if(ch=='-')f=-1;for(;isdigit(ch);ch=getchar())x=(x<<3)+(x<<1)+(ch^48);return x*f;}
constexpr int N=6e5+5;
struct edge{int to,d,nxt;}e[N<<2];
int h[N],ecnt,ins[N],ous1[N],ous2[N],U[N],V[N],C[N],dis[N];
priority_queue<pii>pq;
bitset<N>vis;
void addedge(int u,int v,int d){
	e[++ecnt]={v,d,h[u]};
	h[u]=ecnt;
}ordered_set inc[N],ouc[N];
signed main(){
	int n=rd(),m=rd();
	for(int i=1;i<=m;++i){
		U[i]=rd(),V[i]=rd(),C[i]=rd();
		ouc[U[i]].insert(C[i]);
		inc[V[i]].insert(C[i]);
	}for(int i=1,nw=1;i<=n;++i){
		ins[i]=nw;
		nw+=inc[i].size();
		ous1[i]=nw;
		nw+=ouc[i].size();
		ous2[i]=nw;
		nw+=ouc[i].size();
		for(int j=ous1[i];j<ous2[i]-1;++j)
			addedge(j,j+1,0);
		for(int j=ous2[i]+1;j<nw;++j)
			addedge(j,j-1,0);
		for(int j=0;j<int(inc[i].size());++j){
			int u=*inc[i].find_by_order(j);
			int lb=ouc[i].order_of_key(u);
			if(lb!=0)
				addedge(ins[i]+j,ous2[i]+lb-1,0);
			int rb=ouc[i].order_of_key(u+1);
			if(rb!=int(ouc[i].size()))
				addedge(ins[i]+j,ous1[i]+rb,0);
		}
	}for(int i=1;i<=m;++i){
		int p1=ouc[U[i]].order_of_key(C[i]+1);
		int p2=inc[V[i]].order_of_key(C[i]+1);
		addedge(ous1[U[i]]+p1-1,ins[V[i]]+p2-1,1);
		addedge(ous2[U[i]]+p1-1,ins[V[i]]+p2-1,1);
	}memset(dis,63,sizeof dis);int ans=*dis;
	for(int i=ous1[1];i<ins[2];++i)
		pq.emplace(0,i),dis[i]=0;
	while(!pq.empty()){
		int u=pq.top().second,d=-pq.top().first;
		pq.pop();
		if(dis[u]!=d||vis[u])continue;
		vis[u]=1;
		for(int i=h[u];i;i=e[i].nxt){
			int v=e[i].to,d=e[i].d;
			if(dis[v]>dis[u]+d){
				dis[v]=dis[u]+d;
				pq.emplace(-dis[v],v);
			}
		}
	}for(int i=ins[n];i<ous1[n];++i)ans=min(ans,dis[i]);
	if(ans>1e9)cout<<"-1\n";
	else cout<<ans<<'\n';
}
```

---

### 题解 4：题解：AT_abc485_e [ABC485E] Colorful Route

- 作者：c2024008（UID 1664904）
- 发布时间：2026-11-22 12:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xgk7hsuz

# AT_abc485_e [ABC485E] Colorful Route
由于边权为 1，首选 bfs。

如果直接暴力 bfs，时间复杂度高达 $O(MN)$，考虑优化。为了满足题目中所给的约束条件，我们很容易得出一个点只需最多两个不同颜色的入边即可覆盖其所有出边。于是按这个思想做就可以了。

由于答案数组需要包含两个不同的入边颜色，直接使用二维表不仅不够而且多余。这里采用 `unordered_map` 实现，由于每个节点最多入队两次，总时间复杂度 $O(M+N)$，常数略大。
## 代码实现
```cpp
#include<unordered_map>
#include<iostream>
#include<string.h>
#include<queue>
#define type pair<int,int>
#define F first
#define S second
#define mp make_pair
using namespace std;
const int N=2e5+5;
int hh[N],to[N],nex[N],val[N],tot,col[N],f[N];
unordered_map<int,int>ans[N];
void add(int u,int v,int w){
	to[++tot]=v;
	val[tot]=w;
	nex[tot]=hh[u];
	hh[u]=tot;
}
queue<type>q;
void bfs(int u){
	ans[u][-1]=0,q.push(mp(u,-1));//初始节点没有前驱颜色
	while(!q.empty()){
		type t=q.front();
		q.pop();
		for(int i=hh[t.F];i;i=nex[i]){
			int v=to[i];
			if(t.S==val[i]) continue;//题目约束
			if(!f[v]&&col[v]!=val[i]){//一个点只由两个不同颜色更新
				if(col[v]==0) col[v]=val[i];
				else f[v]=1;//无需再次更新
				ans[v][val[i]]=ans[t.F][t.S]+1;
				q.push(mp(v,val[i]));
			}
		}
	}
}
int main(){
	int n,m;cin>>n>>m;
	for(int i=1;i<=m;i++){
		int u,v,w;cin>>u>>v>>w;
		add(u,v,w);
	}
	bfs(1);
	int an=1e9;
	for(int i=1;i<=m;i++)
		if(ans[n].find(i)!=ans[n].end())
			an=min(an,ans[n][i]);
	cout<<(an==1e9?-1:an);
	return 0;
}
```
[提交记录](https://atcoder.jp/contests/abc485/submissions/81026043)

---

### 题解 5：题解：AT_abc485_e [ABC485E] Colorful Route

- 作者：2023fyc（UID 795472）
- 发布时间：2026-11-22 09:14
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/dfurieqv

## 题目大意
给出一张 $n$ 个点 $m$ 条边的有向图，每条边都有一种颜色 $c$，你需要找到一条从 $1$ 到 $n$ 的最短路径，满足路径中经过的每一条边都与经过的上一条边颜色不同，或者报告无解。
## 思路
首先我们可以手玩一下样例，发现直接暴力是非常不优的。例如当前我们有以 $i$ 为起点，颜色分别为 $1$、$2$、$3$ 的边。如果我们走到点 $i$ 是通过了颜色为 $1$ 的边，那我们此时只能走以 $i$ 为起点，颜色为 $1$ 和 $2$ 的边。如果我们走到点 $i$ 是通过了颜色为 $2$ 的边，那我们此时能走以 $i$ 为起点，颜色为 $2$ 和 $3$ 的边。我们发现以 $i$ 为起点且颜色为 $3$ 的边被我们走了两次，这显然是没必要的。于是我们就可以进行 bfs。假设当前走到的点 $i$，上一条边的颜色为 $C$ 时，我们就可以继续走以 $i$ 为起点并没有标记过的边，然后将所有以 $i$ 为起点，颜色不为 $C$ 的边全都标记起来。如果走到了点 $n$，那么就输出路径最小值。如果所有边都被标记了还没走到点 $n$，那就输出 $-1$。由于每条边都只会经过一次，所以时间复杂度是 $\mathcal O(m)$ 的。
## code
代码非常简短。
~~~cpp
#include<bits/stdc++.h>
using namespace std;
int n,m,l,r,q[2000005],p[2000005],o[2000005];
vector<pair<int,int>>g[200005];
int main(){
	cin>>n>>m;
	for(int i=1,x,y,z;i<=m;i++){
		cin>>x>>y>>z;
		g[x].push_back(make_pair(y,z));
	}
	l=r=q[1]=1;
	while(l<=r){
		if(q[l]==n) return cout<<o[l],0;
		vector<pair<int,int>>A;
		for(auto i:g[q[l]]){
			if(p[l]==i.second) A.push_back(i);
			else q[++r]=i.first,p[r]=i.second,o[r]=o[l]+1;
		}
		swap(A,g[q[l]]),l++;//swap就相当于把所有颜色不为C的边都删掉了
	}
	return cout<<"-1",0;
}
~~~

---

### 题解 6：题解：AT_abc485_e Colorful Route

- 作者：tZEROちゃん（UID 219791）
- 发布时间：2026-11-21 22:56
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/dlse6wq4

> 给定 $n$ 个点 $m$ 条边的有向图，边权为 $1$，每条边有颜色 $c_i$，你要从 $1$ 点到 $n$ 点，但不能连续走两条颜色相同的边，求最短路。
>
> $2\le n\le 2 \times 10^5$，$1\le m\le 2\times 10^5$。

~~看题把 $c_i$ 看成既是颜色也是边权了就写了个 Dijkstra。~~

如果正常的从 $1$ 开始跑最短路，你发现如果走过一条颜色为 $C$ 的边之后，如果必须还要走一条颜色为 $C$ 的边，那就不符合题意了。

这说明我们只算最短路肯定是不够的，考虑把每个点 $u$ 拆成 $2u$ 和 $2u+1$ 两个状态，$2u$ 是当前到达 $u$ 的最优状态，$2u+1$ 是当前最后颜色与 $2u$ 不同的最优备选状态。

诶，为什么每个点只用记录两个状态呢？考虑到达 $u$ 的所有路径，我们把它们按照最后一条边的颜色分类，每种颜色我们肯定只关注距离最小的那条。此时我们设全局最小的是颜色 $a$，距离 $dis_a$，而在最后一条边颜色不是 $a$ 的路径中，最小距离的最后一条边是颜色 $b$，距离 $dis_b$。那么对于任意下一条边颜色 $z$：

- 如果 $z\neq a$，那我们肯定选择走颜色 $a$ 的最优路径；
- 如果 $z=a$，此时就不能走颜色 $a$，走颜色 $b$ 的路径最优。

所以你发现，其他颜色的路径不会比这俩更优，因此每个点只需保留两个最后颜色不同的最优状态。

代码实现上就是直接开俩数组 $d_i,col_i$ 表示走到 $i$ 这个状态时的最短路径和最后一条边的颜色，稍微改一改 Dijkstra 的松弛操作就可以实现，还是比较好写的，最后答案就是 $d_{2n}$ 和 $d_{2n+1}$ 的最小值。


```cpp
#include<bits/stdc++.h>
using namespace std;

#define rep(a, b, c) for (auto a = b; a <= c; ++a)
#define per(a, b, c) for (auto a = b; a >= c; --a)

#define int long long

const int N = 4e5 + 10;
const int inf = 0x3f3f3f3f3f3f3f3f;

vector<pair<int, int>> G[N];
int d[N], col[N];
bool v[N];
priority_queue<pair<int, int>> q;

void dijkstra(int s) {
  memset(d, 0x3f, sizeof d);
  memset(v, 0, sizeof v);
  memset(col, 0, sizeof col); 
  d[s * 2] = 0;
  q.push({0, s * 2});
  while (q.size()) {
    int x = q.top().second; q.pop();
    if (v[x]) continue;
    v[x] = 1;
    int u = x / 2;
    for (auto &yy : G[u]) {
      int y = yy.first, z = yy.second;
      if (z == col[x]) continue;
      if (d[y * 2] > d[x] + 1) {
        if (col[y * 2] == z) {
          d[y * 2] = d[x] + 1;
          q.push({-d[y * 2], y * 2});
        } else {
          d[y * 2 + 1] = d[y * 2], col[y * 2 + 1] = col[y * 2];
          if (d[y * 2 + 1] != inf) q.push({-d[y * 2 + 1], y * 2 + 1}); 
          d[y * 2] = d[x] + 1, col[y * 2] = z;
          q.push({-d[y * 2], y * 2});
        }
      } 
      else if (d[y * 2 + 1] > d[x] + 1 && z != col[y * 2]) {
        d[y * 2 + 1] = d[x] + 1, col[y * 2 + 1] = z;
        q.push({-d[y * 2 + 1], y * 2 + 1});
      }
    }
  }
}

signed main() {
  int n, m; cin >> n >> m;
  rep (i, 1, m) {
    int u, v, c;
    cin >> u >> v >> c;
    G[u].push_back({v, c});
  }
  dijkstra(1);
  int ans = min(d[n * 2], d[n * 2 + 1]);
  cout << (ans >= inf ? -1 : ans);
}
```

---

### 题解 7：题解：AT_abc485_e [ABC485E] Colorful Route

- 作者：shenqiliang1008（UID 1821481）
- 发布时间：2026-11-22 08:52
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/pm5ysljg

### 思路

由于 $M \leq 2 \times 10^5$ 且最多会经过 $M+1$ 个点，所以使用 BFS 进行最短路就可以了。但是这样会超时几个点。那么就要优化，因为每个点有多个颜色，是按不同的点处理的，如果某个点被遍历的颜色，每次就会遍历所有边，由于 BFS 第一次搜到的就是最短的，所以对于使用过的边或终点已经被探索的就删除，这样下次就不会遍历了。

### AC Code

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define pb push_back
#define mp make_pair
#define fi first
#define se second

int n, m;
vector<pair<int, int>> adj[200005];//存边
struct Node { int u, c, dis; };
int h, t;
Node q[200005];//手写队列
set<pair<int, int>> Set;//已经探索的点集

signed main()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> n >> m;
    for (int i = 0; i < m; ++i)
    {
        int u, v, w;
        cin >> u >> v >> w;
        adj[u].pb(mp(v, w));//单向边
    }
    //加入起点
    h = 0, t = -1;
    q[++t] = (Node){1, 0, 0};
    Set.insert(mp(1, 0));
    while (h <= t)//队列中有数
    {
        int u = q[h].u,
            c = q[h].c,
            dis = q[h].dis;
        ++h;
        for (int i = 0; i < adj[u].size(); )
        {
            int v = adj[u][i].fi,
                w = adj[u][i].se;
            if (w == c)//颜色相同忽略
            {
                ++i;
                continue;
            }
            if (Set.find(mp(v, w)) != Set.end())//已探索的删边
            {
                swap(adj[u][i], adj[u].back());
                adj[u].pop_back();
                continue;
            }
            if (v == n)//找到直接输出
            {
                cout << dis + 1 << "\n";
                return 0;
            }
            q[++t] = (Node){v, w, dis + 1};
            Set.insert(mp(v, w));//加入点集
            swap(adj[u][i], adj[u].back());//已使用删边
            adj[u].pop_back();
        }
    }
    cout << "-1\n";//无解
    return 0;
}
```

---

### 题解 8：题解：AT_abc485_e [ABC485E] Colorful Route

- 作者：maxiaomeng（UID 588753）
- 发布时间：2026-11-23 15:16
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/807e0k4v

# 题意
给定一个**有向图**，边有边权，求点 $1$ 到点 $n$ 经过的最少**边数**，要求路径中相邻两条边**边权不相同**。无解输出 `-1`。

# 做法
由于路径权值跟**边**有关，所以按边建图：把边变成点，边权变成点权，如果一个新点对应的旧边能接上另一个新点对应的旧边，就连一条新边，如图。

![](https://cdn.luogu.com.cn/upload/image_hosting/e60glgh3.webp)

但是这样边数是 $O(n^2)$ 的，考虑优化图的结构。注意到一个点权为 $a$ 的新点（对应旧边为 $u\rightarrow v$），能接上一个点权为 $b$ 的新点（对应旧边为 $p\rightarrow q$）当且仅当：
* $a>b$ 或 $a<b$。
* $v=p$。

当每个点的出边按终点点权排序，符合要求的点为出边序列的一个前缀和一个后缀的并（也有可能只有一个前缀或一个后缀），因此给每个出边序列建一正一反两个虚点链（每条边边权均为 $0$），每个虚点连向对应的出边新点（边权为 $0$），每个入边新点连向对应前缀和后缀的端点（边权为 $1$），如图。

![](https://cdn.luogu.com.cn/upload/image_hosting/fqe9l2w5.webp)

答案即为 $1$ 的所有出边新点到 $n$ 的所有入边新点的最短路，加上 $1$（因为终点的入边未计入最短路）。可使用 0-1 BFS 或 Dijkstra，时间复杂度均为 $O(m\log m)$（瓶颈为给边排序）。代码中使用 Dijkstra 实现。

:::success[code]
```cpp
#include<bits/stdc++.h>
#define pr pair<int,int>
#define fi first
#define se second
#define endl '\n'
using namespace std;
const int N=600005;
int n,m,u[N],v[N],w[N],dis[N];
bitset<N>vis;
vector<int>ie[N],oe[N];
vector<pr>g[N];
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=m;i++){
		cin>>u[i]>>v[i]>>w[i];
		ie[v[i]].push_back(i); // 记录每个点的入边出边
		oe[u[i]].push_back(i);
	}
	for(int i=1;i<=n;i++){ // 枚举每个点
		vector<pr>vec;
		for(auto j:oe[i]){ // 获取该点所有出边
			vec.emplace_back(w[j],j);
		}
		sort(vec.begin(),vec.end()); // 按边权（新点权）排序
		for(int j=0;j+1<vec.size();j++){ // 建虚点链
			g[vec[j].se+m].emplace_back(vec[j+1].se+m,0); // 正向虚点链，小连大
			g[vec[j+1].se+m+m].emplace_back(vec[j].se+m+m,0); // 反向虚点链，大连小
		}
		for(auto j:vec){ // 虚点连向出边
			g[j.se+m].emplace_back(j.se,0);
			g[j.se+m+m].emplace_back(j.se,0);
		}
		for(auto j:ie[i]){ // 枚举所有入边
			auto itl=lower_bound(vec.begin(),vec.end(),pr(w[j],0xc0c0c0c0)); // 二分前后缀端点
			auto itr=upper_bound(vec.begin(),vec.end(),pr(w[j],0x3f3f3f3f));
			if(itl!=vec.begin())g[j].emplace_back((itl-1)->se+m+m,1); // 入边连向前后缀端点，如前后缀为空则不连
			if(itr!=vec.end())g[j].emplace_back(itr->se+m,1);
		}
	}
	memset(dis,0x3f,sizeof(dis));
	priority_queue<pr>q;
	for(auto i:oe[1])dis[i]=1,q.emplace(-1,i); // 初始距离为 1（因为终点的入边未计入最短路）
	while(!q.empty()){ // Dijkstra
		auto top=q.top().se;
		q.pop();
		if(vis[top])continue;
		vis[top]=1;
		for(auto i:g[top]){
			int v=i.fi,w=i.se;
			if(dis[v]>dis[top]+w){
				dis[v]=dis[top]+w;
				q.emplace(-dis[v],v);
			}
		}
	}
	int res=0x3f3f3f3f;
	for(auto j:ie[n])res=min(res,dis[j]);
	if(res>=0x3f3f3f3f) res=-1;
	cout<<res; // 输出结果
	return 0;
}
```
:::

---

### 题解 9：题解：AT_abc485_e [ABC485E] Colorful Route

- 作者：good163（UID 1236589）
- 发布时间：2026-11-22 12:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6j8h40tr

我们考虑最暴力的做法，对于每一个节点 $u$ 记录到达该节点时最后一次经过颜色 $col$ 情况下的最短距离。由于边权为 $1$，这个可以用 bfs 转移，时间复杂度最坏为 $O(m^2)$，需要优化。时间复杂度里枚举出边的 $m$ 不好优化，因此考虑减少状态数。

我们注意到其实只要记录最优的两种颜色的状态就可以了。为什么呢？假设我们记录了两种状态 $(u,c_1,dis_1)$ 和 $(u,c_2,dis_2)$，此时如果还有第三种状态 $(u,c_3,dis_3)$，且 $dis_1,dis_2\le dis_3$。若下一次转移的边颜色为 $c_1$，则用 $c_2$ 这种状态进行转移一定比 $c_3$ 更优的，若颜色为 $c_2$ 则用 $c_1$ 的状态转移一定比用 $c_3$ 更优，如果不为 $c_1,c_2$ 则取 $c_1,c_2$ 中最优的进行转移也比 $c_3$ 更优，所有我们只要记录 $c_1,c_2$ 这两种状态就可以了。

综上，这种做法时间复杂度为 $O(n+m)$。当然我非常愚蠢，用了 `map` 记录边颜色是否被访问过，所有复杂度应该是 $O((n+m)\log n)$

[提交记录](https://atcoder.jp/contests/abc485/submissions/81025598)

---

### 题解 10：题解：AT_abc485_e [ABC485E] Colorful Route

- 作者：abc5172（UID 1934562）
- 发布时间：2026-11-22 12:24
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/yyn2snfy

# 题解：AT_abc485_e  Colorful Route
## 思路
这题是无权最短路，考虑 BFS。
普通 BFS 以节点作为状态，本题增加约束：不能连续走两条颜色相同的边，朴素点判重不再适用。我们改用 `到达该点时上一条边的颜色` 作为状态信息，设计特殊的标记数组 $vis_u$：

- $vis_u=0$：$u$ 还未被处理
- $vis_u=c$：$u$ **仅剩**颜色为 $c$ 的出边还没有向外拓展。第一次处理 $u$ 的时候，已经拓展了除颜色 $c$ 以外所有合法出边。
- $vis_u=-1$：$u$ 的所有合法出边都已经完成拓展，不再处理任何到达 $u$ 的状态

## 正确性及复杂度证明

BFS 的性质保证首次抵达终点时得到的就是最短路径。第一次处理 $u$ 时，记来边颜色为 $c_0$，拓展所有颜色不等于 $c_0$ 的出边。后续如果有新状态到达 $u$：如果来色等于 $c_0$，直接跳过，否则则拓展剩下这批颜色为 $c_0$ 的出边。两轮拓展合起来覆盖全部合法转移，不会漏掉可行路径，同时不会产生相邻边同色的非法转移。

每个点最多遍历两遍邻接表，每条边最多被扫描两次，邻边访问量 $O(m)$，加上节点标记开销，总复杂度 $O(n+m)$。

## AC Code
```
#include <bits/stdc++.h>
using namespace std;
const int maxn=2e5+5;
int vis[maxn];
vector <pair<int,int> > g[maxn];
struct edge{
	int v,c,d;
};
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	int n,m;
	cin >> n >> m;
	for (int i=1;i<=m;i++){
		int u,v,c;
		cin >> u >> v >> c;
		g[u].push_back({v,c});
	}
	queue <edge> q;
	for (auto [v,c]:g[1])
		q.push({v,c,1});
	while (!q.empty()){
		edge now=q.front();
		q.pop();
		if (now.c==vis[now.v]||vis[now.v]==-1) //颜色已被访问或已结束处理
    //特别地，如果还没被处理，vis为0，不可能和任何颜色相等
			continue;
		if (now.v==n){ //先到达终点，路径一定最短，直接结束
			cout << now.d;
			return 0;
		}
		for (auto [v,c]:g[now.v]){
			if (!vis[now.v]){ //没被处理过时
				if (c==now.c) //只有颜色不合法跳过
					continue;
				q.push({v,c,now.d+1});
			}
			else { //只剩一种颜色没被处理
				if (c==vis[now.v]) //只处理需要颜色
					q.push({v,c,now.d+1});
			}
		}
		if (vis[now.v]&&now.c!=vis[now.v]) //本来只剩一种颜色没处理，且刚刚跳过处理的不是需要处理的颜色，标记处理完毕
			vis[now.v]=-1;
		if (!vis[now.v]) //之前没处理过的话，标记现在只剩下刚刚跳过的颜色需要处理
			vis[now.v]=now.c;
	}
	cout << -1;//没找到答案就是无解
	return 0;
}
```
::::info[一些题外话]
这题调了我几个小时，看着挺善良的，就先写。开始写假了，一直TLE，结果D都忘写了。。。。
![屏幕截图 2026-11-22 010625.png](https://cdn.luogu.com.cn/upload/image_hosting/qrk9mj8w.webp)
::::

注：本文使用AI润色，核心思路、证明和代码均为独立完成。

---

