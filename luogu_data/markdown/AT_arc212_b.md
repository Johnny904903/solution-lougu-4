# AT_arc212_b [ARC212B] Stones on Grid

- 难度：提高+/省选−（difficulty=4）
- 标签：图论建模, 最短路
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc212_b

## 题目描述

有一个 $N$ 行 $N$ 列的方格。第 $i$ 行从上数、第 $j$ 列从左数的格子被称作 $(i,j)$。

你需要依次进行 $i=1,2,\ldots,M$ 次如下操作：

- 操作 $i$：选择是否在格子 $(x_i, y_i)$ 上放置一颗石子。如果选择放置石子，则需要支付 $c_i$ 的花费；否则不花费任何费用。

但是，**你必须在第 1 次操作中放一颗石子**。

请判断是否能够实现以下目标，如果可以，请求出最小的总花费。

- 目标：对于每个 $i\ (1 \leq i \leq N)$，第 $i$ 行所放石子的数量恰好等于第 $i$ 列所放石子的数量。

## 输入格式

输入由标准输入给出，格式如下：

> $N\ M$  
> $x_1\ y_1\ c_1$  
> $x_2\ y_2\ c_2$  
> $\vdots$  
> $x_M\ y_M\ c_M$

## 输出格式

如果无法达成目标，输出 `-1`。如果可以，请输出实现目标的最小总花费。

## 样例

### 样例输入 #1

```text
4 5
2 4 5
4 1 2
2 1 3
3 3 9
1 2 4
```

### 样例输出 #1

```text
11
```

### 样例输入 #2

```text
3 3
1 1 1000000000
2 2 100000000
3 3 10000000
```

### 样例输出 #2

```text
1000000000
```

### 样例输入 #3

```text
2 1
1 2 10
```

### 样例输出 #3

```text
-1
```

## 提示

### 样例解释1

可以通过在第 1、2、5 次操作中各放一个石子来达成目标。

此时总花费为 $5+2+4=11$。为了实现目标，无法做到比 $11$ 更少，因此输出为 $11$。

### 样例解释2

你必须在第 1 次操作中放一颗石子。

### 题目约束

- $1 \le N, M \le 2 \times 10^5$
- $1 \le x_i, y_i \le N$
- $1 \le c_i \le 10^9$
- $(x_i, y_i)$ 两两不同。
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 16 篇，已抓取 16 篇）

### 题解 1：题解：AT_arc212_b [ARC212B] Stones on Grid

- 作者：Fall_Dream（UID 1373205）
- 发布时间：2026-01-13 20:58
- 点赞：15
- 原文链接：https://www.luogu.com.cn/article/0luv4yn9

我们把 $(x,y,c)$ 的石头看作 $x\to y$，边权为 $c$ 的边。则约束可看作所有点的入度和出度相同。即选择若干个边，使得边权和最小且所有点的入度和出度相同，并且必须包含边 1。\
由于这个图是有向图，所以满足要求的图都是若干个环加起来的图。因为边权为正，所以我们可以选一个边权和最小的环。

:::info[证明满足要求的图都是若干个环加起来]  
使用反证法：

假设 $G$ 是一个 DAG 且每个点入度等于出度。
取 $G$ 的一个拓扑序 $v_1, v_2, \dots, v_n$，因为是 DAG，所有边从编号小的指向编号大的。考虑最后一个顶点 $v_n$，它没有出边（因为没有编号比它大的顶点），所以出度为 0。但入度等于出度，所以入度也为 0。  
那么在子图 $G \setminus \{v_n\}$ 中，$v_{n-1}$ 成为最后一个顶点，同理它的出边只能指向 $v_n$（但 $v_n$ 已删去，因此 $v_{n-1}$ 出度为 $0$），因此入度也为 0。  
以此类推，可推出所有点的出入度均为 $0$，即 $G$ 为空图。  
所以若 $G$ 有边，则不可能同时是 DAG 且所有点入度等于出度。而题目要求 $G$ 不为空，于是得证。
:::


于是原问题转化为求必选边 1 的最小环，求出 $y_1 \to x_1$ 的最短路即可。

```cpp
 
#include<bits/stdc++.h>
#define int long long
#define x first
#define y second
#define rep(i,l,r) for(int i=l;i<=r;i++)
using namespace std;
typedef pair<int,int> pii;
constexpr int mod=998244353;
int n,x[1000005],y[1000005],z[1000005],dis[1000005],m;
vector<pii>e[1000005];
signed main(){
	memset(dis,0x3f,sizeof dis);
	cin>>n>>m;
	priority_queue<pii,vector<pii>,greater<pii>>q;
	rep(i,1,m){
		cin>>x[i]>>y[i]>>z[i];
		if(i==1&&x[i]==y[i]) cout<<z[i],exit(0);
		if(i==1) q.push({y[i],0});
		e[x[i]].push_back({y[i],z[i]});
	}
	while(!q.empty()){
		auto [u,qwq]=q.top();q.pop();
		if(qwq>dis[u]) continue;
		for(auto [v,w]:e[u])
			if(dis[v]>qwq+w&&(u!=x[1]||v!=y[1]))
				dis[v]=qwq+w,q.push({v,dis[v]});
	}
	if(dis[x[1]]>1e18) cout<<-1;
	else cout<<z[1]+dis[x[1]];
} 
```

---

### 题解 2：题解：AT_arc212_b [ARC212B] Stones on Grid

- 作者：Sharkat_Star（UID 1508216）
- 发布时间：2026-01-12 10:56
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/liwbua2q

## 题意简述
有一个 $N\times N$ 的网格，现在可以进行 $M$ 次操作，第 $i$ 次操作可以选择在 $(x_i,y_i)$ 放置一个点，花费为 $c_i$。特别的，第一次操作必须放置一个点。

求问要使网格达到以下状态，需要的最小花费：
+ 对于每一个 $i$（$1\le i\le N$），第 $i$ 行和第 $i$ 列放置的点数相同。
## 解题思路
我们先考虑有解的情况，然后由它的条件推出无解的情况。

