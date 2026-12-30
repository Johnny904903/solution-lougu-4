# AT_abc144_f [ABC144F] Fork in the Road

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc144_f

## 题目描述

有 $N$ 个房间和 $M$ 条只能单向通行的通道组成的洞窟。每个房间编号为 $1$ 到 $N$。

高桥君现在在房间 $1$，房间 $N$ 是出口。第 $i$ 条通道连接房间 $s_i$ 和房间 $t_i$（$s_i < t_i$），只能从房间 $s_i$ 走向房间 $t_i$。已知除了房间 $N$ 以外，每个房间至少有一条出发的通道。

高桥君尝试从洞窟中逃脱。每当他到达一个房间时（开始时视为到达房间 $1$），他会等概率随机选择一条从该房间出发的通道前进。

高桥君的朋友青木君可以在高桥君从房间 $1$ 出发前，选择封锁一条通道（也可以什么都不做）。但不能封锁导致高桥君无法到达房间 $N$ 的通道。

设高桥君到达房间 $N$ 前经过的通道数的期望为 $E$。请你求出青木君在使 $E$ 最小化的情况下，$E$ 的值。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $M$  
> $s_1$ $t_1$  
> $s_2$ $t_2$  
> $\vdots$  
> $s_M$ $t_M$

## 输出格式

输出青木君在使 $E$ 最小化的情况下，$E$ 的值。  
当你的输出与标准答案的绝对误差或相对误差不超过 $10^{-6}$ 时，将被判定为正确。

## 样例

### 样例输入 #1

```text
4 6
1 4
2 3
1 3
1 2
3 4
2 4
```

### 样例输出 #1

```text
1.5000000000
```

### 样例输入 #2

```text
3 2
1 2
2 3
```

### 样例输出 #2

```text
2.0000000000
```

### 样例输入 #3

```text
10 33
3 7
5 10
8 9
1 10
4 6
2 5
1 7
6 10
1 4
1 3
8 10
1 5
2 6
6 9
5 6
5 8
3 6
4 8
2 7
2 9
6 7
1 2
5 9
6 8
9 10
3 9
7 8
4 5
2 10
5 7
3 5
4 7
4 9
```

### 样例输出 #3

```text
3.0133333333
```

## 提示

## 限制条件

- $2 \leq N \leq 600$
- $N-1 \leq M \leq \frac{N(N-1)}{2}$
- $s_i < t_i$
- 对于 $i \neq j$，$(s_i, t_i) \neq (s_j, t_j)$（2021-11-23 补充）
- 对于任意 $v = 1, 2, \ldots, N-1$，存在某个 $i$ 使得 $v = s_i$

## 样例解释 1

如果青木君封锁了从房间 $1$ 到房间 $2$ 的通道，高桥君有 $\frac{1}{2}$ 的概率走 `1` → `3` → `4`，有 $\frac{1}{2}$ 的概率走 `1` → `4`。此时 $E = 1.5$，这是 $E$ 能取得的最小值。

## 样例解释 2

无论封锁哪条通道，高桥君都无法到达房间 $N$，因此青木君不能封锁任何通道。

由 ChatGPT 4.1 翻译

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：ABC144题解

- 作者：IsaacX（UID 631576）
- 发布时间：2023-06-07 18:26
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/tzuqvuz8

# [Fork in the Road](https://www.luogu.com.cn/problem/AT_abc144_f)
update in 2024.5.14：感觉一年前的自己太 naive 了，过来补充一下。
## 思路
首先，题目中 “$s_i<t_i$” 告诉我们图是一个 DAG。

考虑不删边的情况，设 $f_u$ 表示从 $u$ 走到 $n$ 的期望步数，就是 DAG 上随机游走。显然有： 
$$f_u= \frac{\sum f_{to}}{out_u}+1$$
如果暴力枚举删除哪一条边，复杂度 $\mathcal{O}(M^2)$ ，考虑优化。

结论：对于一个点，应该把它连接**期望值最大**的点对应的边删掉。

口胡证明：考虑删除一条边 $(u,v)$ 对 $f$ 的影响。显然 $f$ 值会产生变化的的点集为 $u$ 和 $u$ 的前驱，即**能到达 $u$ 的点集**。分类讨论：

