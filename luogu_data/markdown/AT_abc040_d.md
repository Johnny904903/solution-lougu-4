# AT_abc040_d [ABC040D] 道路の老朽化対策について

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc040_d

## 题目描述

在某个国家有 $N$ 个城市，每个城市编号为 $1$ 到 $N$。这些城市之间有 $M$ 条道路，第 $i$ 条道路连接城市 $a_i$ 和城市 $b_i$，并且是在 $y_i$ 年修建的。

这个国家的国民非常担心安全，因此他们认为太老的道路有较高的事故风险，有时会选择不使用这些道路。现在你需要调查这个国家的交通状况。

给定 $Q$ 位国民的信息。对于第 $j$ 位国民，已知他住在城市 $v_j$，并且不会使用修建年份不晚于 $w_j$ 年（即 $w_j$ 年及以前）的道路。

对于每位国民，求出仅通过道路能够从他所居住的城市到达的城市数量。

## 输入格式

输入按以下格式从标准输入读入。

> $N$ $M$ $a_1$ $b_1$ $y_1$ : $a_M$ $b_M$ $y_M$ $Q$ $v_1$ $w_1$ : $v_Q$ $w_Q$

## 输出格式

输出 $Q$ 行。第 $j$ 行输出第 $j$ 位国民仅通过道路能够到达的城市数量。

## 样例

### 样例输入 #1

```text
5 4
1 2 2000
2 3 2004
3 4 1999
4 5 2001
3
1 2000
1 1999
3 1995
```

### 样例输出 #1

```text
1
3
5
```

### 样例输入 #2

```text
4 5
1 2 2005
3 1 2001
3 4 2002
1 4 2004
4 2 2003
5
1 2003
2 2003
1 2001
3 2003
4 2004
```

### 样例输出 #2

```text
3
3
4
1
1
```

### 样例输入 #3

```text
4 5
1 2 10
1 2 1000
2 3 10000
2 3 100000
3 1 200000
4
1 0
2 10000
3 100000
4 0
```

### 样例输出 #3

```text
3
3
2
1
```

## 提示

## 限制条件

- $1\leq N\leq 100,\!000$
- $0\leq M\leq 200,\!000$
- $1\leq a_i, b_i\leq N$
- $a_i\neq b_i$
- $1\leq y_i\leq 200,\!000$
- $1\leq Q\leq 100,\!000$
- $1\leq v_j\leq N$
- $0\leq w_j\leq 200,\!000$

## 部分分

- 对于 $50$ 分的测试点，满足 $N\leq 1,\!000$，$M\leq 2,\!000$，$Q\leq 1,\!000$。

## 样例解释 1

对于每一位国民，答案如下：

- 第 1 位国民住在城市 1，不会使用 $2000$ 年及以前修建的道路。城市 1 唯一连接的道路是在 $2000$ 年修建的，因此无法前往其他城市，答案为 $1$。
- 第 2 位国民住在城市 1，可以前往城市 2 和 3。但不会使用 $1999$ 年及以前修建的道路，因此无法前往城市 4，答案为 $3$。
- 第 3 位国民不会使用 $1995$ 年及以前修建的道路，但所有道路都比这更新，因此可以到达所有城市，答案为 $5$。

## 样例解释 3

请注意，可能存在两座城市之间有两条或以上的道路，也可能存在即使使用所有道路也无法到达的城市。

由 ChatGPT 4.1 翻译

## 题解（共 15 篇，已抓取 15 篇）

### 题解 1：题解：AT_abc040_d [ABC040D] 道路の老朽化対策について

- 作者：Charlie_oua（UID 1364135）
- 发布时间：2026-10-24 16:05
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/751qf739

### 形式化题意

给定一张包含 $N$ 个顶点与 $M$ 条边的无向带权图，顶点编号为 $1$ 到 $N$。

你需要回答 $Q$ 次询问，每次给出两个整数 $(v_j, w_j)$，表示从顶点 $v_j$ 出发，只允许使用权值严格大于 $w_j$ 的边。询问从 $v_j$ 出发能够到达的顶点数量（包括 $v_j$ 本身）。

### 思路

如果我们对每个查询单独做 BFS / DFS，时间复杂度会很高。注意到所有查询的本质是 "只使用某些边"，我们可以考虑离线处理。

1. 我们可以将所有查询按阈值 $w_j$ 从大到小排序，将边按修建年份 $y_i$ 从大到小排序。
2. 单调性：当处理阈值越大的查询时，需要加入的边越少；阈值越小，需要加入的边越多。因此我们可以用双指针逐步加边；当处理排序后第 $j$ 个查询时，所有排序后修建年份 $> w_j$ 的道路 $i$ 都应当加入了图中。
3. 维护连通块大小：因为我们只需要知道连通块的大小，所以我们可以用并查集来维护连通性：每次合并两个连通块时，更新新连通块的大小。

### 代码

```
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=3e5+5;
int n,m,Q,ans[N],fa[N],siz[N];
struct G{//边
	int u,v,w;
}g[N];
struct que{
	int u,x,id;
}q[N];
bool cmp(G a,G b){//按照修建年份排序
	return a.w>b.w;
}
bool cmp1(que a,que b){//按照查询中的年份排序
	if(a.x!=b.x)
		return a.x>b.x;	
	else
		return a.id<b.id;
}
int find(int x){ //并查集查询祖先
	if(fa[x]==x)return x;
	return fa[x]=find(fa[x]);
}
signed main(){
	cin.tie(0),cout.tie(0);
	ios::sync_with_stdio(0);
	cin>>n>>m;
	for(int i=1;i<=m;i++)
		cin>>g[i].u>>g[i].v>>g[i].w;
	cin>>Q;
	for(int i=1;i<=Q;i++){
		cin>>q[i].u>>q[i].x;
		q[i].id=i;
	}
	for(int i=1;i<=n;i++)//初始化连通块大小为1，祖先为自己
		siz[i]=1,fa[i]=i;
	sort(g+1,g+m+1,cmp);
	sort(q+1,q+Q+1,cmp1);
	for(int i=1,j=1;j<=Q;){
		while(i<=m&&g[i].w>q[j].x){//当前的边不能大于查询的阈值
			int fx=find(g[i].u),fy=find(g[i].v);
			if(fx!=fy){//合并连通块
				fa[fx]=fy;
				siz[fy]+=siz[fx],siz[fx]=0;
			}
			i++;
		}
		ans[q[j].id]=siz[find(q[j].u)];//存储答案
		j++;
	}
	for(int i=1;i<=Q;i++)
		cout<<ans[i]<<"\n";
	return 0;
} 
```