既然第一个操作是必选的，我们就先在 $(x_1,y_1)$ 放置一个点，然后观察网格的状态：
+ 对于 $x_1$，第 $x_1$ 行已有一个点，还需要在第 $x_1$ 列放置一个点。
+ 对于 $y_1$，第 $y_1$ 列已有一个点，还需要在第 $y_1$ 行放置一个点。

所以我们接下来分两种情况讨论：
+ $x_1=y_1$：已经达到所要求的状态，不需要再操作了。
+ $x_1\ne y_1$：现在还需要满足 $x_1$ 和 $y_1$ 的条件（即行、列上数量相等），我们考虑先满足 $y_1$ 的条件，再找一个 $(x_t,y_t)$ 满足 $x_t=y_1$，在上面放置石子。

对于 $(x_t,y_t)$，又需要重复上面的步骤 . . . 直到放置到某个点 $(y_s,x_1)$，使得 $x_1$ 的条件被满足

发现了吗？最终的放置情况一定是：
$$ (x_1,y_1)\rightarrow (y_1,y_k)\rightarrow (y_k,y_t)\rightarrow \dots \rightarrow(y_s,x_1) $$
这不由得让我们想到环。如果将每一个 $(x_i,y_i)$ 看作一条由 $x_i$ 连向 $y_i$ 的有向边，那么最终的局面必以 $x_1$ 开始形成一个环，且包含边 $(x_1,y_1)$。

最小化花费，直接代入理解，也就是找到包含边 $(x_1,y_1)$的最小环。

其实我们还可以进一步简化问题：已知 $(x_1,y_1)$ 是必选的（即：不能再优化花费），我们不妨把它从环里拿出去，那么剩下的部分就是从 $y_1$ 到 $x_1$ 的一条最短路。

当然，如果不能找到满足条件的路径，就是无解的情况了。

思路部分到此结束，可以去写代码了。
:::warning[注意事项]
观察 $c_i$ 的取值范围，可以知道最终求出的总花费可能很大，会超出 int 范围，所以需要用 **long long** 存储。

同时，给 `dis` 数组赋初值时，注意也要赋 **long long 类型的最大值**（如 `0x3f3f3f3f3f3f3f3f`）。
:::
## AC Code
```cpp
#include<bits/stdc++.h>
//find the min cycle which starts at 1
using namespace std;
long long const INF=0x3f3f3f3f3f3f3f3f;
int const N=2e5+1;
vector<pair<int,long long> > g[N];
bitset<N> vis;
long long dis_g[N];
long long c,s_w,ans=INF;
int n,m,x,y,s_x,s_y;
inline long long read(){
	char ch=getchar();
	long long res=0;
	int f=1;
	while(!isdigit(ch)){
		if(ch=='-'){
			f=-1;
		}
		ch=getchar();
	}
	while(isdigit(ch)){
		res=(res<<1)+(res<<3)+(ch^48);
		ch=getchar();
	}
	return res*f;
}
inline void print(long long x){
	if(x<0){
		putchar('-');
		x=-x;
	}
	if(x>9){
		print(x/10);
	}
	putchar((x%10)^48);
}
inline void dijkstra(int s_x,int s_y,long long s_w,vector<pair<int,long long> > (&g)[N],long long (&dis)[N]){
	priority_queue<pair<long long,int>,vector<pair<long long,int> >,greater<pair<long long,int> > > pq;
	vis.reset();
	memset(dis,INF,sizeof dis);
	pq.push({s_w,s_y});
	dis[s_y]=s_w;
	while(!pq.empty()){
		int u=(pq.top()).second;
		pq.pop();
		if(vis[u]){
			continue;
		}
		vis.set(u);
		for(int i=0;i<g[u].size();++i){
			int v=g[u][i].first,w=g[u][i].second;
			if(dis[u]+w<dis[v]){
				dis[v]=dis[u]+w;
				pq.push({dis[v],v});
			}
		}
	}
}
inline void find_min_path(){
	dijkstra(s_x,s_y,s_w,g,dis_g);
	ans=dis_g[s_x];
	if(ans==INF){
		ans=-1;
	}
}
int main(){
	n=read();
	m=read();
	for(int i=1;i<=m;++i){
		x=read();
		y=read();
		c=read();
		if(i==1){
			s_x=x;
			s_y=y;
			s_w=c;
		}
		g[x].push_back({y,c});
	}
	find_min_path();
	print(ans);
	return 0;
}
/*
 ____   _                     _
|  __| | |                   | |  __           _    __/\__
| |__  | |___   _____   ___  | | / /  _____   | |   \    /
|__  | |  _  | |  _  | |  _| | |/ /  |  _  | |   |  /____\
 __| | | | | | | |_| | | |   | |\ \  | |_| |  | |
|____| |_| |_| |___|_| |_|   |_| \_\ |___|_|  |_|           */
```
听懂请点个赞吧 u！

---

### 题解 3：题解：AT_arc212_b [ARC212B] Stones on Grid

- 作者：Frostveil（UID 1420917）
- 发布时间：2026-01-13 12:04
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/hdcxnvo4

~~个人感觉比第一题更简单~~

## 思路：
我们可以在样例解释一中发现：如果我们把它当做一个图，那么取的三条边恰好构成了一个环！它恰好满足了条件，即每种点在行与列的出现次数相同。

由于第一条边必取。那么，有没有一种可能，最优解是由两个甚至更多的环组成呢？

答案显然是不可能的，因为所有的边权 $c_i ≥ 0$ ，所以只需要取包含第一条边的环就行了，剩下的环只会增加花费，没有必要。

因为不好处理环，且第一条边一定会用到。所以我们先把它“剔”出，然后求从 $y_1$ 到 $x_1$ 的最短路，再加上 $c_1$ 就是最终的最小花费了。

那么这道题就迎刃而解啦。

