# AT_abc280_f [ABC280F] Pay or Receive

- 难度：提高+/省选−（difficulty=5）
- 标签：图论, 图论建模, 最短路
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc280_f

## 题目描述

有 $N$ 个编号为 $1,\ldots,N$ 的城市，以及 $M$ 条编号为 $1,\ldots,M$ 的道路。

第 $i$ 条道路连接城市 $A_i$ 和城市 $B_i$。通过道路时，所持有的“点数”会按如下方式增减：

- 如果使用第 $i$ 条道路从城市 $A_i$ 移动到城市 $B_i$，点数增加 $C_i$；如果从城市 $B_i$ 移动到城市 $A_i$，点数减少 $C_i$。

所持有的点数可以为负数。

请回答接下来的 $Q$ 个询问。

- 当你以点数为 $0$ 从城市 $X_i$ 出发时，抵达城市 $Y_i$ 时所能拥有的最大点数是多少？  
  如果无法从城市 $X_i$ 到达城市 $Y_i$，请输出 `nan`；如果在城市 $Y_i$ 时点数可以无限增加，请输出 `inf`。

## 输入格式

输入按以下格式从标准输入给出。

> $N$ $M$ $Q$  
> $A_1$ $B_1$ $C_1$  
> $\vdots$  
> $A_M$ $B_M$ $C_M$  
> $X_1$ $Y_1$  
> $\vdots$  
> $X_Q$ $Y_Q$

## 输出格式

请按照题目要求输出 $Q$ 行。  
第 $i$ 行输出第 $i$ 个询问的答案。

## 样例

### 样例输入 #1

```text
5 5 3
1 2 1
1 2 2
3 4 1
4 5 1
3 5 2
5 3
1 2
3 1
```

### 样例输出 #1

```text
-2
inf
nan
```

### 样例输入 #2

```text
2 1 1
1 1 1
1 1
```

### 样例输出 #2

```text
inf
```

### 样例输入 #3

```text
9 7 5
3 1 4
1 5 9
2 6 5
3 5 8
9 7 9
3 2 3
8 4 6
2 6
4 3
3 8
3 2
7 9
```

### 样例输出 #3

```text
inf
nan
nan
inf
-9
```

## 提示

## 限制条件

- $2\leq N \leq 10^5$
- $0\leq M \leq 10^5$
- $1\leq Q \leq 10^5$
- $1\leq A_i,B_i,X_i,Y_i \leq N$
- $0\leq C_i \leq 10^9$
- 所有输入均为整数

## 样例解释 1

对于第 $1$ 个询问，使用道路 $5$ 从城市 $5$ 移动到城市 $3$，可以在城市 $3$ 时拥有 $-2$ 的点数。无法再获得更大的点数，因此答案为 $-2$。  
对于第 $2$ 个询问，可以“反复使用道路 $2$ 从城市 $1$ 到城市 $2$，再使用道路 $1$ 从城市 $2$ 回到城市 $1$”，然后再使用道路 $2$ 从城市 $1$ 到城市 $2$，这样可以让在城市 $2$ 时的点数无限增加。  
对于第 $3$ 个询问，无法从城市 $3$ 出发到达城市 $1$。

## 样例解释 2

输入中可能包含起点和终点为同一城市的道路，或起点和终点为同一城市的询问。

由 ChatGPT 4.1 翻译

## 题解（共 22 篇，已抓取 22 篇）

### 题解 1：ABC280F Sol

- 作者：CarroT1212（UID 319803）
- 发布时间：2022-12-10 13:17
- 点赞：22
- 原文链接：https://www.luogu.com.cn/article/i1h91gs8

### 题目大意

有一张 $N$ 个点 $2M$ 条边的有向图，第 $i$ 条边是一条从第 $A_i$ 个点到第 $B_i$ 个点，权值为 $C_i$ 的边，第 $i+m$ 条边是一条从第 $B_i$ 个点到第 $A_i$ 个点，权值为 $-C_i$ 的边。现给定 $Q$ 次询问，每次询问给定 $X_i,Y_i$，你需要输出从第 $X_i$ 个点到第 $Y_i$ 个点的路径上的权值最大值（可以重复经过某个点或某条边）。如果两点不连通，输出 `nan`；如果最大值为无限大，输出 `inf`。

输入格式：第一行三个整数 $N,M,Q$，接下来 $M$ 行每行三个整数 $A_i,B_i,C_i$，再接下来 $Q$ 行每行两个整数 $X_i,Y_i$，表示 $Q$ 组询问。

输出格式：共 $Q$ 行，每行一个整数或是一个字符串，表示对应询问的回答。

数据范围：$2 \le N \le 10^5$，$0 \le M \le 10^5$，$1 \le Q \le 10^5$，$1 \le A_i,B_i,X_i,Y_i \le N$，$0 \le C_i \le 10^9$。

------------

### 解法分析

赛时被 D 把心态搞崩了没去仔细想，赛后听学长讲评后发现是很有意思的一道题。

下面的分析全部建立在本题图的特殊性质条件的基础上。

显然的是只要 $X_i,Y_i$ 不在同一个连通块中，这组询问的答案就是 `nan`。

（~~然而赛时的我止步于此。~~）

同样显然的是只要 $X_i,Y_i$ 在同一个连通块中，而且这个连通块内存在正环的话，这组询问的答案就是 `inf`。

并且，只要有负环，就一定有正环，反之亦然。

那只出现什么样的环才能不存在正环或者负环呢？

边上权值之和为 $0$ 的环。

而且，显然环上任意两点之间都有两条简单路径，然后我们会发现，当环满足边权之和为 $0$ 的条件时，这两条路径的权值相同。

所以，**当一个连通块中不存在正环与负环时，块上任意两点之间不管有多少条不同路径，它们的权值都是相等的。**

信息量有点大，花点时间理解一下。

于是利用上面的结论我们可以发现一种解法：对于每个连通块，从块上任意一点搜索整个块，设这个点与第 $i$ 个点的距离为 $dis_i$。由刚刚的结论我们可以知道如果块内不存在正环的话 $dis_i$ 是唯一的，如果不唯一就说明有正环。如果询问中的 $X_i,Y_i$ 在同一连通块且块内不存在正环的话，这一组询问的答案就为 $dis_{Y_i}-dis_{X_i}$（可以理解为 $dis_{Y_i}+(-dis_{X_i})$。同样利用结论，两点之间所有路径权值相等，所以只要求出任意一条路径的权值就足够了）。

------------

### 代码

```cpp
#include <bits/stdc++.h>
#define ll long long
#define pb push_back
#define pll pair<ll,ll>
using namespace std;
const ll N=1e5+7;
ll n,m,q,coid,vis[N],dis[N],isnf[N],co[N];
vector <pll > v[N];
void dfs(ll pos) {
	co[pos]=coid; // 记连通块编号
	for (pll i:v[pos]) {
		ll x=i.first,y=i.second;
		if (!vis[x]) dis[x]=dis[pos]+y,vis[x]=1,dfs(x);
		else if (dis[x]!=dis[pos]+y) isnf[coid]=1; // 存在不相等路径，则有正环，注意这个时候还不能直接退出，你连通块编号还没记完呐
	}
}
int main() {
	scanf("%lld%lld%lld",&n,&m,&q);
	for (ll i=1,r1,r2,r3;i<=m;i++)
		scanf("%lld%lld%lld",&r1,&r2,&r3),v[r1].pb({r2,r3}),v[r2].pb({r1,-r3});
	for (ll i=1;i<=n;i++) if (!vis[i]) coid++,vis[i]=1,dfs(i); // 对每个连通块搜索
	for (ll r1,r2;q--;) {
		scanf("%lld%lld",&r1,&r2);
		if (co[r1]!=co[r2]) printf("nan\n"); // 不在同一连通块
		else if (isnf[co[r1]]) printf("inf\n"); // 有正环
		else printf("%lld\n",dis[r2]-dis[r1]);
	}
	return 0;
}
```

---

### 题解 2：AT_abc280_f [ABC280F] Pay or Receive 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2026-10-15 16:17
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/k44gofgt

我是区，连这题都不会。

观察好题（点赞。

---

令询问的两个点为 $x \to y$。

`nan` 的情况是简单的，只要 $x$ 和 $y$ 不在一个连通块里面就输出 `nan`。这个可以用并查集一类维护。

但是剩下的呢？

注意到输出 `inf` 当且仅当 $x$ 和 $y$ 所在的连通块内存在正环，而正环倒着走就是负环，也就是说一旦有非 $0$ 环就直接输出 `inf` 了。

而唯一能合法存在的 $0$ 环等价于滚木，所以可以直接 dfs 求出距离，最后输出 $dis_y - dis_x$ 就行了。

下面的提交记录是 vj 机器人交的，所以你不用在意那个用户是谁。

