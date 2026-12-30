# AT_soundhound2018_summer_qual_d Saving Snuuk

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_soundhound2018_summer_qual_d

## 题目描述

kenkoooo 正在计划在すぬけ国旅行。すぬけ国有 $n$ 个城市，$m$ 条火车线路。城市编号为 $1$ 到 $n$，第 $i$ 条火车连接城市 $u_i$ 和 $v_i$，且可以双向通行。通过换乘火车，可以从任意城市到达任意其他城市。

すぬけ国有两种货币：日元和スヌーク。每条火车的票价可以用任意一种货币支付，第 $i$ 条火车用日元支付为 $a_i$ 日元，用スヌーク支付为 $b_i$ スヌーク。

每个城市都有兑换所，可以将所有持有的日元以 $1:1$ 的比例兑换成スヌーク。但兑换时必须将所有日元一次性兑换成スヌーク。例如，若 kenkoooo 持有 $X$ 日元，兑换后将持有 $X$ スヌーク。当前所有城市都有兑换所，但第 $i$ 个城市的兑换所将在 $i$ 年后关闭，$i$ 年后及之后无法再使用。

kenkoooo 持有 $10^{15}$ 日元，从城市 $s$ 出发前往城市 $t$。途中可以在任意有兑换所的城市将日元兑换成スヌーク。可以在城市 $s$ 或 $t$ 的兑换所进行兑换。

kenkoooo 想通过合理选择路线和兑换城市，使得到达城市 $t$ 时持有的スヌーク数量最大。请对于 $i=0,\ldots,n-1$，求出 $i$ 年后从城市 $s$ 到城市 $t$ 时，kenkoooo 能持有的最大スヌーク数量。注意，旅行过程中不会跨年。

## 输入格式

输入通过标准输入给出，格式如下：

> $n$ $m$ $s$ $t$  
> $u_1$ $v_1$ $a_1$ $b_1$  
> $\vdots$  
> $u_m$ $v_m$ $a_m$ $b_m$

## 输出格式

输出 $n$ 行。第 $i$ 行输出 $i-1$ 年后从城市 $s$ 到城市 $t$ 时，kenkoooo 能持有的最大スヌーク数量。

## 样例

### 样例输入 #1

```text
4 3 2 3
1 4 1 100
1 2 1 10
1 3 20 1
```

### 样例输出 #1

```text
999999999999998
999999999999989
999999999999979
999999999999897
```

### 样例输入 #2

```text
8 12 3 8
2 8 685087149 857180777
6 7 298270585 209942236
2 4 346080035 234079976
2 5 131857300 22507157
4 8 30723332 173476334
2 6 480845267 448565596
1 4 181424400 548830121
4 5 57429995 195056405
7 8 160277628 479932440
1 6 475692952 203530153
3 5 336869679 160714712
2 7 389775999 199123879
```

### 样例输出 #2

```text
999999574976994
999999574976994
999999574976994
999999574976994
999999574976994
999999574976994
999999574976994
999999574976994
```

## 提示

## 限制条件

- $2 \leq n \leq 10^5$
- $1 \leq m \leq 10^5$
- $1 \leq s, t \leq n$
- $s \neq t$
- $1 \leq u_i < v_i \leq n$
- $1 \leq a_i, b_i \leq 10^9$
- 当 $i \neq j$ 时，$u_i \neq u_j$ 或 $v_i \neq v_j$
- 任意城市之间都可以通过火车换乘到达
- 所有输入均为整数

## 样例解释 1

$0$ 年后，在城市 $1$ 兑换最优。$1$ 年后，在城市 $2$ 兑换最优。即使兑换所关闭，仍然可以访问城市 $1$。注意，兑换时必须将所有日元一次性兑换成スヌーク，不能只兑换部分。$2$ 年后，在城市 $3$ 兑换最优。$3$ 年后，在城市 $4$ 兑换最优。可以多次使用同一条火车线路。

由 ChatGPT 4.1 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：[SoundHound 2018 Qual D] Saving Snuuk 题解

- 作者：FFTotoro（UID 556366）
- 发布时间：2023-06-02 21:35
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/pnljzfb4

注意到我们可以枚举 Kenkoooo 兑换钱币的那个中转点。

记 $x_i$ 为从起点 $s$ 到中转站 $i$ 使用日元的最少总花费，$y_i$ 为从中转站 $i$ 到终点 $t$ 使用 snuuk 的最少总花费。因为边是双向的，所以从 $s$ 和 $t$ 为源点分别跑最短路（推荐使用 Dijkstra 算法）可以便捷地求出所有的 $x_i$ 和 $y_i$。

