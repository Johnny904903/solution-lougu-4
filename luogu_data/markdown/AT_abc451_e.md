# AT_abc451_e [ABC451E] Tree Distance

- 难度：提高+/省选−（difficulty=4）
- 标签：生成树, 最近公共祖先 LCA
- 提供者：洛谷
- 时间限制：6000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc451_e

## 题目描述

判断是否存在一棵有 $N$ 个结点的无向带权树，满足以下条件：

- 对于任意的整数 $i$ 和 $j$，其中 $1 \le i < j \le N$，结点 $i$ 到结点 $j$ 的距离为 $A_{i,j}$。

这里，结点 $i$ 到结点 $j$ 的距离定义为连接这两个结点的唯一简单路径上所有边权的和。

## 输入格式

输入按以下格式从标准输入给出：

> $N$   $A_{1,2}$   $A_{1,3}$   $\ldots$   $A_{1,N}$   $A_{2,3}$   $\ldots$   $A_{2,N}$   $\vdots$   $A_{N-1,N}$

## 输出格式

如果存在满足条件的树，输出 `Yes`；否则输出 `No`。

## 样例

### 样例输入 #1

```text
4
2 5 4
3 2
5
```

### 样例输出 #1

```text
Yes
```

### 样例输入 #2

```text
4
2 5 4
3 2
6
```

### 样例输出 #2

```text
No
```

### 样例输入 #3

```text
10
1039 1802 3781 231 5828 1944 392 262 1481
763 2742 1270 4789 905 1431 1301 442
1979 2033 5552 142 2194 2064 1205
4012 7531 2121 4173 4043 3184
6059 2175 161 493 1712
5694 6220 6090 5231
2336 2206 1347
654 1873
1743
```

### 样例输出 #3

```text
Yes
```

## 提示

### 样例解释 1

例如，下述边集的树满足条件：

- 边 $(1, 2)$ 的权重为 $2$。
- 边 $(2, 3)$ 的权重为 $3$。
- 边 $(2, 4)$ 的权重为 $2$。

因此，输出 `Yes`。

### 样例解释 2

不存在满足条件的树。因此，输出 `No`。

### 数据范围

- $2 \le N \le 3000$
- $1 \le A_{i,j} \le 9999$
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：E - Tree Distance

- 作者：BGM114514（UID 705058）
- 发布时间：2026-03-28 21:33
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/20d1bna4

## 题意（转化？）

给定一个无向完全图，求是否存在一个原图的生成树，使得概述的任两个点距离与原图中的两点间**直接**距离相同。

## 思路

其实看完转化就秒了，想象一个删边得到生成树的方法，每次删的边都要满足剩下的边和所有 $N$ 个点组成的生成子图中连接两个点的简单路径中有**至少一条**边权和等于该边边权。

那删的边肯定不能小于剩余边最小值，否则由于边权为正数，剩下的大边凑不出小边。即剩下的都是**能组成树的**最小边。

所以剩下的边组成的生成树是什么？对了，就是最小生成树。

综上，唯一可能符合条件的树就是最小生成树。

于是求出最小生成树，进行判定。

怎么判呢？一些大手子可能想到直接 $\mathcal{O}(\log n)$ 求最近公共祖先，然而这样是 $\mathcal{O}(n^2\log n)$ 的，不够优秀。

其实我们可以像点分治那样进行一遍 dfs，枚举子树中以当前点作为最近公共祖先的点对，这样可以做到 $\mathcal{O}(n^2)$，可以通过本题。

具体实现看代码，这里不再赘述。

