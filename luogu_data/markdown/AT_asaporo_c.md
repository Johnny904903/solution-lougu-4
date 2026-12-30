# AT_asaporo_c グラフ

- 难度：提高+/省选−（difficulty=4）
- 标签：图论, 生成树
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_asaporo_c

## 题目描述

高桥君发现了一个连通无向图，这个图包含 $N$ 个顶点和 $M$ 条边。顶点按 $1, 2, \ldots, N$ 编号，第 $i$ 条边连接顶点 $a_i$ 和 $b_i$，且边的权值为 $c_i$。

高桥计划进行 $Q$ 次游戏。在第 $i$ 次游戏中，他选定两个顶点 $S_i$ 和 $T_i$。他需要选择一些边，使得所有顶点都可以从 $S_i$ 或 $T_i$ 出发，通过选定的那些边到达。

请你计算每次游戏中所选边的权值总和的最小可能值。

## 输入格式

输入以下列格式提供，来自标准输入：

> $N\ M\ a_1\ b_1\ c_1\ a_2\ b_2\ c_2\ \ldots\ a_M\ b_M\ c_M\ Q\ S_1\ T_1\ S_2\ T_2\ \ldots\ S_Q\ T_Q$

## 输出格式

输出 $Q$ 行，每行表示对应游戏中边的权值总和的最小值。

## 样例

### 样例输入 #1

```text
4 3
1 2 3
2 3 4
3 4 5
2
2 3
1 4
```

### 样例输出 #1

```text
8
7
```

### 样例输入 #2

```text
4 6
1 3 5
4 1 10
2 4 6
3 2 2
3 4 5
2 1 3
1
2 3
```

### 样例输出 #2

```text
8
```

## 提示

- $1 \le N \le 4000$
- $1 \le M \le 400000$
- $1 \le Q \le 100000$
- $1 \le a_i, b_i, S_i, T_i \le N$
- $1 \le c_i \le 10^9$
- $a_i \neq b_i$
- $S_i \neq T_i$
- 提供的图是连通图。

### 部分得分
- 在 $200$ 分的测试数据中，游戏次数 $Q = 1$。
- 在另外 $300$ 分的测试数据中，游戏次数 $Q \le 3000$。

### 样例说明 1
对于每次游戏：
- 第 $1$ 次游戏中，选择边 $1$ 和边 $3$，可使权值总和最小为 $8$。
- 第 $2$ 次游戏中，选择边 $1$ 和边 $2$，可使权值总和最小为 $7$。

### 样例说明 2
这个输入同时满足两个部分得分的约束条件。

 **本翻译由 AI 自动生成**

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：题解：AT_asaporo_c グラフ

- 作者：mystic_clouds（UID 1435010）
- 发布时间：2026-06-17 17:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8vsvnbxx

题意：给定**无向**连通加权图，$Q$ 次查询中每次指定 $S$ 和 $T$，需选边使所有点能从 $S$ 或 $T$ 到达，求最小总边权。

可以发现，问题要求的最小边权是一棵最小生成树，但要减去 $1$ 条边，这样能使边权更小。而减去的这一条边，恰好是 $S$ 到 $T$ 之间最短路中最长的一条边。
:::success[AC Code]
```cpp line-numbers
#include<bits/stdc++.h>
using namespace std;
typedef unsigned long long ull;
typedef long long ll;
ll n,m,Q,f[4010],sum,dist[4010][4010];
vector<pair<ll,ll> >mst[4010];
class cla
{
	private:

	public:
		ll u;
		ll v;
		ll w;
		bool operator<(const cla&k)const
		{
			return w<k.w;
		}
	protected:

};
cla edge[400010];
struct str
{
	ll u;
	ll v;
};
namespace
{

};
void bfs(ll s)
{
	queue<ll>q;
	q.push(s);
	dist[s][s]=0;
	while(!q.empty())
	{
		ll u=q.front();
		q.pop();
		for(auto [v,w]:mst[u])
		{
			if(dist[s][v]==-1)
			{
				dist[s][v]=max(dist[s][u],w);
				q.push(v);
			}
		}
	}
}
ll find(ll x)
{
	if(f[x]==x)
	{
		return x;
	}
	return f[x]=find(f[x]);
}
bool unite(ll u,ll v)
{
	u=find(u);
	v=find(v);
	if(u==v)
	{
		return 0;
	}
	f[v]=u;
	return 1;
}
int main()
{
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=m;i++)
	{
		cin>>edge[i].u>>edge[i].v>>edge[i].w;
	}
	for(int i=1;i<=n;i++)
	{
		f[i]=i;
	}
	sort(edge+1,edge+m+1);
	for(int i=1;i<=m;i++)
	{
		ll u=edge[i].u;
		ll v=edge[i].v;
		ll w=edge[i].w;
		if(unite(u,v))
		{
			mst[u].push_back({v,w});
			mst[v].push_back({u,w});
			sum+=w;
		}
	}
	memset(dist,-1,sizeof(dist));
	for(int i=1;i<=n;i++)
	{
		bfs(i);
	}
	cin>>Q;
	while(Q--)
	{
		ll s,t;
		cin>>s>>t;
		cout<<sum-dist[s][t]<<"\n";
	}
	return 0;
}
```
:::

---

