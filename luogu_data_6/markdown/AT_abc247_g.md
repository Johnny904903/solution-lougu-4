# AT_abc247_g [ABC247G] Dream Team

- 难度：省选/NOI−（difficulty=6）
- 标签：网络流, 费用流
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc247_g

## 题目描述

有 $N$ 名竞技程序员。  
第 $i$ 名竞技程序员所属的大学为 $A_i$，擅长的领域为 $B_i$，强度为 $C_i$。

由 $N$ 名程序员中的若干人组成的团队，若同时满足以下两个条件，则称为**梦想团队**：

- 团队中任意两人的所属大学均不相同；
- 团队中任意两人的擅长领域均不相同。

设可以组成的梦想团队的人数最大值为 $k$。对于每个 $i=1,2,\ldots,k$，请解决下列问题：

问题：对于恰好由 $i$ 个人组成的梦想团队，求团队成员强度之和的最大值。

## 输入格式

输入以如下格式从标准输入读入。

> $N$  
> $A_1$ $B_1$ $C_1$  
> $A_2$ $B_2$ $C_2$  
> $\vdots$  
> $A_N$ $B_N$ $C_N$

## 输出格式

设可以组成的梦想团队的人数最大值为 $k$。  
第一行输出 $k$，接下来 $k$ 行，第 $i$ 行依次输出恰好由 $i$ 个人组成的梦想团队的最大强度和。

## 样例

### 样例输入 #1

```text
3
1 1 100
1 20 10
2 1 1
```

### 样例输出 #1

```text
2
100
11
```

### 样例输入 #2

```text
10
1 4 142135623
2 6 457513110
3 1 622776601
5 1 961524227
2 2 360679774
2 4 494897427
3 7 416573867
5 2 915026221
1 7 320508075
5 3 851648071
```

### 样例输出 #2

```text
4
961524227
1537802822
2032700249
2353208324
```

## 提示

### 数据范围

- $1 \leq N \leq 3 \times 10^4$
- $1 \leq A_i, B_i \leq 150$
- $1 \leq C_i \leq 10^9$
- 输入中的所有值均为整数

### 样例解释 1

- 由 $1$ 个人组成的梦想团队，当选择第 $1$ 名程序员时，强度和最大为 $100$。
- 由 $2$ 个人组成的梦想团队，当选择第 $2$、$3$ 名程序员时，强度和最大为 $11$。
- 无法组成恰好 $3$ 个人的梦想团队。

由 ChatGPT 4.1 翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：ABC247G-solution

- 作者：igAC（UID 780168）
- 发布时间：2023-08-06 23:58
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/nc0qlq0i

# $\text{Description}$

~~闲话：$20\text{min}$ 切一道蓝色水网络流，好好好。~~