## code
```
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5+5;
const int INF=1e18;
int n,m,rec_u,rec_v,rec_w,dis[N],inq[N];
struct node{
	int to,val;
};
vector<node>e[N];
void add(int u,int v,int w){
	e[u].push_back({v,w});
} 
void SPFA(int st){
	queue<int>q;
	for(int i=1;i<=n;i++){
		dis[i]=INF;
	}
	q.push(st);
	inq[st]=1;
	dis[st]=0;
	while(!q.empty()){
		int u=q.front();
		q.pop();
		inq[u]=0;
		for(auto v:e[u]){
			if(dis[v.to]>dis[u]+v.val){
				dis[v.to]=dis[u]+v.val;
				if(!inq[v.to]){
					q.push(v.to);
					inq[v.to]=1;
				}
			}
		}
	}
}
signed main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=m;i++){
		int u,v,w;
		cin>>u>>v>>w;
		if(i==1){
			rec_u=u;
			rec_v=v;
			rec_w=w;
		} 
		else{
			add(u,v,w);
		}
	}
	SPFA(rec_v);
	if(dis[rec_u]==INF){
		cout<<-1;
	}
	else{
		cout<<dis[rec_u]+rec_w;
	}
}
```

---

### 题解 4：题解：AT_arc212_b [ARC212B] Stones on Grid

- 作者：Risen_Wind（UID 427045）
- 发布时间：2026-01-13 10:21
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/bh9nqaji

水题，难度很小。

首先我们很容易想到这样一件事：如果你选择了 $(x,y)$ 这个点，那么就必然要选择 $(y,z)$ 这样一个点。也就是有下面这样一个关系：

$$(x,y)\to(y,z)$$

所以我们可以把那两个 $y$ 放在一起，于是就得到了这样一个东西：

$$x\to y\to z$$

很明显，这是一个图。

至于代价就很好考虑了：因为我选了 $(x,y)$ 就会有 $c$ 的代价，所以我可以理解为 $x\to y$ 的边权就是 $c$。

那么要每一行、每一列的石子数量相同，其实就是最后要能回到起点，这样就会形成一个环，正好可以让每一行、每一列都有相同的石子数量。

因为第一次操作必须选，所以我们就从 $y_1$ 开始，看看回到 $x_1$ 的最短路是多长，把这个结果加上 $x_1\to y_1$ 的边权就行了。

**代码实现：**

```cpp
#include<bits/stdc++.h>
#define int long long
#define code using
#define by namespace
#define plh std
code by plh;
inline int read()
{
	int z=0,f=1;
	char c=getchar();
	if(c==EOF)
	{
		exit(0);
	}
	while(c<'0'||c>'9')
	{
		if(c=='-')
		{
			f=-1;
		}
		c=getchar();
	}
	while(c>='0'&&c<='9')
	{
		z=z*10+c-'0';
		c=getchar();
	}
	return z*f;
}
inline void write(int x)
{
	if(x<0)
	{
		putchar('-');
		x=-x;
	}
	static int top=0,stk[106];
	while(x)
	{
		stk[++top]=x%10;
		x/=10;
	}
	if(!top)
	{
		stk[++top]=0;
	}
	while(top)
	{
		putchar(char(stk[top--]+'0'));
	}
}
inline void write(string s)
{
	for(auto i:s)
	{
		putchar(i);
	}
}
int n,m,st,f[200006];
vector<pair<int,int>>v[200006];
void dijkstra(int x)
{
	priority_queue<pair<int,int>,vector<pair<int,int>>,greater<pair<int,int>>>pq;
	pq.push(make_pair(f[x],x));
	while(!pq.empty())
	{
		pair<int,int>p=pq.top();
		pq.pop();
		int u=p.second;
		for(auto i:v[u])
		{
			if(f[i.first]>f[u]+i.second)
			{
				f[i.first]=f[u]+i.second;
				pq.push(make_pair(f[i.first],i.first));
			}
		}
	}
}
void solve()
{
	n=read(),m=read();
	int t=0;
	memset(f,0x3f,sizeof(f));
	for(int i=1,x,y,z;i<=m;i++)
	{
		x=read(),y=read(),z=read();
		v[x].push_back(make_pair(y,z));
		if(i==1)
		{
			st=x;
			t=y;
			f[y]=z;
		}
	}
	dijkstra(t);
	if(f[st]>=(int)(1e15))
	{
		write(-1);
	}
	else
	{
		write(f[st]);
	}
}
signed main()
{
	int T=1;
//	T=read();
	while(T--)
	{
		solve();
	}
	return 0;
}
```

---

### 题解 5：题解：AT_arc212_b [ARC212B] Stones on Grid

- 作者：Hack_Table（UID 1243587）
- 发布时间：2026-08-12 15:59
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ssf00pes