时间复杂度：$O((M+Q)\log N)$。

---

### 题解 2：题解：AT_abc040_d [ABC040D] 道路の老朽化対策について

- 作者：likerui（UID 1573626）
- 发布时间：2026-10-24 16:01
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/mbv8c8zh

## 题目大意
在一个无向带权图，有 $q$ 次询问：只允许经过权值大于 $x$ 的边，从 $u$ 可到达多少个原图顶点？

## 思路
1. 对于50分的数据，我们可以考虑在每一次询问的时候都遍历一遍图，找到与节点 $u$ 可以到达的所以边的和，时间复杂度是 $O(q \cdot (n+m))$ 会超时，所以我们考虑其他做法。
2. 对于所有数据我们观察发现我们可以离线处理每个询问的时间，我们可以先把所有边从大到小去排序，让边具有单调性，我们再对询问的时间进行排序，让时间也具有单调性，这样我们每次询问都只需要从上次的数量往后找，然后每次都把合法的边合并，并记录并查集大小，最后用一个数组记录答案即可。时间复杂度大约是 $O(M \log M + Q \log Q)$，可以通过。

## CODE
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long 
const int N=6e5+5;
int n,m,q,u,v,w,fa[N],ans[N],siz[N],xb;
struct edge{
	int u,v,w;
};
vector<edge> e;
bool cmpp(edge x,edge y)//按边权排序
{
	return x.w>y.w;
}
int find(int x)//并查集
{
	if(fa[x]==x) return x;
	return fa[x]=find(fa[x]);
}
struct node{
	int xx,ww,id;
}a[N];
bool cmp(node x,node y)//按边权排序
{
	return x.ww>y.ww;
}
signed main()
{
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=m;i++)
	{
		cin>>u>>v>>w;
		e.push_back({u,v,w});
	}
	sort(e.begin(),e.end(),cmpp); 
	cin>>q;
	for(int i=1;i<=q;i++)
	{
		cin>>a[i].xx>>a[i].ww;
		a[i].id=i;
	}
	sort(a+1,a+q+1,cmp);
	for(int i=1;i<=n;i++)//初始化并查集
	{
		fa[i]=i;
		siz[i]=1;
	}
	
	for(int i=1;i<=q;i++)
	{
		int x=a[i].xx;
		int wi=a[i].ww;
		while(xb<m && e[xb].w>wi)//找到所有大于的边权
		{
			int fx=find(e[xb].u),fy=find(e[xb].v);//并查集合并
			if(fx!=fy)
			{
				if(fy<fx)
				{
					swap(fx,fy);
				}
				fa[fx]=fy;
				siz[fy]+=siz[fx];//合并大小
			}
			xb++;
		}
		ans[a[i].id]=siz[find(x)];//记录答案
	}
	for(int i=1;i<=q;i++)
	{
		cout<<ans[i]<<"\n";
	}
    return 0;
}
```

---

### 题解 3：ABC040D题解

- 作者：Wf_yjqd（UID 526094）
- 发布时间：2023-01-08 21:18
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/mj6mnq0y

## 前置知识：
[并查集](https://www.baidu.com/s?ie=utf-8&f=8&rsv_bp=1&tn=baidu&wd=%E5%B9%B6%E6%9F%A5%E9%9B%86)
## 题意：
$ n $ 个点，$ m $ 条边的无向图，给出每条边出现时间 $ y_i $。$ q $ 次询问，每次给出点 $ v_j $，和时间 $ w_j $，求出一个整数，表示从 $ v_j $ 出发，不经过出现时间 $ y_i \le w_j $ 的边，能到达的点的个数。
## 分析：
无向图的连通问题，想到用并查集，又想到可以离线处理建边，就成了并查集板子题。

根据时间将边和询问排序，依序连接两点，同时记录以 $ i $ 为根的树的大小，每次询问答案为 $ v_j $ 所在树的大小，及 $ v_j $ 祖先为根的树的大小。

最后按询问顺序输出答案即可。

可以不按质合并，总体复杂度不变，即 $ O(m \log m) $。
## code（含注释）：
```cpp
#include<bits/stdc++.h>
using namespace std;
const int maxn=2e5+84;
struct Edge{//边
    int a,b,y;
    friend bool operator<(Edge xy,Edge zb){
        return xy.y>zb.y;//晚出现的在前
    }
}e[maxn];
struct Ask{//询问
    int v,w,i;
    friend bool operator<(Ask kn,Ask ai){
        return kn.w>ai.w;//与上相同
    }
}qq[maxn];
struct UF_Set{//并查集板子
    int fa[maxn],s[maxn];//某个前辈，树大小
    void init(int n){//初始化
        for(int i=1;i<=n;i++){
            fa[i]=i;
            s[i]=1;
        }
        return ;
    }
    int find(int ka){//寻找最终祖先
        return fa[ka]=ka==fa[ka]?ka:find(fa[ka]);
        /*相当于
        if(ka==fa[ka])
        	fa[ka]=ka;
        else
        	fa[ka]=find(fa[ka]);
        return fa[ka];
        */
    }
    void cnct(int xy,int zb){//连接
        int fxy=find(xy),fzb=find(zb);//找各自祖先
        if(fxy!=fzb){//相同不用连
            fa[fxy]=fzb;//认爹
            s[fzb]+=s[fxy];//统计树大小
        }
        return ;
    }
}s;
int n,m,q,j,ans[maxn];
int main(){
    scanf("%d%d",&n,&m);
    for(int i=1;i<=m;i++)
        scanf("%d%d%d",&e[i].a,&e[i].b,&e[i].y);
    sort(e+1,e+m+1);
    scanf("%d",&q);
    for(int i=1;i<=q;i++){
        scanf("%d%d",&qq[i].v,&qq[i].w);
        qq[i].i=i;
    }
    sort(qq+1,qq+q+1);
    j=1;
    s.init(n);
    for(int i=1;i<=q;i++){
        while(e[j].y>qq[i].w){//连边
            s.cnct(e[j].a,e[j].b);
            j++;
        }
        ans[qq[i].i]=s.s[s.find(qq[i].v)];//统计答案
    }
    for(int i=1;i<=q;i++)
        printf("%d\n",ans[i]);//原序输出
    return 0;
}
```

---

### 题解 4：题解：AT_abc040_d [ABC040D] 道路の老朽化対策について

- 作者：残阳如血（UID 726139）
- 发布时间：2025-02-08 12:56
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rweyfis7

### $\textbf{Solution}$
统计连通性的问题，考虑**并查集**。

但是并查集只支持合并和查询，并不支持分裂。

如果在线处理这个问题，每个人的 $w$ 没有顺序关系，无法处理。

故考虑离线。

将所有边和人按照时间从大到小排序。

遍历每一个人，将其可以使用的道路加入并查集进行合并。

因为每个人的时间不增，所以每个人可以使用的道路是不减的，即并查集只有合并。

用一个指针（不是语法上的指针）维护当前加入的边，指针的下标不增。

总的时间复杂度为 $O(m\log m+q\log q)$，瓶颈在排序。

### $\textbf{Code}$

[record](https://atcoder.jp/contests/abc040/submissions/62486138)。

```cpp
#include <bits/stdc++.h>
const int N = 1e5 + 10, M = 2e5 + 10;