::::success[code && [submission](https://atcoder.jp/contests/abc280/submissions/80055681)]
```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define pLL pair<LL,LL>
#define pDD pair<LD,LD>
#define fr first
#define se second
#define pb push_back
#define isr insert
#define _i128 __int128
using namespace std;
const int N = 1e5+5;
int n,m,Q,fa[N];
LL dis[N];
bool vis[N],can[N];
vector<pLL> g[N];
LL read(){
    LL su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
int FF(int u){return (fa[u]==u?u:fa[u]=FF(fa[u]));}
void DFS(int u){
    for(pii to:g[u]){
        int v=to.fr;LL w=to.se;
        if(!vis[v])vis[v]=1,dis[v]=dis[u]+w,DFS(v);
        else if(dis[v]!=dis[u]+w)can[FF(u)]=1; 
    }return;
}
int main(){
    n=read(),m=read(),Q=read();
    for(int i=1;i<=n;i++)fa[i]=i,vis[i]=0;
    for(int i=1;i<=m;i++){
        int x=read(),y=read();LL w=read();
        g[x].pb({y,w}),g[y].pb({x,-w});
        x=FF(x),y=FF(y);if(x!=y)fa[x]=y;
    }
    for(int i=1;i<=n;i++)
        if(!vis[i])vis[i]=1,DFS(i);
    while(Q--){
        int x=read(),y=read();
        int fx=FF(x),fy=FF(y);
        if(fx!=fy)cout<<"nan\n";
        else if(can[fx])cout<<"inf\n";
        else cout<<dis[y]-dis[x]<<"\n";
    }
    return 0;
}
```
::::

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 3：题解：AT_abc280_f [ABC280F] Pay or Receive

- 作者：summer0703（UID 1638023）
- 发布时间：2026-10-15 15:54
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/e8ny7wa2

[原题传送门](https://atcoder.jp/contests/abc280/tasks/abc280_f?lang=en)

显然的，如果查询的两个点不在同一个连通块内就无解。

然后我们考虑：如果两点所在的连通块内有正环，那么就是 `inf`。而如果是负环，倒着走也就是正环，也是 `inf`。

否则，现在只剩下两种情况：$0$ 环和没有环。

前者“缩点”后就变成了后者，而后者就是树，统计距离可以直接 DFS。

::::info[对缩点的解释]
在一个 $0$ 环上，任意两点之间的两条路径长度相等（同向走的话互为相反数，但因为方向不同，所以负负得正），所以在这个联通块内，任意两个点之间的任意一条路径就是最短路
::::

我们直接指定当前连通块内一个点进行 DFS 即可。

::::info[如何判断是否有正/负环]
我们直接正常 DFS 求最短路，如果有最短路更新 `dis[y.first] != -1 && dis[y.first] != dis[x] + y.second`，则意味着出现了正环。
::::

查询可以做到 $O(1)$，时间复杂度 $O(n+m+q)$。

---

### 题解 4：题解 ABC280F 【Pay or Receive】

- 作者：StudyingFather（UID 22030）
- 发布时间：2022-12-08 01:16
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/2wg4kwbv

首先分析一下题目所给图的特殊性质：该图上的边总是成对出现，且一对方向相反的边权值互为相反数。之后会发现，这一特殊性质会大大简化后续问题的求解。

先解决第一个子问题：两点间路径存在性的判定。因为本题图上边总是成对出现，所以直接使用并查集维护连通性即可，不再赘述。

现在考虑如何判定“两点间最长路不存在”这一点。该问题显然等价于判定两点所在的连通分量内是否存在正权环。同样，利用该图的特殊性质，正权环判定可以转化为负权环判定。

直接使用常规的 Bellman-Ford 算法判定负环，并求解最长路时间复杂度是 $O(nm)$ 的，并不能满足解决问题的需要。

考虑利用该图的特殊性质简化问题。注意到，在正权环和负权环都不存在的情况下，图上即使存在环路，也只能是零权环路。从零权环路上的 $u$ 点到 $v$ 点时，两个方向的距离是相等的。推而广之，如果图上不存在正（负）权环，从 $u$ 点到 $v$ 点的任何一条路径的长度均相等！

在这一前提下，我们可以直接任意指定图上一点 $s$ 为起点跑 DFS，求出 $s$ 到图上任意一点的距离 $dis(u)$，并完成该连通分量内正（负）环的存在性判定：如果 DFS 过程中重复访问了某个点，且求出的路径长度与之前求得的长度不等，则整个图一定存在正（负）权环。

对于每一组询问 $(u,v)$，利用所有路径的等距性，可以将该路径转换为 $u \to s \to v$ 的路径，从而所求答案为 $dis(v) - dis(u)$。

```cpp
// Problem: F - Pay or Receive
// Contest: AtCoder - Denso Create Programming Contest 2022 Winter(AtCoder
// Beginner Contest 280)
// URL: https://atcoder.jp/contests/abc280/tasks/abc280_f
// Author : StudyingFather
// Site : https://studyingfather.com
// Memory Limit: 1024 MB
// Time Limit: 2000 ms
//
// Powered by CP Editor (https://cpeditor.org)

#include <algorithm>
#include <cstring>
#include <iostream>
#include <queue>
#include <vector>
using namespace std;
typedef pair<int, int> pii;
struct dsu {
  int fa[100005], siz[100005];
  void init(int n) {
    for (int i = 1; i <= n; i++) fa[i] = i, siz[i] = 1;
  }
  int find(int x) { return fa[x] == x ? x : fa[x] = find(fa[x]); }
  bool merge(int u, int v) {
    u = find(u), v = find(v);
    if (u == v) return false;
    fa[v] = u, siz[u] += siz[v];
    return true;
  }
  bool together(int u, int v) { return find(u) == find(v); }
  int size(int u) { return siz[find(u)]; }
} ds;
bool vis[100005], inf[100005], inque[100005];
vector<pii> e[100005];
long long dis[100005];
int n, m, q;
void dfs(int u) {
  vis[u] = true;
  for (auto ed : e[u]) {
    int v = ed.first, w = ed.second;
    if (vis[v]) {
      if (dis[v] != dis[u] + w) inf[ds.find(u)] = true;
    } else {
      dis[v] = dis[u] + w;
      dfs(v);
    }
  }
}
int main() {
  ios::sync_with_stdio(false);
  cin.tie(0), cout.tie(0);
  cin >> n >> m >> q;
  ds.init(n);
  for (int i = 1; i <= m; i++) {
    int u, v, c;
    cin >> u >> v >> c;
    e[u].emplace_back(v, c);
    e[v].emplace_back(u, -c);
    ds.merge(u, v);
  }
  for (int i = 1; i <= n; i++) {
    if (vis[i]) continue;
    dfs(i);
  }
  while (q--) {
    int u, v;
    cin >> u >> v;
    if (!ds.together(u, v))
      cout << "nan" << '\n';
    else if (inf[ds.find(u)])
      cout << "inf" << '\n';
    else
      cout << dis[v] - dis[u] << '\n';
  }
  return 0;
}
```

---

### 题解 5：题解：AT_abc280_f [ABC280F] Pay or Receive

- 作者：haokai_luo（UID 1188089）
- 发布时间：2026-10-20 22:49
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/pr3lcjp5

### **思路**

1. 对于点 $u,v$ 是否连通可以用并查集维护连通块。

2. 对于点 $u$ 到 $v$ 的路径的点数是否可以无限大，显然就是判断点 $u$ 能否到达一个点数和为正数的环。

3. 因为正数环倒着走就变成了负数环，所以问题转化为点 $u$ 所在的连通块是否存在非负环。

4. 如果点 $u$ 至少有两种不同的方式到达点 $v$，且两种方式的点数和不同，那么在点 $u$ 和 $v$ 之间就形成了一个非负环。

5. 对于每个连通块以任意一个点为起点跑 $bfs$，维护从起点到点 $i$ 的距离 $dist_i$，如果重复到达点 $i$，且新距离与旧距离不同，就说明这个连通块存在非负环，标记即可。

6. 如果上述情况均不存在，那么就直接输出点 $u$ 到 $v$ 的距离 $dist_v-dist_u$。

7. 关于 $6.$ 的解释：$u$ 先到 $lca(u,v)$，距离为 $-(dist_u-dist_{lca(u,v)})$；再从 $lca(u,v)$ 到 $v$，距离为 $dist_v-dist_{lca(u,v)}$。两式和为 $dist_v-dist_u$。

8. 时间复杂度：$O(n)$。

### **代码**

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int INF=0x3f3f3f3f3f3f3f3f;
int n,m,q,u,v,w,fa[100005],dist[100005];
bool huan[100005];
vector<int> ve[100005],wi[100005];
queue<int> qu;
int Find(int x){
    if(fa[x]==x){
        return x;
    }
    return fa[x]=Find(fa[x]);
}
void add(int u,int v){
    u=Find(u),v=Find(v);
    if(u!=v){
        fa[u]=v;
    }
}
void bfs(int x){
    qu.push(x); 
    dist[x]=0;//初始化，dist[i]:点 x 到点 i 的距离 
    while(qu.size()){
        u=qu.front();
        qu.pop();
        for(int i=0;i<ve[u].size();i++){
            v=ve[u][i];
            if(dist[v]==INF){//未到达 
                dist[v]=dist[u]+wi[u][i];//更新距离 
                qu.push(v);//更新后入队 
            }else{//到达过 
                if(dist[v]!=dist[u]+wi[u][i]){//距离不同 -> 有非负环 
                    huan[x]=1;
                }
            }
        }
    }
}
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);
    cin>>n>>m>>q;
    for(int i=1;i<=n;i++){
        fa[i]=i;
        dist[i]=INF;//初始化为极大值 
    }
    for(int i=1;i<=m;i++){
        cin>>u>>v>>w;
        ve[u].push_back(v);
        ve[v].push_back(u);
        wi[u].push_back(w);
        wi[v].push_back(-w);
        add(u,v);//并查集维护连通块 
    }
    for(int i=1;i<=n;i++){
        if(Find(i)==i){
            bfs(i);//在祖先节点为 i 的连通块跑 bfs 
        }
    }
    while(q--){
        cin>>u>>v;
        if(Find(u)!=Find(v)){//不在同一个连通块 -> 无法到达 
            cout<<"nan\n";
        }else if(huan[Find(u)]){//出现了非负环 -> 点数和为无限大 
            cout<<"inf\n";
        }else{//输出距离 
            cout<<dist[v]-dist[u]<<'\n';
        }
    }
    return 0;
}
```

### **后记**

作为一个合格的题解作者，在此~~不要脸地~~要个赞。

你们看作者连这么~~完美~~易懂的题解都编辑了，你们忍心不给赞咩 $QwQ$。

如果本题解有错误之处或写的不好的地方可以在评论区指出或私信作者（~~轻点喷~~）。我会尽快修改。

---

### 题解 6：题解：AT_abc280_f [ABC280F] Pay or Receive

- 作者：Slclcc（UID 736496）
- 发布时间：2026-10-20 20:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/50pbgn2d

### Sol

容易发现两个性质，若图中有正环，则一定有负环，反之亦然。还有，若 $x$ 到 $y$ 的路径上有至少两条权值不一样的边，则可以相互拼接形成一个权值非 $0$ 的环，此时输出 `inf`。

所以，若 $x,y$ 在同一连通块中，并权值不是无限大，则 $x$ 到 $y$ 的所有简单路径必须权值相同。若点 $x,y$ 不在同一联通块中，则无法到达，输出 `nan`。

考虑用 DFS 预处理每个连通块内从点 $u$ 到每个点 $v$ 的距离 $dis_v$，对于询问的 $x,y$，在同一连通块中且路径上没有非 $0$ 环的答案就是 $dis_y - dis_x$。

:::success[Code]
```cpp
#include <bits/stdc++.h>
#define int long long

using namespace std;

const int N = 1e5 + 10;

int n, m, q, fa[N], cnt[N], dis[N];
bool vis[N], Cycle[N];

struct Edge {
	int v, w;
};
vector<Edge> nbr[N];

int Find(int x) {
	return (fa[x] == x ? x : fa[x] = Find(fa[x]));
} 

void Union(int x, int y) {
	x = Find(x), y = Find(y);
	if (x != y)
		fa[x] = y;
}

void dfs(int u) {
	vis[u] = 1;
	for (auto it : nbr[u]) {
		int v = it.v, w = it.w;
		if (!vis[v]) {
			dis[v] = dis[u] + w;
			dfs(v);
		} else if (dis[v] != dis[u] + w) {
			Cycle[Find(u)] = 1;
		}
	}
}

signed main() {
	ios::sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
//	freopen("pay.in", "r", stdin);
//	freopen("pay.out", "w", stdout);
	cin >> n >> m >> q;
	for (int i = 1; i <= n; i++)
		fa[i] = i, dis[i] = 1e18;
	for (int i = 1; i <= m; i++) {
		int u, v, w;
		cin >> u >> v >> w;
		nbr[u].push_back({v, w});
		nbr[v].push_back({u, -w});
		Union(u, v);
	}
	for (int i = 1; i <= n; i++) {
		if (!vis[i])
			dis[i] = 0, dfs(i);
	}
	for (; q--;) {
		int x, y;
		cin >> x >> y;
		int fx = Find(x), fy = Find(y);
		if (fx != fy)
			cout << "nan\n";
		else if (Cycle[fx])
			cout << "inf\n";
		else
			cout << dis[y] - dis[x] << '\n';
	}
	return 0;
}
```
:::

---

### 题解 7：题解：AT_abc280_f [ABC280F] Pay or Receive

- 作者：kumi125（UID 1900754）
- 发布时间：2026-10-15 16:06
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/k9ny45dj

# [AT_abc280_f [ABC280F] Pay or Receive](https://www.luogu.com.cn/problem/AT_abc280_f)
首先考虑思考那些情况会输出特殊情况，如果两个点不在一个连通块中，直接输出 `nan`，如果有正环或者负环，则可以随意选择，输出 `inf`。

接着思考对于没有以上条件的怎么计算最长路。

如果当前连通块没有环，且既没有正环，也没有负环，所以换上的和为 $0$，缩点后其实就会变为一棵树。树上最短路就很好计算了，可以通过跟到第一个点减去第二个点的方法计算。

注意判断时的一些细节就可以了。

```cpp
#include<bits/stdc++.h>
#define ll long long
#define ull unsigned long long
using namespace std;
const ll N = 2e5 + 5;
const ll M = 1e5 + 5;
const ll INF = 1e18;
const ll MOD = 1e9 + 7;
struct edge{
    ll v,w;
};
ll n,m,q,a[N],tmp[N],dis[N],tot,flag[N];
vector<edge> E[N];
bool vis[N];
void dfs(int u){
    vis[u] = 1,tmp[u] = tot; //记录连通块编号
    for(auto e : E[u]){
        ll v = e.v,w = e.w;
        if(vis[v]){
            if((dis[u] + w != dis[v])){ //与之前矛盾，即有正负环
                flag[tot] = 1; //标记连通块
            }
        }else{
            dis[v] = dis[u] + w; //计算
            dfs(v); //继续搜索
        }
    }
}
void work(){
    cin >> n >> m >> q;
    for(int i = 1;i <= m;i++){
        ll u,v,w;
        cin >> u >> v >> w;
        E[u].push_back({v,w});
        E[v].push_back({u,-w});
    }
    for(int i = 1;i <= n;i++){
        if(vis[i] == 0){
            tot++;
            dfs(i);
        }
    }
    while(q--){
        int u,v;
        cin >> u >> v;
        if(tmp[u] != tmp[v]){ //不在一个连通块
            cout << "nan\n";
        }else if(flag[tmp[u]]){ //有正负环
            cout << "inf\n";
        }else{ //距离之差
            cout << dis[v] - dis[u] << "\n";
        }
    }
}
int main(){
	ios::sync_with_stdio(false);
	cin.tie(nullptr);cout.tie(nullptr);
	//freopen(".in","r",stdin);
	//freopen(".out","w",stdout);
	int oT_To = 1;
	//cin >> oT_To;
	while(oT_To--){ work();}
	return 0;
}
```

---

### 题解 8：题解：AT_abc280_f [ABC280F] Pay or Receive

- 作者：Bc2_Ch1ckenPr1nce（UID 814343）
- 发布时间：2026-09-08 18:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ebwvxf7t

## Solution

虽然我挂分了，但是这题如此简单，个人感觉有些思路讲复杂了。

容易发现，题目所求即为最长路。

首先思考什么情况下不能到达，显然，$X$ 和 $Y$ 不连通。

在思考什么情况下可以无限大，学过 SPFA 的应该都知道，有一个东西叫**正环**，也就是边权和 $> 0$ 的环，如果在**一个联通块**里出现正环，那么**块内**所有点都可以先到达正环，然后一直转圈圈，无限增加。所以，如果一个联通块里出现正环，那么所有**块内**点对都需要输出 `inf`。

最后就很简单了，处理完最长路 $\text{dis}_1, \text{dis}_2, \cdots, \text{dis}_n$ 之后，由于路径是 $X \to Y$，且可以发现所有 $X \to Y$ 的路径长度都是相等的，所以可以先转化为 $X \to s \to Y$（其中 $s$ 为跑最长路时候的起点），答案显然为 $\text{dis}_y - \text{dis}_x$。

联通块直接染色或者并查集，输出 `inf` 的情况可以直接标记哪个联通块有正环，然后判断正环建议别用 SPFA，容易挂，反正我调了两个小时，最后改用 DFS 了。

## Code

最终代码极其简短，但我赛时写了 109 行，警钟长鸣。

```cpp
#include <bits/stdc++.h>

using namespace std;

using ll = long long;
using ull = unsigned long long;

const int kMaxN = 2e5 + 20;

ll n, m, q, dis[kMaxN], vis[kMaxN], col[kMaxN], cnt;
bool ok[kMaxN];
vector<pair<ll, ll>> e[kMaxN];

void Dfs(ll x) {
  col[x] = cnt;
  for (auto i : e[x]) {
    if (!vis[i.first]) {
      dis[i.first] = dis[x] + i.second;
      vis[i.first] = 1;
      Dfs(i.first);
    } else if (dis[i.first] != dis[x] + i.second) {
      ok[cnt] = 1;
    }
  }  
}

int main() {
  ios::sync_with_stdio(0), cin.tie(0), cout.tie(0); 
  cin >> n >> m >> q;
  for (ll i = 1, u, v, w; i <= m; ++ i) {
    cin >> u >> v >> w;
    e[u].push_back({v, w});
    e[v].push_back({u, -w});
  }
  fill(dis + 1, dis + n + 1, -1e18); 
  for (int i = 1; i <= n; ++ i) {
    if (!vis[i]) {
      ++ cnt;
      Dfs(i);
    }
  }
  for (ll x, y; q; -- q) {
    cin >> x >> y;
    if (col[x] != col[y]) {
      cout << "nan\n";
    } else if (ok[col[x]]) {
      cout << "inf\n";
    } else {
      cout << dis[y] - dis[x] << '\n';
    }
  }
  return 0;
}
```

---

### 题解 9：ABC280F

- 作者：Magus（UID 701460）
- 发布时间：2026-03-25 20:38
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/2bi57ku3

校内模拟赛考到了，成功被硬控。

下面把询问的起点称为 $u$，终点称为 $v$。

我们知道，由于是双向边，所以一个连通块一定是一个强连通分量。所以 `nan` 的条件就是 $u$ 和 $v$ 不在同一个连通块内，用并查集维护即可。

能无限增加肯定就是该连通块内存在正环，这个结论可以推广到该连通块内存在负环也能无限增加。因为有一条反向边一定就会有一条正向边，所以有负环就一定有正环。

把这些排除在外，那什么样的情况下有解呢？

把以上的都排除，我们就知道了，有解的情况下环对答案是没有影响的。即该连通块内只有零环或没有环。没有环时，$u$ 到 $v$ 是只有一条路径的。有零环时，$u$ 到 $v$ 虽然有不止一条路径，但零环对答案没有任何影响，所以有解时，$u$ 到 $v$ 的距离是一定的。

根据以上结论，我们可以选择这个连通块内任意一个点来遍历整个连通块，类似于做一个最短路的过程，我们如果遍历到两条路径的距离不一样，那么就是 `inf` 的情况，否则答案即为 $dis_v-dis_u$。

```cpp
#include<bits/stdc++.h>
#define FastIO ios::sync_with_stdio(0);cin.tie(0);cout.tie(0)
#define int long long
#define I using
#define AK namespace
#define CSPS2026 std
I AK CSPS2026;
const int maxn=1e6+10,maxm=1e3+10,mod=998244353;
int t,n,m,x,y,z,u,v,w,arr[maxn],fa[maxn],vis[maxn],dis[maxn],sta[maxn];
vector<pair<int,int> >e[maxn];
int getfa(int x)
{
	if(fa[x]==x)return x;
	return fa[x]=getfa(fa[x]);
}
void merge(int x,int y)
{
	if(x==y)return;
	fa[getfa(x)]=getfa(y);
	return;
}
void dfs(int u)
{
	for(auto v:e[u])
	{
		int x=v.first,y=v.second;
		if(!vis[x])
		{
			vis[x]=1;
			dis[x]=dis[u]+y;
			dfs(x);
		}
	    else if(dis[x]!=dis[u]+y)sta[getfa(u)]=1;
	}
	return;
}
signed main()
{
//	freopen("path.in","r",stdin);
//	freopen("path.out","w",stdout);
	cin>>n>>m>>t;
	for(int i=1;i<=n;i++)fa[i]=i;
	for(int i=1;i<=m;i++)
	{
		cin>>u>>v>>w;
		sta[u]=(u==v and w>0);
		e[u].push_back({v,w});
		e[v].push_back({u,-w});
		merge(u,v);
	}
	for(int i=1;i<=n;i++)
	{
		if(!vis[getfa(i)])dfs(i);
	    vis[getfa(i)]=1;
	}
	while(t--)
	{
		cin>>u>>v;
		if(getfa(u)!=getfa(v))cout<<"nan\n";
		else if(sta[getfa(u)])cout<<"inf\n";
		else cout<<dis[v]-dis[u]<<"\n";
	}
	return 0;
}

```

---

### 题解 10：题解：AT_abc280_f [ABC280F] Pay or Receive

- 作者：liyao2025（UID 975044）
- 发布时间：2025-05-22 13:30
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/a7n8o3be

## 题目大意
有一张有向图，其中 $\text{n}$ 个顶点，$\text{2m}$ 条边。第 $\text{i}$ 条边连接 $a_{i}$ 和 $b_{i}$，其中从 $a_{i}$ 到 $b_{i}$ 的权值为 $c_{i}$，从 $b_{i}$ 到 $a_{i}$ 的权值为 $-c_{i}$。给出 $Q$ 个问题：
- 从 $X_{i}$ 到 $Y_{i}$ 时的最大得分。
- 如果 $X_{i}$ 与 $Y_{i}$ 不在一个子图里，输出 `nan`。
- 如果 $X_{i}$ 到 $Y_{i}$ 的分数可以是无限，输出 `inf`。
  
注：本题解的子图可以理解为强连通分量。

## 思路
### 分析
这是&zwnj;**最长路**&zwnj;问题，根据题意，输出有 $3$ 种情况。

- &zwnj;**第一种情况**&zwnj;：需 $a_i$ 与 $b_i$ 在同一子图中。  
- &zwnj;**第二种情况**&zwnj;：$a_i$ 与 $b_i$ 不在同一子图，输出 `nan`。  
- &zwnj;**第三种情况**&zwnj;：子图存在正环，输出 `inf`。  

### 解法
首先我们需要了解图的两个知识。

1. 如下图，我们举个例子，我们问从 $1$ 号点到 $6$ 号点的最大距离是多少？很容易看出 $1$ 号点到 $6$ 号有两条路径，通过观察，我们易得，只要到终点的其中两条路径不相等，则这个子图是正环，也就是子图内的所有点的到图内任意点的距离都是可以无限刷分的。

![正环示例图](https://cdn.luogu.com.cn/upload/image_hosting/rmid4x3r.png)

2. 直接暴力搜图的肯定是不行的，所以我想到的一个类似前缀和的方法。还是那个图，如果我们问 $4$ 号点到 $5$ 号点的最长路，我们就可以用 $1$ 到 $5$ 号点的最长路减 $1$ 到 $4$ 号点的最长路，即 $l[y] - l[x]$ 其中 $l[]$ 为 $1$ 到 $x$ 点的最长路。

按上述枚举一遍边，最后输出答案。

## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
// 表示从一个节点到另一个节点的有向边
struct node 
{	
    long long to, z;	 // to: 目标节点, z: 边的权值 
};

vector<node> v[1000009];
long long n, m, q, x, y, t;
long long l[1000009];  // l[]: 节点 i 在当前子图中的基准得分
long long j[1000009];  // j[]: 节点 i 所属的子图编号
long long cnt;         // cnt: 当前子图的编号
long long p[1000009];  // p[]: 标记子图 i 是否存在正环（可获得无限分数）
bool f[1000009];  

void dfs(long long dis)
{
    j[dis] = cnt;  
    f[dis] = true;  
    long long len = v[dis].size();  
    for(long long i = 0; i < len; i++)  // 遍历所有边
    {
        long long u = v[dis][i].to;  
        if(f[u] == false)  // 如果目标节点未被访问
        {
            l[u] = l[dis] + v[dis][i].z;  
            dfs(u);  
        }
        else if(l[u] != l[dis] + v[dis][i].z)  // 说明存在正环
            p[cnt] = 1;  // 标记当前子图存在正环
    }
    return ;
}

int main()
{
    scanf("%lld%lld%lld", &n, &m, &q); 
    for(long long i = 1; i <= m; i++) 
    {
        scanf("%lld%lld%lld", &x, &y, &t);
        node p; 
        p.to = y, p.z = t;  // 设置正向边（x->y，得分为 t）
        v[x].push_back(p); 
        p.to = x, p.z = -t;  // 设置反向边（y->x，得分为 -t）
        v[y].push_back(p); 
    }
    
    for(long long i = 1; i <= n; i++)  // 遍历所有节点，处理各个子图
        if(f[i] == false)  // 如果节点 i 未被访问（属于新的子图）
        {    
            cnt++;  // 子图编号加 1
            dfs(i);  // 从节点 i 开始深度优先搜索
        }
    
    while(q--)
    {
        scanf("%lld%lld", &x, &y); 
        if(j[x] != j[y])  // 如果两个节点不在同一个子图中
            printf("nan\n");
        else if(p[j[x]])  // 存在正环
            printf("inf\n");
        else printf("%lld\n", l[y] - l[x]); 
    }
    return 0;
}

---

### 题解 11：题解：AT_abc280_f [ABC280F] Pay or Receive

- 作者：chrispang（UID 786127）
- 发布时间：2025-02-23 10:47
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/eqiixovh

## 题目大意

给定一张 $n$ 个点，$2m$ 条边的图。其中第 $i$ 条边是由 $A_i$ 连向 $B_i$，边权为 $C_i$ 组成的。第 $i+m$ 条边是由 $B_i$ 连向 $A_i$，边权为 $-C_i$ 组成的。

之后有 $Q$ 次询问，每次询问给定两个点 $X_i,Y_i$，问从 $X_i$ 到 $Y_i$ 的路径中，边权和最大的哪条路径边权和为多少？

对于每次询问，若 $X_i$ 到不了 $Y_i$，则输出 `nan`；若 $X_i$ 到 $Y_i$ 的路径中有路径可以做到边权和有无限大，则输出 `inf`；否则，输出最大边权和。

$n\le 10^5,m\le 10^5,Q\le 10^5$。

## 题目分析

如何判断第一种情况呢？

仔细观察一下，发现只有存在两个点不在同一个连通块中，那么它们就不能互相到达，则输出 `nan`。

判断两点是否联通可以使用 `DFS` 染色或者使用并查集，此处使用第一种方法。

---

如何判断第二种情况呢？

若 $X_i,Y_i$ 在同一个连通块中，而且这个连通块内存在正环的话，那这组询问的答案就是 `inf`。

而有了负环也一定会存在正环，所以负环与正环都不能出现。

那该怎么判断是否存在正负环呢？

我们知道，`SPFA` 可以判断正负环，可惜它的时间复杂度最高能飞到 $O(nm)$，因此不考虑这种算法。

那该怎么做呢？

我们可以反向思考，一个环，不是 $0$ 环就是正负环，因此我们只要判断是否存在 $0$ 环就可以了。

可 $0$ 环又该怎么判断呢？

~~显然~~，环上任意两点之间都有两条简单路径，然后我们会发现，当环满足边权之和为 $0$ 的条件时，这两条路径的权值相同。

所以，**当一个连通块中不存在正环与负环时，块上任意两点之间不管有多少条不同路径，它们的权值都是相等的。**

总结上面的结论，我们可以发现一种解法：对于每个连通块，从块上取任意一点搜索整个块，设这个点与第 $i$ 个点的距离为 $dis_i$。根据上述结论，若没有正环，则 $dis_i$ 是唯一的。否则 $dis_i$ 将不唯一，那就说明出现了正环。

---

如何得到最终的答案呢？

由于我们已经求出了 $dis_i$，这里可以画一张图来理解一下使用 $dis$ 数组的方法。

![](https://cdn.luogu.com.cn/upload/image_hosting/o3hltyck.png)

从中可见 $X\to Y$ 的最大边权和为 $dis_Y- dis_X$。每次询问输出 $dis_Y- dis_X$ 即可。

## 题目代码

```cpp
#include <bits/stdc++.h>
#define int long long
#define maxn 100010
#define endl "\n"
using namespace std;

struct edge {
    int to, w;
};

int n, m, Q, coil, isco[maxn], co[maxn], dis[maxn]; //isco表示连通块有无正环、co表示一个点属于哪个连通块，dis数组见上述讲解
bool vis[maxn]; //判断一个点是否走过
vector<edge> linker[maxn];
void add(int x, int y, int w) { linker[x].push_back({ y, w }); } //加入一条边
void dfs(int x) {
    co[x] = coil; //染色
    for (auto i:linker[x]) {
        int v = i.to, w = i.w;
        if(!vis[v]) dis[v] = dis[x] + w, vis[v] = 1, dfs(v); //如果没有走过，则更新dis数组，并且进行标记，接着往下搜
        else if(dis[v] != dis[x] + w) isco[coil] = 1; //若已经走过，且dis值不唯一，说明存在正环。
    }
}

signed main() {
    cin >> n >> m >> Q;
    for (int i = 1, A, B, C; i <= m; i++) {
        cin >> A >> B >> C;
        add(A, B, C), add(B, A, -C);
    }
    for (int i = 1; i <= n; i++) if(!vis[i]) coil++, dfs(i); //给每一个连通块染色
    while (Q--) {
        int x, y;
        cin >> x >> y;
        if (co[x] != co[y])  printf("nan\n"); //两点之间无路径
        else if(isco[co[x]]) printf("inf\n"); //连通块中有正环
        else cout << dis[y] - dis[x] << endl; //两点最大边权和
    }
    return 0;
}
```

本题解借鉴了[CarroT1212](https://www.luogu.com.cn/user/319803)大佬的[题解](https://www.luogu.com.cn/article/i1h91gs8)思路，但我只是想写一篇学习笔记，求求大家不要生气呀！

---

### 题解 12：题解：AT_abc280_f [ABC280F] Pay or Receive

- 作者：zlqwq（UID 1198194）
- 发布时间：2024-11-02 13:15
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/pb5agp1p

我们先特判一下：

$x$ 和 $y$ 之间是否连通，若不连通，直接输出 nan 即可。

$x$ 和 $y$ 之间若存在正环，直接输出 inf 即可。
## 思路：

对于找环，我们可以直接用 Bellman-Ford 处理，边记录一个数组 $dis$，$dis_i$ 表示 $i$ 点到源点的最短距离。

处理连通性，我们可以运用到强连通分量的思路。处理每个点所在连通分量的编号。特判两个点的值是否相同。

然后对于每次询问，输出两个点的 $dis$ 值之差即可。

## 代码：

提示：请不要直接抄袭。


```cpp
#include<iostream>
#define int long long
#define PII pair<int,int>

using namespace std;
const int N=1e6+5;
int n,m,q; 
vector<PII> ed[N];
bool vis[N];
int belong[N],idx;
bool in_circle[N];
void tarjan(int now){
	vis[now]=1;
	for(auto p:ed[now]){
		int v=p.first;
		int w=p.second;
		if(!vis[v]){
			dis[v]=dis[now]+w;
			tarjan(v);
		}
		else if(dis[v]!=dis[now]+w){
			in_circle[idx]=1;
		}
	}
}
signed main() {
	cin>>n>>m>>q;
	while(m--){
		int u,v,w;
		cin>>u>>v>>w;
		ed[u].push_back({v,w});
		ed[v].push_back({u,-w});
	}
	int u=0;
	for(int i=1;i<=n;++i){
		if(!vis[i]){
			idx++;
			belong[i]=idx;
			tarjan(i);
		}
	}
	while(q--) {
		int u,v;
		cin>>u>>v;
		if(belong[u]!=belong[v]){
			cout<<"nan\n";
		}
		else if(in_circle[belong[u]]){
			cout<<"inf\n";
		}
		else cout<<dis[v]-dis[u]<<'\n';
	}
	retur 0;
}
```

---

### 题解 13：题解：AT_abc280_f [ABC280F] Pay or Receive

- 作者：PineappleSummer（UID 880187）
- 发布时间：2024-10-04 18:09
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/hqw1p848

这题几个重要结论还是好想的吧。

1. 如果 $x$ 和 $y$ 不在一个连通块内，肯定无法到达，输出 `nan`。
2. 如果 $x$ 到 $y$ 的路径上存在正环，那么可以挣得无限的分数，输出 `inf`。
3. 若 $x$ 到 $y$ 只存在边权和为 $0$ 的环，则 $x$ 到 $y$ 路径唯一，这时才输出最大得分。

对于判 `nan`，可以对每个连通块用不同颜色标记，再进行判断。

对于判 `inf`，只需 DFS 判断到这个点的多条路径长度是否相同即可。

对于距离，DFS 的时候顺便记录一个 $dis$，用 $dis$ 相减便可得到最终距离。

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
typedef long long LL;
typedef pair <int, int> pii;
const int N = 1e6 + 10;
int n, m, q, col, dis[N], c[N], f[N];
bool vis[N];
vector <pii> G[N];
void dfs (int u) {
    c[u] = col;
    for (auto [v, w] : G[u]) {
        if (!vis[v]) dis[v] = dis[u] + w, vis[v] = 1, dfs (v);
        else if (dis[v] != dis[u] + w) f[col] = 1;
    }
}
signed main () {
    ios::sync_with_stdio (false);
    cin.tie (0); cout.tie (0);
    
    cin >> n >> m >> q;
    for (int i = 1, u, v, w; i <= m; i++) {
        cin >> u >> v >> w;
        G[u].push_back ({v, w});
        G[v].push_back ({u, -w});
    }
    for (int i = 1; i <= n; i++)
        if (!vis[i]) col ++, vis[i] = 1, dfs (i);
    for (int u, v; q--;) {
        cin >> u >> v;
        if (c[u] != c[v]) cout << "nan\n";
        else if (f[c[u]]) cout << "inf\n";
        else cout << dis[v] - dis[u] << '\n';
    }
    return 0;
}
```

---

### 题解 14：AT_abc280_f

- 作者：cwfxlh（UID 340819）
- 发布时间：2023-01-16 16:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/eokpkbqk

## [题面传送门](https://www.luogu.com.cn/problem/AT_abc280_f)
题意不再赘述。    
我们从题目要求的回答来分析题目：   
第一种，两点不能互相到达：因为这是个无向图，所以使用并查集来判断即可。   

第二种，可以获得无限价值：即存在正环使得价值不受限制，这种情况我们可以用 dfs 来判断。因为是无向图，所以随便选这个连通块中的一个点，使用 dfs 来跑一个最短路，如果到某个点的最短路被更新了（出现了两种不同权值的路径），那么这个连通块就存在正环。    
解释一下，如果出现了两种不同权值的路径，则可以从起点出发，选择权值较大的路径到达目标点，再用权值较小的路径的逆路径走回去，这样就会导致权值之和大于 0，即存在正环。    

第三种，要求输出路径长。在第二点中我们已经分析过了，两点间如果有不同长度的路径，必定会导致正环，所以当下两点中任意一条路径均为答案。这里我们可以挑选这样一条路径：在第二点中，预处理这个连通块时，我们选择了 $s$ 作为起点来 dfs，不妨选择从 $x$ 到 $s$ 再到 $y$ 这样一条路径，权值即为：$dist[y]-dist[x]$，输出即可。    
____
思路分析完了，那么代码的内容就出来了，读入图后跑一下并查集，再把每个连通块都跑一个 dfs，如果有正环就把这个连通块标记一下。输入时直接调用即可。
____
上代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
long long n,m,q,k1,k2,k3,head[1000003];
struct Edge{
	long long st;
	long long ed;
	long long val;
	long long nxt;
}E[2000003];
long long totE;
void addEdge(long long X,long long Y,long long Z){
	totE++;
	E[totE].st=X;
	E[totE].ed=Y;
	E[totE].val=Z;
	E[totE].nxt=head[X];
	head[X]=totE;
	return;
}
long long dist[1000003],vis[1000003],bcj[1000003],rd[1000003],sz[1000003];
void dfs(long long now){
	for(long long i=head[now];i!=0;i=E[i].nxt){
		if(vis[E[i].ed]==0){
			dist[E[i].ed]=dist[now]+E[i].val;
			vis[E[i].ed]=1;
			dfs(E[i].ed);
		}
		else{
			if(dist[E[i].ed]!=E[i].val+dist[now]){
				rd[bcj[now]]=1;
			}
		}
		if(rd[bcj[now]])return;
	}
	return;
}
long long finf(long long now){
	if(bcj[now]!=now)bcj[now]=finf(bcj[now]);
	return bcj[now];
}
int main(){
	scanf("%lld%lld%lld",&n,&m,&q);
	for(long long i=1;i<=n;i++)bcj[i]=i;
	for(long long i=1;i<=m;i++){
		scanf("%lld%lld%lld",&k1,&k2,&k3);
		addEdge(k1,k2,k3);
		addEdge(k2,k1,-k3);
		bcj[finf(k2)]=finf(k1);
	}
	for(long long i=1;i<=n;i++)
	{
		bcj[i]=finf(i);
		sz[bcj[i]]++;
	}
	for(long long i=1;i<=n;i++){
		if(!vis[i]){
			dfs(i);
		}
	}
	while(q--){
		scanf("%lld%lld",&k1,&k2);
		if(bcj[k1]!=bcj[k2]){
			printf("nan\n");
			continue;
		}
		if(rd[bcj[k1]]){
			printf("inf\n");
			continue;
		}
		printf("%lld\n",dist[k2]-dist[k1]);
	}
	return 0;
}
```

---

### 题解 15：[ABC280F] Pay or Receive

- 作者：dapingguo8（UID 280163）
- 发布时间：2022-12-06 21:10
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3dohvz9h

### 题意

给定一张包含 $N$ 个点和 $2M$ 条边的带权有向图，对于 $1\le i \le M$，第 $i$ 条边从 $A_i$ 连向 $B_i$，边权为 $C_i$；第 $i+M$ 条边从 $B_i$ 连向 $A_i$，边权为 $-C_i$。

$Q$ 次询问两个点 $X_i,Y_i$ 间最长路。若 $X_i,Y_i$ 不连通则输出 `nan`，若最长路长度无限则输出 `inf`。

$2\le N \le 10^5,0\le M\le 10^5,1\le Q \le 10^5$

$1\le A_i,B_i,X_i,Y_i \le N,0\le C_i \le 10^9$

#### Solution

结论：

- 若 $X_i$ 和 $Y_i$ 不在同一连通块则答案为 `nan`。

- 若 $X_i$ 至 $Y_i$ 的所有不同路径长度均相同则答案为路径长度，否则答案为 `inf`。

对于第二条的证明：

假设存在两条长度不相同的从 $X_i$ 至 $Y_i$ 的路径，长度分别为 $W_1$，$W_2$。不妨设 $W_1<W_2$，由题目性质可得必然存在一条从 $Y_i$ 至 $X_i$ ，总长度为 $-W_1$ 的路径，这样就形成了一个总长度为 $W_2-W_1>0$ 的正环，因此最长路长度无限。

引申结论为同一连通块内两个点 $X_i$ 与 $Y_i$ 间所有不同路径长度均相同当且仅当这两个点所属连通块中的任意两个点均满足该性质（若有两个点不满足该性质，则从 $X_i$ 至 $Y_i$ 必然可以经过这两个点所形成的的正环，使得 $X_i$ 与 $Y_i$ 也不满足该性质），从而连通块内每个点均可以用“势能”描述：

- 对于一个连通块，设 $x$ 为其中任意一个点，令点 $x$ 的势能为 $0$，同一连通块内其他点的势能为 $x$ 至其的距离。

逐一判断每个连通块内的点是否满足势能性质，若满足则求出每个点的势能。

回答询问时先判断两个点是否位于同一连通块，是的话再判断该连通块是否满足势能性质，若不满足则答案为 `inf`，否则答案为终点势能减去起点势能。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int M=3e5+5;
#define int long long
struct edge{
	int u[2*M],nxt[2*M],v[2*M],l[2*M];
	int head[M],cnt;
	void add(int x,int y,int z){
		cnt++;
		u[cnt]=x;
		v[cnt]=y;
		l[cnt]=z;
		nxt[cnt]=head[x];
		head[x]=cnt;
	}
	void init(int n,int m){
		for(int i=1;i<=n;i++){
			head[i]=0;
		}
		for(int i=1;i<=m;i++){
			u[i]=v[i]=l[i]=nxt[i]=0;
		}
		cnt=0;
	}
}e;

int n,m,q,cnt;
int p[100005],d[100005],v[100005];
//p:每个点所属连通块编号
//d:每个点的势能
//v:每个点所在连通块是(0)/否(1)满足势能性质
void bfs(int u){
	queue<int>q;
	q.push(u);
	p[u]=++cnt;
	d[u]=0;
	set<int>st;
	bool dif=0;
	while(!q.empty()){
		int u=q.front();
		q.pop();
		st.insert(u);
		for(int i=e.head[u];i;i=e.nxt[i]){
			int v=e.v[i];
			if(!p[v]){
				d[v]=d[u]+e.l[i];//经过一条长度为l的边则将势能加l
				q.push(v);
				p[v]=cnt;
			}
			else if(d[v]!=d[u]+e.l[i]){//不满足势能性质
				dif=1;
			}
		}
	}
	if(dif){
		for(auto it:st)v[it]=1;//若不满足势能性质则将连通块内所有点打上标记
	}
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cin>>n>>m>>q;
	for(int i=1;i<=m;i++){
		int x,y,z;
		cin>>x>>y>>z;
		e.add(x,y,z);
		e.add(y,x,-z);
	}
	for(int i=1;i<=n;i++){
		if(!p[i]){
			bfs(i);
		}
	}
	for(int i=1;i<=q;i++){
		int x,y;
		cin>>x>>y;
		if(p[x]!=p[y])cout<<"nan"<<endl;//不在同一连通块
		else if(v[x])cout<<"inf"<<endl;//连通块不满足势能性质
		else cout<<d[y]-d[x]<<endl;//终点势能减去起点势能
	}
}
```

---

### 题解 16：题解：AT_abc280_f [ABC280F] Pay or Receive

- 作者：scguo（UID 931664）
- 发布时间：2026-10-20 22:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/k901lybt

对于 `nan` 的情况，直接判是不是在同一个连通块中就好了。

对于 `inf` 的情况，说明所在连通块中存在至少一个正环。如果存在一个负环，那么倒着走就可以变成正环，所以需要判断的就是是不是一个非 $0$ 环。

对于其他情况，说明有一条最长路，如果有环，则环的权值和一定是 $0$，看成一个点即可。那么，这个连通块就相当于一棵树，我们随便找一个起点，算出它到这个连通块中其他点的距离 $d_i$，因为是一棵树，所以 $x \to rt$ 的距离为 $-d_x$，$rt \to y$ 的距离为 $d_y$，最终的答案就是 $-d_x + d_y = d_y - d_x$。

如果 $rt$ 不在 $x \to y$ 的最长路上，多余的那部分也会抵掉。

```cpp
#include <bits/stdc++.h>
#define int long long

using Pii = std::pair<int, int>;

const int kMaxN = 1e5 + 25;

int n, m, q, d[kMaxN], c[kMaxN], idx;
std::vector<Pii> e[kMaxN];
bool vis[kMaxN];

void S(int x) {
  c[x] = idx;
  for (auto i : e[x]) {
    if (!c[i.first]) {
      d[i.first] = d[x] + i.second;
      S(i.first);
    } else if (d[i.first] != d[x] + i.second) {
      vis[idx] = 1;
    }
  }
}

signed main() {
  std::cin.tie(0)->sync_with_stdio(false);
  std::cin >> n >> m >> q;
  for (int i = 1, x, y, z; i <= m; i++) {
    std::cin >> x >> y >> z;
    e[x].emplace_back(y, z), e[y].emplace_back(x, -z);
  }
  for (int i = 1; i <= n; i++) {
    if (!c[i]) {
      idx++;
      S(i);
    }
  }
  for (int x, y; q--;) {
    std::cin >> x >> y;
    if (c[x] != c[y]) {
      std::cout << "nan\n";
      continue;
    }
    if (vis[c[x]]) {
      std::cout << "inf\n";
      continue;
    }
    std::cout << d[y] - d[x] << '\n';
  }
  return 0;
}
```

---

### 题解 17：题解：AT_abc280_f [ABC280F] Pay or Receive

- 作者：yixinc（UID 1650079）
- 发布时间：2026-10-16 09:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8qorrqpv

首先可以先按题目的要求建边。

然后对于每一个连通块，可以先定一个根，然后直接搜索，记录下每个点的 $dis_u$ 表示 $u$ 到根的距离。

对于每个询问：

如果当前的两个点不在同一个连通块，直接输出 `nan`。

如果搜索时这个连通块多次更新，就说明这个连通块有环，输出 `inf`。

否则这个图就是一个树了，直接输出两个点的 $dis$ 相减就行了。

```cpp
#include <bits/stdc++.h>

using ll = long long;
using ull = unsigned long long;
using i128 = __int128;
using db = double;
#define all(x) (x).begin(), (x).end()
#define pb push_back
#define pf push_front
#define mp std::make_pair
#define s second
#define f first
const int inf = (1 << 30) - 1;
const ll INF = 1LL << 60LL;
const int mod = 998244353;
const db eps = 1e-9;
std::mt19937_64 rng(std::chrono::system_clock::now().time_since_epoch().count());

const int N = 1e5 + 10;
int n, m, q, tot, id[N];
ll dis[N];
bool fl[N], vis[N];
std::vector<std::pair<int, ll>> g[N];

void dfs(int u) {
    if (vis[u]) return;
    id[u] = tot, vis[u] = true;
    for (auto &[v, w] : g[u]) if (!vis[v]) {
        dis[v] = dis[u] + w;
        dfs(v);
    } else if (dis[u] + w != dis[v]) fl[tot] = true;
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr), std::cout.tie(nullptr);
    std::cin >> n >> m >> q;
    for (int i = 1; i <= m; i++) {
        int u, v, w;
        std::cin >> u >> v >> w;
        g[u].pb({v, w}), g[v].pb({u, -w});
    }
    for (int i = 1; i <= n; i++) if (!vis[i]) {
        ++tot;
        dfs(i);
    }
    while (q--) {
        int x, y;
        std::cin >> x >> y;
        if (id[x] != id[y]) std::cout << "nan\n";
        else if (fl[id[x]]) std::cout << "inf\n";
        else std::cout << dis[y] - dis[x] << '\n';
    }
}
```

---

### 题解 18：题解：AT_abc280_f [ABC280F] Pay or Receive

- 作者：_pig_（UID 989034）
- 发布时间：2026-05-12 12:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jbejtx7h

$\Large\text{Solution}$

若在两个连通块中，则是 `nan`。

若在同一个连通块中，若此连通块中有环且不是零环，那么正着走反着走总有一个方向是正环，输出 `inf`。

否则，这个零环不会影响答案，把它当成树求距离即可。

$\Large\text{Code}$
```cpp line-numbers lines=26,70
#include <bits/stdc++.h>
#define int long long
#define x first
#define y second
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
typedef pair <int, int> pii;
typedef pair <int, pii> piii;
const double PI = acos (-1);
const double eps = 1e-10;
const int inf = 1e18;
const int N = 1e5 + 10, M = 2e5 + 10;
//const int mod = 1e9 + 7;
//const int mod = 998244353;
vector <pii> v[N];
int id[N], st[N][17], dep[N], f[N][17], d[N], tp[N], idx;
void dfs(int u, int num)
{
    id[u] = num;
    // for (int i = 1; i <= 16; i++)
    //     st[u][i] = st[st[u][i - 1]][i - 1],
    //     f[u][i] = f[u][i - 1] + f[st[u][i - 1]][i - 1];
    for (pii t : v[u])
    {
        if (d[t.x] != -inf)//这个点来过且非零环就标记这个连通块
        {
            if (d[t.x] != d[u] + t.y) tp[num] = 1;
            continue;
        }
        dep[t.x] = dep[u] + 1, d[t.x] = d[u] + t.y;
        // st[t.x][0] = u, f[t.x][0] = t.y;
        dfs (t.x, num);
    }
}
// int LCA(int a, int b)
// {
//     if (dep[a] < dep[b]) swap (a, b);
//     for (int i = 16; i >= 0; i--)
//         if (dep[st[a][i]] >= dep[b])
//             a = st[a][i];
//     if (a == b) return a;
//     for (int i = 16; i >= 0; i--)
//         if (st[a][i] != st[b][i])
//             a = st[a][i], b = st[b][i];
//     return st[a][0];
// }
signed main()
{
    cin.tie (0), cout.tie (0);
    ios :: sync_with_stdio (false);
    int n, m, q;
    cin >> n >> m >> q;
    for (int i = 1; i <= m; i++)
    {
        int x, y, w;
        cin >> x >> y >> w;
        v[x].push_back ({y, w});
        v[y].push_back ({x, -w});
    }
    for (int i = 1; i <= n; i++) d[i] = -inf;
    for (int i = 1; i <= n; i++)
        if (!id[i]) d[i] = 0, dfs (i, ++idx);
    while (q--)
    {
        int x, y;
        cin >> x >> y;
        if (id[x] != id[y]) cout << "nan\n";
        else if (tp[id[x]]) cout << "inf\n";
        else cout << -d[x] + d[y] << "\n";//前半段是反着走的，刚好把lca抵消掉
    }
    return 0;
}
```

---

### 题解 19：题解：AT_abc280_f [ABC280F] Pay or Receive

- 作者：N_Position（UID 373198）
- 发布时间：2024-04-20 09:18
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/vor59iw4

# AT_abc280_f
## 分析

几个显然的性质：

- 不在同一个连通块中的两个节点互相不可到达；
- 若两个点在同一个连通块中，若这个连通块存在正环，则最大距离一定为 `inf`。
- 一个连通块中，有正环一定有负环，反之亦然。

前两个性质显然，最后一个简单证明：

若有正环，则正环所对应的相反的边，每一条边的边权都相反，因此这个环一定是负环。

- 推论一：任意一个没有正环的连通块中，任意两个点之间的所有简单路径的长度都相等。

推论一证明：

若存在两条路径长度不相等，则第一条路径与第二条路径的反路径构成负环或正环，与假设矛盾。所以不存在两条起点终点相同，路径长度不同的两条路径。

- 推论二：最大路径为简单路径，如不为简单路径，则另一条存在简单路径与其等价。

推论二证明：

若最大路径不为简单路径，则路径中必定存在环，由性质三可知，这个环的长度为 $0$，则存在另一条简单路径即为最大路径。

- 推论三：任意一个没有正环的连通块中，任意两个点之间的简单路径长度即为最大路径长度。

推论三证明：

因为最大路径为简单路径，由推论一知，所有简单路径的长度均相等，得证。

综上所述，`inf` 和 `nan` 的判断较为简单，否则：

设两点为 $A$ 和 $B$，其中一条简单路径上的中间点 $C$，若我们已经知道 $dis_{C,A}$ 和 $dis_{C,B}$ 则 $dis_{A,B} = dis_{C,B} - dis_{C,A}$，有点像向量。

## 代码实现
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N = 1e5+5;
vector<pair<int,int> > e[N];
int belong[N],cnt = 0;
ll dis[N];
bool is_inf[N],vis[N];
void add(int u,int v,int w){
	e[u].push_back(make_pair(v,w));
	e[v].push_back(make_pair(u,-w));
}
void dfs(int u){
	vis[u] = true;
	belong[u] = cnt;
	for(auto it:e[u]){
		int v = it.first;
		int w = it.second;
		if(!vis[v]){
			dis[v] = dis[u] + w;
			dfs(v);
		}else if(dis[v] != dis[u] + w){
			is_inf[cnt] = true;
		}
	}
}
int main(){
	int n,m,q;
	scanf("%d%d%d",&n,&m,&q);
	for(int i=1;i<=m;i++){
		int u,v,w;
		scanf("%d%d%d",&u,&v,&w);
		add(u,v,w);
	}
	for(int i=1;i<=n;i++){
		if(!vis[i]){
			cnt ++;
			dfs(i);
		}
	}
	for(int i=1;i<=q;i++){
		int x,y;
		scanf("%d%d",&x,&y);
		if(belong[x] != belong[y]){
			puts("nan");
		}else if(is_inf[belong[x]]){
			puts("inf");
		}else{
			printf("%lld\n",- dis[x] + dis[y]);
		}
	}
}
```

---

### 题解 20：[ABC280F] Pay or Receive 题解

- 作者：_ChiFAN_（UID 520748）
- 发布时间：2023-12-30 23:15
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/hkimqiy0

算是比较有意思的题目。

首先不难发现，假若连通块内存在正环，一定可以跑到正无穷，假若存在负环，则一定可以倒着跑变成正环因此也是正无穷。

然后考虑在连通块内先用并查集建出一棵生成树，接着加入剩下的边，假若构成了正环或者负环那么就是正无穷，否则一个边权和为 $0$ 的环加了之后不会改变两点的距离，因此最后只要算两点在树上的距离即可。

随后发现两点最近公共祖先的贡献会被抵消，距离就是两点深度之差。

因此就有一个简单的 $O(n + m \log n + q)$ 的做法了。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn = 1e5+114;
int fa[maxn];
int dep[maxn];
int E[maxn],w[maxn];
int col[maxn],cl,q;
int infty[maxn];
vector< pair<int,int> >edge[maxn];
int n,m;
void dfs(int u,int father){
	col[u]=cl;
	for(pair<int,int> nxt:edge[u]){
		if(nxt.first==father) continue;
		dep[nxt.first]=dep[u]+nxt.second;
		dfs(nxt.first,u);
	}
}
int dis(int u,int v){
	return dep[u]-dep[v];
}
int found(int u){
	return fa[u]=(fa[u]==u?u:found(fa[u]));
}
pair<int,int> e[maxn];
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>m>>q;
	for(int i=1;i<=n;i++){
		fa[i]=i;
	}
	for(int i=1;i<=m;i++){
		int u,v,c;
		cin>>u>>v>>c;
		if(found(u)!=found(v)){
			edge[u].push_back(make_pair(v,c));
			edge[v].push_back(make_pair(u,-c));
			fa[found(u)]=found(v);
		}	
		e[i].first=u,e[i].second=v;
		w[i]=c;
	}
	for(int i=1;i<=n;i++){
		if(col[i]==0){
			cl++;
			dfs(i,0);
		}
	}
	for(int i=1;i<=m;i++){
		if(dis(e[i].second,e[i].first)!=w[i]){
			infty[col[e[i].first]]=1;
		}
	}	
	while(q--){
		int x,y;
		cin>>x>>y;
		if(col[x]!=col[y]){
			cout<<"nan\n";
		}else{
			if(infty[col[x]]==1){
				cout<<"inf\n";
			}
			else{
				cout<<-dis(x,y)<<'\n';
			}
		}
	}
}
```

---

### 题解 21：[ABC280F] Pay or Receive 题解

- 作者：#SUSPENDED#（UID 775296）
- 发布时间：2022-12-26 15:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/arov5jx0

### 算法分析

如果两点不在同一个连通块中，则答案是 `nan`

如果两点所在的连通块里存在非零费用的环的话，则答案是 `inf`

- 从一个点 $v$ 出发，我们可以通过 `dfs` 求出 $v$ 到每个点的费用

- 从点 $v$ 到某个点的费用不唯一当且仅当存在非零费用的环

对于其他情况，所有环的费用都是 $0$，所以在任意 $\text{dfs}$ 生成树中两点之间的距离是唯一的

### 代码
```
#include <bits/stdc++.h>
#define rep(i, n) for (int i = 0; i < (n); ++i)

using namespace std;
using ll = long long;

struct Edge {
    int to, cost;
    Edge() {}
    Edge(int to, int cost): to(to), cost(cost) {}
};

int main() {
    int n, m, q;
    cin >> n >> m >> q;

    vector<vector<Edge>> g(n);
    rep(i, m) {
        int a, b, c;
        cin >> a >> b >> c;
        --a; --b;
        g[a].emplace_back(b, c);
        g[b].emplace_back(a, -c);
    }

    vector<ll> po(n);
    vector<int> cid(n, -1);
    vector<bool> ok;
    int cn = 0;
    auto dfs = [&](auto& f, int v, ll np=0) -> void {
        if (cid[v] != -1) {
            if (po[v] != np) ok[cn] = false;
            return;
        }
        cid[v] = cn;
        po[v] = np;
        for (auto e : g[v]) {
            f(f, e.to, np+e.cost);
        }
    }; 

    rep(i, n) {
        if (cid[i] != -1) continue;
        ok.push_back(true);
        dfs(dfs, i);
        cn++;
    }

    rep(qi, q) {
        int a, b;
        cin >> a >> b;
        --a; --b;
        if (cid[a] != cid[b]) puts("nan");
        else if (!ok[cid[a]]) puts("inf");
        else cout << po[b]-po[a] << '\n';
    }

    return 0;
}
```

---

### 题解 22：题解：AT_abc280_f [ABC280F] Pay or Receive

- 作者：chenshixian（UID 749793）
- 发布时间：2026-10-20 21:57
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/06fjjefp

# [AT_abc280_f [ABC280F] Pay or Receive](https://www.luogu.com.cn/problem/AT_abc280_f)

## 思路
有三种情况。


1. 当 $X_i$ 与 $Y_i$ 不在同一连通块时答案就是 `nan`。
2. 当 $X_i$ 与 $Y_i$ 在的连通块存在正环或者负环时就是 `inf`，因为负环倒着走就是正环，正环就可以把点数刷到无穷。
3. 不满足以上两个条件的就是 $X_i$ 到 $Y_i$ 的最长路。

可是要怎么判环呢？肯定不能用 Bellman-Ford 和 SPFA 啦！那我们换一个切入点。

我们先不看环，想想正常的路径。

![](https://cdn.luogu.com.cn/upload/image_hosting/n4keharz.webp)

假如两个点之间有 $x$ 点数和 $y$ 点数的两条路径。

我们走一圈的点数就是 $x-y$ 或 $y-x$，这两个如果在 $x!=y$ 的情况下一定有一个是正的，所以一定有正环。

那就简单了，只要到一个点有不同点数的路线，那么一定有正环。

接下来解决第三种情况。

![](https://cdn.luogu.com.cn/upload/image_hosting/8cdjlen6.webp)

先说结论，$x$ 到 $y$ 的路径就是绿色的那条路径。

设从根节点到 $i$ 的点数是 $d_i$，那么 $x$ 到 $y$ 的点数就是 $d_y-d_x$。

到这里坑定就有蒟蒻要问了假如红色路径到 $y$ 更短怎么办？如果真是这样的话那么 $root$ 到 $y$ 不久就有两条不同点数的边了吗，那不就是第二种情况吗。

## code
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long

struct P{
	int x,y;
};
vector<P>e[100010];
int n,m,q,id,st[100010],d[100010],f[100010];
void bfs(int s){
    queue<int>q;
    id++;
    st[s]=id;
    d[s]=0;
    q.push(s);
    while(!q.empty()){
        int x=q.front();q.pop();
        for(auto &ee:e[x]){
            int y=ee.x,z=ee.y;
            if(!st[y]){
                st[y]=id;//更新在那个连通块
                d[y]=d[x]+z;//点数
                q.push(y);
            }else if(d[y]!=d[x]+z)f[id]=1;//如果出现两条不同点数的边那么一定有正环，标记
        }
    }
}
signed main(){
    cin>>n>>m>>q;
    for(int i=0;i<m;i++){
    	int x,y,z;
    	cin>>x>>y>>z;
        e[x].push_back({y,z});
        e[y].push_back({x,-z});
    }
    for(int i=1;i<=n;i++)if(!st[i])bfs(i);//图可能不连通
    for(int i=0,x,y;i<q;i++){
        cin>>x>>y;
        if(st[x]!=st[y])cout<<"nan\n";//情况1
        else if(f[st[x]])cout<<"inf\n";//情况2
        else cout<<d[y]-d[x]<<"\n";//情况3
    }
    return 0;
}


```

求赞，谢谢。

---