让 $x_i$ 向 $y_i$ 连边，那么题目就变成在这个图上找出一个包含 $x_1$ 到 $y_1$ 的边的环并且这个环的边数最小。 \
去掉 $x_1$ 到 $y_1$ 的一条边，然后去求 $x_1$ 到 $y_1$ 的最短路即可。
:::success[code]
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef double db;
typedef long double ldb;
int n,m;
vector<array<int,2>>edges[200005];
ll dis[200005];
bool vis[200005];
int main(){
	scanf("%d%d",&n,&m);
	array<ll,3> qwq;
	for(int i=1;i<=m;i++){
		int x,y,z;
		scanf("%d%d%d",&x,&y,&z);
		if (i==1){
			qwq={x,y,z};
		}
		edges[x].push_back({y,z});
	}
	for(int i=1;i<=n;i++){
		dis[i]=9e18;
	}
	priority_queue<array<ll,2>>q;
	q.push({0,qwq[1]});
	dis[qwq[1]]=0;
	while(!q.empty()){
		auto [W,x]=q.top();
		q.pop();
		if (vis[x]){
			continue;
		}
		vis[x]=1;
		for(auto [y,w]:edges[x]){
			if (dis[y]>dis[x]+w){
				dis[y]=dis[x]+w;
				q.push({-dis[y],y});
			}
		}
	}
	if (dis[qwq[0]]==9e18){
		puts("-1");
	}else{
		printf("%lld\n",dis[qwq[0]]+qwq[2]);
	}
	return 0;
}
```
:::

---

### 题解 6：题解：AT_arc212_b [ARC212B] Stones on Grid

- 作者：nick_zha（UID 479716）
- 发布时间：2026-05-18 09:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/mtjwx5dy

### 思路

我们把 $x_i,y_i$ 的限制变为 $x_i \to y_i$ 的有向边，权值为 $c_i$，那么问题就变成必须选 $x_1 \to y_1$ 这条边，然后求最小环大小。那我们就在建图的时候不加入 $x_1 \to y_1$ 这条边，然后去求 $y_1$ 到 $x_1$ 的最短路，最后加上 $c_1$ 即可。

### Code

```cpp
#include<bits/stdc++.h>
using namespace std;
const int M = 1e6 + 2;
long long d[M];
struct Node {
	int id;
	long long dis;
	friend bool operator <(Node a, Node b) {
		return a.dis > b.dis;
	}
};
vector<Node>vec[M];
priority_queue<Node>que;
int n, m;
int main() {
	cin >> n >> m;
	memset(d, 0x3f3f, sizeof d);
	int u1 = 0, v1 = 0, w1 = 0;
	for (int i = 1; i <= m; ++i) {
		int u, v, w;
		cin >> u >> v >> w;
		if (i == 1) {
			u1 = u;
			v1 = v;
			w1 = w;
			if (u1 == v1) {
				cout << w1;
				return 0;
			}
		}
		vec[u].push_back((Node) {v, w});
	}
	d[v1] = 0;
	que.push((Node) {v1, 0});
	while (!que.empty()) {
		Node tmp = que.top();
		que.pop();
		int now = tmp.id;
		if (d[now] < tmp.dis)continue;
		for (long signed int i = 0; i < vec[now].size(); ++i) {
			int to = vec[now][i].id;
			if (now == u1 && to == v1)continue;
			if (d[to] > d[now] + vec[now][i].dis) {
				d[to] = d[now] + vec[now][i].dis;
				que.push((Node) {to, d[to]});
			}
		}
	}
	if (d[u1] > 1e18) cout << -1;
	else cout << w1 + d[u1];
	return 0;
}
```

---

### 题解 7：ARC212B 题解

- 作者：Sving1024（UID 1007938）
- 发布时间：2026-01-12 00:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/nlvufi5l

Modnote：移除了[魔怔内容](https://www.luogu.com.cn/paste/841edivp)。

考虑对于每行和每列写一个点，记作 $l_i,r_i$。我们发现每次操作相当于给一个 $l$ 和一个 $r$ 的权值加上 $1$。我们最终要保证 $l_i$ 和 $r_i$ 的权值相等。

我们发现保证两个点权值相等很像网络流的流量守恒，因此我们考虑直接把两个点合并成一个点，或者考虑从 $r_i$ 向 $l_i$ 连一条容量为无穷大的边即可。由于每个点都需要流量守恒，并且有一个边有下界限制，因此我们需要跑无源汇上下界可行最小费用流。

但是进一步观察发现，如果一个流（必然是一个环，否则无法流量守恒）不经过操作 $1$ 对应的边，那么去掉显然不会更劣。因此我们要找到一个经过特定边的最小环。断开那条边，相当与要找最短路。跑迪杰斯特拉即可。

[参考代码](https://atcoder.jp/contests/arc212/submissions/72408624)。

---

### 题解 8：题解：AT_arc212_b [ARC212B] Stones on Grid

- 作者：zhoujiefu（UID 378915）
- 发布时间：2026-01-14 18:25
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9soqyvwp

将每个操作 $(x,y,c)$ 转化成一条 $x$ 连向 $y$ 的边权为 $c$ 的有向边，又因为要选 $(x_1,y_1)$ 这条边，相当于要找一个包含 $(x_1,y_1)$ 这条边，权值最小的环，这样环上的点入度等于出度，也就是行和列对应个数相等。直接做换不好做，转化成以 $y_1$ 原点，求 $y_1$ 到 $x_1$ 的最短路，最后再加上 $c_1$ 就行。
```cpp
#include<bits/stdc++.h>
#ifndef __linux__
#define gc getchar
#define pc putchar
#else
#define gc getchar_unlocked
#define pc putchar_unlocked
#endif
#define int long long
#define pii pair<int,int>
#define fi first
#define se second
#define rep(i,a,b) for(int i=a;i<=b;++i)
#define per(i,a,b) for(int i=a;i>=b;--i)
#define debug(x) cerr<<#x<<'='<<x<<'\n'
using namespace std;
namespace IO{
    template<typename T>
    inline void read(T &x){
        x=0;bool f=1;
        char c=gc();
        while(c<'0'||c>'9'){if(c=='-')f=0;c=gc();}
        while(c>='0'&&c<='9') x=(x<<1)+(x<<3)+(c^48),c=gc();
        x=f?x:-x;
    }
    template<typename T>
    void write(T x){
        if(x<0) pc('-'),x=-x;
        if(x>9) write(x/10);
        pc(x%10+'0');
    }
    inline void read(char &x){while(isspace(x=gc()));}
    inline void read(string &x){
        char c=gc();
        while(isspace(c)) c=gc();
        while(!isspace(c)) x.push_back(c),c=gc();
    }
    inline void write(char x){pc(x);}
    inline void write(string x){for(auto c:x) pc(c);}
};using namespace IO;
const int N=1e6+5,inf=1e18;
int n,m;
struct edge{
    int v,w;
};
vector<edge>g[N];
bool vis[N];
int dis[N];
struct node{
   int u,dis;
   friend bool operator<(node a,node b){
       return a.dis>b.dis;
   }
};
inline void dij(int s){
    rep(i,1,n) dis[i]=inf;
    priority_queue<node>q;
    dis[s]=0;q.push({s,0});
    while(!q.empty()){
        int u=q.top().u;q.pop();
        if(vis[u]) continue;
        vis[u]=1;
        for(edge i:g[u]){
            int v=i.v,w=i.w;
            if(dis[u]+w<dis[v]){
                dis[v]=dis[u]+w;
                q.push({v,dis[v]});
            }
        }
    }
}
signed main(){
    read(n),read(m);
    int x1,y1,c1;
    read(x1),read(y1),read(c1);
    rep(i,2,m){
        int u,v,w;
        read(u),read(v),read(w);
        g[u].push_back({v,w});
    }
    if(x1==y1){write(c1);return 0;}
    dij(y1);debug(dis[x1]);
    if(dis[x1]!=inf) write(c1+dis[x1]);
    else puts("-1");
    return 0;
}
```

---

### 题解 9：题解：AT_arc212_b [ARC212B] Stones on Grid

- 作者：__yuanhaoran（UID 1053324）
- 发布时间：2026-01-13 16:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6fwydps1

[题目链接](https://atcoder.jp/contests/arc212/tasks/arc212_b)

# 思路：
---
考虑现在有一块石头在 $(x,y)$ ,那就需要一块 $(y,x)$ 的石头使它满足限制，如果没有 $(y,x)$ 但有 $(y,z)$ ,那就可以用 $(y,z)$ 这块石头，那么现在就缺一块 $(z,x)$ 的石头，没有 $(y,x)$ 却有 $(z,x)$ 也是同理。

再想一下就是对于每个石头 $(x,y)$ ,让 $x$ 向 $y$ 连一条长度为 $c$ 的边，那题目就转化为了找一个经过第一条边的长度最小的环，找环不好做，可以直接以第一条边的 $y$ 为起点，$x$ 为终点跑最短路，最后加上第一条边的 $c$ 即可。

# code:
---
```cpp
#include<bits/stdc++.h>
using namespace std;
long long n,m,h[200005],qx,qy,u[200005],an,f[200005],cnt;
struct bian{long long n,d,c;}b[200005];
struct node{long long x,y;}d[2000005],aa;
void up(int x)
{
	while(x>1)
	{
		if(d[x].x<d[x/2].x)swap(d[x],d[x/2]),x>>=1;
		else break;
	}
}
void down(int x)
{
	while(x*2<=cnt)
	{
		if(x*2+1>cnt||d[x*2].x<d[x*2+1].x)
		{
			if(d[x*2].x<d[x].x)swap(d[x],d[x*2]),x<<=1;
			else break;
		}
		else
		{
			if(d[x*2+1].x<d[x].x)swap(d[x],d[x*2+1]),x<<=1,x++;
			else break;
		}
	}
}
int main()
{
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	cin>>n>>m;
	for(int i=1,x,y,z;i<=m;i++)
	{
		cin>>x>>y>>z;
		if(i==1)qx=x,qy=y,an=z;
		b[i]={h[x],y,z},h[x]=i;
	}
	for(int i=1;i<=n;i++)f[i]=LONG_LONG_MAX/3;
	cnt=1,u[qy]=0;
	f[qy]=an;
	d[1]={an,qy};
	while(cnt)
	{
		while(u[d[1].y]&&cnt)d[1]=d[cnt--],down(1);
		if(!cnt)break;
		aa=d[1];
		u[d[1].y]=1;
		d[1]=d[cnt--],down(1);
		for(int i=h[aa.y];i;i=b[i].n)
		{
			if(!u[b[i].d])
			{
				if(aa.x+b[i].c<f[b[i].d])f[b[i].d]=aa.x+b[i].c,d[++cnt]={f[b[i].d],b[i].d},up(cnt);
			}
		}
	}
	if(f[qx]==LONG_LONG_MAX/3)cout<<-1;
	else cout<<f[qx];
	return 0;
}
```

---

### 题解 10：题解：AT_arc212_b [ARC212B] Stones on Grid

- 作者：Exoplanetary_Mirage（UID 1270894）
- 发布时间：2026-01-13 12:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/c132h7jv

把 $x_i\to y_i$ 连边，那么一行的数量就是这个点的出度，一列的数量就是入度。

那么割掉 $x_1\to y_1$ 这个边，$x_1$ 出度 $-1$，$y_1$ 入度 $-1$，那么相当于找到一条 $y_1\to x_1$ 的路径使得边权和最小。

最短路即可。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define pii pair<int,int>

const int N=2e5+5;
int n,m,dis[N],vis[N];
vector<pii> e[N];
priority_queue<pii,vector<pii>,greater<pii>> qp;

int s,t,ans;
void dij(){
	qp.push({0,s});
	memset(dis,0x3f,sizeof dis);
	dis[s]=0;
	while(!qp.empty()){
		int f=qp.top().second;qp.pop();
		if(vis[f]) continue;
		vis[f]=1;
		for(pii i:e[f]){
			if(dis[i.first]>dis[f]+i.second){
				dis[i.first]=dis[f]+i.second;
				qp.push({dis[i.first],i.first});
			}
		}
	}
}

signed main(){
	ios::sync_with_stdio(0);cin.tie(0);
	cin>>n>>m;
	for(int i=1;i<=m;i++){
		int u,v,w;cin>>u>>v>>w;
		if(i==1){
			s=u,t=v,ans=w;
			continue;
		}
		e[u].push_back({v,w});
	}
	swap(s,t);
	dij();
	if(dis[t]>1e15) cout<<-1;
	else cout<<dis[t]+ans;
	return 0;
}
```