## Code
```cpp
#include<bits/stdc++.h>
//#define int long long
using namespace std;
const int maxn=3005;
int a[maxn][maxn],f[maxn][maxn];
int n;
int fa[maxn];
int find(int x){return (fa[x]==x)?x:fa[x]=find(fa[x]);}
struct edge{
	int u,v,w;
	bool operator<(edge &tmp){return w<tmp.w;}
}e[maxn*maxn/2];
vector<int> G[maxn];
int cnt=0,num=0,dep[maxn];
vector<int> son[maxn];//每个点子树的点集
bool ok=1;
void dfs(int u,int fa){
	//u 自身在自身的点集中
	son[u].push_back(u);
	for(int v:G[u]){
		if(v==fa)continue;
		dep[v]=dep[u]+max(a[u][v],a[v][u]);
		dfs(v,u);
		//判定
		for(int node1:son[v]){
			for(int node2:son[u]){
				if(dep[node1]+dep[node2]-2*dep[u]!=max(a[node1][node2],a[node2][node1]))ok=0;
			}
		}
		//更新当前点集
		for(int node:son[v])son[u].push_back(node);
	}
}
void solve(){
	cin>>n;
	for(int i=1;i<=n;i++){
		fa[i]=i;
		for(int j=i+1;j<=n;j++)cin>>a[i][j],e[++cnt].u=i,e[cnt].v=j,e[cnt].w=a[i][j];
	}
	sort(e+1,e+cnt+1);
	//最小生成树
	for(int i=1;i<=cnt;i++){
		int u=e[i].u,v=e[i].v;
		int fu=find(e[i].u),fv=find(e[i].v);
		if(fu==fv)continue;
		fa[fu]=fv;
		G[u].push_back(v);
		G[v].push_back(u);
		num++;
		if(num==n-1)break;
	}
	//判定
	dfs(1,0);
	if(ok)cout<<"Yes\n";
	else cout<<"No\n";
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	int t=1;
	//cin>>t;
	while(t--)solve();
	return 0;
} 
```

---

### 题解 2：[Solution]「ABC451-E」Tree Distance

- 作者：MindOnFeet_（UID 1784986）
- 发布时间：2026-03-29 08:23
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/ryih8izw

不妨令根节点为 $1$。

考虑从 $1$ 出发遍历整棵树时，若点 $i$ 在 $1$ 到 $j$ 的路径上，显然有：
$$a_{1,j}=a_{1,i}+a_{i,j}$$
并且从 $1$ 到 $i$ 的路径一定全部在 $1$ 到 $j$ 的路径上。

考虑节点 $u$ 的父节点 $f_u$，由上我们可以得到：
$$a_{1,u}=a_{1,f_u}+a_{f_u,u}$$
我们可以先枚举出所有满足上式的点，接下来考虑哪个点作为 $u$ 的父节点最合适。

由于 $a_i$ 是正数，所以在 $1$ 到 $u$ 的路径上经过的所有点（此处不含 $u$）中，$f_u$ 必然是离 $1$ 号点最远的点。故把这个点找出来，并将它们连边。注意，此时的边权 $a_{1,u}-a_{1,f_u}$ 必须 $> 0$，否则也是不可行的。

最后再 DFS 判断一下即可。由于 $n\le 3\times 10^3$，所以可以对每个点都跑一次 DFS，时间复杂度 $O(n^2)$，可通过。

参考代码：

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=3e3+5;
int n,a[N][N],fa[N],w[N],dis[N];
vector<pair<int,int>>g[N];
bool vis[N];
void dfs(int s,int u,int d){
    dis[u]=d;
    for(auto [v,w]:g[u]){
        if(!vis[v]){
            vis[v]=1;
            dfs(s,v,d+w);
        }
    }
}
signed main(){
    ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
    cin>>n;
    for(int i=1;i<=n;++i) for(int j=i+1;j<=n;++j) cin>>a[i][j],a[j][i]=a[i][j];
    for(int i=1;i<=n;++i) a[i][i]=0;
    fa[1]=0;
    for(int i=2;i<=n;++i){
        int best=1;
        for(int j=1;j<=n;++j){
            if(j!=i){
                if(a[1][i]==a[1][j]+a[j][i]) if(a[1][j]>a[1][best]) best=j;
            }
        }
        fa[i]=best;
        w[i]=a[1][i]-a[1][best];
        if(w[i]<=0){cout<<"No"; return 0;}
        g[best].push_back({i,w[i]});
        g[i].push_back({best,w[i]});
    }
    for(int s=1;s<=n;++s){
        memset(vis,0,sizeof vis);
        memset(dis,0,sizeof dis);
        vis[s]=1;
        dfs(s,s,0);
        for(int t=1;t<=n;++t){
            if(dis[t]!=a[s][t]){cout<<"No"; return 0;}
        }
    }
    cout<<"Yes";
    return 0;
}
```

---

### 题解 3：题解：AT_abc451_e [ABC451E] Tree Distance

- 作者：small_lemon_qwq（UID 715948）
- 发布时间：2026-03-31 22:14
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/4rd5tlw8

注意到点 $u,v$ 在树中有边的条件为 $\min\limits_{k\neq u,k\neq v}A_{u,k}+A_{v,k}>A_{u,v}$，其中 $j<i$ 时，$A_{i,j}=A_{j,i}$，原因是如果不是树边，那么 $k$ 只要是 $u,v$ 路径上的点即可，否则一定会走弯路。

这样做是 $\operatorname{O}(n^3)$ 的，我们注意到数据范围区区 $3000$，而时限有足足六秒，显然可以通过，实现时只要交换循环顺序，使得访问连续化，然后再在代码开头加一个 `#pragma GCC optimize("Ofast")` 即可通过。