- 对于 $u$，$f_u$ 的变化为 $\frac{\sum f_{to}}{out_u}+1\rightarrow\frac{\sum\limits_{to\neq v}f_{to}}{out_u-1}+1$。分母是固定的，$f_v$ 越大，$\sum\limits_{to\neq v}f_{to}$ 越小，$f_u$ 越小。

- 对于 $u$ 的前驱 $pre$，$f_{pre}$ 的转移和转移系数完全不变，所以 $f_u$ 越小，$f_{pre}$ 越小。

综上，对于一个点 $u$，$f_v$ 越大，$f_1$ 也就是答案越小。

那么解法就出来了：先跑一遍 dp，枚举每个点 $u$，找到 $u$ 的 $f$ 值最大的后继 $v$，删除 $(u,v)$ 后再跑一遍 dp。 

注意：不能删除一条边使 $1$ 无法到达 $n$，也就是每个点出发都能到达 $n$，所以不考虑出度为 $1$ 的点即可。
## 代码
```cpp
#include <bits/stdc++.h>
using namespace std;
int n,m,tot,head[605],out[605],maxx;
double f[605],dp[605],ans;
struct Edge
{
    int next,to;
}e[200005];
void add_edge(int u,int v)
{
    e[++tot].next=head[u];
    e[tot].to=v;
    head[u]=tot;
}
void solve(int nod)
{
    maxx=0;
    out[nod]--;//删边
    for(int i=head[nod];i;i=e[i].next)
    {
        int v=e[i].to;
        if(f[v]>f[maxx])
            maxx=v;//寻找期望值最大的边
    }
    memset(dp,0,sizeof dp);
    for(int u=n;u;u--)
    {
        for(int i=head[u];i;i=e[i].next)
        {
            int v=e[i].to;
            if(u==nod&&v==maxx)//被删除的边跳过
                continue;
            dp[u]+=(dp[v]+1)/out[u];
        }
    }
    out[nod]++;//边加回来
    if(dp[1])
        ans=min(ans,dp[1]);
}
int main()
{
    scanf("%d%d",&n,&m);
    for(int i=1;i<=m;i++)
    {
        int x,y;
        scanf("%d%d",&x,&y);
        add_edge(x,y);
        out[x]++;
    }
    for(int u=n-1;u;u--)
    {
        for(int i=head[u];i;i=e[i].next)
        {
            int v=e[i].to;
            f[u]+=(f[v]+1)/out[u];//初始的期望值
        }
    }
    ans=f[1];
    for(int i=1;i<n;i++)
    {
		if(out[i]==1)//无法到达的情况
			continue;
        solve(i);
    }
    printf("%.10lf",ans);
}
```

---

### 题解 2：ABC144F 题解

- 作者：lzqy_（UID 288716）
- 发布时间：2023-10-17 14:32
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/jisvz1xa

爆一下标，$n,m$ 可以开到 $10^6$。

不带修改是好做的，设 $f_x$ 表示 $1\rightarrow x$ 的概率，$g_x$ 表示 $1\rightarrow x$ 的期望，拓扑排序转移即可。考虑分析删去一条边 $(u,v)$ 的影响。

先 $f,g$ 肯定正反分别跑一遍，即 $f_x,g_x$ 表示 $1\rightarrow x$，$F_x,G_x$ 表示 $x\rightarrow n$。

首先经过边 $(u,v)$ 的贡献会被减去。即 $\frac{g_u}{sz_u}+\frac{G_v+1}{f_usz_u}$。

其次，经过点 $u$ 但是不经过 $(u,v)$ 的边的占比会增大。考虑对于一条路径 $x_1,x_2,\dots,x_k$，其权重为 $\prod sz_{x_i}$。发现这些路径的权重变化是一致的，即乘上 $\frac{sz_x}{sz_x-1}$。因此相当于加上 $\frac 1 {sz_u-1}(g_u+f_uG_u-S)$。其中 $S$ 是是经过边 $(u,v)$ 的步数期望。

时间复杂度 $O(n+m)$。