---

### 题解 11：题解：AT_arc212_b [ARC212B] Stones on Grid

- 作者：CrystalCore（UID 1332423）
- 发布时间：2026-01-13 10:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gmwuhkjc

~~后悔赛时没有做这道题~~

# 题目大意

有一个 $n \times n$ 的矩阵，现在有 $m$ 块石头，第 $a_i$ 块石头可以放在 $(x_i,y_i)$ 的位置上，花费为 $c_i$，求最小的花费使每一行 $h_i$ 上的石头和列 $l_i$ 上的石头数量相同。

# 解题思路

乍一眼看，可能会以为是 DP，但仔细想想，其实这道题是图论中的最短路算法。

这道题实际上要使用单源最短路算法（模版）。

因为第一块石头一定会选择，所以我们设 $x_1$ 为起点，构建从 $x_i$ 到 $y_i$ 的边，并且边权为 $c_i$，这样就转化为图论了，目标就是提取出一个环，使环上每一个点的入度等于出度。

跑一遍 Dij，求出每个点到 $x_1$ 的权值，然后找到所有可以到达 $x_1$ 的点，取最小的权值即可，当然要加上这个点到 $x_1$ 的权值之后再去最小值。

Q：这样做为什么是对的？（其实不对，不过之后再讲）

A：这样保证了确实是一个环，每个点的入度和出度都只有 1，花费一定优于存在入度和出度大于 1 的方案。

