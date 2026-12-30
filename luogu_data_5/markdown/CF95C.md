# CF95C Volleyball

- 难度：提高+/省选−（difficulty=5）
- 标签：优先队列, 最短路, 队列
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：256000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF95C

## 题目描述

Petya 非常热爱排球。有一天他去看排球比赛快迟到了。由于还没买车，他只好叫出租车。这座城市有 $n$ 个十字路口，部分路口由双向道路连接。每条道路的长度以正整数米为单位，不同道路长度可能不同。

最初每个十字路口都停着一辆出租车。位于第 $i$ 个路口的司机愿意载 Petya 前往其他路口（可途经多个路口），只要行驶总距离不超过 $t_i$ 米。车费与距离无关，固定为 $c_i$ 布尔。出租车不能在道路中途停靠。每辆出租车最多只能使用一次。Petya 只能在出租车初始停靠的路口搭乘。

现在 Petya 位于 $x$ 号路口，排球馆在 $y$ 号路口。请计算 Petya 到达球场所需的最低费用。

## 输入格式

第一行两个整数 $n$ 和 $m$（$1 \le n \le 1000, 0 \le m \le 1000$），分别表示城市中的路口数量和道路数量，路口编号为 $1 \sim n$。

第二行两个整数 $x$ 和 $y$（$1 \le x, y \le n$），表示起点和终点路口编号。

接下来 $m$ 行描述道路信息，每行三个整数 $u_i,v_i,w_i$（$1 \le u_i,v_i \le n, 1 \le w_i \le 10^9$），表示相连的两个路口编号及道路长度。

最后 $n$ 行给出 $n$ 组整数 $t_i$ 和 $c_i$（$1 \le t_i,c_i \le 10^9$），描述第 $i$ 个路口出租车的最大行驶距离和车费。道路不会连接相同路口，但两个路口间可能存在多条道路。

## 输出格式

若无法乘出租车到达目的地，输出 `-1`，否则输出最低费用。

## 样例

### 样例输入 #1

```text
4 4
1 3
1 2 3
1 4 1
2 4 1
2 3 5
2 7
7 2
1 2
7 7
```

### 样例输出 #1

```text
9
```

## 提示

样例解释：

最优路线为从 $1$ 号路口经 $4$ 号路口到 $2$ 号路口，再从 $2$ 号路口到 $3$ 号路口。总费用 $7 + 2 = 9$ 布尔。