```cpp
#include<bits/stdc++.h>
#define db double
#define il inline
using namespace std;
const int maxn=610;
const db eps=1e-10;
il int read(){
    int x=0;
    char c=getchar();
    for(;!(c>='0'&&c<='9');c=getchar());
    for(;c>='0'&&c<='9';c=getchar())
        x=(x<<1)+(x<<3)+c-'0';
    return x;
}
db f1[maxn],g1[maxn];
db f2[maxn],g2[maxn];
int d1[maxn],d2[maxn];
int len1[maxn],len2[maxn];
vector<int>v1[maxn],v2[maxn];
int n,m;
queue<int>q;
void tp1(){
    f1[1]=1,g1[1]=0;
    for(int i=1;i<=n;i++)
    	for(int j=0;j<v1[i].size();j++){
    		f1[v1[i][j]]+=f1[i]/len1[i];
    		g1[v1[i][j]]+=(f1[i]+g1[i])/len1[i];
		}
}
void tp2(){
    f2[n]=1,g2[n]=0;
    for(int i=n;i;i--)
    	for(int j=0;j<v2[i].size();j++){
    		f2[v2[i][j]]+=f2[i]/len1[v2[i][j]];
    		g2[v2[i][j]]+=(f2[i]+g2[i])/len1[v2[i][j]];
		}
}
int main(){
    n=read(),m=read();
    for(int i=1;i<=m;i++){
        int x=read(),y=read();
        v1[x].push_back(y),d1[y]++;
        v2[y].push_back(x),d2[x]++;
    }
    for(int i=1;i<=n;i++){
        len1[i]=v1[i].size();
        len2[i]=v2[i].size();
    }tp1(),tp2();
    db E=g1[n],mE=g1[n];);
    for(int i=1;i<=n;i++){
        if(len1[i]<=1) continue;
        for(int j=0;j<v1[i].size();j++){
        	db p1=1.0/len1[i],p2=(len1[i]-1.0)/len1[i];
            db t1=(g1[i]*p1+(g2[v1[i][j]]+1)*f1[i]*p1); 
            db t2=(g1[i]+g2[i]*f1[i]); t2-=t1;
			E=min(E,mE-t1-t2+t2*len1[i]/(len1[i]-1.0));
        }
    }
    printf("%.10lf\n",E);
    return 0;
}
```

---

### 题解 3：题解 AT_abc144_f【[ABC144F] Fork in the Road】

- 作者：zhaoyp（UID 302636）
- 发布时间：2022-10-24 20:33
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/53txmgvq

### upd on 23.08.11 修改笔误