Q：为什么没有存在入度和出度大于 1 且花费更小的方案？

A：假设入度和出度大于 1 且花费更小的方案中最后指向 $x_1$ 的点是 $p$，那么至少可以保证 $x_1$ 是可以到达点 $p$ 的，既然我们跑的是最短路，那么最短路获得的最终花费一定是优于入度和出度大于 1 的方案的。所以说，只要存在入度和出度大于 1 的方案，那么就一定存在起点与终点与之相同，但是花费更少的方案！

那么我们就可以愉快的写代码啦\~

# Code

```cpp
#include <bits/stdc++.h>
#define ll long long
#define str string
#define db double
using namespace std;
constexpr ll MAXN = 2e5 + 5;
ll n, m, ans = 1e18, dis[MAXN];
// 存图
vector<pair<ll, ll>> vec[MAXN];
// 标记是否到达过当前点
bitset<MAXN> vis;
class stone {
public:
	ll x, y, c;
} a[MAXN];
class node {
public:
	ll dis, u;
	inline bool operator<(const node& x) const { return dis > x.dis; }
};
priority_queue<node> q;
// 模版 堆优化Dij
inline void dij() {
	memset(dis, 0x3f, sizeof dis);
	q.emplace(node({0, a[1].x})), dis[a[1].x] = 0;
	while (q.size()) {
		ll u = q.top().u;
		q.pop();
		if (vis.test(u))
			continue;
		vis.set(u);
		for (const pair<ll, ll>& v : vec[u])
			if (dis[u] + v.second < dis[v.first])
				dis[v.first] = dis[u] + v.second, q.emplace(node({dis[v.first], v.first}));
	}
}
int main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr), cout.tie(nullptr);
	cin >> n >> m;
	for (ll i = 1; i <= m; ++i) {
		cin >> a[i].x >> a[i].y >> a[i].c;
		// 建边
		vec[a[i].x].emplace_back(make_pair(a[i].y, a[i].c));
	}
	// Dij 模版
	dij();
	for (ll i = 1; i <= m; ++i)
		// 如果这个点指向起点，就取最小值
		if (a[i].y == a[1].x)
			ans = min(ans, dis[a[i].x] + a[i].c);
	// 不存在方案
	if (ans == 1e18)
		cout << -1 << '\n';
	else
		cout << ans << '\n';
	return 0;
}
```

然后你就会惊奇的发现，样例无法通过！

输出中间过程，就会发现，原本的路线是这样的：$2 \to 4 \to 1 \to 2$。

但是代码的路线过程是：$2 \to 1 \to 2$。

代码一开始并没有选择走必选的路线！

特判一下就行了，除了 $x_1$ 到 $y_1$ 的边，一律放弃建 $x_1$ 到其它点的边，反正 $x_1$ 的出度只会是 1，而且只能是连向 $y_1$。

那么就可以愉快的写代码啦\~

**为你献上！**

```cpp
	for (ll i = 1; i <= m; ++i) {
		cin >> a[i].x >> a[i].y >> a[i].c;
		// 加上这么一句话即可
		if (a[i].x == a[1].x && i != 1)
			continue;
		// 建边
		vec[a[i].x].emplace_back(make_pair(a[i].y, a[i].c));
	}
```