Translate by @[Moya_Rao](https://www.luogu.com.cn/user/814130)

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：CF95C 题解

- 作者：EuphoricStar（UID 275273）
- 发布时间：2022-01-14 08:47
- 点赞：12
- 原文链接：https://www.luogu.com.cn/article/gkgbuczl

## 思路

先求出所有点对之间的最短路。

然后有一种很显然的构图方法：如果 $dis_{i,j} \le t_i$，则向 $i$ 到 $j$ 连一条权值为 $c_i$ 的边。

最后重新跑最短路即可。

## 代码

```cpp
/*

p_b_p_b txdy
AThousandMoon txdy
AThousandSuns txdy
hxy txdy

*/

#include <bits/stdc++.h>
#define pb push_back
#define fst first
#define scd second

using namespace std;
typedef long long ll;
typedef pair<ll, ll> pii;

const int maxn = 1010;
const ll inf = 0x3f3f3f3f3f3f3f3fLL;

ll n, m, S, T, dis[maxn][maxn], f[maxn];
bool vis[maxn];
vector<pii> G[maxn];
struct node {
	ll dis, pos;
	node() {}
	node(ll a, ll b) : dis(a), pos(b) {}
	bool operator < (const node &u) const {
		return dis > u.dis;
	}
};
priority_queue<node> pq;

void dij(int S, ll *dis) {
	for (int i = 1; i <= n; ++i) {
		dis[i] = inf;
	}
	memset(vis, 0, sizeof(vis));
	dis[S] = 0;
	pq.push(node(0, S));
	while (pq.size()) {
		int u = pq.top().pos;
		pq.pop();
		if (vis[u]) {
			continue;
		}
		vis[u] = 1;
		for (pii p : G[u]) {
			ll v = p.fst, d = p.scd;
			if (dis[v] > dis[u] + d) {
				dis[v] = dis[u] + d;
				if (!vis[v]) {
					pq.push(node(dis[v], v));
				}
			}
		}
	}
}

void solve() {
	scanf("%lld%lld%lld%lld", &n, &m, &S, &T);
	while (m--) {
		ll u, v, d;
		scanf("%lld%lld%lld", &u, &v, &d);
		G[u].pb(make_pair(v, d));
		G[v].pb(make_pair(u, d));
	}
	for (int s = 1; s <= n; ++s) {
		dij(s, dis[s]);
	}
	for (int i = 1; i <= n; ++i) {
		G[i].clear();
	}
	for (int i = 1; i <= n; ++i) {
		ll t, c;
		scanf("%lld%lld", &t, &c);
		for (int j = 1; j <= n; ++j) {
			if (dis[i][j] <= t && i != j) {
				G[i].pb(make_pair(j, c));
			}
		}
	}
	dij(S, f);
	printf("%lld", f[T] < inf ? f[T] : -1LL);
}

int main() {
	int T = 1;
	// scanf("%d", &T);
	while (T--) {
		solve();
	}
	return 0;
}
```

---

### 题解 2：CF 95C题解

- 作者：Komorebi_03（UID 748679）
- 发布时间：2023-05-05 20:04
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/2che69eo

### 思路：
跑两边 Dijkstra。

第一次跑 $n$ 次 Dijkstra，求出所有点间的最短路。

然后建新图再跑一次 Dijkstra，求出 $S$ 点到 $T$ 点的最短路。

注意开 long long，并且 INF 要设大一点（~~因为这个被卡了好几发~~。
```cpp
// Problem: CF95C Volleyball
// Contest: Luogu
// URL: https://www.luogu.com.cn/problem/CF95C
// Memory Limit: 250 MB
// Time Limit: 2000 ms
// 
// Powered by CP Editor (https://cpeditor.org)

//By:Komorebi_03
#include<bits/stdc++.h>
using namespace std;
#define clear(a) memset(a,0,sizeof a)
#define int long long
const int INF = 0x7fffffffffffffff;
const int N = 1e6+5;
int n,m,s,t,dis[N],dist[N],cost[N];
bool vis[N];
vector<pair<int,int>> g[N],G[N];
inline int read()
{
	int x=0,f=1;char ch=getchar();
	while (ch<'0'||ch>'9'){if (ch=='-') f=-1;ch=getchar();}
	while (ch>='0'&&ch<='9'){x=x*10+ch-48;ch=getchar();}
	return x*f;
}

void DJ1(int s)
{
	clear(vis);
	for (int i=0;i<=n;i++)
		dis[i]=INF;
	dis[s]=0;
	priority_queue<pair<int,int>> q;
	q.push(make_pair(0,s));
	while (!q.empty())
	{
		int u=q.top().second;
		q.pop();
		if(vis[u])
			continue;
		vis[u]=true;
		for (int i=0;i<g[u].size();i++)
		{
			int v=g[u][i].first;
			if(!vis[v] && dis[v]>g[u][i].second+dis[u])
			{
				dis[v]=g[u][i].second+dis[u];
				q.push(make_pair(-dis[v],v));
			}
		}
	}
	for (int i=1;i<=n;i++)
		if(i!=s && dis[i]<=dist[s])
			G[s].push_back(make_pair(i,cost[s]));
}

void DJ2(int s)
{
	clear(vis);
	for (int i=0;i<=n;i++)
		dis[i]=INF;
	dis[s]=0;
	priority_queue<pair<int,int>> q;
	q.push(make_pair(0,s));
	while (!q.empty())
	{
		int u=q.top().second;
		q.pop();
		if(vis[u])
			continue;
		vis[u]=true;
		for (int i=0;i<G[u].size();i++)
		{
			int v=G[u][i].first;
			if(!vis[v] && dis[v]>G[u][i].second+dis[u])
			{
				dis[v]=G[u][i].second+dis[u];
				q.push(make_pair(-dis[v],v));
			}
		}
	}
}

signed main()
{
	n=read();
	m=read();
	s=read();
	t=read();
	for (int i=1;i<=m;i++)
	{
		int u=read();
		int v=read();
		int w=read();
		g[u].push_back(make_pair(v,w));
		g[v].push_back(make_pair(u,w));
	}
	for (int i=1;i<=n;i++)
	{
		dist[i]=read();
		cost[i]=read();
	}
	for (int i=1;i<=n;i++)
		DJ1(i);
	DJ2(s);
	if(dis[t]==INF)
		cout<<-1;
	else
		cout<<dis[t];
	return 0;
	//Amireux_35
}
```

---

### 题解 3：题解 CF95C 【Volleyball】

- 作者：ifyml（UID 57146）
- 发布时间：2018-04-19 14:34
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/zorheyrl

这题就是用了两遍dijkstra（队列优化）  
第一次是用来建一个新图  
第二次就找最短路


```cpp
#include<cstdio>
#include<queue>
#include<vector>
#include<cstring>
#define N 1001
using namespace std;
int n,m,s,f,a,b;
struct ss{
	int to;
	long long c;
	bool operator < (const ss &r)const
	{return r.c<c;}//重载小于符号：让它明白你的优先队列的优先级
};
vector<ss> q[N*2],q2[N*2];//两个图:原图和新图
int d[N],co[N],used[N];
long long dis[N],di;
void dij1(int ok)
{
	for(int i=0;i<=n;i++)dis[i]=9999999999999,used[i]=0;
    //这个地方要注意：它的数据的距离很大，所以初始化要更大...
	dis[ok]=0;
	priority_queue<ss> que;
	que.push((ss){ok,0});
	while(!que.empty())
	{
		ss te=que.top();que.pop();
		int to=te.to;
		if(used[to])continue;//如果已经得到最优值，就无需再继续
		used[to]=1;
		for(int i=0;i<q[to].size();i++)
		{
			int v=q[to][i].to;
			long long dist=q[to][i].c+dis[to];
			if(!used[v]&&dist<dis[v])
			{
				dis[v]=dist;
				que.push((ss){v,dis[v]});//加入队列
			}
		}
	}
	for(int i=1;i<=n;i++)
	 if(i!=ok&&d[ok]>=dis[i])
		q2[ok].push_back((ss){i,co[ok]});
        //开始建图：这个点和能到达的点建边，以cost为边权，
        //第二遍只需找最短路，就可以找到起点到终点的最小代价
}
void dij2(int ok)
{
	for(int i=0;i<=n;i++)dis[i]=9999999999999,used[i]=0;
	dis[ok]=0;
	priority_queue<ss> que;
	que.push((ss){ok,0});
	while(!que.empty())
	{
		ss te=que.top();que.pop();
		int to=te.to;
		if(used[to])continue;
		used[to]=1;
		for(int i=0;i<q2[to].size();i++)
		{
			int v=q2[to][i].to;
			long long dist=q2[to][i].c+dis[to];
			if(!used[v]&&dist<dis[v])
			{
				dis[v]=dist;
				que.push((ss){v,dis[v]});
			}
		}
	}
	if(dis[f] == 9999999999999)printf("-1\n");//不能到达
	else printf("%lld\n",dis[f]);//输出最小代价
}
int main()
{
	scanf("%d%d%d%d",&n,&m,&s,&f);
    for(int i=1;i<=m;i++)
	 {
		 scanf("%d%d%lld",&a,&b,&di);
		 q[a].push_back((ss){b,di});//建边
		 q[b].push_back((ss){a,di});
	 }
    for(int i=1;i<=n;i++)
	 scanf("%d%d",&d[i],&co[i]);//每辆车的行驶距离和相应费用
	for(int i=1;i<=n;i++)
	 dij1(i);
	dij2(s);
	return 0;//完美结束
}

```

---

### 题解 4：题解：CF95C Volleyball

- 作者：Rocketcar（UID 1449703）
- 发布时间：2024-12-16 13:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gtf5y794

### 思路
其实就是 Dijkstra 算法的模板题。

考虑使用 Dijkstra 最短路算法。\
学习链接（[Dijkstra](https://www.luogu.com.cn/article/13x1az3d)）

题目给出了一张 $n$ 个点，$m$ 条边的无向图，并不是让我们直接跑最短路，而是每个点有一个 $t$ 和 $c$，表示这个点最多跑 $t$ 的距离，需要 $c$ 的花费。

那么思路就非常明显了：

- 先直接建图跑最短路，算出以所有点为起点的最短路 $dis_{i, j}$。
- 双重循环判断两点 $i$，$j$，是否 $dis_{i, j} \le t_{i}$，如果是就可以直接建一条边权为 $c_{i}$ 边。\
（注意：**不要建重边**）
- 然后再跑一边最短路，算出起点到终点的最短路径即可。

### 代码：
```cpp
#include <bits/stdc++.h>
typedef long long LL;
using namespace std;
#define int long long
const int INF = 1e18;
const int N = 2e3 + 5;

struct Edge {
	int v, w;
};
struct Node {
	int id, w;
	bool operator < (const Node & a) const {
		return w > a.w;
	}
};
vector<Edge> G[N] ;
int n, m, dis[N][N], vis[N], s, t, T[N], c[N];
void Dijkstra(int *dis, int ss) {
	for (int i = 1; i <= n; i++) {
		dis[i] = INF;
		vis[i]  = 0;
	}
	priority_queue<Node> Q;
	dis[ss] = 0;
	Q.push({ss, 0});
	while (!Q.empty()) {
		int u = Q.top().id;
		Q.pop();
		if (vis[u] == true) continue ;
		vis[u] = true;
		for (int i = 0; i < G[u].size(); i++) {
			int v = G[u][i].v, w = G[u][i].w;
			if (vis[v] == false && dis[v] > dis[u] + w) {
				dis[v] = dis[u] + w;
				Q.push({v, dis[v]});
			}
		}
	}
	return ;
}
void add_edge(int u, int v, int w) {
	G[u].push_back({v, w});
	G[v].push_back({u, w});
	return ;
}
void work() {
	cin >> n >> m >> s >> t;
	for (int i = 1; i <= m; i++) {
		int u, v, w;
		cin >> u >> v >> w;
		add_edge(u, v, w);
	}
	for (int i = 1; i <= n; i++) Dijkstra(dis[i], i);
	for (int i = 1; i <= n; i++) G[i].clear();
	for (int i = 1; i <= n; i++) cin >> T[i] >> c[i];
	for (int i = 1; i <= n; i++) {
		for (int j = 1; j <= n; j++) {
			if (i == j) continue ;
			if (dis[i][j] <= T[i]) {
				G[i].push_back({j, c[i]});
			}
		}
	}
	Dijkstra(dis[s], s);
	if (dis[s][t] != INF) cout << dis[s][t] << '\n';
	else cout << -1 << '\n'; 
	return ;
}

signed main() {
    ios::sync_with_stdio(false); cin.tie(0); cout.tie(0);
	work();
	return 0;
}
```

---

### 题解 5：题解：CF95C Volleyball

- 作者：OIer_ACMer（UID 415773）
- 发布时间：2024-08-08 22:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/aysklw86

# 题目解析：

本题由于十分复杂，又是限制车费又是限制每辆车行驶距离的。所以，我们要“逆其道而行之”。

我们可以首先用迪杰斯特拉算法从 $1$ 到 $n$ 枚举每一个点，找出每个点到其它所有点的最短路，并用 $dis$ 数组储存。

之后，到了第二步，求最短花费。我们再把花费看作距离，再跑一个最短路，不过，这个时候的**最短路由于每辆车有其固定的行驶距离**，所以只有在满足车的最大行驶距离时，才可以更新。再说简单点，这部分就相当于重新建一次图，只不过区别是再每次添加权值时直接进行求解计算代价，不用建完图之后再一一求解，且不用存图，减少了空间复杂度炸的风险。

最后，由于数据最终答案太大，所以在这里建议开长长整型数组，且数组范围一定要开够。

还有，本题我们最好用[数组对](https://blog.csdn.net/sevenjoin/article/details/81937695)来存放每个点下标以及其答案，因为优先队列时间复杂度不是很稳定，但主要原因是，容易写错~~本人亲测~~！！！

# 代码如下：

```

#include <bits/stdc++.h>
using namespace std;
#define INF 0x3f3f3f3f3f3f3f3f
#define int long long
struct node
{
    int to, val, next;
} edge[1000009];
int head[1000009], cnt;
void add(int u, int v, int w)
{
    edge[++cnt].to = v;
    edge[cnt].next = head[u];
    edge[cnt].val = w;
    head[u] = cnt;
}
int n, m;
int st, ed;
// int t[1000009], c[1000009];

int vis[1009];
int dis[1009][1009];
int cover[1009], w[1009];
int cost[1009];
void dij(int s)
{
    memset(vis, 0, sizeof(vis));
    fill(dis[s] + 1, dis[s] + 1 + n, INF);
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> q;
    q.push(make_pair(0, s));
    dis[s][s] = 0;
    while (!q.empty())
    {
        int u = q.top().second;
        q.pop();
        if (vis[u])
        {
            continue;
        }
        vis[u] = 1;
        for (int i = head[u]; i; i = edge[i].next)
        {
            int v = edge[i].to;
            int w = edge[i].val;
            if (dis[s][v] > dis[s][u] + w)
            {
                dis[s][v] = dis[s][u] + w;
                q.push(make_pair(dis[s][v], v));
            }
        }
    }
}
signed main()
{
    cin >> n >> m;
    cin >> st >> ed;
    for (int i = 1; i <= m; i++)
    {
        int u, v, w;
        cin >> u >> v >> w;
        add(u, v, w);
        add(v, u, w);
    }
    for (int i = 1; i <= n; i++)
    {
        cin >> cover[i] >> w[i];
        dij(i);
    }
    fill(cost + 1, cost + 1 + n, INF);
    memset(vis, 0, sizeof(vis));
    cost[st] = 0;
    while (1)
    {
        int v = -1;
        for (int u = 1; u <= n; ++u)
        {
            // cout << vis[u] << endl;
            if (vis[u] == 0 && (v == -1 || cost[u] < cost[v]))
            {
                v = u;
            }
        }
        if (v == -1)
        {
            break;
        }
        vis[v] = 1;
        for (int u = 1; u <= n; ++u)
        {
            if (dis[v][u] <= cover[v])
            {
                cost[u] = min(cost[u], cost[v] + w[v]);
            }
        }
    }
    if (cost[ed] == INF)
    {
        cout << -1 << endl;
    }
    else
    {
        cout << cost[ed] << endl;
    }
    return 0;
}

```

---

### 题解 6：题解：CF95C Volleyball

- 作者：aaa_lvzekai（UID 1055005）
- 发布时间：2024-05-25 21:24
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/9krpmd9e

## 注意事项

- 如果你 WA on test 3，请检查是否在无解时输出 $-1$。（翻译没说）
- 如果你 RE on test 22 or 32，请检查是否将数组开大。（比如 $1000000$）

## 题意

给定一个无向正权图，每次在 $i$ 点给定 $t$，$c$。表示可以在 $i$ 点走到距离 $\le t$ 的一个点，花费为 $c$。告诉你起点、终点，求最少花费。

## 思路

很明显，我们可以每次在第 $i$ 个结点跑 Dijkstra。然后把距离 $\le t$ 的加入 wait_add 数组，并按照 wait_add 来建边权为 $c$ 的有向图跑 Dijkstra 即可。

## AC代码
```
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll N=1000010,INF=0x3f3f3f3f3f3f3f3f;
ll n,m,s,t,cnt,dist[N];
pair<pair<ll,ll>,ll> wait_add[N];
ll h[N],e[N],w[N],ne[N],idx;
bool vis[N];
void add(ll x,ll y,ll z)
{
	e[idx]=y,w[idx]=z,ne[idx]=h[x],h[x]=idx++;
}
void dijkstra(ll start)
{
	priority_queue<pair<ll,ll>,vector<pair<ll,ll>>,greater<pair<ll,ll>>> heap;
	pair<ll,ll> u;
	heap.push({0,start});
	memset(dist,0x3f,sizeof(dist));
	dist[start]=0;
	memset(vis,false,sizeof(vis));
	while(heap.size())
	{
		u=heap.top();
		heap.pop();
		if(vis[u.second])
		{
			continue;
		}
		vis[u.second]=true;
		for(int i=h[u.second],j;~i;i=ne[i])
		{
			j=e[i];
			if(dist[j]>dist[u.second]+w[i])
			{
				dist[j]=dist[u.second]+w[i];
				heap.push({dist[j],j});
			}
		}
	}
}
int main()
{
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>m;
	cin>>s>>t;
	memset(h,-1,sizeof(h));
	while(m--)
	{
		ll x,y,z;
		cin>>x>>y>>z;
		add(x,y,z),add(y,x,z);
	}
	for(int i=1;i<=n;i++)
	{
		ll x,y;
		cin>>x>>y;
		dijkstra(i);
		for(int j=1;j<=n;j++)
		{
			if(i!=j&&dist[j]<=x)
			{
				cnt++;
				wait_add[cnt].first.first=i,wait_add[cnt].first.second=j,wait_add[cnt].second=y;
			}
		}
	}
	memset(h,-1,sizeof(h)),idx=0;
	for(int i=1;i<=cnt;i++)
	{
		add(wait_add[i].first.first,wait_add[i].first.second,wait_add[i].second);
	}
	dijkstra(s);
	if(dist[t]>=INF/2)
	{
		cout<<-1<<"\n";
	}
	else
	{
		cout<<dist[t]<<"\n";
	}
	return 0;
}
```

---

### 题解 7：CF95C 题解

- 作者：Yealin（UID 706523）
- 发布时间：2023-10-09 20:46
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/y94wdx2d

## Solution 

很水的最短路题。

很显然地先对原有的图跑一遍最短路，假如 $dis_{i,j} \leq t_i$，就可以从 $i \to j$，花费为 $c_i$，所以再建出一个图，用 $c_i$ 做为边权，求出 $S$ 到 $T$ 的最短路即可。总的时间复杂度为 $O(n^2 \log n)$。

注意开 `long long`。

```cpp
#include<bits/stdc++.h>
#define int long long
#define x first
#define y second 
#define il inline 
#define db double
#define il inline 
#define low(x) x&-x 
#define pb(x) push_back(x) 
#define debug() puts("-------")  
using namespace std;
typedef pair<int,int> pii;
typedef pair<int,pii> PII; 
const int N=1010,INF=1e18+7;  
int n,m; 
int S,T; 
pii a[N]; 
bool st[N]; 
int dise[N]; 
int dis[N][N]; 
int h[N],idx=0;  
int he[N],idxe=0; 
struct Node{ 
	int w; 
	int to,ne; 
}tr[N<<1],tre[N*N];  
struct Mind{  
	il bool operator<(Mind &Cyan)const{ } 
}; 
il int read(){ 
	int x=0,f=1; char c=getchar();
	while(c<'0'||c>'9'){ if(c=='-') f=-1; c=getchar(); } 
	while(c>='0'&&c<='9'){ x=(x<<3)+(x<<1)+c-48; c=getchar(); } 
	return x*f;
} 
il void add(int u,int v,int w){
	tr[idx].w=w,tr[idx].to=v,tr[idx].ne=h[u],h[u]=idx++; 
} 
il void adde(int u,int v,int w){
	tre[idxe].w=w,tre[idxe].to=v,tre[idxe].ne=he[u],he[u]=idxe++; 
} 
il void dij(int s){ 
	priority_queue<pii> q; 
	memset(st,false,sizeof st); 
	dis[s][s]=0; q.push({0,s}); 
	while(!q.empty()){ 
		int u=q.top().y; q.pop(); 
		if(st[u]) continue; st[u]=true; 
		for(int i=h[u];i!=-1;i=tr[i].ne){
			int to=tr[i].to; 
			if(dis[s][to]>dis[s][u]+tr[i].w){
				dis[s][to]=dis[s][u]+tr[i].w; 
				q.push({-dis[s][to],to}); 
			} 
		} 
	} 
} 
il void dije(int s){ 
	priority_queue<pii> q; 
	memset(st,false,sizeof st); 
	dise[s]=0; q.push({0,s}); 
	while(!q.empty()){ 
		int u=q.top().y; q.pop(); 
		if(st[u]) continue; st[u]=true; 
		for(int i=he[u];i!=-1;i=tre[i].ne){
			int to=tre[i].to; 
			if(dise[to]>dise[u]+tre[i].w){
				dise[to]=dise[u]+tre[i].w; 
				q.push({-dise[to],to}); 
			} 
		} 
	} 
} 
signed main(){ 
	memset(h,-1,sizeof h); 
	memset(he,-1,sizeof he); 
	n=read(),m=read(),S=read(),T=read(); 
	for(int i=1;i<=n;i++) for(int j=1;j<=n;j++) dis[i][j]=INF,dise[i]=INF; 
	while(m--){ 
		int u=read(),v=read(),w=read(); 
		add(u,v,w),add(v,u,w); 
	} for(int i=1;i<=n;i++) a[i].x=read(),a[i].y=read(); 
	for(int i=1;i<=n;i++){
		dij(i); 
		for(int j=1;j<=n;j++){
			if(dis[i][j]<=a[i].x){ 
				adde(i,j,a[i].y);
			} 
		} 
	} dije(S); printf("%lld\n",(dise[T]==INF)?-1:dise[T]); 
	return 0; 
} /* */ 
```

---

### 题解 8：CF95C题解

- 作者：yi_fan0305（UID 715213）
- 发布时间：2023-05-05 20:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3noo5rhn

一看题，好像是最短路，数据范围 $n \le 1000$，可以跑 dijkstra，但是他要求每个点最远走 $t_i$ 的距离，所以我们要预处理出点两两之间的距离，跑 $n$ 遍 dijkstra 即可。

处理完之后，就可以根据 $t_i$ 和 $c_i$ 建新图了，在新图上跑一边最短路求出答案即可。最后的最后，一定要注意，如果不能到达，要输出 $-1$。~~这个翻译没说。~~

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef pair<ll, int> pli;

const int N = 1010;

int n, m, S, T;
ll t[N], c[N];
ll dis[N][N], Dis[N];
bool vis[N];
vector<pli> son[N], nson[N];

void dij(int s) {
	priority_queue<pli, vector<pli>, greater<pli> > q;
	for (int i = 1; i <= n; ++ i) {
		dis[s][i] = 1e18;
		vis[i] = 0;
	}
	dis[s][s] = 0;
	q.push({0, s});
	while (! q.empty()) {
		int u = q.top().second;
		q.pop();
		if (vis[u])	continue;
		vis[u] = 1;
		for (auto [w, v] : son[u]) {
			if (dis[s][v] > dis[s][u] + w) {
				dis[s][v] = dis[s][u] + w;
				q.push({dis[s][v], v});
			}
		}
	}
}

void Dij(int s) {
	priority_queue<pli, vector<pli>, greater<pli> > q;
	for (int i = 1; i <= n; ++ i) {
		Dis[i] = 1e18;
		vis[i] = 0;
	}
	Dis[s] = 0;
	q.push({0, s});
	while (! q.empty()) {
		int u = q.top().second;
		q.pop();
		if (vis[u])	continue;
		vis[u] = 1;
		for (auto [w, v] : nson[u]) {
			if (Dis[v] > Dis[u] + w) {
				Dis[v] = Dis[u] + w;
				q.push({Dis[v], v});
			}
		}
	}
}

int main() {
	scanf("%d%d%d%d", &n, &m, &S, &T);
	for (int i = 1, x, y; i <= m; ++ i) {
		ll w;
		scanf("%d%d%lld", &x, &y, &w);
		son[x].push_back({w, y});
		son[y].push_back({w, x});
	}
	for (int i = 1; i <= n; ++ i) {
		scanf("%lld%lld", &t[i], &c[i]);
		dij(i);
	}
	for (int i = 1; i <= n; ++ i) {
		for (int j = 1; j <= n; ++ j) {
			if (dis[i][j] <= t[i]) {
				nson[i].push_back({c[i], j});
			}
		}
	}
	Dij(S);
	if (Dis[T] == 1e18) {
		puts("-1");
		return 0;
	}
	printf("%lld\n", Dis[T]);
	return 0;
}
```

---

### 题解 9：CF95C 题解

- 作者：Bulyly（UID 295398）
- 发布时间：2023-02-17 21:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/y8rxd17g

### 题意
给出 $n$ 个节点，每个点都有一辆车。每辆车都有一个最远行驶距离和代价，**且只能到最大路程的节点。** 每辆车只能用一次，求从起点 $x$ 到终点 $y$ 的最小花费，若不能到达输出 $-1$。

### 思路
先做一遍全源最短路，求出每个点对之间的最短距离。然后再以 $x$ 为起点，做一遍单源最短路，与朴素最短路相比，此题距离更新时需要满足车的距离**不小于**点对之间的距离。

下附代码：
```cpp
#include <cstdio> 
#include <cstring>
#include <iostream>
#include <algorithm>
#include <queue>
#include <vector>
#define x first
#define y second

using namespace std;

typedef long long LL;
typedef pair<LL,LL> PLL;
const int N=2010;
const LL INF=0x3f3f3f3f3f3f3f3f;
vector<PLL> edge[N];
int n,m,x,y;
LL dist[N][N];
bool st[N];
LL cost[N],path[N],w[N];

void dijkstra1(int s)
{
	memset(st,false,sizeof st);
	fill(dist[s]+1,dist[s]+n+1,INF);
    priority_queue<PLL,vector<PLL>,greater<PLL>> q;
    dist[s][s]=0;
	q.push({0,s});
    while(q.size())
    {
    	int t=q.top().y;q.pop();
    	if(st[t])  continue;
    	st[t]=true;
    	for(auto v:edge[t])
    	{
    		LL j=v.x,w=v.y;
    		if(dist[s][j]>dist[s][t]+w)
    		{
    			dist[s][j]=dist[s][t]+w;
    			q.push({dist[s][j],j});
			}
		}
    }
}

void dijkstra2()
{
	fill(cost+1,cost+n+1,INF);
	memset(st,false,sizeof st);
	cost[x]=0;
	for(int i=1;i<=n;i++)
	{
		int t=-1;
		for(int j=1;j<=n;j++)
		    if(!st[j] && (t==-1||cost[t]>cost[j]))
		       t=j;
		st[t]=1;
		for(int j=1;j<=n;j++)
			if(dist[t][j]<=path[t])
			   cost[j]=min(cost[j],cost[t]+w[t]);
	}
}

int main()
{
	scanf("%d%d",&n,&m);
	scanf("%d%d",&x,&y);
	
	for(int i=1;i<=m;i++)
	{
		int a,b;LL c;
		scanf("%d%d%lld",&a,&b,&c);
		edge[a].push_back({b,c});
		edge[b].push_back({a,c});
	}
	
	for(int i=1;i<=n;i++)  dijkstra1(i); 
	for(int i=1;i<=n;i++)  scanf("%lld%lld",&path[i],&w[i]);
	dijkstra2();
	if(cost[y]==INF)  puts("-1");
	else printf("%lld\n",cost[y]);
	
	return 0;
}
```
完结撒花~

---

### 题解 10：CF95C

- 作者：wzy2021（UID 186091）
- 发布时间：2022-03-01 15:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ravtze2f

跑两遍最短路。

设 $dis_{i,j}$ 表示从 $i$ 走到 $j$ 的最短路径，注意这里不是乘车。

对于每一个在 $i$ 位置的司机，

如果 $dis_{i,j} \leq t_i$，则 $i$ 司机就可以从 $i$ 开到 $j$，花费为 $c_i$,

我们就再建一个图，若能乘车从 $i$ 到 $j$ 并要花费 $c$，那么我们就连一条从 $i$ 到 $j$，长度为 $c$ 的边。

最后我们在上图的基础上，求一遍最短路，求出 $x$ 到 $y$ 的最小花费。

备注：发现 $n, m \leq 1000$，$dis_{i, j}$ 就 $n$ 遍 Dijskra 算出即可。

~~~cpp
#include <queue>
#include <vector>
#include <cstdio>
#include <iostream>
using namespace std;

typedef long long ll;

const int N = 1010;
const ll inf = (1ll << 60);

int n, m;
int vis[N];
ll dis[N][N];
int t[N], c[N];
vector <pair <int, ll> > e[N]; // 用 vector 存图

int read() {
	int x = 0, f = 1;
	char ch = getchar();
	while (ch < '0' || ch > '9') {
		if (ch == '-') f = -1;
		ch = getchar();
	}
	while (ch >= '0' && ch <= '9') {
		x = (x << 1) + (x << 3) + (ch ^ 48);
		ch = getchar();
	}
	if (f == 1) return x;
	else if (f == -1) return -x;
}

void dij (int s) { // 以 s 为起点求到其他点的最短路
	priority_queue <pair<ll, int> > pq;
	for (int i = 1; i <= n; ++i) {
		dis[s][i] = inf; vis[i] = false; // 每次都要把 vis[i] 清空
	}
	pq.push (make_pair (0, s)); dis[s][s] = 0;
	while (!pq.empty()) {
		int u = pq.top().second; ll d = -pq.top().first; pq.pop();
		if (vis[u]) continue;
		vis[u] = true;
		for (int i = 0; i < e[u].size(); ++i) {
			pair <int, ll> v = e[u][i];
			if (dis[s][v.first] > d + v.second) {
				dis[s][v.first] = d + v.second; pq.push (make_pair (-dis[s][v.first], v.first)); // 由于是大根堆，所以进入 pq 的权值变号，保证是小的先。
			}
		}
	}
}

int main() {
	int x, y;
	n = read(); m = read(); x = read(); y = read();
	for (int i = 1; i <= m; ++i) {
		int u, v, w; u = read(); v = read(); w = read();
		e[u].push_back (make_pair (v, w)); e[v].push_back (make_pair (u, w));
	}
	for (int i = 1; i <= n; ++i) {
		t[i] = read(); c[i] = read(); 
	}
	for (int i = 1; i <= n; ++i) {
		dij (i); // 对于每个 i 都求一次最短路
	}
	for (int i = 1; i <= n; ++i) {
		e[i].clear(); // 要新建图，别忘清空！！！
	}
	for (int i = 1; i <= n; ++i) {
		for (int j = 1; j <= n; ++j) {
			if (dis[i][j] <= t[i] && i != j) { // 注意：i != j
				e[i].push_back (make_pair (j, c[i]));
			}
		}
	}
	dij (x); // 起点是 x，不是 1。
	if (dis[x][y] == inf) printf ("-1\n");
	else printf ("%lld\n", dis[x][y]);
	return 0;
}
~~~

---

### 题解 11：CF95C 题解

- 作者：Vitamin_B（UID 743373）
- 发布时间：2024-06-18 11:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/vbkbsxol

# 思路
先跑一遍全源最短路（要用 $n$ 次 dijkstra，floyd 可能会超时）算出距离，然后给 $dis_{i\to j}\le t$ 的点对连上一条边跑最短路算距离。

[Code](https://codeforces.com/problemset/submission/95/266255338)。

---