[ABC144F](https://atcoder.jp/contests/abc144/tasks/abc144_f)
$\text{Difficulty : 2189}$ ：$n$ 个点，$m$ 条单向路径，由编号小的点指向编号大的点，每次会从当前点的通道中等概率随机选择一个通道行走。可以至多删去一条边，求 $1$ 到 $n$ 的期望步数最小值。

------------


记 $f_u$ 为 $u$ 到 $n$ 的期望步数。

有 $f_u = \sum\limits_{v}\dfrac{f_v+1}{d_u}$，其中 $d_u$ 为 $u$ 的出度。

暴力是枚举删去的边然后做期望 dp，时间复杂度 $O(m^2)$。

考虑优化。

为了使期望步数最小，观察柿子可以发现最小值取时，必然是删去 $f_v$ 最大的边。

枚举删去哪一个点的出边。

然后做期望 dp，时间复杂度 $O(mn)$。

## code:
```cpp
#include<bits/stdc++.h>
using namespace std;
const int maxn = 606; 
int n,m,u,v,de[maxn];
double g[maxn],f[maxn],ans;
vector <int> G[maxn];
inline int read()
{
	int x = 0,f = 1;
	char ch = getchar();
	while(ch < '0'||ch > '9'){if(ch == '-'){f = -1;}ch = getchar();}
	while(ch <= '9'&&ch >= '0'){x = (x << 1) + (x << 3) + ch - '0',ch = getchar();}
	return f * x;
}
void input()
{
	n = read(),m = read();
	for(int i = 1;i <= m;i++)
		u = read(),v = read(),G[u].push_back(v),de[u]++;
}
void prefix()
{
	for(int i = n - 1;i;i--)
		for(int j = 0;j < (int) G[i].size();j++)
			g[i] += 1.0 * (g[G[i][j]] + 1) / de[i];
	ans = g[1];
}
void solve(int u)
{
	if(G[u].size() == 0)
		return ;
	v = G[u][0];
	for(int j = 1;j < (int) G[u].size();j++)
		if(g[G[u][j]] > g[v])
			v = G[u][j];
	de[u]--;
	for(int i = 1;i <= n;i++)
		f[i] = -1;
	f[n] = 0;
	for(int i = n - 1;i;i--)
		for(int j = 0;j < (int) G[i].size();j++)
			if(i != u||G[i][j] != v)
			{
				if(f[G[i][j]] == -1)
				{
					f[i] = -1;break;
				}
				if(f[i] == -1)
					f[i] = 0;
				f[i] += 1.0 * (f[G[i][j]] + 1) / de[i];
			}
	if(f[1] != -1)
		ans = min(ans,f[1]);
	de[u]++;
}
int main()
{
	input();
	prefix();
	for(int i = 1;i <= n;i++)
		solve(i);
	printf("%.11lf",ans);
	return 0 ;
}
/*
CSP-S2022 RP++
*/
```

---

### 题解 4：AT_abc144_f

- 作者：f_hxr_（UID 754467）
- 发布时间：2023-08-17 12:17
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/0z1wb434

[**洛谷传送门**](https://www.luogu.com.cn/problem/AT_abc144_f) [**AT 传送门**](https://atcoder.jp/contests/abc144/tasks/abc144_f)

其实这道题挺水的，我们只要把[ P4316 ](https://www.luogu.com.cn/problem/P4316)的代码稍微改动即可 AC 本题。

强烈建议先切~~双倍经验~~ P4316。

切完了吗？好，现在正文开始。

我们定义 $out_u$ 为结点 $u$ 的出度，$f_u$ 为高桥从结点 $u$ 走到结点 $n$ 花费的距离的期望。根据期望的性质，有：

$$f_u=\sum_{u \to v \text{存在}}\dfrac{f_v+1}{out_u}$$

暴力枚举每一条边然后删掉进行期望 DP，时间复杂度 $O(M^2)$。

考虑优化。我们发现要删去一条边 $u \to v$ 使得 $f_u$ 最小，那么其对应的 $f_v$ 要最大。

因此，我们可以预先跑一遍期望 DP。然后对于每一个结点 $u$，找出一个与其连接的 $f_v$ 最大的结点 $v$，删去边 $u \to v$，跑一遍期望 DP，最后更新答案即可。

注意到不能堵住一条边使得高桥**有可能**到不了终点，所以我们要保证每一个点的出度大于等于 1 。将出度为 1 的点跳过即可。

特别的，如果每一个结点的出度都是 1，那么我们只需要在第一次期望 DP 时直接输出答案即可。

时间复杂度 $O(NM)$。

code：

（注意，虽然一下代码可以 [AC](https://atcoder.jp/contests/abc144/submissions/44652608) 但由于评测机波动，同一份代码，有时会 [TLE](https://atcoder.jp/contests/abc144/submissions/44654519) 2~3 个点。）

![](https://cdn.luogu.com.cn/upload/image_hosting/inghvyri.png)

```
#include<bits/stdc++.h>
using namespace std;
typedef long long LL;
const LL maxn=200005;
LL N,M;
LL head[maxn],nxt[maxn],to[maxn],cnt;
LL head2[maxn],nxt2[maxn],to2[maxn],cnt2;
LL deg[maxn];
double f[maxn],G[maxn],ans=1e9+7;
void edge(LL U,LL V){
	nxt[++cnt]=head[U];//正边 
	to[cnt]=V;head[U]=cnt;
	nxt2[++cnt2]=head2[V];//反边
	to2[cnt2]=U;head2[V]=cnt2;
	return;
}
LL f_hxr_(LL v){
	LL ret=0;
	for(int i=head[v];i;i=nxt[i])
		if(G[to[i]]>G[to[ret]])ret=i;
	return ret;
}
void Topsort(LL v){
	memset(f,0,sizeof(f));
	LL T[maxn];queue<LL>q;
	LL e=f_hxr_(v);
	deg[v]--;
	for(LL i=1;i<=N;i++)T[i]=deg[i];
	q.push(N);
	while(!q.empty()){
		LL x=q.front();q.pop();
		for(int i=head2[x];i;i=nxt2[i]){
			if(i==e)continue;
			LL p=to2[i];
			f[p]+=(f[x]+1.0)/deg[p];
			if(--T[p]==0)q.push(p);
		}
	}
	deg[v]++;
	return;
}
int main(){
	scanf("%lld%lld",&N,&M);
	for(int i=1;i<=M;i++){
		LL a,b;scanf("%lld%lld",&a,&b);
		edge(a,b);deg[a]++;
	}
	Topsort(0);
	LL T=0;
	for(int i=1;i<=N;i++){
		G[i]=f[i];
		if(deg[i]==0)T++; 
	}
	if(T==N){printf("%.6f",f[1]);return 0;}
	for(int i=1;i<=N;i++){
		if(deg[i]==1)continue;
		Topsort(i);
		ans=min(ans,f[1]);
	}
	printf("%.6f",ans);
	return 0;
}
```

---

### 题解 5：题解：AT_abc144_f [ABC144F] Fork in the Road

- 作者：Wxb2010（UID 1415227）
- 发布时间：2026-12-20 16:14
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2qoohs0z

# 前言

这题数据范围咋这么小。这是一个 $O(n+m)$ 的做法。

# 分析

首先注意到关键条件 $s_i<t_i$，发现是 DAG。根据期望 DP 的一般方法，倒着 DP，设 $f_i$ 表示 $i$ 到终点的期望步数，则 $f_u=1+\frac{\sum_{(u,v)}f_v}{deg_u}$。

如果一个点度数为 $1$，则不能删去它的出边，判掉即可。

考虑删一条边怎么做，假设删的是 $(u,v)$，那么会改变 $f_u$，这里我们需要重新往回 DP 一遍吗？

并不需要，设 $1$ 号点有 $g_u$ 的概率经过 $u$ 点，那么当 $f_u$ 变化到 $x$ 时，新的答案是 $f_1-g_u(f_u-x)$，即走到这里时可以少花 $f_u-x$ 的代价。而 $g_u$ 也可以简单 DP 出来，转移：$g_v\gets \frac{g_u}{deg_u}$ 对存在边 $(u,v)$ 时进行。

# 实现

时空复杂度都是 $O(n+m)$，代码里面相当于选取了最小的 $x$ 去算新答案 $f_1-g_u(f_u-x)$。

:::info[code]
```cpp
#include<bits/stdc++.h>
using namespace std;

const int N=605;
vector<int>E[N];
int n,m,deg[N];
double f[N],g[N],ans;

int main(){
    ios::sync_with_stdio(0),cin.tie(0);
    cout.tie(0),cin>>n>>m,g[1]=1;
    for(int i=1,u,v;i<=m;i++){
        cin>>u>>v,E[u].emplace_back(v),deg[u]++;
    }
    for(int i=n-1;i>=1;i--){
        for(auto &v:E[i]) f[i]+=f[v];
        f[i]=f[i]/deg[i]+1;//到终点的期望步数
    }
    for(int i=1;i<n;i++){
        double x=g[i]/deg[i];
        for(auto &v:E[i]) g[v]+=x;
    }//起点到达该点的期望步数
    ans=f[1];
    for(int i=1;i<n;i++){
        if(deg[i]==1) continue;
        double mx=0,sum=(f[i]-1)*deg[i],x;
        for(auto &v:E[i]) mx=max(f[v],mx);//要删肯定删最大的
        if((x=(sum-mx)/(deg[i]-1)+1)<f[i]){
            ans=min(ans,f[1]-g[i]*(f[i]-x));
        }
    }
    printf("%.10lf",ans);
    return 0;
} 
```
:::

---

### 题解 6：题解：AT_abc144_f [ABC144F] Fork in the Road

- 作者：Composite_Function（UID 531746）
- 发布时间：2025-03-30 09:07
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tbngmqbj

注意到一眼 DAG 上期望 dp。关键在于删哪一条边。

注意到删的那条边 $u \rightarrow v$ 在走过 $u$ 以后便没有后效性了，同时这条边不会影响 $u$ 之前的转移。于是我们立刻得到一个贪心：对于每个 $u$，选择 $u \rightarrow v$ 中期望边数最大的 $v$。

然后就做完了。

---

```cpp
#include <bits/stdc++.h>
using namespace std;

struct FastIO {
	inline FastIO& operator >> (short& x) {
		x = 0;
		char f = 0, ch = getchar();
		while (ch > '9' || ch < '0') f |= (ch == '-'), ch = getchar();
		while (ch <= '9' && ch >= '0') x = (x << 1) + (x << 3) + (ch ^ 48), ch = getchar();
		return x = (f ? -x : x), *this;
	}
	inline FastIO& operator >> (int& x) {
		x = 0;
		char f = 0, ch = getchar();
		while (ch > '9' || ch < '0') f |= (ch == '-'), ch = getchar();
		while (ch <= '9' && ch >= '0') x = (x << 1) + (x << 3) + (ch ^ 48), ch = getchar();
		return x = (f ? -x : x), *this;
	}
	inline FastIO& operator >> (long long& x) {
		x = 0;
		char f = 0, ch = getchar();
		while (ch > '9' || ch < '0') f |= (ch == '-'), ch = getchar();
		while (ch <= '9' && ch >= '0') x = (x << 1) + (x << 3) + (ch ^ 48), ch = getchar();
		return x = (f ? -x : x), *this;
	}
	inline FastIO& operator >> (double& x) {
		x = 0;
		char f = 0, ch = getchar();
		double d = 0.1;
		while (ch > '9' || ch < '0') f |= (ch == '-'), ch = getchar();
		while (ch <= '9' && ch >= '0') x = x * 10 + (ch ^ 48), ch = getchar();
		if (ch == '.') {
			ch = getchar();
			while (ch <= '9' && ch >= '0') x += d * (ch ^ 48), d *= 0.1, ch = getchar();
		}
		return x = (f ? -x : x), *this;
	}
} rin;

#define ll long long
#define uint unsigned int
#define reg register
#define ld long double
#define uint unsigned int
#define ull unsigned long long
#define qint const int&
#define qll const ll&
#define quint cosnt uint&
#define qull const ull&
#define endl "\n"

inline void qmod(int& x, const int& mod) {
	x = x >= mod? x - mod : x;
}

const int N = 605;
int n, m, mx[N];
vector<int> to[N];
double f[N];

signed main() {
	rin >> n >> m;
	for (int i = 1, u, v; i <= m; ++i) {
		rin >> u >> v;
		to[u].push_back(v);
	}
	f[n] = 0;
	for (int i = n - 1; i >= 1; --i) {
		for (int v : to[i]) {
			f[i] += f[v] + 1;
			if (f[v] > f[mx[i]]) mx[i] = v;
		}
		f[i] /= to[i].size();
	}
	double ans = f[1];
	for (int i = 1; i < n; ++i) {
		if (to[i].size() == 1) continue;
		f[n] = 0;
		for (int j = n - 1; j >= 1; --j) {
			f[j] = 0;
			for (int v : to[j]) {
				if (j == i && v == mx[i]) continue;
				f[j] += f[v] + 1;
			}
			f[j] /= to[j].size() - (j == i);
		}
		ans = min(ans, f[1]);
	}
	cout << setprecision(10) << fixed << ans << endl;
	return 0;
}
```

---

### 题解 7：题解：AT_abc144_f [ABC144F] Fork in the Road

- 作者：Yuneko（UID 820056）
- 发布时间：2026-03-17 20:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/j76t3u5t

感性理解一下，对于一个点删去其能到达的其他点的期望边数最大的经过边，那么我们先一开始跑一次 dp，枚举删掉哪个点的出边再跑一遍 dp 即可。

时间复杂度 $O(nm)$。

:::info[参考代码]
```cpp
ll n,m;
ll x,y;
ll d[100010];
vector<ll>G[100010];
db f[610],g[610],ans;
void Solve(ll x)
{
    if(G[x].size()==0)
        return ;
    ll y=G[x][0];
    for(auto j:G[x])
        if(g[j]>g[y])
            y=j;
    d[x]--;
    forl(i,1,n)
        f[i]=-1;
    f[n]=0;
    forr(i,n-1,1)
        for(auto j:G[i])
            if(i!=x || j!=y)
            {
                if(f[j]==-1)
                {
                    f[i]=-1;
                    break;
                }
                if(f[i]==-1)
                    f[i]=0;
                f[i]+=(f[j]+1)/d[i];
            }
    if(f[1]!=-1)
        Min(ans,f[1]);
    d[x]++;
}
void solve()
{
    cin>>n>>m;
    forl(i,1,m)
        cin>>x>>y,
        G[x].pb(y),
        d[x]++;
    forr(i,n-1,1)
        for(auto j:G[i])
            g[i]+=(g[j]+1)/d[i];
    ans=g[1];
    forl(i,1,n)
        Solve(i);
    cout<<fixed<<setprecision(12)<<ans<<endl;
}
```
:::

---