struct Edge {
	int u, v, t;
} e[M];

struct People {
	int id, p, t, ans;
} a[N];

int n, m, q, pos, fa[N], siz[N];
// siz 记录每个点的集合大小

void input() {
	std::cin >> n >> m;
	for (int i = 1; i <= n; ++i) fa[i] = i, siz[i] = 1;
	for (int i = 1; i <= m; ++i)
		std::cin >> e[i].u >> e[i].v >> e[i].t;
	std::cin >> q;
	for (int i = 1; i <= q; ++i)
		std::cin >> a[i].p >> a[i].t, a[i].id = i;
}

int find(int x) {
	return fa[x] == x ? x : fa[x] = find(fa[x]);
}

void merge(int x, int y) {
	int fx = find(x), fy = find(y);
	if (fx != fy) fa[fx] = fy, siz[fy] += siz[fx];
}

int main() {
	input();
	
	std::sort(e + 1, e + m + 1, [](Edge x, Edge y){
		return x.t > y.t;
	}); // 按照时间排序
	std::sort(a + 1, a + q + 1, [](People x, People y){
		return x.t > y.t;
	}); // 按照时间排序
	
	for (int i = 1; i <= q; ++i) {
		while (pos < m && e[pos + 1].t > a[i].t) {
      // 加入边
			++pos;
			merge(e[pos].u, e[pos].v);
		}
		a[i].ans = siz[find(a[i].p)];
	}
	
	std::sort(a + 1, a + q + 1, [](People x, People y){
		return x.id < y.id;
	}); // 变回初始顺序
	
	for (int i = 1; i <= q; ++i)
		std::cout << a[i].ans << "\n";
	return 0;
}
```

---

### 题解 5：题解：AT_abc040_d [ABC040D] 道路の老朽化対策について

- 作者：_Weslie_（UID 511959）
- 发布时间：2024-09-07 19:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bkalve4u

一道很经典的并查集离线题。

## Solution

### Idea

我们发现每一次都对于一个询问单独加边，时间复杂度肯定会爆炸。

于是我们思考：如何才能让加边的次数变少呢？

不难发现，我们的每一条边都有一个修建年份，并且修建在 $x$ 年的一定会被排斥 $y$ 年以前的使用，当且仅当 $y<x$ 时。

如果我们对于询问按照排斥年份从晚到早排序，把边按照修建时间从晚到早排序，则我们先加入的边一定不会被后面的询问排斥，因为显然越靠后的人所能接受的年份越早。

显然有一个要求：对于每一组询问只能添加修建年份更晚的边。如果我们按照排序，每一次更新，我们都只需在原有的基础上添加修建年份在 $w_{i-1}$ 与 $w_i$ 之间的边，就可以做到在不多不少的情况下恰好加 $n$ 次边。

注意因为排了序，所以要记录询问序号，然后最后统一输出。

### Code

```
#include<bits/stdc++.h>
using namespace std;
const int N=100005,M=200005;
int n,m;
struct node{
	int u,v,y;
	friend bool operator <(node _,node __){
		return _.y>__.y;
	}
}a[M];
struct ask{
	int x,y,id;
	friend bool operator <(ask _,ask __){
		return _.y>__.y;
	}
}e[N];
int fa[N],siz[N];
int findd(int now){
	if(fa[now]==now)return now;
	return fa[now]=findd(fa[now]);
}
void vnion(int u,int v){
	u=findd(u),v=findd(v);
	if(u==v)return;
	fa[u]=v;
	siz[v]+=siz[u];
}
int q,ans[N];
int main(){
	scanf("%d%d",&n,&m);
	for(int i=1;i<=n;i++){
		fa[i]=i;
		siz[i]=1;
	}
	for(int i=1;i<=m;i++){
		scanf("%d%d%d",&a[i].u,&a[i].v,&a[i].y);
	}
	sort(a+1,a+m+1);
	scanf("%d",&q);
	for(int i=1;i<=q;i++){
		scanf("%d%d",&e[i].x,&e[i].y);
		e[i].id=i;
	}
	sort(e+1,e+q+1);
	for(int i=1,j=1;i<=q;i++){
		while(j<=m&&a[j].y>e[i].y){
			vnion(a[j].u,a[j].v);
			j++;
		}
		ans[e[i].id]=siz[findd(e[i].x)];
	}
	for(int i=1;i<=q;i++)printf("%d\n",ans[i]);
	return 0;
}
```

---

### 题解 6：[ABC040D] 道路の老朽化対策について

- 作者：kkxacj（UID 704089）
- 发布时间：2024-01-24 16:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/pjuyt2yl

[题目传送门](https://www.luogu.com.cn/problem/AT_abc040_d)

#### 思路

首先假设只有一个人，如何快速求出他能到那些城市？

很容易想到先把边按建造年份从大到小排序，把所有对于这个人来说可以走的路连起来，看他在的城市属于哪一个连通块，求出这个连通块的个数即可，**并查集**可以很好的解决这个问题。

我们现在已经知道如何求一个人的了，那如果是 $q$ 个人呢？我们可以把每个人按 $w_i$ 从大到小排序，按顺序对于每一个人编号赋为 $1∼n$，一条边如果在 $w_i$ 年后建造，那么这条边不仅编号为 $i$ 的人可以通过，编号为 $i + 1$ 到 $q$ 的人也一定可以通过，那么每条边最多就只用被加一遍了，就跟只有一个人一样了。

**code**
```cpp
#include <bits/stdc++.h>
using namespace std;
int f[100010],n,m,q,o,ans[200010],z[200010];
int find(int x)
{
	if(f[x] == x) return x;
	return f[x] = find(f[x]);
}
struct w
{
	int x,y,z;
}b[200010]; 
struct w1
{
	int x,y,id;
}c[200010]; 
bool cmp(w a,w b){return a.z > b.z;}
bool cmp1(w1 a,w1 b){return a.y > b.y;}
int main()
{
	scanf("%d%d",&n,&m);
	for(int i = 1;i <= n;i++) f[i] = i,z[i] = 1;
	for(int i = 1;i <= m;i++) scanf("%d%d%d",&b[i].x,&b[i].y,&b[i].z);
	sort(b + 1,b + 1 + m,cmp);//对于边排序 
	scanf("%d",&q);
	for(int i = 1;i <= q;i++) scanf("%d%d",&c[i].x,&c[i].y),c[i].id = i;
	sort(c + 1,c + 1 + q,cmp1);//对于人排序 
	o = 1;
	for(int i = 1;i <= q;i++) 
	{
		for(;o <= m && b[o].z > c[i].y;o++) //把所有满足条件的加入进来 
			if(find(b[o].x) != find(b[o].y)) z[find(b[o].y)] += z[find(b[o].x)],z[find(b[o].x)] = 0,f[find(b[o].x)] = find(b[o].y);
		ans[c[i].id] = z[find(c[i].x)];
	} 
	for(int i = 1;i <= q;i++) printf("%d\n",ans[i]);
	return 0;
}
```

---

### 题解 7：c题解

- 作者：maple_trees_112（UID 739948）
- 发布时间：2023-10-09 21:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/s4eqop3g

这道题不多说，熟悉图论的一眼就能看出是并查集。
不懂可以先看 [这](https://blog.csdn.net/qq_42388742/article/details/112464016)

这道题是个无向图联通，所以要用并查集，~~而且还是板子~~。

## 思路

由于这道题保证不删边，那么我们只需要用一个数组维护，再排序输出即可。

这道题其实算比较好的板子题，应因为他前面访问的路能走那么后面一定也可以，这样大大减少了时间复杂度，不会超时。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int maxn = 3e7 + 10; 
long long n,m,mary,fa[maxn],tmp=1,sum[maxn],ans[maxn];
struct wdge
{
	int u,v,slute,id;
}w[maxn],q[maxn];
bool cmp(wdge a,wdge b)
{
	return a.slute > b.slute;
}
int find(int x)
{
	if(x != fa[x])
	{
		return fa[x] = find(fa[x]);
	}
	else 
	{
		return x;
	}
}
void unionn(int a,int b)
{
	int x = find(a);
	int y = find(b);
	if(x > y)
	{
		swap(x,y);
	}
	if(x != y)
	{
		sum[y] += sum[x];
		sum[x] = 0;
	}
	fa[x] = y;
}
int query(int x)
{
	if(x!=fa[x])return query(fa[x]);
	else return sum[x];
}

int main()
{
    std::cin>>n>>m;
	for(int i = 1;i <= m;i++)
	{
		std::cin>>w[i].u>>w[i].v>>w[i].slute;
	}
	for(int i = 1;i <= n;i++)
	{
		fa[i]=i;
		sum[i] = 1;
	}
	sort(w + 1,w + 1 + m,cmp);
	std::cin>>mary;
	for(int i = 1;i <= mary;i++)
	{
		std::cin>>q[i].u>>q[i].slute;
		q[i].id=i;
	}
	sort(q + 1,q + 1 + mary,cmp);
	for(int i = 1;i <= mary;i++)
	{
        while(q[i].slute < w[tmp].slute)
		{
			unionn(w[tmp].u,w[tmp].v);
			tmp++;
		}
		ans[q[i].id] = query(q[i].u);
	}
	for(int i = 1;i <= mary;i++)
	{
		std::cout<<ans[i]<<endl;
	}
	return 0;
}
```