最后如果建出了树，求一遍全源最短路，与 $A$ 比较即可。

[AC 记录](https://atcoder.jp/contests/abc451/submissions/74489895)。

---

### 题解 4：题解：AT_abc451_e [ABC451E] Tree Distance

- 作者：Shellchen（UID 935896）
- 发布时间：2026-03-31 16:28
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/qdzfyw4s

注意到 $A_{1,i}+A_{i,j}=A_{1,j}$ 时，$i$ 是 $j$ 的祖先。于是把所有的点按 $A_{1,i}$ 从小到大排序，额外维护一下深度，扫一遍所有点，每次往前找，找到深度最大的祖先，这个点就是当前点的祖先。这样就能 $O(n^2)$ 确定树的结构。

接下来，通过倍增（或者其它方法）对于所有 $(i,j)$ 求出 $\operatorname{lca}(i,j)$，判断是否满足 $A_{i,j}=A_{1,i}+A_{1,j}-2A_{1,\operatorname{lca}(i,j)}$ 即可。如果这里也满足了那这棵树就是对的，直接 `Yes` 就行了。

我写的是倍增 LCA，6s 的时限对于 $O(n^2 \log n)$ 的复杂度还是比较轻松的。因为我懒得粘代码所以 [Submission](https://atcoder.jp/contests/abc451/submissions/74489665)。

---

### 题解 5：题解：AT_abc451_e [ABC451E] Tree Distance

- 作者：Expert_Dream（UID 768530）
- 发布时间：2026-03-31 06:54
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/q4qrx7v9

首先注意到，将边的边权从小到大排序后，去跑一遍最小生成树，对于目前未连通的 $(u,v)$ 他必定是以一条形式出现，而不是路径。所以构造的最小生成树实际上就是题目目标的树。那对于剩下的其他就是路径的距离，所以只需要去对于每一个节点为根，去搜一下判断即可。

---

### 题解 6：ABC451E 题解

- 作者：FXLIR（UID 617688）
- 发布时间：2026-03-31 21:55
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/73zshx8p

### 思路
可以发现，我们连边时，在保证是树的情况下，连的肯定是最小的 $n-1$ 个 $A_{i,j}$ 对应的边，因为其它边的权值都大于 $A_{i,j}$，绕路走的话最后的距离不可能符合要求。

然后我们发现，如果按照以上的连边策略，连完边后的图一定是最小生成树。因此可以通过 Kruskal 算法进行连边。 

连完边后，考虑如何判断这个图是否合法。由于 $n \leq 3000$，对每个点跑一轮 dfs，求出两两之间的距离并判断是否符合条件即可。
### 代码
```cpp
#include<vector>
#include<cstring>
#include<iostream>
#include<algorithm>
//#define int long long
using namespace std;
const int N=3e3+5,INF=1e9;
struct node{
	int x,y,dat;
	friend bool operator <(node ax,node bx){
		return ax.dat<bx.dat;
	}
}t[N*N];
struct edge{
	int v,w;
};
bool flag;
vector<edge> to[N];
int n,a[N][N],tot,sum,fa[N],dis[N];
void init(){
	for(int i=1;i<=n;i++){
		fa[i]=i;
	}
}
int find_fa(int x){
	return fa[x]==x?x:fa[x]=find_fa(fa[x]);
}
void uni(int x,int y){
	int i=find_fa(x),j=find_fa(y);
	if(i!=j){
		fa[i]=j;
	}
}
void dfs(int x,int fa,int qs){
	for(auto v:to[x]){
		if(v.v!=fa){
			dis[v.v]=dis[x]+v.w;
			if(dis[v.v]!=a[min(qs,v.v)][max(qs,v.v)]){
				flag=1;
				return;
			}
			dfs(v.v,x,qs);
		}
	}
}
signed main(){
	ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++){
		for(int j=i+1;j<=n;j++){
			cin>>a[i][j];
			t[++tot]={i,j,a[i][j]};
		}
	}
	sort(t+1,t+tot+1);
	init();
	for(int i=1;i<=tot&&sum<n-1;i++){
		if(find_fa(t[i].x)!=find_fa(t[i].y)){
			uni(t[i].x,t[i].y);
			to[t[i].x].push_back({t[i].y,a[t[i].x][t[i].y]});
			to[t[i].y].push_back({t[i].x,a[t[i].x][t[i].y]});
		}
	}
	for(int i=1;i<=n;i++){
		memset(dis,0,sizeof dis);
		dfs(i,0,i);
		if(flag){
			cout<<"No";
			return 0;
		}
	}
	cout<<"Yes";
	return 0;
}
```

---

### 题解 7：[ABC451E] Tree Distance

- 作者：Seqfrel（UID 711859）
- 发布时间：2026-03-31 16:47
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/eafz5o6n

# [ABC451E] Tree Distance

## 思路

构造一棵树，对于一棵树中相邻的三个点 $i,j,k$，我们令 $k$ 代表 $i,j$ 中间的点。

![](https://cdn.luogu.com.cn/upload/image_hosting/qqiz67o8.png)

这棵树中 $\operatorname{dis}(i,j)$ 即为 $A_{i,k}+A_{k,j}$。仅当 $\operatorname{dis}(i,j)=A_{i,j}$ 时树才合法。

那么 $A_{i,j}$ 要成为 $A_{i,k}$ 与 $A_{k,j}$ 的和，首先得是三个权里最大的。

对于任意三个点也是一样的，不连边的距离要等于连了边的距离和。所以我们去连小的边，留下最大的边，也就是构造**最小生成树**保证最优。

然后跑 $n$ 轮 DFS 求出两两点之间的距离，判断他们是否等于 $A_{i,j}$ 即可。这部分的时间复杂度为 $O(n^2)$。

## 实现

用 Kruskal 实现的时间复杂度为 $O(n^2\log n^2)$。用 Prim 可以达到 $O(n^2\log n)$。均可通过此题。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=3010;
int n,tot;
int g[N][N];
struct Node{
    int from,to,w;
}e[N*N];
struct eNode{
    int to,nxt,w;
}e2[N*N];
int h[N],toth;
void Add(int u,int v,int w){
    toth++;
    e2[toth].to=v;
    e2[toth].w=w;
    e2[toth].nxt=h[u];
    h[u]=toth;
}
bool cmp(Node x,Node y){
    return x.w<y.w;
}
int fa[N];
int Find(int x){
    if(fa[x]==x) return x;
    else return fa[x]=Find(fa[x]);
}
void Merge(int x,int y){
    x=Find(x),y=Find(y);
    fa[x]=y;
}
void Kruskal(){
    for(int i=1;i<=n;i++) fa[i]=i;
    int num=0;
    for(int i=1;i<=tot;i++){
        int u=e[i].from,v=e[i].to,w=e[i].w;
        int fu=Find(u),fv=Find(v);
        if(fu!=fv){
            Merge(fu,fv);
            Add(u,v,w),Add(v,u,w);
            num++;  
            if(num==n-1) return ;
        }
    }
}
int dis[N][N];
void dfs(int s,int u,int fa){
    for(int i=h[u];i;i=e2[i].nxt){
        int v=e2[i].to;
        if(v==fa) continue;
        dis[s][v]=dis[s][u]+e2[i].w;
        dfs(s,v,u);
    }
}
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);
    cin>>n;
    for(int i=1;i<=n-1;i++){
        for(int j=i+1;j<=n;j++){
            int w;
            cin>>w;
            e[++tot]=(Node){i,j,w};
            g[i][j]=w;
        }
    }
    sort(e+1,e+1+tot,cmp);
    Kruskal();
    for(int i=1;i<=n;i++) dfs(i,i,0);
    for(int i=1;i<n;i++){
        for(int j=i+1;j<=n;j++){
            if(dis[i][j]!=g[i][j]){
                cout<<"No";
                return 0;
            }
        }
    }
    cout<<"Yes";
    return 0;
}
```

---

