# AT_abc428_e [ABC428E] Farthest Vertex

- 难度：提高+/省选−（difficulty=4）
- 标签：树形 DP, 树的直径
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc428_e

## 题目描述

有一棵包含 $N$ 个结点的树，结点编号为 $1$ 到 $N$。第 $i$ 条边连接结点 $A_i$ 和 $B_i$。

定义结点 $u$ 和 $v$ 之间的距离为以 $u$ 和 $v$ 为端点的路径中边的数量（该路径唯一确定）。

对于 $v = 1, 2, \dots, N$，请解决下列问题：

- 在所有结点 $1, 2, \dots, N$ 中，输出距离结点 $v$ 最远的结点编号。如果有多个结点满足要求，则输出**编号最大的结点**。

## 输入格式

输入以如下格式从标准输入给出：

> $N$  
> $A_1$ $B_1$  
> $A_2$ $B_2$  
> $\vdots$  
> $A_{N-1}$ $B_{N-1}$

## 输出格式

输出 $N$ 行，第 $i$ 行表示对于 $v=i$ 时的答案。

## 样例

### 样例输入 #1

```text
3
1 2
2 3
```

### 样例输出 #1

```text
3
3
1
```

### 样例输入 #2

```text
5
1 2
2 3
2 4
1 5
```

### 样例输出 #2

```text
4
5
5
5
4
```

## 提示

### 样例解释 1

距离结点 $1$ 最远的结点是结点 $3$。

距离结点 $2$ 最远的结点是结点 $1$ 和 $3$，其中编号最大的结点 $3$ 作为答案。

距离结点 $3$ 最远的结点是结点 $1$。

### 数据范围

- $2 \leq N \leq 5 \times 10^5$
- $1 \leq A_i < B_i \leq N$
- 输入给出的图保证是一棵树。
- 所有输入数据均为整数。

由 ChatGPT 5 翻译

## 题解（共 26 篇，已抓取 26 篇）

### 题解 1：AT_abc428_e 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2025-10-19 12:25
- 点赞：17
- 原文链接：https://www.luogu.com.cn/article/timfkmgo

嗯对就是树的直径的性质。

::::success[树的直径的性质]{open}
对于树上任意一个节点 $u$，在所有与 $u$ 存在路径的节点中，距离 $u$ 最远的节点 $v$，必定是该树某条直径的两个端点之一。
::::

::::success[性质的证明]
采用反证法。

首先定义函数 $dis(a,b)$ 表示 $a$ 到 $b$ 之间的距离。

设树的一条直径为 $a \to b$（即 $dis(a,b)$ 是树中最大路径长度），任取节点 $u$，其最远点为 $v$，且 $v$ 既不是 $a$ 也不是 $b$。

由于树无环，$u \to v$、$u \to a$、$u \to b$ 三条路径必然会交于一个公共节点，记为 $w$。根据先前定义，$dis(u,v) > dis(u,a)$ 且 $dis(u,v)>dis(u,b)$。

因此，有 $dis(v,a) = dis(v,w) + dis(w,a)$，$dis(v,b) = dis(v,w) + dis(w,b)$。由 $dis(u,v) > dis (u,a)$，可得 $dis(v,w) = dis (u,v) - dis (u,w) > dis (u,a) - dis (u,w) = dis (w,a)$，同理有 $dis (v,w) > dis (w,b)$。  
代入得 $dis (v,a) = dis (v,w) + dis (w,a) > dis (w,a) + dis (w,a)$，而直径 $dis (a,b) = dis (w,a) + dis (w,b)$（因为 $w$ 在 $a \to b$ 的路径上）。若 $dis (w,a) \ge dis (w,b)$，则 $dis (v,a) > dis (w,a) + dis (w,b) = dis (a,b)$，这与 “$a \to b$ 是树的直径” 矛盾。

故假设不成立，因此 $v$ 必须是直径 $a \to b$ 的端点，即 $v$ 要么是 $a$，要么是 $b$。
::::

知道了这个东西以后，我们就可以考虑在树上使用两次 DFS 的方法求出某条直径，然后算出两个 $dis$ 数组，判断一下输出即可。

注意这里要求输出编号最大的节点，因此找节点的时候要注意不是随便找一个都行，是要尽可能找编号大的。

```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define pLL pair<LL,LL>
#define fr first
#define se second
#define pb push_back
using namespace std;
const int N = 5e5+5;
int n,f[N],dis[N],St,Ed;
vector<int> g[N];
int read(){
    int su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
void DFS1(int u,int fa){
    f[u]=f[fa]+1;
    for(int v:g[u])
        if(v^fa)DFS1(v,u);
    return;
}
void DFS2(int u,int fa){
    dis[u]=dis[fa]+1;
    for(int v:g[u])
        if(v^fa)DFS2(v,u);
    return;
}
int main(){
    n=read();
    for(int i=1;i<n;i++){
        int x=read(),y=read();
        g[x].pb(y),g[y].pb(x);
    }DFS1(1,0);
    for(int i=1;i<=n;i++)
        if(f[i]>=f[St])St=i;
    memset(f,0,sizeof(f));
    DFS1(St,0);
    for(int i=1;i<=n;i++)
        if(f[i]>=f[Ed])Ed=i;
    DFS2(Ed,0);
    for(int x=1;x<=n;x++)
        if(f[x]>dis[x])cout<<St<<"\n";
        else if(f[x]<dis[x])cout<<Ed<<"\n";
        else cout<<max(St,Ed)<<"\n";
    return 0;
}
```

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 2：题解 AT_abc428_e [ABC428E] Farthest Vertex

- 作者：Eason_lyx（UID 930718）
- 发布时间：2025-10-19 15:04
- 点赞：15
- 原文链接：https://www.luogu.com.cn/article/ahrjgkrt

## 前言
我怎么不知道有重题。

为什么这么简单的题放在 E 题？
## 题目大意
给你一个 $N$ 个点的**无权**树，两点之间的距离为其路径边数。求每个顶点最远的点是几号点。**特别地，当有多个最远的点时，输出编号最大的。**