点个[关注](https://www.luogu.com.cn/user/1332423)吧喵\~

---

### 题解 12：AT_arc212_b [ARC212B] Stones on Grid

- 作者：_Arlecchino__（UID 1228834）
- 发布时间：2026-01-12 11:23
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/y22bodt1

## AT\_arc212\_b \[ARC212B] Stones on Grid

其实比第一题还好想一些。

### 题意：

有一个 $n$ 行 $n$ 列的表格，给定 $m$ 个坐标点 $( x , y )$ 和权值 $c$。

对于每一个坐标点，可以选择放置一块石子或者不放置。特别的，第一个坐标点必须放置。

满足对于任意的 $1 \le i \le n$，第 $i$ 行和第 $i$ 列的石子数总相同情况下，求一种放置方案，使得被放置石子权值总和最小。

若没有任何满足的放置方案，输出 $-1$。

### 思路：

观察样例一，可以发现行列之间存在依赖关系：

![](https://cdn.luogu.com.cn/upload/image_hosting/d4zrvnkl.png)

这样就很清晰了：对于每个坐标点 $( x , y )$，我们从 $x$ 向 $y$ 建一条有向边，权值为 $c$，然后以 $y_1$ 为起点、$x_1$ 为终点跑一遍最短路即可。

最后要加上 $c_1$，因为它必选，被排除在外了。

### 代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
struct node{
	int to,cost;
};
struct P{
	int d,u;
	bool operator<(const P&a) const{
		return d>a.d;
	}
};
int n,m,x,y,c,ed,st,aa,dis[200005];
vector<node> G[200005];
priority_queue<P> q;
bool vis[200005];
void Dijkstra(int st){
	dis[st]=0;
	q.push((P){0,st});
	while(!q.empty()){
		int u=q.top().u;
		q.pop();
		if(vis[u])continue;
		vis[u]=true;
		for(auto i : G[u]){
			int v=i.to;
			int w=i.cost;
			if(dis[v]>dis[u]+w){
				dis[v]=dis[u]+w;
				q.push((P){dis[v],v});
			}
		}
	}
	return ;
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=m;i++){
		cin>>x>>y>>c;
		if(i==1){
			ed=x;
			st=y;
			aa=c;
		}
		G[x].emplace_back((node){y,c});
	}
	for(int i=1;i<=n;i++)dis[i]=10000000000000000;
	Dijkstra(st);
	if(dis[ed]==10000000000000000)cout<<-1;
	else cout<<dis[ed]+aa;
	return 0;
}
```

---

### 题解 13：题解：AT_arc212_b [ARC212B] Stones on Grid

- 作者：fan_xiaoyi（UID 1495223）
- 发布时间：2026-01-13 10:08
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bn461nl7

# AT_arc212_b [ARC212B] Stones on Grid
## 思路
要使得所有第 $i$ 行和第 $i$ 列的棋子数均相等，则需要使选的所有 $x_j=i$ 和 $y_j=i$ 的数量相等。  
那这不就是找环吗？  
形式化题面：如何找到含有给定边 $(x_1,y_1)$ 的最小环。  
这就很简单了，跑出 $y_1$ 到所有点的最短路 $dis$，再枚举所有边，若对应的 $y_i=x_1$ ，则答案和 $c_1+dis_{x_i}+c_i$ 取最小值。  
对上面的式子的解释：从 $x_1$ 出发先到 $y_1$，然后从 $y_1$ 出发到某个点 $x_i$，最后从 $x_i$ 出发回到 $y_i$，也就是 $x_1$。  
没有负边权，可以用 Dijkstra 跑。
## 代码
```cpp
#include<bits/stdc++.h>
#define fir first
#define sec second 
#define int long long
#define pii pair<int,int>
#define fep(i,s,e) for(int i=s;i<e;i++)
#define pef(i,s,e) for(int i=s;i>e;i--)
#define rep(i,s,e) for(int i=s;i<=e;i++)
#define per(i,s,e) for(int i=s;i>=e;i--)
namespace FastIO{
	template<typename T>inline void read(T &x){
		x=0;int f=1;char c=getchar();
		for(;!isdigit(c);c=getchar())if(c=='-')f=-1;
		for(;isdigit(c);c=getchar())x=(x<<1)+(x<<3)+(c^48);x*=f;
	}
	template<typename T,typename...Args>
    inline void read(T &x,Args&...args){
        read(x);
        read(args...);
    }
	template<typename T>void print(T x){
		if(x<0)x=-x,putchar('-');
		if(x>9)print(x/10);
		putchar((x%10)^48);
	}
}
using namespace std;
using namespace FastIO;
const int N=2e5+47;
const int inf=1e18;
int n,m,ans;
int x[N],y[N],c[N];
vector<pii>G[N];
set<pii>S;
int dis[N],vis[N];
void dij(int s){
	rep(i,1,n)dis[i]=inf;
	dis[s]=0;
	S.insert({0,s});
	while(S.size()){
		auto b=S.begin();
		int u=b->second;
		S.erase(b);
		if(vis[u])continue;
		vis[u]=1;
		fep(i,0,G[u].size()){
			int v=G[u][i].fir;
			int w=G[u][i].sec;
			if(dis[v]>dis[u]+w){
				dis[v]=dis[u]+w;
				S.insert({dis[v],v});
			}
		}
	}
}
signed main(){
	read(n,m);
	rep(i,1,m){
		read(x[i],y[i],c[i]);
		G[x[i]].emplace_back(pii{y[i],c[i]});
	}
	if(x[1]==y[1]){
		print(c[1]);
		return 0;
	}
	ans=inf;
	dij(y[1]);
	rep(i,2,m){
		if(y[i]!=x[1])continue;
		ans=min(ans,c[1]+dis[x[i]]+c[i]);
	}
	if(ans!=inf)print(ans);
	if(ans==inf)print(-1);
}
```

---

### 题解 14：Stones on Grid

- 作者：Antimony_（UID 1098931）
- 发布时间：2026-01-12 11:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8iter9wm

### Statement
有一个 $N$ 行 $N$ 列的网格。

对于每一个操作 $i$：选择在单元格 $(x_i,y_i)$ 上放置一块石头，或者不放。如果放置石头，会产生 $c_i$ 的代价；否则，不产生任何代价。

但是，你必须在操作 $1$ 中放置石头。

判断以下目标是否可以实现，如果可以，求出产生的最小代价总和,若不能，输出 $-1$。

### Solution
遇事不决，观察样例。

![](https://cdn.luogu.com.cn/upload/image_hosting/7k6o09l0.png)

我们将样例中的五个点转换到了平面直角坐标系上，分别对应 $A(2,4),B(4,1),C(2,1),D(3,3),E(1,2)$。

根据题面描述，若一个点 $P(x_p,y_p)$ 已经放置，则必须有 $Q(x_q,y_q)$ 也要放置，当且仅当 $y_p=x_q$ 或 $x_p=y_q$。那么我们将必须配对在一起的点连起来，表示若选择点 $P$，则必须也要选点 $Q$，他们缺一不可。

![](https://cdn.luogu.com.cn/upload/image_hosting/ecf10ayg.png)

因为点 $1$，必须放，所以问题变成了怎么选择点能使从 $A$ 出发又回到 $A$ 的环路总边权最小，那么与点 $A$ 连接的那些点构成的环路最小总边权即答案。

算法：最短路。

其它细节看注释吧。

### Code
```cpp
#include<bits/stdc++.h>
#define int long long
namespace FastIO{
    template<typename T>inline void read(T &x){
        x=0;int f=1;char c=getchar();
        for(;!isdigit(c);c=getchar())if(c=='-')f=-1;
        for(;isdigit(c);c=getchar())x=(x<<1)+(x<<3)+(c^48);x*=f;
    }
    template<typename T,typename...Args>
    inline void read(T &x,Args&...args){
        read(x);
        read(args...);
    }
    template<typename T>void print(T x){
        if(x<0)x=-x,putchar('-');
        if(x>9)print(x/10);
        putchar(x%10^48);
    }
}
using namespace FastIO;
using namespace std;
const int N=2e5+5;
const int inf=0x3f3f3f3f3f3f3f3f;
int n,m,ans=inf;
struct node{
	int x,y,c;
}a[N];
vector<int>H[N];//记录每一行有哪些点
vector<int>G[N];
int dis[N],vis[N];
set<pair<int,int>>S;
void dij(int s){//Dijkstra最短路算法
	memset(dis,0x3f,sizeof dis);
	memset(vis,0,sizeof vis);
	dis[s]=0;
	S.insert(make_pair(0,s));
	while(S.size()){
		auto b=S.begin();
		int u=b->second;
		S.erase(b);
		if(vis[u])continue;
		vis[u]=1;
		for(auto v:G[u]){
			int w=a[v].c;
			if(dis[v]>dis[u]+w){
				dis[v]=dis[u]+w;
				S.insert(make_pair(dis[v],v));
			}
			if(v==1){//如果构成环路，更新答案
				ans=min(ans,dis[u]+a[1].c);
			}
		}
	}
}
signed main(){
	read(n,m);
	for(int i=1;i<=m;i++){
		read(a[i].x,a[i].y,a[i].c);
		H[a[i].x].emplace_back(i);
	}
	for(int i=1;i<=m;i++){
		for(auto j:H[a[i].y]){//点与点能建边当且仅当行等于列
			G[i].emplace_back(j);
		}
	}
	dij(1);
	if(ans==inf){
		print(-1);
	}
	else{
		print(ans);
	}
}
```

---

### 题解 15：AT_arc212_b

- 作者：Modest_xi（UID 717476）
- 发布时间：2026-01-12 11:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/89c7q0mr

## 做法

除第一个点必选外，其它点要选可以是存在一个已经选择了的点的 $y$ 等于我的 $x$ 或 $x$ 等于我的 $y$。

我们假设从和第一个点 $x$ 相同的 $y$ 开始模拟过程。

1. 选择第一个点。
2. 选择一个 $y$ 和上一个选择的点 $x$ 相同的点选择。
3. 如果选择的点是第一个点，结束。
4. 如果不是则因为这个点增加了第 $y$ 行和第 $x$ 列的需求。但上一个选择点的 $y$ 等于这个选择点的 $x$。所以只有第 $y$ 行还需要满足，故重复步骤 $2$。

可以发现这个过程中可能会出现正环（然后不符合题意），但选择一个点会增加其 $c_i$ 的代价，而答案就是上述过程中累计代价最小的一个；所以可以用最短路求解，故不用担心正环。

## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=2e5+10;
int n,m,dis[N];//0表示下一步依赖Y=f[i].x方向 
//vector<int>G[N][2];
struct S{
	int x,y,c,i;
}f[N];
bool vis[N];
vector<S>X[N],Y[N];
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=m;i++)
	{
		cin>>f[i].x>>f[i].y>>f[i].c;
		f[i].i=i;
		if(i>1)
		{
			X[f[i].x].push_back(f[i]);			
			Y[f[i].y].push_back(f[i]);			
		}
		else Y[f[i].y].push_back(f[i]);//从Y=f[1].x的出发 
	}
	if(f[1].x==f[1].y)
	{
		cout<<f[1].c;
		return 0;
	}
	memset(dis,0x3f,sizeof dis);
	multiset<pair<int,int> >q;//当作优先队列用
	for(auto v:Y[f[1].x])
	{
		q.insert({v.c,v.i});
//		cout<<v.i<<"\n";
		dis[v.i]=v.c;
	}
	while(q.size())
	{
		auto u=*(q.begin());
		q.erase(q.begin());
		if(vis[u.second])continue;
		vis[u.second]=1;
		for(auto v:Y[f[u.second].x])
		{
			if(vis[v.i])continue;
			if(dis[v.i]>dis[u.second]+v.c)
			{
				dis[v.i]=dis[u.second]+v.c;
				q.insert({dis[v.i],v.i});
			}
		}
	}
	if(!vis[1])cout<<-1;
	else cout<<dis[1];
	return 0;
}
```

---

### 题解 16：题解：AT_arc212_b [ARC212B] Stones on Grid

- 作者：maxiaomeng（UID 588753）
- 发布时间：2026-01-14 12:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/cue71se2

# ARC212B
## （简化）题意
有两个全 $0$ 数组 $a$ 和 $b$，每次操作有三个数 $x_i$、$y_i$，$w_i$，可以选择给 $a_{x_i}$ 和 $b_{y_i}$ 都加 $1$ 并获得 $w_i$ 代价，或什么都不做，但第一次操作必须加。求使 $a$ 和 $b$ 相等的最小代价。

## 做法
先考虑 $x$ 和 $y$ 是排列的情况。因为是排列，不难想到置换环。

具体地，建立有向边 $x_i\to y_i$，则产生的图是若干个**简单环**，此时选出的边必须组成一个**简单环**（也可以组成多个**简单环**，但显然劣于只选一个**简单环**）。

但是 $x$ 和 $y$ 不一定是排列，此时图不一定由环组成，因此选出的边只需组成一条**不一定简单的环**。

但是如果不是简单环（经过重复的点），则显然可以删去一些边使其变成一个简单环而依旧满足要求，故还是选简单环即可。

怎么求简单环？由于必须选第一条边，则从图上删去第一条边，还需要在图中选取一条 $y_i\to x_i$ 的路径，由于边权为正，用 Dijkstra 求最短路即可。

:::success[code]
```cpp
#include<bits/stdc++.h>
#define int long long
#define pr pair<int,int>
#define fi first
#define se second
#define endl '\n'
using namespace std;
const int N=200005;
int n,m,s,t,r,vis[N],dis[N];
vector<pr>g[N];
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=m;i++){
		int u,v,w;
		cin>>u>>v>>w;
		if(i==1)s=u,t=v,r=w; // 去掉第一条边
		else g[u].emplace_back(v,w);
	}
	priority_queue<pr>q; // Dijkstra
	q.emplace(0,t);
	memset(dis,0x3f,sizeof(dis));
	dis[t]=0;
	while(!q.empty()){
		int u=q.top().se;
		q.pop();
		if(vis[u])continue;
		vis[u]=1;
		for(auto i:g[u]){
			int v=i.fi,w=i.se;
			if(dis[v]>dis[u]+w){
				dis[v]=dis[u]+w;
				q.emplace(-dis[v],v);
			}
		}
	}
	if(dis[s]==0x3f3f3f3f3f3f3f3f)return cout<<-1,0; // 无解
	cout<<r+dis[s]; // 输出
	return 0;
}
```
:::

---