---

### 题解 8：AT_abc040_d 题解

- 作者：zhuweiqi（UID 909294）
- 发布时间：2023-10-06 17:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/luikfkol

首先，大致地浏览一下题目的主要内容，$n$ 个点，$m$ 条边，$q$ 次询问，求连通块大小的问题，快速定位到并查集。

再考虑如何不重复合并，最好的方法是将询问按照其对时间年限的要求排序离线处理，即将第二个参数从大到小排序，因为这样一来，前面的询问可以用的道路肯定也能被后面的询问用，避免了重复合并浪费时间。

最后，考虑将道路按照建造年份从大到小排序，用双指针维护每次询问所能使用的新道路，合并道路两端城市的操作用计数并查集解决，那么本题的解题思路到此就结束啦（感兴趣的读者可以去做做 [P1197](https://www.luogu.com.cn/problem/P1197)，也是一道不错的并查集好题）。参考代码如下：

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1e5+2,M=2e5+2,Q=1e5+2;
int n,m,q;
struct edge{
	int x,y,z;
}s[M];
bool cmp(edge x,edge y){return x.z>y.z;}
struct node{
	int x,y,idx,ans;
}c[Q];
bool cmp1(node x,node y){return x.y>y.y;}
int f[N],cnt[N];
int find(int x){
	if(x==f[x]) return x;
	return f[x]=find(f[x]);
}
void hb(int x,int y){
	if(find(x)==find(y)) return;
	cnt[f[y]]+=cnt[f[x]];
	f[f[x]]=f[y];
	return;
}
bool cmp2(node x,node y){return x.idx<y.idx;}
int main(){
	scanf("%d%d",&n,&m);
	for(int i=1;i<=m;i++) scanf("%d%d%d",&s[i].x,&s[i].y,&s[i].z);
	sort(s+1,s+1+m,cmp);
	scanf("%d",&q);
	for(int i=1;i<=q;i++){
		scanf("%d%d",&c[i].x,&c[i].y);
		c[i].idx=i;
	}
	sort(c+1,c+1+q,cmp1);
	for(int i=1;i<=n;i++) f[i]=i,cnt[i]=1;
	int j=1;
	for(int i=1;i<=q;i++){
		while(j<=m && s[j].z>c[i].y){
			hb(s[j].x,s[j].y);
			j++;
		}
		c[i].ans=cnt[find(c[i].x)];
	}
	sort(c+1,c+1+q,cmp2);
	for(int i=1;i<=q;i++) printf("%d\n",c[i].ans);
	return 0;
}
```

---

### 题解 9：[ABC040D] 道路の老朽化対策について 题解

- 作者：Hilaria（UID 296706）
- 发布时间：2023-08-08 21:17
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/jvk9my0m

### 题意

[link](https://www.luogu.com.cn/problem/AT_abc040_d)

给你一个 $N$ 个点 $M$ 条边的图（相同两点间可能有多条边），每条边有一个权值。

现在有 $Q$ 个询问，每个询问给出两个数 $v_j$ 和 $w_j$，要求出从点 $v_j$ 开始，只能走边权大于 $w_j$ 的边，一共可以到达多少个点（包括当前点 $v_j$）。

我们可以把每个点的 $w_j$ 看做其点权，从点 $j$ 开始，只能走边权**大于**（没有等于！！）$j$ 的点权的边。

---

### 思路

对于每个询问，我们要求出从点 $v_j$ 开始，通过合法的边可以到达的点的个数，其实就是去掉不合法的边后，点 $v_j$ 所在的联通块的个数。

既然我们要维护每个联通块和其个数，那么我们可以用并查集来维护，记录每个点所属的联通块是哪个（用 $fa[i]$ 记录），还有每个联通块的数量（可以在合并时更新）。

然后我们对于每个询问都删除不合法的边，再更新相关联通块的信息？？很显然是不行的，不仅麻烦，而且时间复杂度也不对。

那既然删边不好搞，那就加边咯（保证只加不删，详见下文）。

先把所有询问按点权 $w_j$（年份限制）从大到小排序，每条边按边权（也就是年份）从大到小排序。

我们可以设两个变量 $i,j$，$i$ 指的是现在在算的排行第 $i$ 的那个询问（真实顺序可以开结构体记录），$j$ 指的是现在已经加边加到第 $j$ 条边（第 $j$ 条边还没加）。

一开始，图上没有边，所以每个点的 $fa$ 都是自己，然后不断加入合法的边。

从 $1\sim n$ 遍历 $i$（已排序），对于每一个询问 $i$，从当前加到的第 $j$ 条边开始继续加对于自己的年份合法的边。

为什么 $j$ 不用从头开始遍历查询呢，会不会前面有对于当前询问的点 $i$ 不合法的边？

不会。

- 证明

	首先，我们知道点 $i$ 只能走边权比自己的点权（年份限制）**要大**的边。

	然后经过排序后，点 $i-1$ 的点权一定比点 $i$ 的点权要大。

   而对于点 $i-1$ 合法的边，其边权一定比点 $i-1$ 的点权大。

	而因为点 $i-1$ 的点权一定比点 $i$ 的大，所以之前加的边的边权一定比当前点 $i$ 的点权大，对于点 $i$ 就一定是合法的边，证毕。

这么说有点抽象啊，我们用样例 $2$ 举个栗子。

```cpp
4 5
1 2 2005
3 1 2001
3 4 2002
1 4 2004
4 2 2003
5
1 2003
2 2003
1 2001
3 2003
4 2004
```
然后排序后就变成了酱紫。

```
( id 是原来的输入顺序)

边						询问

id:1  1 2 2005			id:5  4 2004
id:4  1 4 2004			id:1  1 2003
id:5  4 2 2003			id:2  2 2003
id:3  3 4 2002			id:4  3 2003
id:2  3 1 2001			id:3  1 2001

```

我们的 $i$ 在这，$j$ 在这。

```
( id 是原来的输入顺序)

    边						询问

j->  id:1  1 2 2005			id:5  4 2004   <-i
    id:4  1 4 2004			id:1  1 2003
    id:5  4 2 2003			id:2  2 2003
    id:3  3 4 2002			id:4  3 2003
    id:2  3 1 2001			id:3  1 2001

```
我们看 $j$ 这条边啊，非常符合这个 $i$ 点的点权（因为 $2005>2004$），那就把这条边加进图中。如果本来这条边的两个端点就在同一个联通块内就不管它了，否则并查集合并一下，并更新合并后联通块的点数。

然后 $j$ 往下遍历，到下一条边（$id$ 为 $4$ 的那个），发现这条边对于点 $i$ 不合法了（因为 $2004=2004$，要严格大于），那就跳出遍历 $j$ 的循环，但是 $j$ 要保留下来，下次继续从现在遍历到的这个 $j$ 开始遍历。然后总结一下点 $i$ 的答案（直接通过并查集找出点 $i$ 所在联通块的数量），然后继续往下遍历 $i$，直到算完所有询问为止。

时间复杂度 $O(m\log m)$ 。

- 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;

const int MAXX=2e5+10;

int n,m,q;
int fa[MAXX],num[MAXX];
int ans[MAXX];
struct Edge
{
	int from;
	int to;
	int val;
	bool operator<(const Edge &rhs) const
	{
		return val>rhs.val;
	}
}edges[MAXX];

struct People
{
	int id;
	int city;
	int val;
	bool operator<(const People &rhs) const
	{
		return val>rhs.val;
	}
}pep[MAXX];

void init()
{
	for(int i=1;i<=n;i++)
	{
		fa[i]=i;
		num[i]=1;
	}
}

int find(int x)
{
	if(fa[x]==x) return x;
	return fa[x]=find(fa[x]);	//路径压缩
}

void merge(int x,int y)			//合并
{
	int fax=find(x);
	int fay=find(y);
	if(fax==fay) return ;
	fa[fax]=fay;
	num[fay]+=num[fax];
	num[fax]=0;
}

int main()
{
	scanf("%d%d",&n,&m);
	for(int i=1;i<=m;i++)
	{
		scanf("%d%d%d",&edges[i].from,&edges[i].to,&edges[i].val);
	}
	sort(edges+1,edges+1+m);
	scanf("%d",&q);
	for(int i=1;i<=q;i++)
	{
		scanf("%d%d",&pep[i].city,&pep[i].val);
		pep[i].id=i;
	}
	sort(pep+1,pep+1+q);
	init();
	int i=1,j=1;
	while(i<=q)
	{
		while(edges[j].val>pep[i].val&&j<=m)	//不断加边
		{
			merge(edges[j].from,edges[j].to);
			j++;
		}
		int fai=find(pep[i].city);
		ans[pep[i].id]=num[fai];
		i++;
	}
	for(int i=1;i<=q;i++) printf("%d\n",ans[i]);

	return 0;
}
```

---

### 题解 10：AT_abc040_d题解

- 作者：卡卡卡卡卡卡（UID 475494）
- 发布时间：2023-07-06 21:28
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/q7eoczyw

## 分析：

当我们看到数据范围为 $1 \leq N \leq 100,000$，$0 \leq M \leq 200,000$ 时，我们大概可以认定代码的时间复杂度为 $O(M)$ 或者 $O(M\log M)$ 的。

题目询问的是连通块的点个数，我们考虑离线 DSU（并查集）来判断是否连通；

对于连通块的点个数，我们可以用一个 $son$ 数组来维护。

以时间从早到晚排序，保证只加边不删边。

时间复杂度：$O(M\log M)$。

详细内容看代码：

## code:

```cpp
#include<bits/stdc++.h>
using namespace std;
long long n,m,Q,fa[3000001],now=1,son[3000001],ans[3000001];
struct node
{
	int u,v,time,id;
}edge[3000001],q[3000001];
bool cmp(node a,node b)
{
	return a.time>b.time;
}//排序
int find(int x)
{
	if(x!=fa[x])return fa[x]=find(fa[x]);
	else return x;
}
void unionn(int a,int b)
{
	int A=find(a),B=find(b);
	if(A>B)swap(A,B);
	if(A!=B)son[B]+=son[A],son[A]=0;//连通块合并，点数相加，以小点为根
	fa[A]=B;
}//DSU
int query(int x)
{
	if(x!=fa[x])return query(fa[x]);
	else return son[x];
}//查询连通块的点数

int main()
{
    cin>>n>>m;
	for(int i=1;i<=m;i++)cin>>edge[i].u>>edge[i].v>>edge[i].time;
	for(int i=1;i<=n;i++)fa[i]=i,son[i]=1;
	sort(edge+1,edge+1+m,cmp);//边排序
	cin>>Q;
	for(int i=1;i<=Q;i++)cin>>q[i].u>>q[i].time,q[i].id=i;
	sort(q+1,q+1+Q,cmp);
	for(int i=1;i<=Q;i++)
	{
        while(q[i].time<edge[now].time)
		{
			unionn(edge[now].u,edge[now].v);//加边操作
			now++;
		}
		ans[q[i].id]=query(q[i].u);//保留答案
	}
	for(int i=1;i<=Q;i++)cout<<ans[i]<<endl;
}
```

---

### 题解 11：[ABC040D] 道路の老朽化対策について 题解

- 作者：Great_Neck_South（UID 546301）
- 发布时间：2023-03-27 22:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1ijqxnx4

### [ABC040D] 道路の老朽化対策について 题解

分析：

先考虑暴力。

对于每一个询问，做一遍广搜即可。

代码很简单，这里不给出了。

正解：

我们发现询问之间没有关联，所以可以考虑离线处理。

因为每个人走的路的修建时间必须大于 $w_j$，所以我们可以把每一条边按照建造时间从大到小排序，并将询问按 $w_j$ 从大到小排序。

我们维护一个指针变量 $pt$。

对于第 $i$ 个询问，我们将所有建造时间大于 $w_i$ 的边连好，这时我们发现把每一条边按照建造时间从大到小排序可以避免重复加边，可以用 $pt$ 记录连到第几条边，每次秩序判断 $y_{pt}$ 和 $w_i$ 的大小即可。

对于连边这件事，可以用并查集维护，并维护每一个并查集的大小。

计算完答案后按照输入顺序排序回去就可以愉快地输出了。

code：
```cpp
#include<bits/stdc++.h>
using namespace std;

const int maxn=2e5+10;

struct edge{
	int u,v;
	int t;
};
edge e[maxn];
int fa[maxn];
int sz[maxn];

bool cmp1(edge i,edge j){
	return i.t>j.t;
}

struct query{
	int u;
	int t;
	int id;
	int ans;
};
query q[maxn];

bool cmp2(query i,query j){
	return i.t>j.t;
}

bool cmp3(query i,query j){
	return i.id<j.id;
}

int find(int x){
	if (fa[x]==x) return fa[x];
	fa[x]=find(fa[x]);
	return fa[x]; 
}
int n,m,k;

int main(){
	scanf("%d%d",&n,&m);
	for (int i=1;i<=n;i++){
		fa[i]=i;
		sz[i]=1;
	}
	
	for (int i=1;i<=m;i++){
		scanf("%d%d%d",&e[i].u,&e[i].v,&e[i].t);
	}
	
	sort(e+1,e+1+m,cmp1);
	
	scanf("%d",&k); 
	for (int i=1;i<=k;i++){
		scanf("%d%d",&q[i].u,&q[i].t);
		q[i].id=i;
	}
	
	sort(q+1,q+1+k,cmp2);
	
	int pt=1;
	for (int i=1;i<=k;i++){
		while (pt<=m&&e[pt].t>q[i].t){
			int u=e[pt].u,v=e[pt].v;
			int ta=find(u),tb=find(v);
			
			if (ta!=tb){
				fa[tb]=ta;
				sz[ta]+=sz[tb]; 
			}
			
			pt++;
		}
		
		int u=q[i].u;
		u=find(u);
		q[i].ans=sz[u];
	}
	
	sort(q+1,q+1+k,cmp3);
	
	for (int i=1;i<=k;i++) printf("%d\n",q[i].ans);
	return 0;
} 
```

---

### 题解 12：题解：AT_abc040_d [ABC040D] 道路の老朽化対策について

- 作者：FXXK___U（UID 1854978）
- 发布时间：2026-10-24 16:31
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3esjx3hv

## 题解：AT_abc040_d [ABC040D] 道路の老朽化対策について
### 形式化题意：
给定一个 $n$ 个点，$m$ 条边的带权无向图。

给定 $Q$ 次询问 $(u_i,x_i)$，以点 $u_i$ 为起点，只能走边权大于 $x_i$ 的边，问在此约束下 $u$ 能到达多少个点。
### 暴力思路：
搜索，一开始将问题给定的起点入队，在拓展时：对于当前点 $u$ 的邻居 $v$，只有当 $w(u,v)>x$ 时才将 $v$ 入队，每次搜索完输出有多少个点被搜到即可。
### 正解思路：
注意到这是一个连通问题，可以用并查集。

每次询问都要统计一遍，时间复杂度太高，考虑离线处理：对边按边权 $w$ 从大到小排序，对问题按 $x$ 从大到小排序，按排序后的问题从前往后处理，对于问题 $i$：将 $w\le x_i$ 的边加入并查集进行合并，然后问题 $i$ 的答案就是 $u_i$ 所属的并查集的大小。
::::info[答案合法性]
边按边权 $w$ 从大到小加入并查集，若当前边权 $w>x_i$，那么边权 $w$ 必定大于 $x_{i+1},x_{i+2},...,x_n$  从而保证答案合法
::::
::::success[正解代码]
```cpp
#include <bits/stdc++.h>
using namespace std;
int n , m , Q;
struct Edge{
	int u;
	int v;
	int w;
}edge[200005];
bool cmp(Edge a , Edge b){
	return a.w>b.w; 
} 
int idx=0;
struct Question{
	int u;
	int x;
	int num;
	int ans;
}question[100005];
bool Cmp(Question a , Question b){
	return a.x>b.x; 
}
bool CMP(Question a , Question b){
	return a.num<b.num;
}
int fa[100005] , sz[100005];
void INIT(){
	for(int i=1;i<=n;i++){
		fa[i]=i;
		sz[i]=1;
	}
	return ;
}
int find_fa(int x){
	if(fa[x]==x){
		return x;
	}
	fa[x]=find_fa(fa[x]);
	return fa[x];
}
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin >>n>>m;
	for(int i=1;i<=m;i++){
		int u , v , w;
		cin >>u>>v>>w;
		edge[i].u=u;
		edge[i].v=v;
		edge[i].w=w;
	}
	sort(edge+1,edge+m+1,cmp);
	INIT();
    cin >>Q;
	for(int i=1;i<=Q;i++){
		int u , x;
		cin >>u>>x;
		question[i].u=u;
		question[i].x=x;
		question[i].num=i;
	}
	sort(question+1,question+Q+1,Cmp);
	int j=1;
	for(int i=1;i<=Q;i++){
		while((j<=m)&&(edge[j].w>question[i].x)){
			int u=edge[j].u , v=edge[j].v , w=edge[j].w;
			u=find_fa(u) , v=find_fa(v);
			j++;
			if(u==v){
				continue;
			}
			fa[u]=v;
			sz[v]+=sz[u];
		}
		int u=question[i].u;
		u=find_fa(u);
		question[i].ans=sz[u];
	}
	sort(question+1,question+Q+1,CMP);
	for(int i=1;i<=Q;i++){
		cout <<question[i].ans<<"\n";	
	}
	return 0;
}
```
::::
感谢观看。

---

### 题解 13：题解：AT_abc040_d [ABC040D] 道路の老朽化対策について

- 作者：VitrelosTia（UID 672333）
- 发布时间：2024-09-07 20:26
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/mnwh9ym3

非常 trick 的题，想到离线基本就做完了。

首先会想对于时间去分别维护个什么东西，但是时间太长了，肯定是比较困难的。然后你发现对于一次询问 $(v, w)$，它相当于在 $w$ 之后的道路形成的图上求连通块大小，这是 naive 的。然后你就想到了离线，把道路和询问按照年份排序之后维护并查集就做完了。细节是年份相同时询问在前。

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

const int N = 2e5 + 5;
int n, m, Q;
struct Query { bool opt; int x, y, z, v, o; } q[N];
int ans[N];

namespace UnionSet {
	int f[N], siz[N];
	void init(int n) { for (int i = 1; i <= n; i++) f[i] = i, siz[i] = 1; }
	int find(int x) { return f[x] == x ? x : f[x] = find(f[x]); }
	void merge(int x, int y) {
		x = find(x), y = find(y);
		if (x != y) f[x] = y, siz[y] += siz[x];
	}
} using namespace UnionSet;

int main() {
	ios::sync_with_stdio(false); cin.tie(nullptr);
	cin >> n >> m; init(n);
	for (int i = 1; i <= m; i++) cin >> q[i].x >> q[i].y >> q[i].z, q[i].opt = 1;
	cin >> Q;
	for (int i = 1; i <= Q; i++) cin >> q[i + m].v >> q[i + m].z, q[i + m].o = i, q[i + m].opt = 0;
	sort(q + 1, q + m + Q + 1, [](Query x, Query y) { return x.z != y.z ? x.z > y.z : x.opt < y.opt; });
	for (int i = 1; i <= m + Q; i++) {
		if (q[i].opt) merge(q[i].x, q[i].y);
		else ans[q[i].o] = siz[find(q[i].v)];
	}
	for (int i = 1; i <= Q; i++) cout << ans[i] << '\n';
	return 0;
}
```

---

### 题解 14：题解：AT_abc040_d [ABC040D] 道路の老朽化対策について

- 作者：Elairin176（UID 592238）
- 发布时间：2024-05-22 23:17
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zw0x0m11

随机绿题的时候发现了这道水题。  
[传送门](https://www.luogu.com.cn/problem/AT_abc040_d)
## 解法
我们先考虑常规做法。   
对于每个询问，我们需要重新加边，这很麻烦。但是如果可以继承上一次的加边就很简单了。   
所以我们可以将加边和询问按照年份从大到小排序离线处理。   
那么如何计算答案呢？我们可以使用带权并查集维护它所在子树的大小。   
于是本题就做完了，复杂度 $O(q\log q)$，其实也就是排序的复杂度。    
CODE：   
```cpp
//完整缺省源请见洛谷云剪贴板 jo5j6ogx
cst int N=2e5;
int n,m,fa[N+10],ans[N+10],q,siz[N+10];
struct node{
	int x;
	int y;
	int w;
}a[N+10];
struct que{
	int x;
	int w;
	int p;
}b[N+10];
il int find(int x){
	ret x==fa[x]?x:fa[x]=find(fa[x]);
}
il void join(int x,int y){
	int f1=find(x),f2=find(y);
	if(f1!=f2){
		fa[f1]=f2;
		siz[f2]+=siz[f1];
	}
}
int main(void){
	ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
	n=read<int>();
	for(int i=1;i<=n;i++){
		fa[i]=i;
		siz[i]=1;
	}
	m=read<int>();
	for(int i=1;i<=m;i++){
		a[i].x=read<int>();
		a[i].y=read<int>();
		a[i].w=read<int>();
	}
	sort(a+1,a+1+m,[](cst node& x,cst node& y){ret x.w>y.w;});
	q=read<int>();
	for(int i=1;i<=q;i++){
		b[i].x=read<int>();
		b[i].w=read<int>();
		b[i].p=i;
	}
	sort(b+1,b+1+q,[](cst que& x,cst que& y){ret x.w>y.w;});
	int p=1;
	for(int i=1;i<=q;i++){
		while(a[p].w>b[i].w&&p<=m){
			join(a[p].x,a[p].y);
			p++;
		}
		ans[b[i].p]=siz[find(b[i].x)];
	}
	for(int i=1;i<=q;i++){
		write(ans[i]);
		edl;
	}
	ret 0;
}
```

---

### 题解 15：AT_abc040_d [ABC040D] 道路の老朽化対策について 题解

- 作者：_AyachiNene（UID 754502）
- 发布时间：2023-12-21 16:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8l1zdj5i

# 思路：
第一眼看这道题以为是可持久化并查集，但是观察一下发现根本没必要，没有要求强制在线，所以可以考虑离线。题目要求的是只通过时间戳大于询问的时间戳的边能到达的点数，这个东西明显是有单调性的，即时间戳大的询问能走的边，在时间戳更小的询问里肯定也能走，所以直接把询问离线下来，把询问和边的时间戳都按从大到小的顺序排序，再用并查集维护一下联通块大小，直接用双指针跑就行了。
# Code：
```cpp
#include<bits/stdc++.h>
using namespace std;
inline int read()
{
	int res=0,f=1;char c=getchar();
	while(c<'0'||c>'9'){if(c=='-')f=-1;c=getchar();}
	while(c>='0'&&c<='9'){res=(res<<1)+(res<<3)+(c^48);c=getchar();}
	return res*f;
}
void write(int x)
{
    if(x<0){putchar('-');x=-x;}
    if(x>9)write(x/10);
    putchar(x%10+'0');
}
struct node
{
	int x,y,t;
}e[114514<<1];      //边 
bool cmp1(node x,node y)
{
	return x.t>y.t;
}
struct query
{
	int x,t,id;
}que[114514<<1];      //询问 
bool cmp2(query x,query y)
{
	return x.t>y.t;
}
int n,m,q;
int f[114514<<1],siz[114514<<1];
int ans[114514<<1];
int find(int x)
{
	if(f[x]==x)
		return x;
	return f[x]=find(f[x]);
}                //并查集板子 
int main()
{
	n=read(),m=read();
	for(int i=1;i<=n;i++)
		f[i]=i,siz[i]=1;
	for(int i=1;i<=m;i++)
		e[i].x=read(),e[i].y=read(),e[i].t=read();
	q=read();
	for(int i=1;i<=q;i++)
		que[i].x=read(),que[i].t=read(),que[i].id=i;  //把询问离线下来 
	sort(e+1,e+m+1,cmp1);
	sort(que+1,que+q+1,cmp2);        //按时间戳从大到小排序 
	int cur=1;
	for(int i=1;i<=q;i++)
	{
		while(cur<=m&&e[cur].t>que[i].t)     //双指针 
		{
			int fx=find(e[cur].x);
			int fy=find(e[cur].y);
			if(fx!=fy)                 //合并 
			{
				f[fx]=fy;
				siz[fy]+=siz[fx];
			}
			++cur;
		}
		ans[que[i].id]=siz[find(que[i].x)];
	}
	for(int i=1;i<=q;i++)
		write(ans[i]),puts("");
}
```

---