## 思路
一眼与树的直径有关，正如 [OI-wiki](https://oi-wiki.org/graph/tree-diameter/) 所说，求解树的直径有两种办法，两次 DFS 与树形 DP，本文介绍两次 DFS 法。

树的直径有一个很重要的性质：
::::info[树的直径性质]{open}
在一棵树上，从任意节点 $x$ 开始进行一次 DFS，到达的距离其最远的节点 $y$ 必为直径的一端。
::::

所以有：
> 在一棵树上，任意节点 $x$ 距离其最远的节点 $y$ 必为直径的一端。

证明还是详见 [OI-wiki](https://oi-wiki.org/)，反证法即可，不过多赘述。

::::success[具体实现步骤]{open}
1. 输入数据，建图。
2. 从任一点 DFS，找到最远的点 $u$（直径端点一）。
3. 从点 $u$ 开始 DFS，找到最远的点 $v$（直径端点二），同时记录每一个点到点 $u$ 的距离。
4. 第三次 DFS，计算每个点到点 $v$ 的距离。
5. 输出，比较每个点到那个点的距离更长，**注意判断距离相等的情况。**
::::

## 代码
### 分解代码

::::info[DFS（通用）]
```cpp
void dfs(int x,int fa){
    for(int y:g[x]){
        if(y==fa)continue;
        d[y]=d[x]+1;
        dfs(y,x);
    }
}
```
::::

::::info[输入建图]
```cpp
    cin>>n;
    for(int i=1,x,y;i<n;i++){
        cin>>x>>y;
        g[x].push_back(y);
        g[y].push_back(x);
    }
```
::::

::::info[DFS 求直径]
```cpp
  int u=1,v;
	memset(d,0,sizeof d);
    dfs(1,-1);
    for(int i=1;i<=n;i++){
    	if(d[i]>=d[u])u=i;
	}
	memset(d,0,sizeof d);
    dfs(u,-1);
    for(int i=1;i<=n;i++)du[i]=d[i];
    v=u;
    for(int i=1;i<=n;i++){
    	if(d[i]>=d[v])v=i;
	}
	memset(d,0,sizeof d);
    dfs(v,-1);
    for(int i=1;i<=n;i++)dv[i]=d[i];
```
::::

::::info[输出，注意特判！]
```cpp
    for(int i=1;i<=n;i++){
        if(du[i]>dv[i])cout<<u<<"\n";
        else if(dv[i]>du[i])cout<<v<<"\n";
        else cout<<max(u,v)<<"\n";
    }
```
::::
### 完整代码
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=5e5+5;
int n,d[N],du[N],dv[N];
vector<int>g[N];
void dfs(int x,int fa){
    for(int y:g[x]){
        if(y==fa)continue;
        d[y]=d[x]+1;
        dfs(y,x);
    }
}
int main(){
	cin>>n;
    for(int i=1,x,y;i<n;i++){
        cin>>x>>y;
        g[x].push_back(y);
        g[y].push_back(x);
    }
    int u=1,v;
	memset(d,0,sizeof d);
    dfs(1,-1);
    for(int i=1;i<=n;i++){
    	if(d[i]>=d[u])u=i;
	}
	memset(d,0,sizeof d);
    dfs(u,-1);
    for(int i=1;i<=n;i++)du[i]=d[i];
    v=u;
    for(int i=1;i<=n;i++){
    	if(d[i]>=d[v])v=i;
	}
	memset(d,0,sizeof d);
    dfs(v,-1);
    for(int i=1;i<=n;i++)dv[i]=d[i];
    for(int i=1;i<=n;i++){
        if(du[i]>dv[i])cout<<u<<"\n";
        else if(dv[i]>du[i])cout<<v<<"\n";
        else cout<<max(u,v)<<"\n";
    }
	return 0;
}
```
## 后记
可以拿去练习的题目：
1. [ABC267F](https://www.luogu.com.cn/problem/AT_abc267_f)
2. [CF734E](https://www.luogu.com.cn/problem/CF734E)
3. [P5536](https://www.luogu.com.cn/problem/P5536)

~~管理员辛苦了，大家麻烦点个赞吧。~~

---

### 题解 3：题解：AT_abc428_e [ABC428E] Farthest Vertex

- 作者：Chiesl（UID 950799）
- 发布时间：2025-10-19 16:39
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/po9397rk

## 题意简述

给定一棵无根树，对于每个节点，求与其距离最远的节点中最大的编号。

## 解题思路

~~很简单的一个换根 dp 板子，秒了。~~

对于这种要求每个节点答案的，优先考虑换根 dp。

以下的讨论中只考虑距离，编号在具体实现时只需要用 ``pair`` 维护即可。

令节点 $1$ 为根节点，设 $f_u$ 表示以 $u$ 为根的子树中与其距离最大的节点与 $u$ 的距离，显然有以下转移：

- $f_u = \max\limits_{v \in son_u}\{f_v\} + 1$

然后考虑换根，我们设 $g_u$ 表示整棵树中与节点 $u$ 距离最远的节点与 $u$ 的距离。

- $g_u = \max(f_u, g_{fa_u} + 1)$

我们发现，当与 $fa_u$ 距离最大的节点在 $u$ 的子树当中，刚刚的转移方程并不成立。

此时只需要多维护一个距离的次大值 $sec$ 就可以处理这种情况了，具体而言：

当 $g_{fa_u}$ 所代表的节点**不属于**以 $u$ 为根的子树时：

- $g_u = \max(f_u, g_{fa_u} + 1)$

否则：

- $g_u = \max(f_u, sec_{fa_u} + 1)$

特殊的：

- $g_1 = f_1$

注意 $sec_u$ 与 $g_u$ 所代表的节点不能来源于 $u$ 的同一个儿子的子树当中（在程序实现中，对于 $v \in son_u$，不考虑 $sec_u$ 从 $sec_v$ 的转移即可）。

## 代码

```cpp
#include<bits/stdc++.h>
#define PII pair<int, int>
#define mk make_pair
using namespace std;
const int N = 5e5 + 5;
int n, dep[N];
vector<int> e[N];
PII f[N], sec[N];
void dfs1 (int u, int fa) {
	dep[u] = dep[fa] + 1, f[u] = mk(0, u), sec[u] = mk(-1, -1);
	for (int v : e[u]) {
		if (v != fa) {
			dfs1(v, u);
			PII tmp = mk(f[v].first + 1, f[v].second);
			if (tmp.first > f[u].first || (tmp.first == f[u].first && tmp.second > f[u].second)) sec[u] = f[u], f[u] = tmp;
			else if (tmp.first > sec[u].first || (tmp.first == sec[u].first && tmp.second > sec[u].second)) sec[u] = tmp;
		}
	}
}
void dfs2 (int u, int fa) {
	for (int v : e[u]) {
		if (v == fa) continue;
		PII tmp = mk(f[u].first + 1, f[u].second);
		if (f[u].second == f[v].second) tmp = mk(sec[u].first + 1, sec[u].second);
		if (tmp.first > f[v].first || (tmp.first == f[v].first && tmp.second > f[v].second)) sec[v] = f[v], f[v] = tmp;
		else if (tmp.first > sec[v].first || (tmp.first == sec[v].first && tmp.second > sec[v].second)) sec[v] = tmp;
		dfs2(v, u);
	}
}
int main () {
	scanf("%d", &n);
	for (int i = 1, u, v; i < n; i++) {
		scanf("%d%d", &u, &v);
		e[u].push_back(v), e[v].push_back(u);
	}
	dfs1(1, 0), dfs2(1, 0);
	for (int i = 1; i <= n; i++) printf("%d\n", f[i].second);
	return 0;
}
```

时间复杂度：$\operatorname{O}(n)$。



这是蒟蒻第一次 abc 1525 分，特发一篇题解纪念场切 e 题。

感谢管理员神犇耐心看完，求过 qwq。

---

### 题解 4：题解：AT_abc428_e [ABC428E] Farthest Vertex

- 作者：Star_F（UID 1014580）
- 发布时间：2025-10-19 11:23
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/br1y22sn

## 题目大意：
给你一个 $n$ 个节点的树，你需要对于每一个 $i=1,2,\cdots n$ 求出距离 $i$ 最远且编号最大的结点。

数据范围：$n\le 5\times 10^5$。

## 题目分析：
根据两次 DFS 求直径的算法，我们得知：距离一个点最远的点一定是直径的端点。于是我们可以先两次 DFS 求出直径端点，然后求出每个点到 两个端点 的距离，最后取较大值输出即可。

细节：由于要求编号尽可能大，我们在保证是直径的情况下取编号最大的端点。

时间复杂度：$\mathcal{O}(n)$。
## 代码：
```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 1000005;
int n, d[N], A, B, mx, dA[N], dB[N];
int h[N], e[N], ne[N], idx;
void add(int u,int v){
    e[++idx] = v, ne[idx] = h[u], h[u] = idx;
}
void dfs(int u,int fa){
    for (int i = h[u]; i;i=ne[i]){
        int v = e[i];
        if(v==fa) continue;
        d[v] = d[u] + 1;
        if(d[v]>d[mx]) mx = v;
        else if(d[v]==d[mx]) mx = max(mx, v);
        dfs(v, u);
    }
}
void dfsA(int u,int fa){
    for (int i = h[u]; i;i=ne[i]){
        int v = e[i];
        if(v==fa) continue;
        dA[v] = dA[u] + 1;
        dfsA(v, u);
    }
}
void dfsB(int u,int fa){
    for (int i = h[u]; i;i=ne[i]){
        int v = e[i];
        if(v==fa) continue;
        dB[v] = dB[u] + 1;
        dfsB(v, u);
    }
}
int main(){
    cin >> n;
    for (int i = 1; i <= n - 1;i++){
        int u, v;
        cin >> u >> v;
        add(u, v), add(v, u);
    }
    // 求直径两个端点
    dfs(1, 0), A = mx, mx = 0;
    dfs(A, 0), B = mx;

    //求每个点到两个端点的距离
    dfsA(A, 0), dfsB(B, 0);
    
    for (int i = 1; i <= n;i++){
        if(dA[i]>dB[i]) cout << A << endl;
        else if(dA[i]<dB[i]) cout << B << endl;
        else cout << max(A, B) << endl;
    }
}
```

---

### 题解 5：题解：AT_abc428_e [ABC428E] Farthest Vertex

- 作者：recloud（UID 1268457）
- 发布时间：2025-10-19 16:49
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/8smrpit5

## 题意：
给你边权为 $1$ 的一棵树，问这棵树上每个点距离最远的点最大编号。

## 思路：
很容易想到树的 **直径** 。  
由树直径的定义：

- 树上任意两节点之间最长的简单路径即为树的 **直径** 。

答案一定是直径的两个端点之一。（定义直径的端点为 $s$，$t$ ）

1. 节点 $u$ 在直径上：  
![](https://cdn.luogu.com.cn/upload/image_hosting/tf0k8em9.png)

假设距离点 $u$ 最远的点是 $v$ 。  
如果 $v$ 不是 $s$ 或者 $t$ 那么$s \to t$ 就不是直径了。

2. 节点 $u$ 不在直径上:  
![](https://cdn.luogu.com.cn/upload/image_hosting/z57fvpfu.png)

很明显，既然 $u$ 不在直径上了，那么从那个分开的结点到 $t$ 一定优于到 $u$ ，$u$ 只有去搭上直径才是最优的 ，其答案等于直径上距离最近的点的答案。

所以写起来就明了了：

找到直径，再维护一个所有点到根的距离 dis ，用 $dis_{u,v}=dis_{1,u}+dis_{1,v}-2 \times dis_{1,lca(u,v)}$ 来判断取哪一个直径。

## 一点细节：
注意到要取编号最大的点，那么维护直径时记得判断编号。

还有不要直接对每个点作 lca 再判断。（我写T了）   
可以利用直径上点搜到的非直径部分和该点的答案相同，再搜一遍直接处理答案。

时间复杂度： $O(n\log n)$。
找直径 + 倍增求 lca 。

## 代码：
```
/*
雲璃猫猫が好きです
すべての生命よ,歌のように輝いています
截剣式、斬、断、破です!
*/
#include<bits/stdc++.h>
#include<bits/extc++.h>
#define int long long
#define INF 1e18
#define lb long double
#define ls (id<<1)
#define rs (id<<1|1)
#define rep(i,l,r,k) for(int i=(l);i<=(r);i+=(k))
#define dep(i,r,l,k) for(int i=(r);i>=(l);i-=(k))
#define tep(x,y) for(auto x:y)
#define wl while
#define mk(a,b) make_pair(a,b)
#define me(a,b) memset(a,b,sizeof(a))
#define pb(x) push_back(x)
#define pr putchar
#define fi first
#define se second
#define max(a,b)((a)>(b)?(a):(b))
#define min(a,b)((a)<(b)?(a):(b))
using namespace std;
random_device rd;
unsigned int seed=rd();
mt19937 Rand(seed);
typedef pair<int,int> pii;
const int M=5e5+110,mod=1e9+7,Mod=998244353;
__gnu_pbds::gp_hash_table<string,int>ml;
inline int read(){int sum=0,k=1;char c=getchar();
	while(c>'9'||c<'0'){if(c=='-')k=-1;c=getchar();
	}while(c>='0'&&c<='9'){sum=sum*10+c-48;c=getchar();
	}return sum*k;
}inline void wr(int x){if(x<0) putchar('-'),x=-x;
	if(x>9) wr(x/10);return void(putchar(x%10+'0'));}
int n=read(),s,t,dis[M],mx,id,Fa[M][50];//找直径
vector<int>Ed[M];
inline void dfs(int u,int fa,bool ok){
	if(ok){//最后一遍再维护倍增数组
		Fa[u][0]=fa;
		rep(i,1,35,1) Fa[u][i]=Fa[Fa[u][i-1]][i-1];
	}
	for(auto v:Ed[u]){
		if(v==fa) continue;//不往回走
		dis[v]=dis[u]+1;
		//取最大的编号
		if(dis[v]>mx) mx=dis[v],id=v;
		else if(dis[v]==mx) id=max(id,v);
		dfs(v,u,ok);
	}
}
inline int glca(int a,int b){
	//倍增求lca
	if(dis[a]<dis[b]) swap(a,b);
	dep(i,35,0,1) if(dis[Fa[a][i]]>=dis[b]) a=Fa[a][i];
	if(a==b) return a;
	dep(i,35,0,1)
	if(Fa[a][i]!=Fa[b][i]) a=Fa[a][i],b=Fa[b][i];
	return Fa[a][0];
}
int ans[M],vis[M];
inline bool fid(int u,int fa){
	//将直径路上的点打上标记
	if(u==t){
		ans[u]=s;vis[u]=1;
		ans[s]=u;vis[s]=1;
		return 1;//是直径
	}
	for(auto v:Ed[u]){
		if(v==fa) continue;
		if(fid(v,u)){//是直径
			int ds=dis[u]+dis[s]-dis[glca(u,s)]*2,
				dt=dis[u]+dis[t]-dis[glca(u,t)]*2;
			if(ds>=dt) ans[u]=s;
			else ans[u]=t;
			vis[u]=1;
			return 1;
		}
	}return 0;
}
inline void gans(int u,int fa,int wh){
	ans[u]=wh;//维护答案
	for(auto v:Ed[u]){//不搜直径上点
		if(v==fa||vis[v]!=0) continue; 
		gans(v,u,wh);
	}
}
signed main(){
	rep(i,1,n-1,1){
		int u=read(),v=read();
		Ed[u].pb(v);Ed[v].pb(u);
	}
	//找直径
	dfs(1,0,0);s=id;mx=0;id=0;
	dfs(s,0,0);t=id;mx=0;id=0;
	//这里我保证了当s,t距离一样时选s优
	if(s<=t) swap(s,t);
	dfs(1,0,1);
	fid(s,0);
	rep(i,1,n,1)
		if(vis[i]!=0) gans(i,0,ans[i]);
	rep(i,1,n,1) wr(ans[i]),pr(10);	
	return 0;
}
```

---

### 题解 6：奶龙的再一篇题解

- 作者：Trent900（UID 1145280）
- 发布时间：2025-10-19 10:32
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/whuqqesx

其实我是先写的 E，看 D 太麻烦没想去搞。
# ABC428E
看到了求出所有结点的答案，立刻想到换根 DP。换根 DP，就是先求出所有子树的答案，然后再实现 $O(1)$ 的换根操作（即将树根从一个节点挪到另一个相邻的节点），从而在一次 DFS 中计算出所有节点为根节点时的答案。

如何换根？考虑如下一颗树：

![](https://cdn.luogu.com.cn/upload/image_hosting/8ppor7vs.png)

假设目前根是 $1$，现在我们想把根挪到节点 $5$，分为以下两步：
- 把 $5$ 这个儿子的贡献从 $1$ 删去：

![](https://cdn.luogu.com.cn/upload/image_hosting/jr8vvbuh.png)
- $1$ 作为 $5$ 的一个儿子，将 $1$ 目前的答案贡献给 $5$：

![](https://cdn.luogu.com.cn/upload/image_hosting/3xci4qd3.png)

然后就实现了快速的相邻根互换。

但是对于此题，还需要注意以下两点：
- 因为距离相同时，题目要求输出编号较大的，因此重载 pair 的运算符如下：
```cpp
bool operator>(pair<int,int> a,pair<int,int> b){
    if(a.second!=b.second) return a.second>b.second;
    return a.first>b.first;
}
```
- 假如当前根节点的最大值出自我们要删除的儿子的话，那么当前根节点作为儿子的贡献就会没有，于是不难想到在第一次计算的时候再多维护一个次大值，就可以换根了：
```cpp
void dfs(int u,int fa){
    fst[u]={u,0}; snd[u]={-1,-1};
    for(int v:g[u]){
        if(v==fa) continue;
        dfs(v,u);
        pair<int,int> tmp={fst[v].first,fst[v].second+1};
        if(tmp>fst[u]) snd[u]=fst[u],fst[u]=tmp;
        else if(tmp>snd[u]) snd[u]=tmp;
    }
}
void trs(int x,int y){//将根从 x 交换到 y
    if(fst[x].first==fst[y].first) fst[x]=snd[x],snd[x]={-1,-1};
    else if(snd[x].first==fst[y].first) snd[x]={-1,-1};
    pair<int,int> tmp={fst[x].first,fst[x].second+1};
    if(tmp>fst[y]) snd[y]=fst[y],fst[y]=tmp;
    else if(tmp>snd[y]) snd[y]=tmp;
}
void solve(int u,int fa){
    ans[u]=fst[u];
    for(int v:g[u]){
        if(v!=fa) trs(u,v),solve(v,u),trs(v,u);
    }
}
```
如果目前读者还对正确性存疑的话，可以手动模拟。不难发现：不可能出现上述“删除儿子贡献之后就没有了最大值”的情况。
::::success[代码]
https://atcoder.jp/contests/abc428/submissions/70242843
```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;
/*
FACE THE FEAR, MAKE THE FUTURE.
E
*/
const int N=5e5+7;
int n;
pair<int,int> fst[N],snd[N],ans[N];
vector<int> g[N];

bool operator>(pair<int,int> a,pair<int,int> b){
    if(a.second!=b.second) return a.second>b.second;
    return a.first>b.first;
}

void dfs(int u,int fa){
    fst[u]={u,0}; snd[u]={-1,-1};
    for(int v:g[u]){
        if(v==fa) continue;
        dfs(v,u);
        pair<int,int> tmp={fst[v].first,fst[v].second+1};
        if(tmp>fst[u]) snd[u]=fst[u],fst[u]=tmp;
        else if(tmp>snd[u]) snd[u]=tmp;
    }
}

void trs(int x,int y){
    if(fst[x].first==fst[y].first) fst[x]=snd[x],snd[x]={-1,-1};
    else if(snd[x].first==fst[y].first) snd[x]={-1,-1};
    pair<int,int> tmp={fst[x].first,fst[x].second+1};
    if(tmp>fst[y]) snd[y]=fst[y],fst[y]=tmp;
    else if(tmp>snd[y]) snd[y]=tmp;
}

void solve(int u,int fa){
    ans[u]=fst[u];
    for(int v:g[u]){
        if(v!=fa) trs(u,v),solve(v,u),trs(v,u);
    }
}

int main(){
    cin>>n;
    for(int i=1;i<n;i++){
        int u,v; cin>>u>>v;
        g[u].push_back(v);
        g[v].push_back(u);
    }

    dfs(1,0);
    solve(1,0);

    for(int i=1;i<=n;i++){
        cout<<ans[i].first<<"\n";
    }
    return 0;
}
```
::::

---

### 题解 7：题解：AT_abc428_e [ABC428E] Farthest Vertex

- 作者：OneZeroTree_Flipped（UID 1788579）
- 发布时间：2026-02-04 17:23
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/7r4pgng7

就是树的直径性质。

创建一个数组，就是树的邻接表，存储每个节点的相邻节点。

# 必要的函数
## 1.遍历函数
从起点出发，用 BFS 遍历整棵树，找到距离起点最远的节点（距离相同则选编号更大的）。

1. 数组记录每个节点到起点的距离，初始为 $-1$（未访问）。
2. 用一个变量记录当前距离最远的节点，每次更新时优先比较距离，距离相同则比较节点编号。
3. 用队列实现 BFS，逐层遍历节点并更新距离。
## 2.计算函数
从起点出发，用 BFS 计算每个节点到起点的距离，并返回距离数组。

1. 起点距离初始化为 $2$（这个初始值不影响相对距离的比较，仅用于标记已访问）。
2. 遍历过程中，每个节点的距离为父节点距离 $+1$，最终返回完整的距离数组。

## 3.主函数
计算出树的直径，再调用两次遍历函数，一次从节点 $1$ 出发找到最远节点 $U$，第二次从 $U$ 出发找到最远节点 $V$，$U$ 和 $V$ 即为树的直径两端点。

# AC code
```cpp
```cpp
#include <bits/stdc++.h>
using namespace std;

vector<vector<int>> ra; // 邻接表，ra[i]存储与顶点i相邻的所有顶点

// 函数：hf (find farthest) - 通过BFS找到距离某个起点最远的顶点
// 参数：
//   ar: 起点
//   n: 顶点总数
// 返回值：距离起点ar最远的顶点编号（如果多个顶点距离相同，返回编号最大的）
int hf(int ar, int n) {
    vector<int> ti(n+1, -1); // ti[i]存储顶点i到起点ar的距离，初始为-1表示未访问
    queue<int> q;
    q.push(ar);
    ti[ar] = 0;
    int rh = ar; // 记录当前找到的最远顶点
    
    while (!q.empty()) {
        int u = q.front(); q.pop();
        
        // 如果当前顶点距离更远，或者距离相同但编号更大，则更新最远顶点
        if (ti[u] > ti[rh] || (ti[u] == ti[rh] && u > rh)) {
            rh = u;
        }
        
        // 遍历所有相邻顶点
        for (int v : ra[u]) {
            if (ti[v] == -1) { // 如果未访问过
                ti[v] = ti[u] + 1;
                q.push(v);
            }
        }
    }
    return rh;
}

// 函数：co (calculate distances) - 通过BFS计算从起点到所有顶点的距离
// 参数：
//   ar: 起点
//   n: 顶点总数
// 返回值：vector<int>，其中ti[i]表示顶点i到起点ar的距离
vector<int> co(int ar, int n) {
    vector<int> ti(n+1, -1); // 距离数组，初始为-1
    queue<int> q;
    q.push(ar);
    ti[ar] = 2; // 从2开始计数，避免与初始值混淆
    
    while (!q.empty()) {
        int u = q.front(); q.pop();
        for (int v : ra[u]) {
            if (ti[v] == -1) {
                ti[v] = ti[u] + 1; // 距离递增
                q.push(v);
            }
        }
    }
    return ti;
}

int main() {
    int n;
    cin >> n;
    ra.resize(n+1);
    
    // 读入树的边，构建邻接表
    for (int i = 0; i < n-1; i++) {
        int a, b;
        cin >> a >> b;
        ra[a].push_back(b);
        ra[b].push_back(a);
    }
    
    // 步骤1：找到树的直径的两个端点U和V
    // 第一次BFS：从任意点(1)出发，找到最远点U
    int U = hf(1, n);
    // 第二次BFS：从U出发，找到最远点V，则U-V就是树的直径
    int V = hf(U, n);
    
    // 步骤2：分别计算从U和V到所有顶点的距离
    vector<int> si = co(U, n); // si[i]: 顶点i到U的距离
    vector<int> i = co(V, n);  // i[i]: 顶点i到V的距离
    
    // 步骤3：对于每个顶点v，找到距离它最远的顶点
    for (int v = 1; v <= n; v++) {
        if (v == U) {
            // 如果v就是U，那么距离它最远的顶点一定是V
            cout << V << '\n';
        } else if (v == V) {
            // 如果v就是V，那么距离它最远的顶点一定是U
            cout << U << '\n';
        } else {
            // 对于其他顶点v：
            // - 如果v到U的距离 > 到V的距离，则离v最远的是U
            // - 如果v到V的距离 > 到U的距离，则离v最远的是V
            // - 如果距离相等，选择U和V中编号较大的
            if (si[v] > i[v]) {
                cout << U << '\n';
            } else if (i[v] > si[v]) {
                cout << V << '\n';
            } else {
                cout << max(U, V) << '\n';
            }
        }
    }
    
    return 0;
}
```

```

---

### 题解 8：题解：AT_abc428_e [ABC428E] Farthest Vertex

- 作者：Exscallop64_（UID 732034）
- 发布时间：2025-10-19 12:32
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/w3nco2ir

## 题目简述

给定一棵 $n$ 个节点的树，对于每个 $u=1,2,3,\dots,n$，求树上与 $u$ 距离最远的点的编号，若有多个输出编号最大的，定义 $x,y$ 之间的距离为 $x$ 到 $y$ 的简单路径上的边数。

## 思路

[几乎一模一样的题](https://vjudge.net/problem/CSES-1132)。

显然换根 DP，若只算最远距离，先以 $1$ 为根树上 DP，令 $dp_{u,0}$ 为 $u$ 到 $u$ 子树内的最远距离，$dp_{u,1}$ 为次远，转移维护最大次大就行。

然后考虑换根，记 $c_i$ 表示 $i$ 的父亲子树对其的贡献，对于当前节点 $u$ 换根至儿子节点 $v$，则 $v$ 的答案 $ans_v = \max(dp_{v,0},c_v)$。

如何计算 $c_v$？将 $v$ 的父亲子树氛围两部分讨论。

+ 不包括 $v$ 的兄弟节点的部分，则此部分贡献为 $c_u$。

+ 剩余 $v$ 的兄弟节点对其的贡献，若 $dp_{v,0} + 1$ 为 $dp_{u,0}$，则贡献取次大值 $dp_{u,1}$，否则取 $dp_{u,0}$。

$c_v$ 取上述两种情况的 $\max$ 即可，最后记得算上 $(u,v)$ 这条边，长度加 $1$。

至于最远距离对应的节点编号，顺便记录下就行，用 `pair` 可以方便地实现。

## 复杂度分析

+ 时间复杂度：$O(n)$。

+ 空间复杂度：$O(n)$。

```cpp
#include<bits/stdc++.h>

using namespace std;
using pii = pair<int, int>;

const int MAXN = 5e5 + 5;

int n;
pii ans[MAXN], dp[MAXN][2];
vector<int> G[MAXN];

void init(int u, int fa){
  dp[u][0] = {0, u}, dp[u][1] = {0, u};
  for(int v : G[u]){
    if(v != fa){
      init(v, u);
      pii x = {dp[v][0].first + 1, dp[v][0].second};
      dp[u][0] = max(x, dp[u][0]);
    }
  }
  for(int v : G[u]){
    if(v != fa){
      pii x = {dp[v][0].first + 1, dp[v][0].second};
      if(x != dp[u][0]) dp[u][1] = max(dp[u][1], x);
    }
  }
}

void dfs(int u, int fa, pii ans_fa){
  ans[u] = max(dp[u][0], ans_fa);
  for(int v : G[u]){
    if(v != fa){
      pii ans_son, x = {dp[v][0].first + 1, dp[v][0].second};
      if(x == dp[u][0]) ans_son = dp[u][1];
      else ans_son = dp[u][0];
      pii c = max(ans_son, ans_fa);
      dfs(v, u, {c.first + 1, c.second});
    }
  }
}

int main(){
  ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
  cin >> n;
  for(int i = 1, u, v; i < n; i++){
    cin >> u >> v;
    G[u].push_back(v);
    G[v].push_back(u);
  }
  init(1, 0);
  dfs(1, 0, {0, 0});
  for(int i = 1; i <= n; i++){
    cout << ans[i].second << '\n';
  }
  return 0;
}
``````
> AtCoder 出板题有意思吗？AtCoder 出板题有意思吗？AtCoder 出板题有意思吗？

---

### 题解 9：题解：AT_abc428_e [ABC428E] Farthest Vertex

- 作者：xiaoyin2011（UID 377258）
- 发布时间：2025-10-18 22:08
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/1t1e3amc

## AT_abc428_e [ABC428E] 最远的点 题解

[题目链接](https://www.luogu.com.cn/problem/AT_abc428_e)

### 题目大意

给出一个 $N$ 个点的树，对于每个点 $i$，找到与它距离最大的点的编号，如有多个距离相同，输出编号最大的一个。

一条路径的长度是其经过的边的数量。

$N \le 5 \times 10^5$。

### 思路及实现

~~比起前面两题，这题反而显得有些简单了。~~

我们可以通过 $O(N)$ 的 DFS 或 BFS 求出每个点距离一个点的距离，并知道距离这个点的最远的点。但是对于每个 $i$ 都进行一次的复杂度是不可接受的。

因为这种方法在一般的图上都可以使用，考虑在树上的特殊性质能否简化这一过程。

---

树的直径是树中长度最长的一条路径。显然可能有多个。

这里我们抛出一个结论：**对于任意顶点，距离它最远的顶点一定是直径的两个端点之一**。

这个结论如何证明呢？我们采用反证法。

**在树中，任意两条直径必定至少有一个公共顶点**。

若两条直径不相交，设它们是从 $u$ 开始到 $v$ 和 $x$ 到 $y$ 的两条直径。因为树一定连通，在直径一一定存在一点 $a$ 与直径二上一点 $b$ 有路径相连。故更长的路径就产生了。从 $u$ 或 $v$ 到 $a$，再从 $a$ 到 $b$，最后从 $b$ 到 $x$ 或 $y$，一定比原来的直径更长。故原命题成立。

接下来，试图证明上述的总结论。

情况一，**如果顶点 $p$ 在直径 $u$ 到 $v$ 上**。

则 $p$ 到 $u$ 或 $p$ 到 $v$ 的路径总有一条是从 $p$ 开始的最长路径。否则如果有 $p$ 到 $c$ 长于两者，可以由 $c$ 经 $p$ 到 $u$ 或 $v$ 产生更长的路径取代直径。故情况一时结论必须成立。

情况二，**如果顶点 $p$ 不在直径 $u$ 到 $v$ 上**。

设 $p$ 到 $c$ 的路径更长。寻找 $p$ 到 $c$ 和 $p$ 到 $u$ 路径的分叉点 $q$，$q$ 到 $c$ 长于 $q$ 到 $u$，则从 $c$ 到直径上的某一点的最短路径长于从这点到 $u$ 的距离。故存在更长路径。对于 $v$ 也同样成立。

---

这样，上述结论成立。现在我们可以通过 DFS 求得树的直径，并且在选择端点上有些讲究。应当选择编号尽可能大的两个点，以在和其他点距离相等时更优。最后，对于每个点判断到这两点的距离，若相等，取两点中编号大者。

### AC Code

```cpp
#include <bits/stdc++.h>
using namespace std;
int N, A, B;
vector<int> e[500005];
int p1, p2, maxx;
int dis0[500005], dis1[500005], dis2[500005];
void dfs(int u, int fa)
{
	dis0[u] = dis0[fa] + 1;
	for (int i = 0; i < e[u].size(); i++)
		if (e[u][i] != fa)
			dfs(e[u][i], u);
}
void bfs(int u, int *dis)
{
	queue<int> q;
	q.push(u);
	dis[u] = 0;
	while (!q.empty())
	{
		int u = q.front(); q.pop();
		for (int i = 0; i < e[u].size(); i++)
		{
			if (dis[e[u][i]] >= 0) continue;
			dis[e[u][i]] = dis[u] + 1;
			q.push(e[u][i]);
		}
	}
}
int main()
{
	scanf("%d", &N);
	for (int i = 1; i <= N - 1; i++)
	{
		scanf("%d%d", &A, &B);
		e[A].push_back(B);
		e[B].push_back(A);
	}
	dfs(1, 0);
	for (int i = 1; i <= N; i++)
		if (dis0[i] >= maxx)
		{
			maxx = dis0[i];
			p1 = i;
		}
	dfs(p1, 0); maxx = 0;
	for (int i = 1; i <= N; i++)
		if (dis0[i] >= maxx)
		{
			maxx = dis0[i];
			p2 = i;
		}
	memset(dis1, 0x80, sizeof(dis1));
	memset(dis2, 0x80, sizeof(dis2));
	bfs(p1, dis1);
	bfs(p2, dis2);
	for (int i = 1; i <= N; i++)
	{
		if (dis1[i] < dis2[i]) printf("%d\n", p2);
		else if (dis1[i] > dis2[i]) printf("%d\n", p1);
		else printf("%d\n", max(p1, p2));
	}
	return 0;
}
```

---

### 题解 10：题解：AT_abc428_e [ABC428E] Farthest Vertex

- 作者：include13_fAKe（UID 490484）
- 发布时间：2025-10-19 15:13
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/0q02hq3t

葬送整场比赛的题。看不懂直径的做法，来一个**子树合并+换根**的做法。

首先考虑处理出每一个子树 $u$ 内深度前两大的点，要求它们分别属于子树 $v_1$ 和 $v_2$ 内（$v_1$ 和 $v_2$ 均为 $u$ 的直接儿子，且 $v_1\neq v_2$）。记录它们所在的子树、它们本身的编号、距离。

定义 $outmax_u$（以下简称 $omx_u$）代表子树 $u$ 以外的最远点距。从 $fa_u$ 转移过来。在转移时距离要 $+1$。注意也要比较 $fa_{fa_u}$ 的传递效果。这时记录两个就起到作用了，要判断自己所在的子树是否是第一大的。同样既要比距离，也要比点号大小

全程都要注意比较节点编号大小，这题我就死在 $omx$ 没比较上。

时间复杂度 $O(n)$。

```cpp
#include<bits/stdc++.h>
#define int long long
#define mp(a,b) make_pair(a,b)
using namespace std;

const int N=1e6+15;
vector<int> g[N];
int n;

int fa[N];
int max1[N],max1_1[N],max1_[N];	//代表第一大的
int max2[N],max2_2[N],max2_[N];	//第二大  
//分别是距离、点号、来源子树  
void dfs(int u){
	max1[u]=0,max1_1[u]=u,max1_[u]=u;
	for(int i=0;i<g[u].size();i++){
		int v=g[u][i];
		if(fa[u]==v)	continue; 
		fa[v]=u;
		dfs(v);
		if(max1[v]+1>max1[u]||(max1[v]+1==max1[u]&&max1_1[v]>max1_1[u])){
			max2[u]=max1[u];
			max2_2[u]=max1_1[u],max2_[u]=max1_[u];
			max1[u]=max1[v]+1,max1_1[u]=max1_1[v],max1_[u]=v;
		}
		else if(max1[v]+1>max2[u]||(max1[v]+1==max2[u]&&max1_1[v]>max2_2[u])){
			max2[u]=max1[v]+1,max2_2[u]=max1_1[v],max2_[u]=v; 
		}
	} 
}
int omx[N];	//代表外面的最大距离 
int omx1[N];	//外面的最大点号  
void dfs2(int u){
	for(int i=0;i<g[u].size();i++){
		int v=g[u][i];
		if(fa[u]==v){
			//就要处理在 v 的情况 
//			for(int j=0;j<g[v].size();j++){
//				int v1=g[v][j];
//				if(fa[v]==v1)	continue;
//				if(v1!=u){
//					if(max1[u])
//				}
//			} 
			if(max1_[v]==u){
				//代表是它的最大儿子 
				omx[u]=max2[v]+1;
				omx1[u]=max2_2[v]; 
			}
			else{
				omx[u]=max1[v]+1;
				omx1[u]=max1_1[v];
			}
			if(omx[v]+1>omx[u]||(omx[v]+1==omx[u]&&omx1[v]>omx1[u])){
				omx[u]=omx[v]+1;
				omx1[u]=omx1[v];
			}
		} 
	}
	for(int i=0;i<g[u].size();i++){
		int v=g[u][i];
		if(fa[u]==v)	continue;
		dfs2(v);
	}
}
signed main(){
	cin>>n;
	for(int i=1;i<n;i++){
		int u,v;
		cin>>u>>v;
		g[u].push_back(v),g[v].push_back(u);
	}
	//对于最大点要维护的信息有：来源子树、点号 还有长度  
	dfs(1); 
	dfs2(1); 
	for(int i=1;i<=n;i++){
//		cout<<'#'<<i<<' '<<max1[i]<<' '<<max1_1[i]<<' '<<max1_[i]<<'|'<<max2[i]<<' '<<max2_2[i]<<' '<<max2_[i]<<'|'<<omx[i]<<' '<<omx1[i]<<endl;
		if((max1[i]>omx[i])||(max1[i]==omx[i]&&max1_1[i]>omx1[i])){
			cout<<max1_1[i]<<endl;
		}
		else cout<<omx1[i]<<endl;
	}
	cout<<endl;
}
```

---

### 题解 11：题解：AT_abc428_e [ABC428E] Farthest Vertex

- 作者：_zhangcx（UID 1651763）
- 发布时间：2025-10-19 10:20
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/9eoqsg5q

题意：给定一棵树，对于每个点找到距离它最远的那个点。

由于最近刚学完点分治，决定由点分治的思路做，时间复杂度 $O(N \log N)$，稍劣，~~但数组开小了吃了两发罚时~~。

一个 naive 的想法是对于每个 $u$ 枚举 $v$ 并计算距离，然后取距离最小的点，这其实相当于一种找链的操作。

于是想到点分治。考虑对于一个根为 $rt$ 的树，$rt$ 为重心（保证复杂度），$rt$ 的儿子分别为 $s_1$ 到 $s_t$，每次统计经过 $rt$ 的所有链对答案的影响，不经过 $rt$ 的链递归处理。

具体地，设节点 $x$ 深度为 $dep_x$，维护一个最大深度节点 $u$。每次遍历子树 $s_i$ 中的所有节点，每次枚举到 $v$ 就尝试用距离为 $dep_u + dep_v$ 的 $u$ 更新 $v$ 的答案，用距离为$dep_u + dep_v$ 的 $v$ 更新 $u$ 的答案；枚举完一整个子树后再统一更新 $u$（这样才能保证链的两端不会同时在一棵子树内）。特殊考虑根节点 $rt$，最后要用距离为 $dep_u$ 的 $u$ 更新 $rt$ 的答案。

注意要正着处理一遍，倒着再处理一遍，才能处理到所有链。

[1000多ms，有点慢](https://atcoder.jp/contests/abc428/submissions/70265098)

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 5e5 + 5;
using pii = pair<int, int>;
int n;
vector<int> G[N];
int del[N], siz[N], rt, mxs[N], all;
pii ans[N];
void getrt(int u, int ufa) {
    mxs[u] = 0, siz[u] = 1;
    for (int v : G[u]) if (!del[v] && v != ufa)
        getrt(v, u), siz[u] += siz[v], mxs[u] = max(mxs[u], siz[v]);
    mxs[u] = max(mxs[u], all - siz[u]);
    if (mxs[rt] > mxs[u]) rt = u;
}
vector<int> ad; pii mxd;
int dep[N];
ostream &operator<<(ostream &os, const pii &x) { return os << "(" << x.first << "," << x.second << ")"; }
void calcdep(int u, int ufa) {
    ad.push_back(u);
    int tmp = mxd.first + dep[u];
    ans[u] = max(ans[u], pii{tmp, mxd.second});
    ans[mxd.second] = max(ans[mxd.second], pii{tmp, u});
    for (int v : G[u]) if (!del[v] && v != ufa) {
        dep[v] = dep[u] + 1;
        calcdep(v, u);
    }
}
void solve(int u) {
    rt = 0, all = siz[u], getrt(u, 0), u = rt;
    del[u] = 1, dep[u] = 0;
    mxd = {0, u};
    for (int v : G[u]) if (!del[v]) {
        ad.clear(), dep[v] = 1, calcdep(v, u);
        for (int x : ad) mxd = max(mxd, pii{dep[x], x});
    }
    ans[u] = max(ans[u], mxd);
    mxd = {0, u};
    reverse(G[u].begin(), G[u].end());
    for (int v : G[u]) if (!del[v]) {
        ad.clear(), dep[v] = 1, calcdep(v, u);
        for (int x : ad) mxd = max(mxd, pii{dep[x], x});
    }
    ans[u] = max(ans[u], mxd);
    for (int v : G[u]) if (!del[v]) solve(v);
}

int main() {
    ios::sync_with_stdio(0), cin.tie(0);
    cin >> n;
    for (int i = 2; i <= n; i++) {
        int u, v; cin >> u >> v;
        G[u].push_back(v), G[v].push_back(u);
    }
    mxs[0] = n; getrt(1, 0);
    solve(1);
    for (int i = 1; i <= n; i++) cout << ans[i].second << '\n';
    return 0;
}
```

---

### 题解 12：题解：AT_abc428_e [ABC428E] Farthest Vertex

- 作者：IcyDragon（UID 1178907）
- 发布时间：2025-10-19 09:43
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ysobknor

## 思路

显然在一棵树中，距离任意一个节点最远的节点一定是树的直径上的一个端点。

所以我们只需要两次 BFS 求出树的直径的两个端点，然后分别求出它们距离所有节点的距离（可以先用两次 BFS 求直径的端点，再用两次 BFS 求距离；也可在求直径的同时求出距离）。

我们设这两个端点为 $x,y$，节点 $u$ 与 $x,y$ 的距离分别为 $d_{0,u}$ 和 $d_{1,u}$。

则对于节点 $u$，距离它最远的节点为：

- 若 $d_{0,u} = d_{1,u}$，则为 $\max(x,y)$；
- 若 $d_{0,u} < d_{1,u}$，则为 $y$；
- 否则为 $x$。

## 代码

[AC 记录](https://atcoder.jp/contests/abc428/submissions/70264121)

```cpp
#include<iostream>
#include<utility>
#include<queue>
#include<vector>
#include<cstring>
using namespace std;

vector<int> E[500100];
int d[2][500100],f[500100],n;

int bfs(int s,int id){
	for(int i = 1; i <= n; i++){
		f[i] = 0;
		d[id][i] = 0x3f3f3f3f;
	}
	queue<pair<int,int>> q;
	q.push({s,0});
	d[id][s] = 0;
	f[s] = 1;
	while(!q.empty()){
		int u = q.front().first,w = q.front().second;
		q.pop();
		for(int v : E[u]){
			if(f[v]){
				continue;
			}
			f[v] = 1;
			d[id][v] = w+1;
			q.push({v,w+1});
		}
	}
	int u = s;
	for(int i = 1; i <= n; i++){
		if(d[id][u] <= d[id][i]){
			u = i;
		}
	}
	return u;
}

int main(){
	int u,v;
	cin>>n;
	for(int i = 1; i < n; i++){
		cin>>u>>v;
		E[u].push_back(v);
		E[v].push_back(u);
	}
	u = bfs(1,0);
	v = bfs(u,0);
	bfs(v,1);
	for(int i = 1; i <= n; i++){
		if(d[0][i] == d[1][i]){
			cout<<max(u,v);
		}
		else if(d[0][i] < d[1][i]){
			cout<<v;
		}
		else{
			cout<<u;
		}
		cout<<'\n';
	}
	return 0;
}
```

---

### 题解 13：题解：AT_abc428_e [ABC428E] Farthest Vertex

- 作者：He_Jie（UID 1165951）
- 发布时间：2025-12-19 21:28
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rijulfvy

看到这道题之后，没有楼上的思路，但是想到了一个比较奇怪的做法。这种做法并不是一个好做法（常数与时间复杂度大、码量大），写这个题解的意图是因为题解区里没有，所以记录一下。

---

## 思路分析

### 主要思路
首先考虑任意一个节点作为根节点。

找到与根节点符合条件的点 $k$（距离最大，相同则编号最大）。我们可以发现，除了在根节点到 $k$ 的路径上的根节点儿子节点的子树之外，其它所有点的答案都一定是 $k$。因此可以将这些点的答案都设为 $k$。

这是因为其它点与 $k$ 的距离一定更大，并且不会有其它与其距离相同的点序号更大（可以通过模拟理解）。

记录根节点到 $k$ 的路径上的点，然后去掉那些已经确定了答案的点，二分地找到这些点的中间点，将它作为新的根节点，重新进行此操作。直到所有的点都确定了答案。

### 正确性证明
这种做法的正确性在于每次操作之后，剩余还没有确定答案的部分一定构成一棵树，可以递归处理。

### 时间复杂度分析
- 确认点 $k$ 以及染色的时间复杂度是 $O(n)$
- 使用类似二分的方法用新的节点更新答案的时间复杂度是 $O(\log n)$
- 总时间复杂度为 $O(n \log n)$

## 代码实现

```cpp
#include <bits/stdc++.h>

using namespace std;

vector<vector<int>> adj;
vector<int> ans;
array<int, 2> res{};
vector<int> a;
int f;

// 深度优先搜索找到距离最远的点
void dfs(int u, int p, int d) {
    res = max(res, array<int, 2>{d, u});
    for (auto &v : adj[u]) {
        if (v == p) continue;
        dfs(v, u, d + 1);
    }
}

// 将子树中所有节点的答案设置为 d
void dfs1(int u, int p, int d){
    ans[u] = d;
    for (auto &v : adj[u]) {
        if (v == p) continue;
        dfs1(v, u, d);
    }
}

// 查找从 u 到 q 的路径，并处理可以确定答案的节点
bool find(int u, int p, int q){
    if (u == q) {
        if (!ans[u]) a.emplace_back(u);
        return true;
    }
    for (auto &v : adj[u]) {
        if (v == p) continue;
        if (find(v, u, q)) {
            if (!ans[u]) a.emplace_back(u);
            if (u == f) {
                ans[u] = q;
                for (auto &w : adj[u]) {
                    if (w != v) {
                        dfs1(w, u, q);
                    }
                }
            }
            return true;
        }
    }
    return false;
};

// 主要处理函数
void get(int root) {
    res = {0, 0};
    a.clear();
    f = root;

    dfs(root, -1, 0); // 找到距离最远的点 res[1]
    find(root, -1, res[1]); // 找到 root 与 res[1] 路径上的点，并对可以确认答案是 res[1] 的节点进行赋值

    if (a.size() == 1) return;
    get(a[a.size() - 1 >> 1]); // 递归处理剩余部分
}

int main()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;
    adj.resize(n + 1);
    ans.resize(n + 1);
    int u, v;
    for (int i = 1; i < n; i ++) {
        cin >> u >> v;
        adj[u].emplace_back(v);
        adj[v].emplace_back(u);
    }

    get(1);

    for (int i = 1; i <= n; i ++) {
        cout << ans[i] << '\n';
    }

    return 0;
}
```

## 算法说明
本算法采用分治思想，每次确定一部分节点的答案，然后递归处理剩余部分。通过不断选择路径的中点作为新的根节点，确保每次递归都能有效缩小问题规模。

---

### 题解 14：题解：AT_abc428_e [ABC428E] Farthest Vertex

- 作者：rain_cloud（UID 736486）
- 发布时间：2025-12-10 18:35
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/lz43o6xz

# solution

该题主要考查了树的直径相关内容。

首先树的直径有个性质，就是对于树上任意一个节点，距离它最远的点一定是直径的一个端点。也就是说对于每个点，可能的答案只有树的直径的两个端点。

知道了这个性质这个题就好做了。首先求出该树的直径的两端点，再从两端点分别跑一遍 bfs，把这两点距离树上其它点的距离，哪个端点与当前点的距离大就输出哪个。

# code

```cpp
#include<iostream>
#include<vector>
#include<queue>
#include<cstring>
using namespace std;
int n;
vector<int>g[500007];
int dept[500007],dis1[500007],dis2[500007];
void dfs(int now,int fa){
	dept[now]=dept[fa]+1;
	for(auto wx:g[now]){
		if(wx==fa) continue;
		dfs(wx,now);
	}
}
void bfs(int now){
	queue<int>q1;
	memset(dis1,-1,sizeof dis1);
	memset(dis2,-1,sizeof dis2);
	q1.push(now);
	dis1[now]=0;
	while(!q1.empty()){
		int x=q1.front();
		q1.pop();
		for(auto wx:g[x]){
			if(dis1[wx]==-1){
				dis1[wx]=dis1[x]+1;
				q1.push(wx);
			}
		}
	}
	int pts2=0;
	for(int i=1;i<=n;i++){
		if(dis1[pts2]<=dis1[i]) pts2=i;
	}
	q1.push(pts2);
	dis2[pts2]=0;
	while(!q1.empty()){
		int x=q1.front();
		q1.pop();
		for(auto wx:g[x]){
			if(dis2[wx]==-1){
				dis2[wx]=dis2[x]+1;
				q1.push(wx);
			}
		}
	}
	for(int i=1;i<=n;i++){
		if(dis1[i]>dis2[i]){
			cout<<now<<'\n';
		}else if(dis1[i]<dis2[i]){
			cout<<pts2<<'\n';
		}else{
			cout<<max(now,pts2)<<'\n';
		}
	}
}
int main(){
	cin>>n;
	for(int i=1;i<=n-1;i++){
		int x,y;
		cin>>x>>y;
		g[x].push_back(y);
		g[y].push_back(x);
	}
	dfs(1,0);
	int pts=0;
	for(int i=1;i<=n;i++){
		if(dept[i]>=dept[pts]){
			pts=i;
		}
	}
	bfs(pts);
	return 0;
}
```

---

### 题解 15：题解 [ABC428E] Farthest Vertex

- 作者：cjh20090318（UID 577880）
- 发布时间：2025-10-20 17:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ycdevznk

遇到这种问题我们就该直接大炮打蚊子。

这里提供一个没有思维难度的换根做法。

## 分析

从 $u$ 移动到其子节点 $v$ 中，$v$ 到所有点的距离和 $u$ 到所有点的距离有如下变化：

- $v$ 子树中的所有点（包括 $v$）距离减一。
- 非 $v$ 子树中的所有点距离加一。

将树的节点转化为 DFS 序解决问题，以上即为区间加、区间查询最大值，用线段树维护。

时间复杂度 $O(N \log N)$。

## 代码

```cpp
//the code is from chenjh
#include<bits/stdc++.h>
#define MAXN 500005
#define lson (rt<<1)
#define rson (rt<<1|1)
using namespace std;
typedef pair<int,int> PII;
using ci=const int;
int n;
int dep[MAXN],tot=0,in[MAXN],ou[MAXN],rev[MAXN];
vector<int> G[MAXN];
void dfs(ci u,ci FA){
	dep[u]=dep[FA]+1,rev[in[u]=++tot]=u;
	for(ci v:G[u])if(v!=FA) dfs(v,u); 
	ou[u]=tot;//获取子树 DFS 序区间。
}
int lz[MAXN<<2];
PII mx[MAXN<<2];
void bld(ci rt,ci l,ci r){
	if(l==r){mx[rt]=PII(dep[rev[l]],rev[l]);return;}//以深度（即到 1 的距离）为第一关键字，节点编号为第二关键字。
	int mid=(l+r)>>1;
	bld(lson,l,mid),bld(rson,mid+1,r);
	mx[rt]=max(mx[lson],mx[rson]);
}
void pd(ci rt){
	mx[lson].first+=lz[rt],lz[lson]+=lz[rt];
	mx[rson].first+=lz[rt],lz[rson]+=lz[rt];
	lz[rt]=0;
}
void add(ci rt,ci l,ci r,ci L,ci R,ci v){
	if(L>R) return;
	if(L<=l && r<=R){mx[rt].first+=v,lz[rt]+=v;return;}
	pd(rt);
	int mid=(l+r)>>1;
	if(L<=mid) add(lson,l,mid,L,R,v);
	if(mid<R) add(rson,mid+1,r,L,R,v);
	mx[rt]=max(mx[lson],mx[rson]);
}
int ans[MAXN];
void ga(ci u,ci FA){
	ans[u]=mx[1].second;//查询全局，直接调用线段树根节点。
	for(ci v:G[u])if(v!=FA){
		add(1,1,n,in[v],ou[v],-1),add(1,1,n,1,in[v]-1,1),add(1,1,n,ou[v]+1,n,1);//进行操作。
		ga(v,u);
		add(1,1,n,in[v],ou[v],1),add(1,1,n,1,in[v]-1,-1),add(1,1,n,ou[v]+1,n,-1);//撤销操作。
	}
}
int main(){
	scanf("%d",&n);
	for(int i=1,u,v;i<n;i++) scanf("%d%d",&u,&v),G[u].push_back(v),G[v].push_back(u);
	*dep=-1,dfs(1,0),bld(1,1,n),ga(1,0);
	for(int i=1;i<=n;i++) printf("%d\n",ans[i]);
	return 0;
}

```

---

### 题解 16：[ABC428E] Farthest Vertex

- 作者：XXh0919（UID 814145）
- 发布时间：2025-10-19 17:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/zu05d2e7

感觉 E<D，D 题调许久没整出来，看到 E 一眼就秒了。

### 题意

给定一棵树，询问你这棵树上的每个点离它最远的点是哪个，若距离相同就输出编号更大的那个。

### 解法

既然是最远，那么一定和树的直径有关系。所以我们可以先求出树的直径，找到直径的两个端点 $u$ 和 $v$，那么对于其他的点，它们到 $u$ 和 $v$ 的距离一定大于等于它们到非端点的点的距离（感性理解一下？）。所以我们分别以 $u$ 和 $v$ 为树根，找到每个节点到它们的距离，最后找到距离更大的就可以了。

有一个细节要注意，当距离相等时输出编号更大的点，所以我们找直径的时候要找编号更大的那个端点，查询的时候也是一样的。

具体可见代码。

### Code
```cpp
#include <bits/stdc++.h>
#define loop(i,a,b) for(int i=(a);~i;i=(b))
#define eb emplace_back
#define pb push_back
using namespace std;
typedef long long ll;
constexpr int N = 5e5 + 15;

int n, c, u, v;
int head[N], to[N << 1], nxt[N << 1], idx;
int dep[N];
int dis[N][2];

void add (int u, int v) {
	to[idx] = v;
	nxt[idx] = head[u];
	head[u] = idx ++;
}

void get (int u, int fa) {
	loop (i, head[u], nxt[i]) {
		int v = to[i];
		if (v == fa) continue;
		dep[v] = dep[u] + 1;
		if (dep[c] < dep[v]) c = v;
		else if (dep[c] == dep[v]) c = max (c, v);
		get (v, u);
	}
}

int main () {
	memset (head, -1, sizeof head);
	scanf ("%d", &n);
	for (int i = 1; i < n; ++ i) {
		int u, v;
		scanf ("%d%d", &u, &v);
		add (u, v);
		add (v, u);
	}
	get (1, 0);
	u = c;
	dep[c] = 0;
	get (c, 0);
	for (int i = 1; i <= n; ++ i) dis[i][0] = dep[i];//从 u 出发到每个点距离 
	v = c;
	dep[c] = 0;
	get (c, 0);
	for (int i = 1; i <= n; ++ i) dis[i][1] = dep[i];//从 v 出发到每个点距离 
	for (int i = 1; i <= n; ++ i) {
		if (dis[i][0] < dis[i][1]) printf ("%d\n", v);
		else if (dis[i][0] > dis[i][1]) printf ("%d\n", u);
		else printf ("%d\n", max (u, v));
	}
	return 0;
}
```
::::

---

### 题解 17：题解：AT_abc428_e [ABC428E] Farthest Vertex

- 作者：hlw7902（UID 970712）
- 发布时间：2025-10-19 10:15
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/esw15e96

### 题意简述
有一棵 $N$ 个顶点的树，顶点编号 $A_i$ 从 $1$ 到 $N$。对于每个 $i=1,2,\dots,N$，找出离 $A_i$ 最远的点中编号最大的（最远指简单路径最长）。

### 分析与思路

这是一道比较板的题，考查[树的直径](https://oi-wiki.org/graph/tree-diameter/)。

首先，我们发现：对于每个点，答案一定是树的**两端编号最大**的直径的两端点的其中之一。可以利用**反证法**证明：假如答案不是树的直径的两端点之一，那么存在某个点到目标点的距离更长，则原直径就不是树的直径了，显然**矛盾**。

因此，只需要找出树的直径中两端点编号最大的，再以两端点为起点，分别计算它们到其他点的长度，就可以了。

求树的直径，可以用 $2$ 次 DFS 或者 DP，笔者采用的是前者。计算长度直接 DFS 即可。

时间复杂度 $\Omicron(N)$，可以通过，且效率极高。

附上 AC Code。
### AC Code
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=5e5+10;
int n,dismin[N],dismax[N],zja,zjb,dismaxx;
vector<int> vec[N]; 
void dfs1(int u,int fa,int dis){//两次DFS找直径 
	if(dis>dismaxx){
		dismaxx=dis;
		zja=u;
	}
	else if(dis==dismaxx){
		zja=max(zja,u);//一定找两端最大的直径 
	}
	for(int i:vec[u]){
		if(i==fa)continue;
		dfs1(i,u,dis+1); 
	}
}
void dfs21(int u,int fa,int dis){//查找较小点的距离 
	dismin[u]=dis;
	for(int i:vec[u]){
		if(i==fa)continue;
		dfs21(i,u,dis+1); 
	}
}
void dfs22(int u,int fa,int dis){//查找较大点的距离 
	dismax[u]=dis;
	for(int i:vec[u]){
		if(i==fa)continue;
		dfs22(i,u,dis+1); 
	}
}
int main(){
	cin>>n;
	for(int i=1;i<n;i++){
		int u,v;cin>>u>>v;
		vec[v].push_back(u);
		vec[u].push_back(v); 
	}
	dfs1(1,0,0);
	zjb=zja;
	zja=dismaxx=0;
	dfs1(zjb,0,0);
	if(zja>zjb)swap(zja,zjb);//zja为小点，zjb为大点 
	dfs21(zja,0,0);
	dfs22(zjb,0,0);
	for(int i=1;i<=n;i++){
		if(dismin[i]<=dismax[i])cout<<zjb<<"\n";
		else cout<<zja<<"\n";
	}
    return 0;
}

```

---

### 题解 18：题解：AT_abc428_e [ABC428E] Farthest Vertex

- 作者：AKCoder（UID 1753377）
- 发布时间：2025-10-19 14:00
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/142x5mjk

~~呃呃呃，此次比赛 E 题是不是太水了啊！~~

想做这道题，首先要知道两件事：

- 树上路径是唯一的。
- 对于树中的任意一点，距离它最远的点一定是直径的两个端点之一。

那么知道这两件事，我们可以用两次 dfs 来求直径，再求从这个点到直径两端的距离，求一个最小值即可。

注意：编号最大的顶点。

**[代码](https://atcoder.jp/contests/abc428/submissions/70256299)**

---

### 题解 19：题解：AT_abc428_e [ABC428E] Farthest Vertex

- 作者：five_rice_water（UID 901471）
- 发布时间：2025-10-20 15:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/10vpofsh

这道题有两种做法。

众所周知，树上距离每个点最远的点一定在直径上。所以我们似乎可以维护两个端点最大的直径然后看哪个更近就行了。

此篇题解介绍另一种方法，树上 dp。

我们设 $f_x$ 表示 $x$ 为根的子树里，最远的点到 $x$ 的距离。

$g_x$ 表示 $x$ 为根的子树里，最远的点的最大编号。

更新这两个数组就很简单了。$g_x = \max\limits_{v\in son_x \& f_v+1\ge f_x} g_v$，$f_x = \max\limits_{v\in son_x} f_v+1$。 

初始 $g_x = x$，$f_x = 0$。

但是这样我们只得到了子树中的答案，事实上最远的点可能在子树外。

所以我们还需要计算子树外的答案。

记 $F_x$ 表示子树外最远点到 $x$ 的距离，$G_x$ 表示子树外最远点的编号最大值。

对于一个点 $v$，他的答案可以通过兄弟节点的 $f_i+2$ 进行更新，也可以通过父亲节点的 $F_x+1$ 进行更新。

具体实现的时候可以用一个 set，把这两个信息全部丢到 set 里，算答案的时候算到自己就把自己从 set 里面删掉即可。

```c++
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define endl "\n"
const int N = 5e5+5;
int n,f[N],g[N],F[N],G[N];
vector<int>e[N];
struct node{
    int val,id,x;
    friend bool operator <(node a,node b){
        if(a.val==b.val) return a.id>b.id;
        else return a.val>b.val;
    }
};

void dfs(int x,int fa){
    f[x] = 0, g[x] = x;
    F[x] = 0, G[x] = x;
    for(int i = 0; i<e[x].size(); i++){
        int v = e[x][i];
        if(v==fa) continue;
        dfs(v,x);
        if(f[v]+1==f[x]){
            g[x] = max(g[x],g[v]);
        } else if(f[v]+1>f[x]){
            f[x] = f[v]+1;
            g[x] = g[v];
        }
    }
}
void dfs2(int x,int fa){
    set<node>S;
    int son = 0;
    for(int i = 0; i<e[x].size(); i++){
        int v = e[x][i];
        if(v==fa) continue;
        S.insert({f[v]+2,g[v],v});
        son++;
    }
    if(son==0) return;
    S.insert({F[x]+1,G[x],x});
    for(int i = 0; i<e[x].size(); i++){
        int v = e[x][i];
        if(v==fa) continue;
        S.erase({f[v]+2,g[v],v});
        node tmp = *S.begin();
        F[v] = tmp.val;
        G[v] = tmp.id;
        dfs2(v,x);
        S.insert({f[v]+2,g[v],v});
    }
}
void Main(){
    cin>>n;
    for(int i = 1; i<n; i++){
        int x,y;
        cin>>x>>y;
        e[x].push_back(y);
        e[y].push_back(x);
    }
    dfs(1,0);
    dfs2(1,0);
    for(int i = 1;i<=n; i++){
        if(F[i]>f[i]) cout<<G[i]<<endl;
        else if(F[i]<f[i]) cout<<g[i]<<endl;
        else cout<<max(g[i],G[i])<<endl;
    }
}
signed main(){
    int T = 1;
    while(T--){
        Main();
    }
    return 0;
}
```

---

### 题解 20：题解：AT_abc428_e [ABC428E] Farthest Vertex

- 作者：IGpig（UID 450233）
- 发布时间：2025-10-19 20:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/dljor88o

## ABC428E
### Solution 
这题放第五题是真的简单了。\
现在考虑四个点，$v,s,t,u$，这里 $v$ 是题目中的，$s,t$ 分别是树的直径的起点和终点，$u$ 是任意一点且 $u\neq s,u\neq t$。\
分类讨论一下：
- 如果 $v$ 在直径上，那么答案就是 $\max(dis(v,t),dis(v,t))$，如果存在 $u$ 是更长的，那么把 $v\rarr u$ 和直径的另一半拼起来一定比直径长，故不存在。
- 如果 $v$ 不在直径上，那么一定要先走到直径上，再以刚刚的情况考虑，如果不走到直径上而是走到 $u$，也就是说 $v\rarr u$ 的长度会大于 $\max(dis(x,t),dis(x,t))+dis(x,v)$ 其中 $x$ 是直径上一点，那么直径应该就是 $u\rarr t$ 或者 $u\rarr s$，故不成立。

意思就是一定要先走到直径上再走到端点上，上面只是严格的证明。\
记得选编号大的。

### Code
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=5e5+10;
int n,a,b,u1,u2;
int d[N],d1[N],d2[N];
vector<int> g[N];
queue<int> q;
void bfs(int s,int dis[]){
    memset(dis,-1,sizeof(d));
    dis[s]=0;
    while(!q.empty())q.pop();
    q.push(s);
    while(!q.empty()){
        int u=q.front();q.pop();
        for(int v:g[u])if(dis[v]==-1)dis[v]=dis[u]+1,q.push(v);
    }
}
int main(){
    cin>>n;
    for(int i=1;i<n;i++){
        cin>>a>>b;
        g[a].push_back(b);
        g[b].push_back(a);
    }
    bfs(1,d);
    u1=1;
    for(int i=2;i<=n;i++)if(d[i]>d[u1]||(d[i]==d[u1]&&i>u1))u1=i;
    bfs(u1,d1);
    u2=u1;
    for(int i=1;i<=n;i++)if(d1[i]>d1[u2]||(d1[i]==d1[u2]&&i>u2))u2=i;
    bfs(u2,d2);
    for(int i=1;i<=n;i++){
        if(d1[i]>d2[i])cout<<u1<<"\n";
        else if(d1[i]<d2[i])cout<<u2<<"\n";
        else cout<<max(u1,u2)<<"\n";
    }
    return 0;
}

```

---

### 题解 21：题解：AT_abc428_e [ABC428E] Farthest Vertex

- 作者：Debug618（UID 558147）
- 发布时间：2025-10-19 20:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/mi4e5w6o

## 思路

经典树论结论题。

结论：树上任意一点的最远点一定是任意一条直径的两端点之一。

~~严谨的证明就不给了，这里写不下~~

不过可以稍微思考一下。不妨让直径在某一端点是树的根，这时直径必然是根到某个叶子结点的路径。任选一点 $u$，假设距离 $u$ 的最远点是 $v$、直径两端点分别是根节点 $r$ 和某个叶子节点 $s$，$v \not= r$ 且 $v \not= s$。

如果 $u,v$ 的路径不走到 $r$ 或 $s$，可以在某一个点切换路径，向 $r$ 或 $s$ 走去。在切换之前，走的路是一样的；切换之后，在 $u,v$ lca 切换路径走直到走到直径上，继续走下去能得到的长度显然至少是直径的一半。而原路径换掉的那段（即 $u,v$ lca 到 $v$ 的路径）不可能长于直径的一半，否则从直径某点切换路径走到 $v$ 长于原本的直径，矛盾。于是，从 $u$ 走到直径某端点一定不会更劣。

图可以自己画一下，不能理解就多画几张。~~你问我为什么不画？绝对不是因为懒~~

然后就可以用这个结论写这道题了。可以先用两次 dfs 求出直径两端点，然后 lca 求两点间距离，取与直径两端点距离最大值即可。

注意题目要求的是在距离最大的情况下还要节点编号最大。那么可以在 dfs 时~~动动手脚~~，选择距离更大且端点编号尽量大的直径。

## Code

```cpp
#include <bits/stdc++.h>
using namespace std; 

vector<vector<int>> g; 
vector<int> deps; 
vector<vector<int>> fas; 

void dfs (int &res, int u, int fa = 0) { // dfs 求直径
	deps[u] = deps[fa] + 1; 
	if (deps[u] > deps[res] || deps[u] == deps[res] && u > res) res = u; 
    // 如果距离更长就更新最远点，如果距离不劣且编号更大也更新
	for (int v : g[u]) if (v != fa) dfs(res, v, u); 
}

void dfs_lca (int u = 1, int fa = 0) { // 预处理 lca
	fas[u][0] = fa; 
	deps[u] = deps[fa] + 1; 
	for (int i = 1; 1 << i <= deps[u]; i++) fas[u][i] = fas[fas[u][i - 1]][i - 1]; 
	for (int v : g[u]) if (v != fa) dfs_lca(v, u); 
}

int get_lca (int x, int y) { // 倍增求 lca
	if (deps[x] < deps[y]) swap(x, y); 
	while (deps[x] > deps[y]) {
		x = fas[x][(int) log2(deps[x] - deps[y])]; 
	}
	if (x == y) return x; 
	for (int i = log2(deps[x]); ~i; i--) {
		if (fas[x][i] != fas[y][i]) {
			x = fas[x][i]; 
			y = fas[y][i]; 
		}
	}
	return fas[x][0]; 
}

int get_dist (int x, int y) {
	return deps[x] + deps[y] - (deps[get_lca(x, y)] << 1); 
}

int main () {
	
	// freopen("std.in", "r", stdin); 
	// freopen("std.out", "w", stdout); 
	
	ios::sync_with_stdio(false); 
	cin.tie(nullptr); 
	
	int n, x, y; 
	cin >> n; 
	g.resize(n + 5); 
	fas.resize(n + 5, vector<int>(log2(n) + 5)); 
	deps.resize(n + 5); 
	for (int i = 1; i < n; i++) {
		cin >> x >> y; 
		g[x].emplace_back(y); 
		g[y].emplace_back(x); 
	}
	int px = 0, py = 0; 
	dfs(px, 1); 
	dfs(py, px); // 两次 dfs，求得端点编号最大的直径是 px->py
	dfs_lca(); 
	for (int i = 1; i <= n; i++) {
		int distx = get_dist(i, px), disty = get_dist(i, py), res; 
		if (distx > disty) res = px; // 选距离更长且端点编号尽量的大的
		else if (disty > distx) res = py; 
		else res = max(px, py); 
		cout << res << '\n'; 
	}
	return 0; 
}

```

---

### 题解 22：题解：AT_abc428_e [ABC428E] Farthest Vertex

- 作者：Network_Flow（UID 673517）
- 发布时间：2025-10-19 13:57
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/o3pgoyqi

题意简述：给定一棵树，求对于每个点 $i$，距离 $i$ 最远的点的编号，若有多个，输出最大的编号。

看到距离最远的，马上想到直径的两个端点。可以证明，距离最远的点一定是直径的端点之一。

::::info[粗略证明]
反证法，若直径的端点不是距离一个点最远的端点，则必定会有一个点到这个点，加上这个点其他出边可达的最远的点总长大于现有的直径，则这条路径不是直径，这个端点不是直径的端点。
::::

所以三遍 dfs 求出直径的两个端点，就满足了距离最远这个条件。

然后考虑编号最大。对于直径端点的选取，如果有多组点可以构成树的直径，那么一定取这几组中编号分别最大的两个点。这可以在 dfs 中顺便做完（如果存在 $d_x=d_y$ 且 $x>y$，则选 $x$）。而统计答案的时候，如果该点到两个直径端点的距离相等，则取这两个点中编号大的。

```cpp
#include <iostream>
#include <cstdio>
#define ll long long
#define N 500005
#define INF (ll)1e18
#define PII pair<ll, ll>
#define lowbit(x) x&(-x)

using namespace std;
inline ll rd(){
    ll res=0, f=1;
    char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-') f=-1;ch=getchar();}
    while(ch>='0'&&ch<='9') res=(res<<3)+(res<<1)+(ch^48), ch=getchar();
    return (f>0?res:-res);
}
ll n, head[N], tot, d[N], c, d1[N], st, ed;
struct Edge{
    ll to, nxt;
}e[N<<1];
void add(ll x, ll y){
    e[++tot].to=y, e[tot].nxt=head[x], head[x]=tot;
}
void dfs(ll x, ll fa){
    d[x]=d[fa]+1;
    for(int i=head[x]; i; i=e[i].nxt){
        ll y=e[i].to;
        if(y==fa) continue;
        dfs(y, x);
        if(d[y]>d[c]||(d[y]==d[c]&&y>c)) c=y; //求编号最大直径端点
    }
}
void dfs1(ll x, ll fa){
    d1[x]=d1[fa]+1;
    for(int i=head[x]; i; i=e[i].nxt){
        ll y=e[i].to;
        if(y==fa) continue;
        dfs1(y, x);
        if(d1[y]>d1[c]||(d1[y]==d1[c]&&y>c)) c=y;
    }
}
int main(){
    n=rd();
    for(int i=1; i<n; i++){
        ll u=rd(), v=rd();
        add(u, v), add(v, u);
    }
    dfs(1, 0);
    st=c, d[c]=0, dfs(c, 0);
    ed=c, dfs1(c, 0);
    for(int i=1; i<=n; i++){
        if(d[i]>d1[i]) printf("%lld\n", st);
        else if(d[i]==d1[i]) printf("%lld\n", max(st, ed)); //若相等取编号大的
        else printf("%lld\n", ed);
    }

    return 0;
}
```

---

### 题解 23：题解：AT_abc428_e [ABC428E] Farthest Vertex

- 作者：Camellia2025（UID 1039923）
- 发布时间：2025-10-19 11:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/oh6awyyi

给出一种比较暴力的解法吧。

首先我们发现每个点距离最大的点就是以那个点为根时的最大深度的点。

那么我们可以先暴力求出以一为根时，所有点的深度。

然后我们发现，如果原本以 $u$ 为根的点的深度，若要将它转为 $u$ 的儿子 $v$ 的点的深度，那么 $v$ 子树内的点的深度都减一，其余点的深度加一。

你可以想象一下，原本是 $u$ 为根，然后将他的儿子 $v$ 提根，相当于折一下，然后就是符合上述情况的。

然后又因为子树内的 $dfn$ 序是连续的，于是我们可以第一遍遍历时先将以一为根所有点的深度和 $dfn$ 求出来，然后用一个线段树维护每个点的深度值，第二遍遍历，每次要走到儿子的时候，就将深度值更新为以儿子为根时的深度值，然后答案就是以那个点为根时的最大深度值所在的最大点。

注意，要求的不是最大距离，而是其所在点，这里我在线段树上用了一个 $pos$ 维护。

### code

```
#include <bits/stdc++.h>
#define pb push_back
using namespace std;

const int N = 5e5 + 10;

vector <int> g[N];

int n, cnt, dep[N], dfn[N], mxdfn[N], id[N], ans[N];

struct SegmentTree {
	int t[N << 2], pos[N << 2], tag[N << 2];
	
	#define ls (p << 1)
	#define rs (p << 1 | 1)
	#define mid ((l + r) >> 1)
	
	inline void pushup (int p) {
		t[p] = max (t[ls], t[rs]);
		if (t[ls] == t[rs]) pos[p] = max (pos[ls], pos[rs]);
		else pos[p] = (t[ls] > t[rs] ? pos[ls] : pos[rs]);
	}
	
	inline void pushdown (int p) {
		if (tag[p]) t[ls] += tag[p], t[rs] += tag[p], tag[ls] += tag[p], tag[rs] += tag[p], tag[p] = 0;
	}
	
	void build (int p, int l, int r) {
		if (l == r) return t[p] = dep[id[l]], pos[p] = id[l], void ();
		build (ls, l, mid), build (rs, mid + 1, r), pushup (p);
	}
	
	void update (int p, int l, int r, int L, int R, int k) {
		if (L > R) return; 
		if (L <= l and r <= R) return t[p] += k, tag[p] += k, void ();
		pushdown (p);
		if (L <= mid) update (ls, l, mid, L, R, k);
		if (R > mid) update (rs, mid + 1, r, L, R, k);
		pushup (p);
	}
} seg;

void dfs1 (int u, int fa) {
	dep[u] = dep[fa] + 1, dfn[u] = mxdfn[u] = ++cnt, id[cnt] = u;
	for (int v : g[u])
		if (v != fa) dfs1 (v, u), mxdfn[u] = max (mxdfn[u], mxdfn[v]);
}

void dfs2 (int u, int fa) {
	ans[u] = seg.pos[1];
	for (int v : g[u]) 
		if (v != fa) {
			seg.update (1, 1, n, dfn[v], mxdfn[v], -1);
			seg.update (1, 1, n, 1, dfn[v] - 1, 1);
			seg.update (1, 1, n, mxdfn[v] + 1, n, 1);
			dfs2 (v, u);
			seg.update (1, 1, n, dfn[v], mxdfn[v], 1);
			seg.update (1, 1, n, 1, dfn[v] - 1, -1);
			seg.update (1, 1, n, mxdfn[v] + 1, n, -1); 
		}
}

int main () {
	cin >> n;
	for (int i = 1, u, v; i < n; i++) cin >> u >> v, g[u].pb (v), g[v].pb (u); 
	dfs1 (1, 0), seg.build (1, 1, n), dfs2 (1, 0);
	for (int i = 1; i <= n; i++) cout << ans[i] << endl;
	return 0;
}
```

---

### 题解 24：题解：AT_abc428_e [ABC428E] Farthest Vertex

- 作者：XVI_GR（UID 1059234）
- 发布时间：2025-10-19 08:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fzgzx9uq

## 思路


首先先求出树的直径上的两个端点，这样对于每个点，和它距离最长的必定是这两个点中的任意一个。


接下来，把每个点计算一下和这两个端点的距离，距离不同输出距离远的那个，否则输出编号大的那个。


AC 代码：


```cpp
#include<bits/stdc++.h>
#define int long long
#define db double
#define PII pair<int,int>
#define endl "\n"
using namespace std;
const int N=5e5+5;
const int INF=1e18;
const double EPS=1e-8;
const int MOD=998244353;
int n,dis1[N],dis2[N],c,dep[N],u,v,vis[N];
vector<int>g[N]; 
void dfs(int u,int fath){
	for(const auto &v:g[u]){
		if(v==fath)continue;
		dep[v]=dep[u]+1;
		if(dep[v]>dep[c])c=v;
		else if(dep[v]==dep[c])c=max(c,v);
		dfs(v,u);
	} 
}
void dijkstra1(int st){
	priority_queue<PII,vector<PII>,greater<PII>>que;
	for(int i=1;i<=n;i++){
		dis1[i]=INF;
		vis[i]=0;
	}
	que.push({0,st});
	dis1[st]=0;
	while(!que.empty()){
		PII nod=que.top();
		que.pop();
		int u=nod.second;
		if(vis[u])continue;
		vis[u]=1;
		for(auto v:g[u]){
			if(dis1[v]>dis1[u]+1){
				dis1[v]=dis1[u]+1;
				que.push({dis1[v],v});
			}
		}
	}
}
void dijkstra2(int st){
	priority_queue<PII,vector<PII>,greater<PII>>que;
	for(int i=1;i<=n;i++){
		dis2[i]=INF;
		vis[i]=0;
	}
	que.push({0,st});
	dis2[st]=0;
	while(!que.empty()){
		PII nod=que.top();
		que.pop();
		int u=nod.second;
		if(vis[u])continue;
		vis[u]=1;
		for(auto v:g[u]){
			if(dis2[v]>dis2[u]+1){
				dis2[v]=dis2[u]+1;
				que.push({dis2[v],v});
			}
		}
	}
}
void solve(){
	cin>>n;
	for(int i=1;i<n;i++){
		int u,v;
		cin>>u>>v;
		g[u].push_back(v);
		g[v].push_back(u);
	}
	dfs(1,0);
	u=c;
	dep[u]=0;
	dfs(c,0);
	v=c;
	dijkstra1(u);
	dijkstra2(v);//建议别用dijkstra，先求lca再算会更好
	for(int i=1;i<=n;i++){
		if(dis1[i]>dis2[i])cout<<u;
		else if(dis1[i]<dis2[i])cout<<v;
		else cout<<max(u,v);
		cout<<endl;
	}
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0); 
	int T=1;
//	cin>>T;
	while(T--)solve();
	return 0;
}
```

---

### 题解 25：题解：AT_abc428_e [ABC428E] Farthest Vertex

- 作者：yangzichen1203（UID 735509）
- 发布时间：2025-10-19 07:51
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/w8d0i23j

# Solution

考虑树上的直径，其中长度相同时取端点大的那一条。那么可以证明每一个节点的答案都是该直径的两个端点。那么我们只需计算每个节点到直径两端的距离，就做完了。

时间复杂度 $O(n)$，但我场上脑子一抽，写了一个 $O(n\log n)$ 也过了。两者区别在于求距离的方式。

# Code
```cpp
#include<bits/stdc++.h>
#define For(i,j,k) for(auto i=j;i<=k;i++)
#define dFor(i,j,k) for(auto i=j;i>=k;i--)
using namespace std;
#define MAXN 500005
int n,fa[MAXN][19];
vector<int> e[MAXN];
int dep[MAXN];
int LCA(int x,int y){
	if(dep[x]<dep[y]) swap(x,y);
	dFor(i,18,0){
		if(dep[fa[x][i]]>=dep[y]){
			x=fa[x][i];
		}
	}
	if(x==y) return x;
	dFor(i,18,0){
		if(fa[x][i]!=fa[y][i]){
			x=fa[x][i];y=fa[y][i];
		}
	}
	return fa[x][0];
}
bool flag=0;
void dfs(int x,int f){
	dep[x]=dep[f]+1;
	if(flag){
		fa[x][0]=f;
		For(i,1,18){
			fa[x][i]=fa[fa[x][i-1]][i-1];
		}
	}
	for(int y:e[x]){
		if(y!=f){
			dfs(y,x);
		}
	}
}
int dis(int x,int y){
	int l=LCA(x,y);
	return dep[x]+dep[y]-dep[l]*2+1;
}
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>n;
	For(i,1,n-1){
		int u,v;
		cin>>u>>v;
		e[u].push_back(v);
		e[v].push_back(u);
	}
	dfs(1,0);
	int l=0;
	For(i,1,n){
		if(dep[i]>=dep[l]){
			l=i;
		}
	}
	flag=1;
	dfs(l,0);
	int r=0;
	For(i,1,n){
		if(dep[i]>=dep[r]){
			r=i;
		}
	}
	if(l<r) swap(l,r);
	For(i,1,n){
		if(dis(i,l)>=dis(i,r)){
			cout<<l<<endl;
		}else{
			cout<<r<<endl;
		}
	}
	return 0;
}
```

---

### 题解 26：题解：AT_abc428_e [ABC428E] Farthest Vertex

- 作者：OneLeft（UID 574215）
- 发布时间：2025-10-19 10:03
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/eyryhhca

## 题意
给定一棵大小为 $n$ 的树，对于树上的每一个节点求与节点距离最远的节点编号，有多个距离相等则返回较大的那个。
## 解法
考虑树上动态规划，设 $f_{u,0/1}$ 为在以 $u$ 为根的子树中，离节点 $u$ 最远的节点的距离和编号，转移方程如下：
- 设 $v$ 为 $u$ 的子节点，若 $f_{v,0}+1>f_{u,0}$ 或 $f_{v,0}+1=f_{u,0}$ 且 $f_{v,1}>f_{u,1}$，则 $f_{u,0}\gets f_{v,0}+1$，$f_{u,1}\gets f_{v,1}$。

然后考虑换根即可。
## 代码
```cpp
#include<bits/stdc++.h>
#define mkp make_pair
using namespace std;
const int N=5e5+5;
vector<int>edge[N];
void build(int u,int v){edge[u].push_back(v);}
pair<int,int>f[N];
void get_f(int u,int fa)
{
    f[u]={0,u};
    for(int v:edge[u])
    {
        if(v==fa)continue;
        get_f(v,u);
        pair<int,int>tmp={f[v].first+1,f[v].second};
        if(f[u]<tmp)f[u]=tmp;
    }
}
int ans[N];
void get_ans(int u,int fa)
{
    f[u]={0,u};
    pair<int,int>maxn;
    for(int v:edge[u])
    {
        pair<int,int>tmp={f[v].first+1,f[v].second};
        if(tmp>f[u])maxn=f[u],f[u]=tmp;
        else if(tmp>maxn)maxn=tmp;
    }
    ans[u]=f[u].second;
    for(int v:edge[u])
    {
        if(v==fa)continue;
        pair<int,int>t=f[u],tmp={f[v].first+1,f[v].second};
        if(f[u]==tmp)f[u]=maxn;
        get_ans(v,u);
        f[u]=t;
    }
}
signed main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    int n;
    cin>>n;
    for(int i=1,u,v;i<n;i++)cin>>u>>v,build(u,v),build(v,u);
    get_f(1,0),get_ans(1,0);
    for(int i=1;i<=n;i++)cout<<ans[i]<<'\n';
    return 0;
}
```

---