[洛谷 link](https://www.luogu.com.cn/problem/AT_abc247_g)

[ATlink](https://atcoder.jp/contests/abc247/tasks/abc247_g)

简要题意（洛谷翻译）：

平面中有 $n$ 个点，坐标为 $(a_i,b_i)$，权值为 $c_i$。

对于每一行每一列最多只能选一个点，最大化选点个数 $k$ 并输出。

对于每个 $i,i=1,2……k$，最大化选出 $i$ 个点的权值和。

# $\text{Solution}$

最小费用最大流板子题。

对于交点所在的行列建边，流量为 $1$，费用为 $-c_i$。

在二分图上跑最小费用最大流，第 $i$ 次网络的费用就是选 $i$ 个点的分数。

最后答案要取负。

点数：$300$，边数：$n+300$。

具体实现可参考代码。

# $\text{Code}$

```cpp
#include<bits/stdc++.h>
#define LLINF 1e18
#define int long long
#define N 305
#define M 50005
using namespace std;
int read(){
	int x=0,f=1,ch=getchar();
	for(;!isdigit(ch);ch=getchar()) f=(ch=='-')?-1:1;
	for(;isdigit(ch);ch=getchar()) x=(x<<3)+(x<<1)+(ch^48);
	return x*f;
}
int n,m,s,t,head[N],tot=1,ans[N],cnt;
int dis[N],prevv[N],preve[N],mp[N][N];
bool vis[N];
struct Edge{
	int to,nxt;
	int val,cost;
}e[M];
void add_edge(int x,int y,int z,int cost){
	e[++tot].to=y;
	e[tot].val=z;
	e[tot].cost=cost;
	e[tot].nxt=head[x];
	head[x]=tot;
	e[++tot].to=x;
	e[tot].val=0;
	e[tot].cost=-cost;
	e[tot].nxt=head[y];
	head[y]=tot;
}
bool SPFA(){
	for(int i=s;i<=t;++i) dis[i]=LLINF;
	memset(vis,0,sizeof(vis));
	queue<int>q;
	q.push(s),dis[s]=0,vis[s]=true;
	while(!q.empty()){
		int x=q.front();q.pop();
		vis[x]=false;
		for(int i=head[x];i;i=e[i].nxt){
			int y=e[i].to;
			if(e[i].val && dis[y]>dis[x]+e[i].cost){
				prevv[y]=x,preve[y]=i;
				dis[y]=dis[x]+e[i].cost;
				if(!vis[y]){
					q.push(y);
					vis[y]=true;
				}
			}
		}
	}
	return dis[t]!=LLINF;
}
int Dinic(){
	int cost=0;
	while(SPFA()){
		int res=LLINF;
		for(int i=t;i!=s;i=prevv[i]) res=min(res,e[preve[i]].val);
		for(int i=t;i!=s;i=prevv[i]){
			e[preve[i]].val-=res;
			e[preve[i]^1].val+=res;
		}
		cost+=res*dis[t];
		ans[++cnt]=cost;
	}
	return cost;
}
signed main(){
	n=150,m=read(),s=0,t=n+n+1;
	for(int i=1;i<=m;++i){
		int x=read(),y=read();
		mp[x][y]=max(mp[x][y],read());
	}
	for(int i=1;i<=n;++i) add_edge(s,i,1,0);
	for(int i=1;i<=n;++i){
		for(int j=1;j<=n;++j){
			if(mp[i][j]) add_edge(i,j+n,1,-mp[i][j]);
		}
	}
	for(int i=1;i<=n;++i) add_edge(i+n,t,1,0);
	Dinic();printf("%lld\n",cnt);
	for(int i=1;i<=cnt;++i) printf("%lld\n",-ans[i]);
	return 0;
}
```

---

### 题解 2：题目应该没要求吧?

- 作者：Scene（UID 574338）
- 发布时间：2024-09-25 20:35
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/8jm1txs9

AT_abc247_g [ABC247G] Dream Team 题解

这道题和 [圆桌问题](https://www.luogu.com.cn/problem/P3254) 很像，只不过在原来的基础上加了价格。

将每个学校设置为一个点，并将其与源点连接，流量为 1，价格为 0，代表每个学校可以有一个人参加。

再将每个项目设置为一个点，并将其与汇点连接，流量为 1，价格为 0，代表每个项目可以有一个人参加。

若 $A$ 学校有一个人在 $B$ 项目上的分数为 $C$，则将 $A$ 学校的点向 $B$ 项目的点连一条流量为 1，价格为 $-C$ 的边。若这条边流量流完，则代表选择这个人参加，反之则代表这个人不参加。

记得建反向边，让操作可以反悔，保证正确性。

最后答案为费用取负。

#### 怎么满足题目中队伍中有 $x$ 个人的限制？

可以再加一个新源点，新源点向之前的源点连流量为 $x$，价格为 0 的边即可。

或者在写法上改一下，这样更简单。

---

### 题解 3：题解：AT_abc247_g [ABC247G] Dream Team

- 作者：LJQ0808（UID 1284873）
- 发布时间：2026-01-26 21:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/blbjn4mq

[传送门](https://www.luogu.com.cn/problem/AT_abc247_g)

# 题解

因为 $a_i,b_i$ 在 $1$ 到 $150$ 的范围内，所以 $mp_{i,j}$ 记录第 $i$ 所大学和擅长的领域为 $j$ 的最大强度。

将大学放在二分图的左边，擅长的领域放在二分图的右边。

因为求对于恰好由 $i$ 个人组成的梦想团队，求团队成员强度之和的最大值，于是用最小费用最大流，跑 $i$ 次最短路，则选 $i$ 个人的最大强度。

AC code:
```cpp
#include<bits/stdc++.h>
using namespace std;
using ll=long long;
const ll INF=1e18;
const int N=150+5;
const int M=2e4+5;
const int E=5e4+5;
struct Edge{
	int v,nxt;
	ll w,c;
};
Edge e[E<<1];
int head[M];
int tot=1;
void add_edge(int u,int v,ll w,ll c){
	e[++tot]={v,head[u],w,c};
	head[u]=tot;
	e[++tot]={u,head[v],0,-c};
	head[v]=tot;
}
ll dis[M];
bool vis[M];
struct Node{
	ll mnflow;
	int pre_id,pre_edge;
};
Node a[M];
int n,m,s,t;
bool spfa(){
	for(int i=0;i<M;i++){
		dis[i]=INF;
		vis[i]=0;
		a[i]={INF,0,0};
	}
	queue<int> q;
	q.push(s);
	dis[s]=0;
	while(!q.empty()){
		int u=q.front();
		q.pop();
		vis[u]=0;
		for(int i=head[u];i;i=e[i].nxt){
			int v=e[i].v;ll w=e[i].w,c=e[i].c;
			if(!w){
				continue;
			}
			if(dis[v]>dis[u]+c){
				dis[v]=dis[u]+c;
				a[v]={min(a[u].mnflow,w),u,i};
				if(!vis[v]){
					q.push(v);
					vis[v]=1;
				}
			}
		}
	}
	return dis[t]!=INF;
}
ll mp[N][N];
vector<ll> ans;
signed main(){
	//HAPPY!
	ios_base::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>n;
	s=0,t=2*N;
	for(int i=1;i<=n;i++){
		int x,y;ll z;
		cin>>x>>y>>z;
		mp[x][y]=max(mp[x][y],z);
	}
	for(int i=1;i<N;i++){
		add_edge(s,i,1,0);
		add_edge(i+N,t,1,0);
	}
	for(int i=1;i<N;i++){
		for(int j=1;j<N;j++){
			if(mp[i][j]){
				add_edge(i,j+N,1,-mp[i][j]);
			}
		}
	}
	ll mncost=0;
	while(spfa()){
		int nw=t;
		mncost+=a[t].mnflow*dis[t];
		ans.push_back(mncost);
		while(nw!=s){
			e[a[nw].pre_edge].w-=a[t].mnflow;
			e[a[nw].pre_edge^1].w+=a[t].mnflow;
			nw=a[nw].pre_id;
		}
	}
	cout<<ans.size()<<"\n";
	for(ll x:ans){
		cout<<-x<<"\n";
	}
	return 0;
}
```

---

### 题解 4：题解：AT_abc247_g [ABC247G] Dream Team

- 作者：Tyih（UID 903671）
- 发布时间：2025-08-17 19:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/b3uzc8l2

# Solution

如果不考虑最大价值的情况下，可以用二分图来做。将 $A_i,B_i$ 对应的点连边，求二分图的最大匹配即可。

由于加了权值，可以考虑用费用流来做~~就是个板子~~。不过考虑到**恰好由 $i$ 个人组成**这个约束，可以在每次求出一个增广路后统计当前的答案。具体见代码。

# Code

```cpp line-numbers
#include<bits/stdc++.h>
#define IOS cin.tie(0),cout.tie(0),ios::sync_with_stdio(0)
#define ll long long
#define db double
#define pb push_back
#define eb emplace_back
#define MS(x,y) memset(x,y,sizeof x)
#define MC(x,y) memcpy(x,y,sizeof x)
#define PLL pair<ll,ll>
using namespace std;
const int N=300+5,M=1e5;
const ll INF=1ll<<60,mod=998244353;
ll cnt,ans[N];
struct edge{
	int to,nxt;
	ll w,c;
}e[M];
int tot=1,head[N]; 
void add(int u,int v,ll w,ll c){
	e[++tot]={v,head[u],w,c};
	head[u]=tot;
}
void con(int u,int v,ll w,ll c){
	add(u,v,w,c);
	add(v,u,0,-c);
}
namespace SSP{//费用流
	int s,t,Ns[N];
	ll d[N],cost;
	bool vis[N];
	bool spfa(){
		MS(vis,0);MC(Ns,head);MS(d,0x3f);
		queue<int> q;
		q.push(s);d[s]=0;vis[s]=1;
		bool flag=0;
		while(!q.empty()){
			int u=q.front();q.pop();
			vis[u]=0;
			for(int i=head[u];i;i=e[i].nxt){
				int v=e[i].to;ll w=e[i].w;
				if(!w || d[v]<=d[u]+e[i].c) continue;
				d[v]=d[u]+e[i].c;
				if(!vis[v]) q.push(v),vis[v]=1;
				if(v==t) flag=1;
			}
		}
		return flag;
	}
	ll dfs(int u,ll Sum){
		if(u==t){
			//统计答案，由于找到增广路时并没有修改当前增广路的贡献，所以统计的是上一次增广的答案
			ans[cnt++]=-cost;
			return Sum;	
		}
		ll pus=0,k;
		vis[u]=1;
		for(int &i=Ns[u];i;i=e[i].nxt){
			int v=e[i].to;ll w=e[i].w;
			if(vis[v] || !w || d[v]!=d[u]+e[i].c) continue;
			k=dfs(v,min(Sum,w));
			if(!k) d[v]=INF;
			e[i].w-=k;e[i^1].w+=k;
			pus+=k;Sum-=k;
			cost+=k*e[i].c;
			if(!Sum) break;
		}
		vis[u]=0;
		return pus;
	}
	ll calc(){
		ll flow=0;
		while(spfa()) flow+=dfs(s,INF);
		ans[cnt]=-cost;
		return flow;
	}
}
int n;
int main(){
	IOS;cin>>n;
	SSP::s=300+1,SSP::t=300+2;
	for(int i=1;i<=150;i++) con(SSP::s,i,1,0),con(i+150,SSP::t,1,0);
	for(int i=1,a,b,c;i<=n;i++){
		cin>>a>>b>>c;
		con(a,b+150,1,-c);
	}
	int k=SSP::calc();
	cout<<k<<"\n";
	for(int i=1;i<=k;i++) cout<<ans[i]<<"\n";
	return 0;
}
```

---

### 题解 5：ABC247G 题解

- 作者：sunkuangzheng（UID 679936）
- 发布时间：2024-03-04 17:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6xx9brsz

$\textbf{ABC247G}$

> - 平面中有 $n$ 个点，坐标为 $(a_i,b_i)$，权值为 $c_i$。每一行每一列最多只能选一个点，最大化选点个数 $k$ 并输出。
> - 同时对于 $i \in [1,k]$，最大化选出 $i$ 个点的权值和。
> - $1 \le n \le 3 \cdot 10^4,1 \le a_i,b_i \le 150$。

对于一个点 $(x,y)$，如果选了它则第 $x$ 行第 $y$ 列都不能再选其它点，如果把第 $x$ 行向第 $y$ 列连边，这是一个**二分图最大匹配**模型。跑一遍最大流即可求出 $k$ 的值。

考虑第二问其实就是二分图最大权匹配，直接暴力跑 $k$ 遍费用流。令 $N = 300$，时间复杂度 $\mathcal O(N^3n)$，不知道能不能过。

使用 [acl 的费用流](https://atcoder.github.io/ac-library/production/document_en/mincostflow.html)，单次时间复杂度为 $\mathcal O(Nn \log n)$，总复杂度 $\mathcal O(N^2n\log n)$，可以通过。

```cpp
#include<bits/stdc++.h>
#include <atcoder/all>
using ll = long long;
const int N = 5e5+5;
const ll inf = 1e10;
using namespace std;
using namespace atcoder;
int T,n,a[N],b[N],c[N],s,ss,tt,x;
int main(){
    ios::sync_with_stdio(0),cin.tie(0);
    cin >> n;
    for(int i = 1;i <= n;i ++) cin >> a[i] >> b[i] >> c[i];
    auto build = [&](int lim){
        mcf_graph<int,ll> g(302);
        ss = 0,tt = 301;
        for(int i = 1;i <= 150;i ++) g.add_edge(ss,i,1,0),g.add_edge(i+150,tt,1,0);
        for(int i = 1;i <= n;i ++) g.add_edge(a[i],b[i]+150,1,inf - c[i]);
        return g.flow(ss,tt,lim);
    };
    cout << (x = build(1e9).first) << "\n";
    for(int i = 1;i <= x;i ++) cout << - build(i).second + inf * i << "\n";
}
```

---