然后枚举那个中转点，记第 $i$ 次旅行（即在 $i-1$ 年后的那次旅行）的最小花费为 $f_i$，根据兑换局的关闭时间，有 $f_i=\min\{f_{i+1},x_i+y_i\}$，答案即为 $10^{15}-f_i$。

放代码：

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
typedef pair<int,int> pii;
typedef tuple<int,int,int> tpi;
vector<vector<tpi> > g;
void f(int s,bool o,vector<int> &d){
  vector<bool> b(d.size());
  priority_queue<pii,vector<pii>,greater<pii> > q;
  q.emplace(d[s]=0,s);
  while(!q.empty()){
    int u=q.top().second; q.pop();
    if(b[u])continue; b[u]=true;
    for(auto [i,a,b]:g[u])
      if(d[i]>d[u]+(o?a:b))
        q.emplace(d[i]=d[u]+(o?a:b),i);
  }
} // 跑最短路
main(){
  ios::sync_with_stdio(false);
  int n,m,s,t; cin>>n>>m>>s>>t; g.resize(n);
  for(int i=1;i<=m;i++){
    int a,b,c,d; cin>>a>>b>>c>>d;
    g[--a].emplace_back(--b,c,d);
    g[b].emplace_back(a,c,d);
  } // 建图
  vector<int> d1(n,1e15),d2(n,1e15),c(n+1);
  f(s-1,1,d1),f(t-1,0,d2),c[n]=1e15;
  for(int i=n-1;~i;i--)
    c[i]=min(c[i+1],d1[i]+d2[i]); // 枚举
  for(int i=0;i<n;i++)
    cout<<(int)1e15-c[i]<<endl;
  return 0;
}
```

---

### 题解 2：AT_soundhound2018_summer_qual_d 题解

- 作者：Crazyouth（UID 766339）
- 发布时间：2024-01-23 09:13
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4el6ihsc

## 分析

注意到只有一个日元与 snuuk 的转换站，可以考虑枚举它。我们发现，记转换站为 $k$，$s$ 到 $t$ 的最短路径可以表示为 $s$ 到 $k$ 的**使用日元**的最短路加上 $k$ 到 $t$ 的**使用 snuuk** 的最短路。不难想到从 $s$ 开始处理出它到所有点的使用日元的最短路，从 $t$ 开始处理出它到所有点的使用 snuuk 的最短路。记 $dist_i$ 为 $s$ 到 $t$ 的以 $i$ 为转换站的最短路，记 $ans_i$ 为第 $i$ 年旅行的最少花费，于是 $ans_i=\min(ans_{i+1},dist_i)$，也就是我要么用之后那年的转换站（下标大所以还可以转换），要么用 $i$ 这次的转换站。

## AC Code
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int N=100010;
struct node
{
	int u,dist;
	bool operator >(const node& x)const
	{
		return x.dist<dist;
	}
};
struct edge
{
	int v,w1,w2;
};
vector<edge> G[N];
int dist[N],dist2[N],vis[N],vis2[N],ans[N];
priority_queue<node,vector<node>,greater<node>> q;
void dijkstra(int s)
{
	dist[s]=0;
	q.push({s,0});
	while(!q.empty())
	{
		int u=q.top().u;
		q.pop();
		if(vis[u]) continue;
		vis[u]=1;
		for(auto e:G[u])
		{
			int v=e.v,w=e.w1;
			if(dist[v]>dist[u]+w)
			{
				dist[v]=dist[u]+w;
				q.push({v,dist[v]});
			} 
		}
	}
}
void dijkstra2(int s)
{
	dist2[s]=0;
	q.push({s,0});
	while(!q.empty())
	{
		int u=q.top().u;
		q.pop();
		if(vis2[u]) continue;
		vis2[u]=1;
		for(auto e:G[u])
		{
			int v=e.v,w=e.w2;
			if(dist2[v]>dist2[u]+w)
			{
				dist2[v]=dist2[u]+w;
				q.push({v,dist2[v]});
			} 
		}
	}
}
signed main()
{
	int n,m,s,t;
	cin>>n>>m>>s>>t;
	for(int i=1;i<=m;i++)
	{
		int u,v,w1,w2;
		cin>>u>>v>>w1>>w2;
		G[u].push_back({v,w1,w2});
		G[v].push_back({u,w1,w2});
	}
	for(int i=1;i<=n+1;i++) dist[i]=dist2[i]=ans[i]=1e15;
	dijkstra(s);
	dijkstra2(t);
	for(int i=n;i;i--)
	{
		ans[i]=min(ans[i+1],dist[i]+dist2[i]);
	}
	for(int i=1;i<=n;i++) cout<<(int)1e15-ans[i]<<endl;
	return 0;
}
```

---

