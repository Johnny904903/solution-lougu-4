# AT_abc481_f [ABC481F] Evil Shortest Path

- 难度：提高+/省选−（difficulty=5）
- 标签：贪心, 广度优先搜索 BFS, 哈希 hashing
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc481_f

## 题目描述

给定一个有向图，包含 $N$ 个顶点和 $M$ 条边。顶点编号为 $1,2,\ldots,N$。第 $i$ 条边从顶点 $A_i$ 指向顶点 $B_i$，且该边上写有一个 $1$ 到 $9$ 之间的数字 $C_i$。

在按照边的方向移动时，将所经过边上的数字按经过顺序依次拼接而成的整数，称为该移动的**得分**。例如，如果按顺序经过的数字是 $3,1,4$，则该移动的得分为 $314$。同一个顶点或边可以多次经过。

对于每个 $v=2,3,\ldots,N$，求从顶点 $1$ 出发到达顶点 $v$ 的**最小得分**，并对 $998244353$ 取模。保证在该有向图中，总可以由顶点 $1$ 沿着有向边到达任意其它顶点。

## 输入格式

输入以如下格式从标准输入中给出：

> $N$ $M$
> $A_1$ $B_1$ $C_1$
> $A_2$ $B_2$ $C_2$
> $\vdots$
> $A_M$ $B_M$ $C_M$

## 输出格式

输出 $N-1$ 行，第 $(v-1)$ 行输出所求的顶点 $v$ 的值。

## 样例

### 样例输入 #1

```text
4 4
1 2 1
1 3 1
2 4 9
3 4 2
```

### 样例输出 #1

```text
1
1
12
```

### 样例输入 #2

```text
3 5
1 2 9
1 2 2
2 2 1
1 3 9
2 3 1
```

### 样例输出 #2

```text
2
9
```

### 样例输入 #3

```text
11 11
1 2 9
2 3 9
3 4 8
4 5 2
5 6 4
6 7 4
7 8 3
8 9 5
9 10 3
9 10 2
10 11 9
```

### 样例输出 #3

```text
9
99
998
9982
99824
998244
9982443
99824435
998244352
998244352
```

## 提示

### 样例解释 1

- 对于顶点 $2$，$1\xrightarrow{1}2$ 得分为 $1$。
- 对于顶点 $3$，$1\xrightarrow{1}3$ 得分为 $1$。
- 对于顶点 $4$，$1\xrightarrow{1}2\xrightarrow{9}4$ 得分为 $19$，$1\xrightarrow{1}3\xrightarrow{2}4$ 得分为 $12$，所以最小的是 $12$。

因此，输出分别为 $1,\ 1,\ 12$，每个换行输出。

### 样例解释 2

- 对于顶点 $2$，$1\xrightarrow{9}2$ 得分为 $9$，$1\xrightarrow{2}2$ 得分为 $2$，所以最小是 $2$。
- 对于顶点 $3$，$1\xrightarrow{9}3$ 得分为 $9$，$1\xrightarrow{2}2\xrightarrow{1}3$ 得分为 $21$，所以最小是 $9$。

需要注意，图中可能包含重边和自环。

### 样例解释 3

请注意，得分要对 $998244353$ 取模。

### 数据范围

- $2 \le N \le 2\times 10^5$
- $N-1 \le M \le 2\times 10^5$
- $1 \le A_i, B_i \le N$
- $1 \le C_i \le 9$
- 所有输入均为整数。
- 图中保证存在从顶点 $1$ 出发到任意其它顶点的有向通路。

由 ChatGPT 5 翻译

## 题解（共 18 篇，已抓取 18 篇）

### 题解 1：题解：AT_abc481_f [ABC481F] Evil Shortest Path

- 作者：Jason20090916（UID 702147）
- 发布时间：2026-10-28 15:04
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/rrd6y8ke

[ABC481F Evil Shortest Path](https://atcoder.jp/contests/abc481/tasks/abc481_f)

提供一个线性带常数的做法。

## 题意
给定一个边权为 $1$ 到 $9$ 的有向图，定义点 $u$ 的得分为点 $1$ 到 $u$ 某条路径上所有边权按顺序拼接得到的数字，问每个点的最小得分。

## 思路
首先考虑一个简单版的情况：~~我们使用 Python~~ 不考虑溢出的情况，是一个简单的最短路问题，可以使用 Dijkstra 算法求解。
在 Dijkstra 算法中，我们使用堆来维护当前最短路长度最小的节点，那么如何在不溢出的模拟这个过程？
对于点 $u$ 得分的比较，设 $x, y$ 为其前驱节点，有如下思路：
1. 若 $x, y$ 得分位数不相等，选择位数最短的。如 $x$ 为 `123`，$y$ 为 `12`，那么选择 $y$ 是更优的。
2. 若 $x, y$ 得分位数相等，选得分最小的。如 $x$ 为 `123`，$y$ 为 `124`，那么选择 $x$ 是更优的。
3. 若 $x, y$ 得分相等，但 $x$ 到 $u$ 的边权小于 $y$ 到 $u$ 的边权，那么选择 $x$ 是更优的。
4. 如果上述均不满足，则 $x, y$ 等价。

考虑模拟这个选择的过程，设当前点为 $u$ 且模拟的堆中已经按顺序排列，$u$ 的某后继点为 $v$，直接以 $u, v$ 这一条边更新，可以证明这样依旧满足小根堆的性质：
1. 若不存在多个得分相等的点时，在 $u$ 后面某点，其得分要么位数比 $u$ 的得分长，要么在位数相等的情况下大于 $u$ 的得分。
2. 否则对于这些得分相等的点，此时将他们放入同一个点集，点集内按出边边权从小到大处理即可。

复杂度 $\mathcal{O}(N + M)$，同时有约 $10$ 的常数。

## 代码
```cpp
#include<bits/stdc++.h>
#define pii pair<int, int>
#define fi first
#define se second
#define int long long
using namespace std;

const int MAXN = 2e5 + 9, MOD = 998244353;
int n, m, ans[MAXN];
bool vis[MAXN];
vector<int> G[MAXN][10];
vector<vector<int>> now, nxt; // 按位数从小到大分别处理，每次只会增加一位，vector<int> 处理点集情况
void bfs() {
	now.push_back({1});
	vis[1] = 1;
	while(!now.empty()) {
		for(auto &j : now) {
			 for(int i = 1; i <= 9; i++) {
				vector<int> VE; 
				for(auto u : j) {
					for(auto v : G[u][i]) {
						if(vis[v]) continue;
						vis[v] = 1;
						ans[v] = (ans[u] * 10 + i) % MOD;
						VE.push_back(v); 
					}
				}
				if(!VE.empty()) nxt.push_back(VE);
			}
		}
		swap(now, nxt);
		nxt.clear(); 
	}
}
void solve() {
	cin >> n >> m;
	for(int i = 1, u, v, w; i <= m; i++) {
		cin >> u >> v >> w;
		G[u][w].push_back(v);
	}
	bfs();
	for(int i = 2; i <= n; i++) cout << ans[i] << '\n';
	return;
}

signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	solve();
 	return 0;
}
```

---

### 题解 2：ABC481F ！？贪贪？！

- 作者：hlw7902（UID 970712）
- 发布时间：2026-10-25 09:44
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/fsgjk7g7

实现方法很多的好题。这里介绍一种贪心 + BFS 做法。

我们发现最短路是很长的，存不下，不能用传统 Dijkstra 做。因此我们观察一下怎么走是最优的。

我们发现，一个点只能通过走边数最少的路径走到，因为假如多走边，数位会变多，一定不优。所以先跑一遍 BFS，把不符合条件的边删掉。

然后，在精简之后的图上，我们按照 BFS 的层序进行答案的更新。设当前的深度为 $d$。

具体地：

- 每个点可以维护一个 $rk$，表示当前这个点的最短路在当前的这一层中的排名。对于每个深度为 $d+1$ 的点，维护一个二维标记 $tag$，其中 $tag_0$ 代表深度为 $d$，能到达它的点中的最小 $rk$，$tag_1$ 代表 $rk$ 最小的前提下，走到它的边最小是多少。

- 转移的时候，优先看 $tag_0$，假如 $tag_0$ 一样就让 $tag_1$ 尽可能小。

- 转移完了之后，把所有深度为 $d+1$ 的点的 $tag$ 进行排名，重新制定第 $d+1$ 层的 $rk$。

复杂度 $\Omicron(N\log N)$，可以通过。

:::success[[Submission](https://atcoder.jp/contests/abc481/submissions/80334518) & Code]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
typedef long long ll;
typedef pair<int,int> pii;
const int N=2e5+10,inf=1e9,mod=998244353;
struct tag{
	int rk,num;
}cur[N];
bool operator <(tag aa,tag bb){
	if(aa.rk!=bb.rk)return aa.rk<bb.rk;
	return aa.num<bb.num;
}
bool cmp(tag aa,tag bb){
	if(aa.rk!=bb.rk)return aa.rk<bb.rk;
	return aa.num<bb.num;
}
set<tag> st;
map<tag,int> mp;
int n,m,c[N],dep[N],ans[N],idx;
vector<pii> vec[N],g[N];
vector<int> florr[N];
queue<int> q;
signed main(){
	cin>>n>>m;
	for(int i=1,u,v,w;i<=m;i++){
		cin>>u>>v>>w;
		vec[u].push_back({v,w});
	}
	q.push(1);dep[1]=1;
	int tot=1;
	while(!q.empty()){
		int u=q.front();q.pop();tot=max(tot,dep[u]);
		florr[dep[u]].push_back(u);
		for(auto i:vec[u]){
			int v=i.first,w=i.second;
			if(!dep[v]){
				dep[v]=dep[u]+1,g[u].push_back({v,w});
				q.push(v);
			}else if(dep[v]==dep[u]+1){
				g[u].push_back({v,w});
			}
		}
	}
	for(int i=2;i<=n;i++){
		cur[i]={inf,inf};
	}
	cur[1]={1,1};
	for(int i=1;i<tot;i++){
		for(int u:florr[i]){
			int rk=cur[u].rk;
			for(auto k:g[u]){
				int v=k.first,w=k.second;
				tag ne={rk,w};
				if(ne<cur[v]){
			//		cout<<u<<"->"<<v<<"\n";
					cur[v]=ne,ans[v]=(ans[u]*10+w)%mod;
				}
			}
		}
		idx=0;
		for(int u:florr[i+1]){
			st.insert(cur[u]);
		}
		for(auto j:st)mp[j]=++idx;
		for(int u:florr[i+1]){
			cur[u].rk=mp[cur[u]];
		}
		mp.clear();
		st.clear();
	}
	for(int i=2;i<=n;i++)cout<<ans[i]<<"\n";
	return 0;
}
/*
6 6
1 2 2 
1 3 2
1 4 1
4 6 9
2 6 1
3 6 1
*/
```
:::

---

### 题解 3：「ABC481F」Evil Shortest Path

- 作者：GZXUEXUE（UID 1047598）
- 发布时间：2026-10-25 20:58
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/x1t8wu0y

### 写在前面

F < E？

### 提示

建议先看提示，独立思考一会儿再看下面的题解哦！

:::info[提示 1]{open}
位数越少，数值一定越小。
:::

:::info[提示 2]
位数相同的数字需要逐位比较，找出最小值。因此……
:::

### 题解

先想想我们平时是怎么比大小的。我们先比较两个数字的位数，位数相同再逐位比大小。本题做法也是这样。

我们注意到边权 $c$ 的范围是 $[1,9]$ 而不包含 $0$，因此无需考虑前导 $0$。为了取到最小值，我们先做一遍 BFS 找到到每个节点的最少边数，这就是最少位数了，而答案路径一定在最少边数的路径中产生。我们记到达第 $i$ 个节点的最少边数为 $d_i$。

我们知道在所有边数为 $d_i$ 的路径中，数字最小等价于字典序最小，因此我们考虑分层处理。我们把所有节点按照 $d_i$ 分层。对于第 $d_v$ 层的节点 $v$，它的最小数字能从 $u$ 转移过来，当且仅当存在边 $u \xrightarrow{c} v$ 并且 $d_u = d_v - 1$。

因此在处理每一层时，我们可以对该层的每个节点 $v$ 枚举满足条件的 $u$，以前驱字符串的排名 $\mathrm{rk}_u$ 为第一关键字，$c$ 为第二关键字选出最小数字并算出 $\mathrm{ans}_v$。然后重新对每个节点 $v$ 的数字算出排名 $\mathrm{rk}_v$，供下一层使用。

由于第 $0$ 层只有节点 $1$，因此初始状态为 $\mathrm{rk}_1 = 0$ 且 $\mathrm{ans}_1 = 0$。

时间复杂度大概 $O(N \log N)$。

:::success[代码]
```cpp
# include <algorithm>
# include <iostream>
# include <vector>
# include <queue>
# include <map>
// # define MULTEST
# define iL inline
# define stt static
# define p1 first
# define p2 second
# define ll long long
# define ld long double
using namespace std;
const int N = 2e5 + 5;
const ll mod = 998244353;
int n,mxdis,dis[N],rk[N],mnpr[N],mnww[N];
ll ans[N]; int qqaq; pair<int,pair<int,int>> qaq[N];
vector<pair<int,int>> adj[N],radj[N];
vector<int> lv[N];
iL void solve(){
	int m;
	cin >> n >> m;
	for (int i = 2;i <= n;i++)
		dis[i] = -1;
	while (m--){
		int u,v,w;
		cin >> u >> v >> w;
		adj[u].push_back({v,w}),
		radj[v].push_back({u,w});
	}queue<int> q;
	q.push(1);
	while (!q.empty()){
		int u = q.front();
		q.pop();
		for (auto qwq : adj[u]){
			int v = qwq.p1;
			if (dis[v] == -1)
				dis[v] = dis[u] + 1,
				mxdis = max(mxdis,dis[v]),
				q.push(v);
		}
	}for (int u = 1;u <= n;u++)
		lv[dis[u]].push_back(u);
	for (int lvl = 1;lvl <= mxdis;lvl++,qqaq = 0){
		for (int u : lv[lvl]){
			int mnr = 2e9,mnw = 2e9,p = -1;
			for (auto qwq : radj[u]){
				int v = qwq.p1,w = qwq.p2;
				if (dis[v] != lvl - 1) continue;
				if (rk[v] < mnr || (rk[v] == mnr && w < mnw))
					mnr = rk[v],mnw = w,p = v;
			}mnpr[u] = p,mnww[u] = mnw,ans[u] = ((ans[p] * 10) + mnw) % mod;
		}for (int u : lv[lvl])
			qaq[++qqaq] = {u,{rk[mnpr[u]],mnww[u]}};
		sort(qaq + 1,qaq + 1 + qqaq,[](pair<int,pair<int,int>> lll,pair<int,pair<int,int>> rrr){
			if (lll.p2.p1 != rrr.p2.p1) return lll.p2.p1 < rrr.p2.p1;
			return lll.p2.p2 < rrr.p2.p2;
		});
		int currk = 0;
		for (int i = 1;i <= qqaq;i++){
			if (i != 1)
				currk += (qaq[i - 1].p2.p1 != qaq[i].p2.p1 || qaq[i - 1].p2.p2 != qaq[i].p2.p2);
			rk[qaq[i].p1] = currk;
		}
	}for (int i = 2;i <= n;i++)
		cout << ans[i] << '\n';
}int main(){
	int ___ = 1;
	# ifdef MULTEST
	cin >> ___;
	# endif
	while (___--)
		solve();
    return 0;
}
```
:::

---

### 题解 4：题解：AT_abc481_f [ABC481F] Evil Shortest Path

- 作者：manboo（UID 1276888）
- 发布时间：2026-10-25 19:14
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/598wgnlz

前置知识：[最短路径树](https://www.luogu.com.cn/article/86gevhsv)。


对于有向带权图，给定起点，我们可以求出起点到每个点的最短路径（可能有很多条），那么最短路径树就是所有最短路径上的边的并集。

换句话说，设 $dis_u$ 表示起点到点 $u$ 的最短距离，对于有向边 $(u, v, w)$，若 $dis_v = dis_u + w$，则说明该边处于起点到点 $v$ 的某条最短路径上，于是该边属于最短路径树。

对于本题，钦定边权（距离）为 $1$（这里不是题中给的数字），借助上述方法可以求出最短路径树。虽然这个最短路径树不是真正意义上的树，但是它是有向无环图，因此每个点同样有深度，这个深度同时也是本题中的 $dis$。

然后我们考虑分层，将深度相同的点设为一层。假设我们知道了第 $d$ 层的点的答案，如何推出第 $d + 1$ 层的点的答案呢？

我们希望一个点由答案最小的前驱转移过来，如果有多个答案最小的前驱，就走数字最小的边。于是，我们还需要保证第 $d$ 层的点按照答案从小到大排序。

假设我们保证了这一点，是不是就可以做了呢？当然是可以的。我们可以对每个点的答案设置哈希，使得答案相同的点的哈希值相同。于是，对于第 $d$ 层的点，答案相同的点必然相邻，其哈希值也相同。我们可以按照答案从小到大的顺序遍历这些点，找到每个哈希值相同的极大集合，把集合里的点的出边存储起来，按边上的数字排序，按数字从小到大去更新子节点。当然，如果子节点在之前就被更新过了，那这次肯定是不优的，不能更新。

这样，就可以保证第 $d + 1$ 层的点都由最优情况转移，如果按照更新的顺序将它们排序的话，那它们就仍然是按照答案从小到大排序的！于是可以从第 $0$ 层（只有 $1$ 号点，必然有序）开始，不断往后推，使得每一层有序。

由于最短路径树上的每条边只会被遍历到一次，因此时间复杂度为 $O(m \log m)$。当然，如果不按边上的数字排序，而是对每个数字 $1 \sim 9$ 存储边，那么可以优化到 $O(km)$，其中 $k = 9$。

注意不能直接判断答案相同，必须使用哈希，因为更新答案的乘数是 $10$，不是质数。更新哈希需要使用大于 $9$ 的质数。

```cpp
const int N = 200005;
int n, m;
struct EDGE{
	int u, v, w;
}edge[N];
struct SON{
	int ver, val, nxt;
}o[N];
int tot, head[N];
inline void add_edge(int u, int v, int w){
	o[++tot] = SON{v, w, head[u]};
	head[u] = tot;
}
int dis[N];
bool vis[N];
inline void BFS(){
	memset(dis, 0x3f, sizeof(dis));
	queue<pair<int, int>> q; q.push({dis[1] = 0, 1});
	while(!q.empty()){
		int u = q.front().second; q.pop();
		if(vis[u]) continue;
		vis[u] = true;
		for(int i = head[u]; i; i = o[i].nxt){
			int v = o[i].ver;
			if(dis[v] > dis[u] + 1) q.push({dis[v] = dis[u] + 1, v});
		}
	}
}
vector<int> p[N];
const int mod = 998244353;
int ans[N], hs[N];
signed main(){
	n = read(), m = read();
	for(int i = 1; i <= m; i++){
		int u = edge[i].u = read(), v = edge[i].v = read(), w = edge[i].w = read();
		add_edge(u, v, w);
	}
	BFS();  // 求最短距离。
	tot = 0; for(int i = 1; i <= n; i++) head[i] = 0;
	for(int i = 1; i <= m; i++){
		int u = edge[i].u, v = edge[i].v, w = edge[i].w;
		if(dis[v] == dis[u] + 1) add_edge(u, v, w);
	}  // 建最短路树，深度为 dis[u]。
	for(int i = 1; i <= n; i++) p[dis[i]].push_back(i);
	memset(vis, false, sizeof(vis));
	for(int d = 0; d < n; d++){
		if(p[d + 1].empty()) break;
		vector<int> ls;  // 存储第 d + 1 层的点按更新顺序排好序后的结果。
		for(auto it = p[d].begin(); it != p[d].end(); it++){
			auto jt = it;
			while(jt + 1 != p[d].end() && hs[*(jt + 1)] == hs[*it]) jt++;  // it ~ jt 的哈希值相同，答案相同。
			vector<pair<int, int>> son[10];
			for(auto t = it; t <= jt; t++){
				int u = *t;
				for(int i = head[u]; i; i = o[i].nxt) son[o[i].val].push_back({u, o[i].ver});
			}
			for(int i = 1; i < 10; i++)
				for(auto s : son[i]){
					int u = s.first, v = s.second;
					if(!vis[v]){
						vis[v] = true, ans[v] = (ans[u] * 10ll + i) % mod, hs[v] = (hs[u] * 11ll + i) % mod;
						ls.push_back(v);
					}
				}
			it = jt;  // 这句话卡了我一万年，比较容易忘。
		}
		p[d + 1] = ls;
	}
	for(int i = 2; i <= n; i++) print(ans[i]), putchar('\n');
	return 0;
}
```

---

### 题解 5：题解：AT_abc481_f [ABC481F] Evil Shortest Path

- 作者：yzyUUU（UID 785636）
- 发布时间：2026-10-26 12:11
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/5hj8zipb

在赛时读成了求边走边取模的最小值，没有做出来，赛后得知了 @[zhuxiangrui2010](luogu://user/1257600) 的一种乱搞做法，于是特地来这里介绍一下。

## 题意简述：

给定一张**有向图**，$n$ 个点、$m$ 条边，每条边有一个 $1\sim 9$ 的数字。  
从点 $1$ 出发沿有向边走到点 $v$，把路径上经过的边权数字按顺序拼成一个十进制整数，称为这条路径的得分。允许重复经过点和边。

对每个 $v=2,3,\dots,n$，求从 $1$ 到 $v$ 的所有路径中，得分最小的那个，并输出它对 $998244353$ 取模的结果。

得分的匹配规则是：

- 先比位数，位数越少越小；
- 位数相同再按字典序比较。

## 分析

既然这样，我们只需要在普通最短路的基础，把排序的关键字换成长度和数字大小即可，如何快读判断两个数字的字典序大小呢？这两个数都是位数特别多的字符串。

直接去比较显然是比较麻烦的，于是考虑一种乱搞做法：把长数字串压成一个大整数，用大整数的大小近似字典序。

具体地，取一个大模数 $998244353\times 10^9$，用当前得分对这个取模的结果作为第二关键字，总长度作为第一关键字，最后把答案直接再对 $998244353$ 取模一次即可。

感性理解一下，我们在前面使用长度作为第一关键字，保证了我们得到的那些数字数量级大致相同，使用 $998244353 \times 10^9$ 作为模数，显然只有长度大于等于 $19$ 位才会有风险，但是只有两条路的得分差值恰好落在模数倍数附近才有可能错误。

这个东西随机数据几乎是卡不掉的，而且我们可以随机模数，让模数等于 $998244353$ 的随机大质数倍，造数据的人不知道具体的质数是几乎卡不掉的。

## 代码

::::success[代码]
```cpp
#include <bits/stdc++.h>
#define int unsigned long long
#define pii pair<int,int>
using namespace std;
using Clock=chrono::steady_clock;
Clock::time_point st,ed;
#define TIME_START st=Clock::now()
#define TIME_END ed=Clock::now(); cerr<<fixed<<setprecision(3)<<"\nTime: "<<chrono::duration<double,milli>(ed-st).count()<<" ms"<<"\n"
constexpr int N=2e5+5;
constexpr int inf=1e18;
constexpr int mod=998244353000000000;
constexpr int mx=998244353;


int n,m;
vector<pii> g[N];
struct node {
	int len,num,u;
	bool operator<(const node& a)const {
		if(len!=a.len)return len>a.len;
		return num>a.num;
	}
};
priority_queue<node> q;
int dx[N],ds[N];
bool vis[N];

void dij() {
	for(int i=1;i<=n;i++)dx[i]=inf,ds[i]=inf;
	dx[1]=0;
	ds[1]=0;
	q.push({0,0,1});
	while(q.size()) {
		auto [len,num,u]=q.top();
		q.pop();
		if(vis[u])continue;
		vis[u]=1;
		for(auto [v,w]:g[u]) {
			int nlen=dx[u]+1;
			int nnum=(ds[u]*10+w)%mod;
			if(dx[v]>nlen||(dx[v]==nlen&&nnum<ds[v])) {
				dx[v]=nlen;
				ds[v]=nnum;
				q.push({nlen,nnum,v});
			}
		}
	}
}

void solve() {
	cin>>n>>m;
	for(int i=1,u,v,w; i<=m; i++) {
		cin>>u>>v>>w;
		g[u].push_back({v,w});
	}
	dij();
	for(int i=2;i<=n;i++)cout<<ds[i]%mx<<"\n";
}

signed main() {
	int T=1;
	cin.tie(0)->sync_with_stdio(false);
#if __linux__

#else
//	freopen("input.in","r",stdin);
//	freopen(".txt","w",stdout);
#endif
	TIME_START;
//	cin>>T;
	while(T--)solve();
	TIME_END;
}
```
::::

---

### 题解 6：题解：[ABC481F] Evil Shortest Path

- 作者：tai_chi（UID 781046）
- 发布时间：2026-10-26 23:53
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/f9nwu1wp

一个线性做法。

### 题意

给定一张 $N$ 个点 $M$ 条边的有向图，第 $i$ 条边从 $A_i$ 指向 $B_i$，上面写着一个 $1 \sim 9$ 的数字 $C_i$。一条路径的分数是把经过的边的数字依次拼接得到的整数。对每个 $v=2,3,\dots,N$，求 $1 \to v$ 所有路径中分数的最小值对 $998244353$ 取模的结果。

### 分析

考虑从 $1$ 到 $v$ 的两条不同的路径如何比较分数大小。第一关键字是位数，第二关键字是字典序。为保证位数最小，可以先把所有边权看作 $1$，先跑一遍 BFS 建出最短路图，只保留 $d_v=d_u+1$ 的边。

接下来我们思考如何在最短路图上保证字典序最小。一个自然的想法是深搜，把每个点的出边按边权从小到大排序，然后依次搜索。然而这样的做法只能考虑向后一步，无法比较两条边权相同的出边在之后的字典序大小。

![](https://cdn.luogu.com.cn/upload/image_hosting/54clle4u.webp)

既然无法比较大小，那我们直接把分数相同的点扔进一个 `vector`，然后对一个 `vector` 里的点统一处理。

具体地，我们开一个 `stack<vector<int>>` **模拟深搜**，栈里面存的每个 `vector` 包含了分数相同的点集。每次取出栈顶的 `vector`，对 `vector` 里的所有点向其他点松弛，根据边权分为 $1$ 到 $9$ 九组，再从 $9$ 到 $1$ 依次压进栈里。对于入边边权有多种的点，我们只取最小的边权，每更新一次最小数字就重新塞进对应组（因此一个点最多被塞进 $9$ 个组）。这样可以保证栈顶的 `vector` 里存储的点始终是未松弛的点中，分数的字典序最小的。

在模拟 DFS 的过程中可以求出每个点的前驱，然后再深搜一遍就能得到每个点的答案了。

每条边只会被扫描 $1$ 次，每个点至多入栈 $9$ 次，时间复杂度 $O(N+M)$。

[code](https://atcoder.jp/contests/abc481/submissions/80414781)

---

### 题解 7：题解：AT_abc481_f [ABC481F] Evil Shortest Path

- 作者：pipilong2024（UID 1258210）
- 发布时间：2026-10-25 19:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/mcinmdx9

听说 csp 前写题解可以涨 rp，所以我也来一篇。难得一场我会的 F。

我好像在 5min 左右想出了正解的大致方向，但是后来陆陆续续写出了好多错解，到真正 AC 花了好久。
### Solution
显然比较数的大小时，位数越少值越小，所以最终每个点的最小分一定是从路径长度最短（此处的路径长度默认每条边边权均为 $1$）的几条边中找出分数最小的路径。

那么可以得出下列做法：
- 先跑 bfs，得出每个点到源点的路径最短长度 $d$。
- 按照 $d$ 升序处理，记 $D_i$ 表示源点到 $i$ 的最小分，故有 $D_i=\min\limits\{D_j \times 10+C_{j,i}(d_i=d_j+1)\}$。

这个思路固然是对的，但是显然 $D$ 不取模会飙到很大，所以只能先取模，但是你注意到若是先取模两个元素之间的相对大小关系就乱套了，这便是我写的第一个错解。

好在有样例三我没有直接交上去放生 5min。

当时脑抽的我竟然想到再维护一个数组 $K$，$D$ 依旧只存余数，用 $K_i \times 998244353 + D_i$ 表示源点到点 $i$ 的真实最小分，这显然是不对的，总共 $2 \times 10 ^5$ 条边，分值最高可达 $10^{2 \times 10 ^5}$ 量级，$K_i$ 差不多要存下 $10^{2 \times 10^5-10}$ 的数据，显然 `long long` 都爆炸。没错，当时我不仅没想到这里，还幸灾乐祸地实现了一大半代码。这是第二个错解。

想到这里之后容易顺理成章地想到维护好多数组 $K_1,K_2,\cdots,K_k$，真实最小分 为 $D_i+K_1 \times 998244353^1+K_2 \times 998244353^2+\cdots+K_k \times 998244353^k$，你会发现这样做不仅贼难写，本质和高精已经没啥区别了，而且数据的位数贼大，效率拉完了。~~还好我想到了这一点没有实现代码浪费时间。~~

如果你看到这里了说明你已经把上面一段话看完了，但是我要告诉你上面一段话根本不用看，正常人类都不会这么想。

好的，下面说正解。

跑 bfs 之后按 $d$ 分层处理这个显然是对的，我们需要思考怎么正确且高效得求出 $D$。

这个东西其实并不难，你会发现一个可能用来更新 $D_i$ 的点 $j$ 必然满足 $d_j=d_i-1$，即按 $d$ 分层后上一层的点，同时点 $j$ 比点 $k$ 更优当且仅当 $D_j \lt D_k$，或是 $D_j=D_k$ 且 $C_{j,i} \lt C_{k,i}$。$C$ 的比较当然是好做的，关键在于 $D$ 的比较，因为我们不可能把 $D$ 的真实值存下来。

由于我们只需要得到同一层两点 $D$ 值的相对大小关系，那么不妨多开一个 $rk$ 数组，表示点 $i$ 在他所在的一层中按 $D$ 从小到大排序后处在第几名，容易发现比较 $D$ 和比较 $rk$ 是完全等效的。

问题又来了，如何快速得到 $rk$ 数组。

不妨再开两个数组 $Dk,Dw$ 表示 $D_i$ 由 $D_j$ 转移时点 $j$ 的 $rk$ 值和 $C_{j,i}$ 的值。那么排序的时候先按照 $Dk$ 排（等长的情况下，前缀越小，值肯定越小），$Dk$ 相同按 $Dw$ 排，然后就做完了。

:::info[无奖竞猜]
好的，实际上我在想出这里之后兴奋地实现了一份代码，然后因为上述提到的一个特别弱智的点放生了 5min。

欢迎大家自行浏览，看看能否找出错误之处。

[Link](https://atcoder.jp/contests/abc481/submissions/80338296)
:::

我感觉我讲得跟大便一样，但是这已经是我语言沟通的上限了，还是建议再根据代码理解一下。
### Code
:::success[100pts]
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define pii pair<int,int>
const int maxn = 2e5 + 10, inf = 1e18, mod = 998244353;
int n, m, d[maxn], D[maxn], rk[maxn];
int Dw[maxn], Dk[maxn];
vector<pii> e[maxn], re[maxn];
vector<int> ord, B[maxn];
int cmp(int a, int b) {
	if (Dk[a] != Dk[b]) return Dk[a] < Dk[b];
	return Dw[a] < Dw[b];//先按 Dk 排，再按 Dw 排 
}
signed main() {
	ios::sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
	cin >> n >> m;
	for (int i = 1, u, v, w; i <= m; i++) {
		cin >> u >> v >> w;
		e[u].push_back({v, w}), re[v].push_back({u, w});
	}
	for (int i = 1; i <= n; i++) d[i] = inf;
	queue<int> q;
	q.push(1), d[1] = 0;
	int maxd = 0;
	while (!q.empty()) {
		int u = q.front();
		q.pop();
		for (auto [v, w] : e[u]) {
			if (d[v] <= d[u] + 1) continue;
			d[v] = d[u] + 1, maxd = max(maxd, d[v]);
			q.push(v);
		}
	}
	for (int i = 1; i <= n; i++) {
		if (d[i] == inf) continue;
		B[d[i]].push_back(i);
	}
	//以上均为 bfs 部分，B 存出每层的点 
	D[1] = 0, rk[1] = 0;
	for (int i = 1; i <= maxd; i++) {//分层处理 
		for (auto v : B[i]) {
			Dw[v] = 10, Dk[v] = inf;
			int bu = -1;//bu 存储最优转移点 
			for (auto [u, w] : re[v]) {
				if (d[u] != i - 1) continue;
				if (rk[u] < Dk[v] || (rk[u] == Dk[v] && w < Dw[v])) {
					Dk[v] = rk[u], Dw[v] = w;
					bu = u;
				}
			}
			D[v] = (D[bu] * 10 + Dw[v]) % mod;
		}
		sort(B[i].begin(), B[i].end(), cmp);
		int tmp = 0, len = B[i].size();
		for (int j = 0; j < len; j++) {
			int v = B[i][j];
			if (j == 0) rk[v] = tmp;
			else {
				int pre = B[i][j - 1];
				if (Dk[v] != Dk[pre] || Dw[v] != Dw[pre]) tmp++;//完全相同的点共用一个 rk 
				rk[v] = tmp;
			}
		}
	}
	for (int i = 2; i <= n; i++) cout << D[i] << "\n";
	return 0;
}
```
:::

---

### 题解 8：题解：AT_abc481_f [ABC481F] Evil Shortest Path

- 作者：Debug618（UID 558147）
- 发布时间：2026-10-25 19:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/j91gbw7i

由于要求距离数值最小，那么肯定是要最短距离的位数尽量小，然后再考虑字典序最小。

位数尽量小可以将所有边的权值视为 $1$，这启发我们可以使用 bfs，每轮从当前点扩展它们能到达的点作为下一轮的当前点，然后将最先访问某个点时的路径长度视为答案。

在这个基础上，我们还需要让字典序最小。那么可以将每轮点按距离字典序排序，对于当前点中的每个点，选择到达它的路径中排名最小的路径长度作为答案。

接下来的问题是如何排序。显然存储所有边权拼接起来的值排序会 TLE。根据字典序的性质，高位更优的值一定比高位更劣的值优秀。于是可以存储一个 pair，以它上一轮的排名作为第一关键字，以它当前轮被扩展时走的边权作为第二关键字排序，这样就不会 TLE 了。

注意每轮的新当前点数组需要重新设置排名，这个排名必须保证相同的距离拥有相同排名。

最多总扩展轮数 $n-1$，并且由于每个点被访问第一次之后就不再访问，所以总时间复杂度 $O(n\log n)$（将 $n,m$ 视为同阶）。

::::info[Code]

```cpp
#include <bits/stdc++.h>
using namespace std; 

constexpr int N = 2e5 + 5, MOD = 998244353; 

vector<pair<int, int>> g[N]; 
int dis[N]; 

int main () {
	
	// freopen("std.in", "r", stdin); 
	// freopen("std.out", "w", stdout); 
	
	ios::sync_with_stdio(false); 
	cin.tie(nullptr); 
	
    int n, m, x, y, z; 
    cin >> n >> m; 
    while (m--) {
        cin >> x >> y >> z; 
        g[x].emplace_back(y, z); 
    }
    memset(dis + 1, -1, n << 2); 
    vector<tuple<pair<int, int>, int, int>> nows; 
	// 当前点数组，存储方式：[排名, 被扩展时走的边权], 点编号, 距离
    nows.emplace_back(pair{1, 0}, 1, 0); // 放入初始点 1
    for (int i = 1; i <= n; i++) {
	// 虽然只需要扩展 n-1 轮，但按我这种写法，被扩展的下一轮才会将距离存储到 dis 数组，为了偷懒我写到 n
        vector<tuple<pair<int, int>, int, int>> nxts; 
        for (auto [paar, u, dist] : nows) {
            if (~dis[u]) continue; // 若不是第一次访问就跳过
			dis[u] = dist; 
            for (auto [v, w] : g[u]) {
                nxts.emplace_back(pair{paar.first, w}, 
                        v, (1ll * dist * 10 + w) % MOD); 
            }
        }
        ranges::sort(nxts); 
        int tot = 0; pair<int, int> lst{}; 
        for (auto &[paar, u, dist] : nxts) {
            if (paar != lst) tot++; 
			// 如果和上一个不同，说明它大于上一个；否则和上一个相等，为了保证排名正确，相等时新排名要和上一个元素的新排名相同
            lst = paar; 
            paar.first = tot; // 更新排名
        }
        nows = move(nxts); 
    }
    for (int i = 2; i <= n; i++) {
        cout << dis[i] << '\n'; 
    }
	return 0; 
}

```

:::

### 闲话

有一道跟这题很相似的题目 [CF1209F](https://codeforces.com/problemset/problem/1209/F)。

不同之处在于，CF1209F 要求距离字典序最小而非数值最小，并且边权可以 $\ge 10$（可以当成这题的加强版）。

---

糖丸事迹：赛时代码 58 59 两行写反了调了十几分钟 555。

---

### 题解 9：题解：ABC481F

- 作者：xuz_true（UID 1727687）
- 发布时间：2026-10-25 15:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xymrdgio

### 题目大意

给定一张有向图，每条边上有一个 $1$ 至 $9$ 之间的数字。对于每个点，求从节点 $1$ 出发走到该点，路径上数字依次拼接的最小值，答案对 $998244353$ 取模。

### 思路

首先，数字拼接的长度一定要最短才是最优的，证明显然。

那么先设每条边边权为 $1$，跑最短路。直接 bfs 即可。

考虑若存在多个前驱满足条件，选择哪一个。设最优前驱为 $pre$，$ans_i$ 为第 $i$ 个点的答案，即路径上数字依次拼接的最小值。

首先，$ans_{pre}$ 一定要最小。在此基础上，$pre$ 到当前点的边的边权尽可能小。这样是最优的，因为高位的贡献大于低位。

到这里，大致的做法就出来了。\
但还有一个问题，我们没有办法存 $ans_{pre}$ 取模之前的值。\
我们将点按照离节点 $1$ 的距离升序处理，然后在距离增加时维护当前距离的每个节点的 $rk_i$ 即可。\
由于 $dis_{pre}=dis_i-1$，这样是正确的。\
由于需要排序，时间复杂度为 $O\big(n\log n\big)$。

上代码。\
码风比较抽象，凑合看吧。

:::success[AC code]
```cpp
#include <bits/stdc++.h>
using namespace std;
#define N 200010
typedef long long ll;
typedef pair<int,int> P;
const int inf = 1e9+7;
const int mod = 998244353;
int n,m,dis[N],rk[N],fa[N],dig[N],tot;
ll ans[N];
struct node{int l,r,c;}e[N];
struct Node{int id,lst,w;Node(int _id,int _lst,int _w):id(_id),lst(_lst),w(_w){}};
vector<int>a[N],d[N];
vector<P>g[N];
vector<Node>pre[N];
queue<int>q;
inline void bfs(){
    for(int i=1;i<=n;i++)dis[i]=inf;
    q.push(1);dis[1]=0;
    while(!q.empty()){
        int u=q.front();q.pop();
        for(int v:a[u]){
            if(dis[v]!=inf)continue;
            dis[v]=dis[u]+1;
            d[dis[v]].push_back(v);
            q.push(v);
        }
    }
}//bfs求最短路
int main(){
    ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);
    cin>>n>>m;
    for(int i=1;i<=m;i++){
        cin>>e[i].l>>e[i].r>>e[i].c;
        a[e[i].l].push_back(e[i].r);
        g[e[i].r].push_back({e[i].l,i});
        //g用来找前驱
    }
    bfs();rk[1]=1;
    for(int i=1;i<=n;i++){//i为距离
        if(d[i].empty())break;
        for(int v:d[i]){
            int br=inf,bc=0,bv=0;//最佳前驱
            for(P pr:g[v]){
                int u=pr.first,id=pr.second;
                if(dis[u]^(i-1))continue;//只取前驱，即dis[u]==i-1的
                int r=rk[u],c=e[id].c;//利用rk更新答案
                if(r<br || (r==br && c<bc)){br=r;bc=c;bv=u;}//更新最优答案
            }
            fa[v]=bv;dig[v]=bc;//记录前驱和数码
            pre[i].push_back(Node(v,br,bc));//放入pre中，之后处理rk
        }
        sort(pre[i].begin(),pre[i].end(),[](Node x,Node y){if(x.lst!=y.lst)return x.lst<y.lst;return x.w<y.w;});
        //按照ans的顺序排序处理rk
        tot=1;//rk从1开始编号
        for(int j=0,k=-1;j<(int)pre[i].size();j=k+1,tot++){
            while(k+1<(int)pre[i].size() && pre[i][k+1].lst==pre[i][j].lst && pre[i][k+1].w==pre[i][j].w){
                k++;rk[pre[i][k].id]=tot;//将所有ans相同节点的rk置为同一个
                ans[pre[i][k].id]=(ans[fa[pre[i][k].id]]*10+dig[pre[i][k].id])%mod;//计算ans
            }
        }
    }
    for(int i=2;i<=n;i++)cout<<ans[i]<<"\n";
    return 0;
}
```
:::

---

### 题解 10：题解：AT_abc481_f [ABC481F] Evil Shortest Path

- 作者：c2024008（UID 1664904）
- 发布时间：2026-10-25 15:42
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/cfq596ic

# AT_abc481_f [ABC481F] Evil Shortest Path
> 连续两次切不了 E 和 F。都怪光头强。
## 问题分析
显然可以用最短路。但是存在一个局限性：如何判断两条路径上的得分谁大谁小呢？

直接暴力存字符串肯定是不可行的。无论是比较还是转移都需要极大的复杂度。这时我们可以用可持久化 Trie + 倍增 + 哈希来解决。首先设路径 $P$ 的价值为 $\sigma(P)$，以及两条路径 $P_1,P_2=1 \rightsquigarrow u$，长度分别为 $L_1$ 和 $L_2$。
 1. $L_1 \neq L_2$\
显然 $L$ 值较小者得分较小。
 2. $L_1 = L_2$ \
定义节点 $m$ 使得 $1 \rightsquigarrow m$ 长度最短且 $\sigma(1 \rightsquigarrow m) \ne \text{LCP}(\sigma(P_1),\sigma(P_2))$，则两条路径上的得分只需比较 $m$ 节点在 $P_1$ 和 $P_2$ 中的父节点到 $m$ 的边权大小。

这里采用可持久化字典树来存储，存储该节点到根的哈希值，边权，长度。注意到这是一个树的形态，我们可以用类似倍增 $\text{LCA}$ 的思想。每次倍增找到所求的 $m$，就可以比较两条链的得分大小。$\text{LCP}$ 的比较用哈希即可，倍增预处理在加点时处理就好。其余实现看代码，时间复杂度 $O(M \log^2 M)$。
### 细节
1. 在小根堆里定义仿函数时和排序相反，因为 STL 中的堆默认大根堆。
2. $dis$ 数组中存的是字典树中的点编号。
## 代码实现
```cpp
#include<iostream>
#include<vector>
#include<string.h>
#include<queue>
#define ull unsigned long long
#define P pair<int,int>
#define mp make_pair
#define F first
#define S second
#define int long long
using namespace std;
const int N=2e6+5,D=24,mod=998244353;
const ull B=131;
int hh[N],to[N],nex[N],va[N],tt;
void adde(int u,int v,int w){
	to[++tt]=v,va[tt]=w;
	nex[tt]=hh[u];
	hh[u]=tt;
}
struct node{
	ull has;
	int siz=0,val,ans=0;
}T[N];
int f[N][25],tot,dis[N],vis[N];
void add(int ta,int val){//加点
	++tot;
	node ad;
	ad.siz=T[ta].siz+1;
	ad.has=T[ta].has*B+val;
	ad.ans=(T[ta].ans*10%mod+val)%mod;
	ad.val=val;//边权放点权处理
	T[tot]=ad,f[tot][0]=ta;//继承和更新
	for(int i=1;i<=D;i++)//预处理
		f[tot][i]=f[f[tot][i-1]][i-1];
}
bool Comp(int ta,int tb){
	
	if(ta==-1) return 0;
	if(tb==-1) return 1;
	if(T[ta].siz!=T[tb].siz)
		return T[ta].siz<T[tb].siz;
	for(int i=D;i>=0;i--)//倍增跳 
		if(T[f[ta][i]].has!=T[f[tb][i]].has)
			ta=f[ta][i],tb=f[tb][i];
	return T[ta].val<T[tb].val;
}
struct cmp{
	bool operator ()(const P &a,const P &b) const{
		return Comp(b.F,a.F);//注意：要反着写!!
	}
};
priority_queue<P,vector<P>,cmp>q;
void dijkstra(int u){//标准dijkstra
	memset(dis,-1,sizeof dis);
	add(0,0);//建立虚节点
	dis[u]=1,q.push(mp(1,u));//dis存编号
	while(!q.empty()){
		P t=q.top();
		q.pop();
		if(vis[t.S]==1||dis[t.S]!=t.F)
			continue;
		vis[t.S]=1;
		for(int i=hh[t.S];i;i=nex[i]){
			int v=to[i];
			if(dis[v]==-1||T[dis[v]].siz>T[dis[t.S]].siz+1){
				add(dis[t.S],va[i]);
				dis[v]=tot;
				q.push(mp(tot,v));
			}
			else if(T[dis[v]].siz==T[dis[t.S]].siz+1){
				add(dis[t.S],va[i]);
				if(Comp(tot,dis[v])){
					dis[v]=tot;
					q.push(mp(tot,v));
				}
			}
		}
	}
}
signed main(){
	int n,m;
	cin>>n>>m;
	for(int i=1;i<=m;i++){
		int u,v,w;cin>>u>>v>>w;
		adde(u,v,w);
	}
	dijkstra(1);
	for(int i=2;i<=n;i++)
		cout<<T[dis[i]].ans<<'\n';
	return 0;
}
```
[提交记录](https://atcoder.jp/contests/abc481/submissions/80382335)

---

### 题解 11：ABC481F Evil Shortest Path 题解

- 作者：H_dream（UID 1180231）
- 发布时间：2026-10-25 15:31
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/aaexzkdm

## 题目大意
给定一个带权有向图。权值的范围为 $1 \sim 9$。

定义一条路径的得分为：将路径的边权按照**顺序**拼接得到的整数。

对于每个 $v=2,3,\dots,N$，求从顶点 $1$ 到顶点 $v$ 的所有路径的最小得分，并对 $998244353$ 取模。

$2 \le N \le 2\times 10^5$。

## 思路
首先，直接用字符串把得分拼接然后 dij 暴力跑是不行的。很容易就会 MLE，因为极限情况下得分的字符串长度为 $O(N)$，那么总字符数量就是 $O(N^2)$。

所以我们需要另外一种思路。观察到长度小的得分必然优于长度大的。定义 $dis_i$ 表示从 $1$ 号点出发，到达 $i$ 的最少步数，这里的步数指的是经过的边数。进一步思考可以知道，一个点 $v$ 只可能从满足 $dis_v = dis_u + 1$ 的 $u$ 转移得到，于是我们可以用类似“分层”的思想，把 $dis_i$ 相同的 $i$ 看作同一层，记录每一层的相对顺序，那么更新到下一层时只需要通过上一层的相对顺序就可以得到答案了。

## 实现
感觉我的实现好复杂，应该有一车更简单的做法。

### 1. 求 $dis_i$
这里不难用一次 bfs 求出来。
::::success[bfs Code]
```cpp
int dis[N], Max_dis;
void bfs(){
	memset(dis, 0x3f, sizeof dis);
	queue<int> q;
	dis[1] = 0;
	q.push(1);
	while(!q.empty()){
		int x = q.front(); q.pop();
		Max_dis = max(Max_dis, dis[x]);		//顺便记录最大的dis
		for(auto i : vt[x]){
			int y = i.u;
			if(dis[x] + 1 < dis[y]){
				dis[y] = dis[x] + 1;
				q.push(y);
 			}
		}
	}
	return ;
}
```
::::
### 2. 分层
先用 vector 把每一层有哪些点存下来。

然后因为我是用上一层更新当前层的，所以要建反边，只保留原本的图中相邻层的边，然后把它改成反向边。
::::success[分层 Code]
```cpp
	for(int i = 1; i <= n; ++i) p[dis[i]].push_back(i);		//分层
	for(int x = 1; x <= n; ++x){		//建反图
		for(auto i : vt[x]){
			int y = i.u;
			if(dis[x] + 1 != dis[y]) continue;
			E[y].push_back({x, i.w});
		}
	}
```
::::
### 3. 求答案
维护 $pre_i$ 表示点 $i$ 在当前层的得分大小中能排第几位（要注意可能会有一样大而并列的情况）。如果 $pre_u \times 10 + w < pre_v$，说明用上一层的点 $u$ 来更新这一层的点 $v$ 更优，更新 $pre_v$ 和答案。最后对这一层的 $pre$ 离散化避免爆 int。
::::success[求 ans Code]
```cpp
	memset(pre, 0x3f, sizeof pre);		//初始化无穷
	pre[1] = 0;
	for(int i = 1; i <= Max_dis; ++i){
		int cnt = 0;
		for(int v : p[i]){		//当前层的点 v
			for(auto j : E[v]){
				int u = j.u;
				int now = pre[u] * 10 + j.w;
				if(pre[v] > now){		//用这个 u 更优
					pre[v] = now;
					ans[v] = add(mul(ans[u], 10), j.w);
				}
			}
			c[++cnt] = pre[v];
		}
		
		//离散化重新定序
		sort(c + 1, c + cnt + 1);
		cnt = unique(c + 1, c + cnt + 1) - c - 1;
		for(int j : p[i]){
			int now = lower_bound(c + 1, c + cnt + 1, pre[j]) - c;
			pre[j] = now;
		}
	}
```
::::
最后贴上完整 AC 代码。
::::success[AC Code]
```cpp
// Problem: AT ABC481 F
// Contest: AtCoder - SMBC Programming Contest #2 (AtCoder Beginner Contest 481）
// URL: https://atcoder.jp/contests/abc481/tasks/abc481_f
// Memory Limit: 1024 MB
// Time Limit: 2000 ms

#include<bits/stdc++.h>
bool Mst;
#define H_dream return 0
#define ll long long
using namespace std;
const int N = 2e5 + 10;
const int M = 998244353;
int n, m;
struct Edge{
	int u, w;
};
vector<Edge> vt[N], E[N];
int dis[N], Max_dis;
void bfs(){
	memset(dis, 0x3f, sizeof dis);
	queue<int> q;
	dis[1] = 0;
	q.push(1);
	while(!q.empty()){
		int x = q.front(); q.pop();
		Max_dis = max(Max_dis, dis[x]);		//顺便记录最大的dis
		for(auto i : vt[x]){
			int y = i.u;
			if(dis[x] + 1 < dis[y]){
				dis[y] = dis[x] + 1;
				q.push(y);
 			}
		}
	}
	return ;
}
int pre[N], ans[N], c[N];
vector<int> p[N];
bool cmp(int x, int y){
	return pre[x] < pre[y];
}
int add(int x, int y){
	return (1ll * x + y) % M;
}
int mul(int x, int y){
	return 1ll * x * y % M;
}

bool Med;
int main(){
	cerr << "Memory is " << abs((&Med)-(&Mst))/1024.0/1024 << " MB\n";
	ios::sync_with_stdio(0); cin.tie(0); cout.tie(0);
	cin >> n >> m;
	for(int i = 1; i <= m; ++i){
		int u, v, w;
		cin >> u >> v >> w;
		vt[u].push_back({v, w});
	}
	
	bfs();		//广搜求 dis
	
	for(int i = 1; i <= n; ++i) p[dis[i]].push_back(i);		//分层
	for(int x = 1; x <= n; ++x){		//建反图
		for(auto i : vt[x]){
			int y = i.u;
			if(dis[x] + 1 != dis[y]) continue;
			E[y].push_back({x, i.w});
		}
	} 
	
	memset(pre, 0x3f, sizeof pre);		//初始化无穷
	pre[1] = 0;
	for(int i = 1; i <= Max_dis; ++i){
		int cnt = 0;
		for(int v : p[i]){		//当前层的点 v
			for(auto j : E[v]){
				int u = j.u;
				int now = pre[u] * 10 + j.w;
				if(pre[v] > now){		//用这个 u 更优
					pre[v] = now;
					ans[v] = add(mul(ans[u], 10), j.w);
				}
			}
			c[++cnt] = pre[v];
		}
		
		//离散化重新定序
		sort(c + 1, c + cnt + 1);
		cnt = unique(c + 1, c + cnt + 1) - c - 1;
		for(int j : p[i]){
			int now = lower_bound(c + 1, c + cnt + 1, pre[j]) - c;
			pre[j] = now;
		}
	}
	
	for(int i = 2; i <= n; ++i) cout << ans[i] << '\n';
	
	H_dream;
}
```
::::

---

### 题解 12：题解：AT_abc481_f [ABC481F] Evil Shortest Path

- 作者：Tomori_N（UID 808222）
- 发布时间：2026-10-25 14:39
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xjfg17qx

首先位数多的数肯定比位数少的数大，所以第一要务肯定是保证位数尽可能的少。这也意味着要最小化路径长度。那么很自然地，我们可以从节点 $1$ 开始跑一遍单源最短路。

有了单源最短路之后考虑权值的大小。两个位数一样的数，高位大的肯定较大。那么可以贪心：尽可能选择边权小的边。

但是这样还会遇到一个问题，如果节点 $u$ 的出度有多个边权相同的边，我们选择哪一个呢？解决方法有很多种。

我的方法是给图中的每一个节点分层，分层标准为节点 $1$ 为始的单源最短路长度。

分完层之后可以开始执行类似于动态规划的转移。具体来说，我们维护一个 $\mathrm{rk}$ 数组。$\mathrm{rk_u}$ 表示节点 $u$ 在他那一层的最优路径的字典序排名。转移时，一个节点 $v$ 的路径构成会由其所有前驱 $u$ 的 $\mathrm{rk}$ 和边权决定。我们按照边权第一关键字，$\mathrm{rk}$ 为第二关键字排序即可。同时更新 $v$ 的 $\mathrm{rk}$ 以便进行 $v$ 的后继的转移。

第一次广搜求最短路时间复杂度 $O(n+m)$。为每一层排序、转移是 $O(n\log n+m)$ 的。

总时间复杂度 $O(n\log n + m)$。

[附提交记录。](https://atcoder.jp/contests/abc481/submissions/80348213)

---

### 题解 13：题解：AT_abc481_f [ABC481F] Evil Shortest Path

- 作者：zhoubingyan2012（UID 1799673）
- 发布时间：2026-10-25 12:14
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/1jwoei12

要让结果最小，数字的位数一定要尽可能小。因此想到把图分层，然后对于每一位分别处理。

设从 $1$ 到该节点的最短路为 $k$ 的节点构成第 $k$ 层。

对于第 $k$ 层的节点 $u$，它的答案显然有 $k$ 位数字。我们枚举第 $k-1$ 层的节点 $v$，那么节点 $u$ 的答案是节点 $v$ 的答案拼接上 $v\to u$ 的边权，最后取 `min`。

因此对于每个点 $u$，我们维护三个值：
- `pos`：表示当前最优解是从第 $k-1$ 层的哪个节点转移过来的
- `d`：表示从最优转移到 $u$ 的边权
- `rk`：表示 $u$ 在这一层中，答案的字典序排名，方便在取模之后进行大小比较

计算第 $k$ 层时，先枚举第 $k-1$ 层的节点，然后枚举出边进行转移。

确定 $u$ 的最优前驱 $pos_u$ 和最后一位 $d_u$ 后，$ans_u$ 就可以表示为 $ans_{pos_u}\times 10+d_u$。由于此时需要上一层的 $pos_u$ 已经计算完毕，所以逐层递推计算 $ans$ 即可。

```cpp
#include<bits/stdc++.h>
using namespace std;
int read(){
    int x=0,ch=getchar();
    while(!isdigit(ch)) ch=getchar();
    while(isdigit(ch)) x=x*10+ch-'0',ch=getchar();
    return x;
}
const int N=200005,inf=1e9;
const int mod=998244353;
int n,m;
int dis[N],mx;
int tot,head[N],to[N*2],nxt[N*2],w[N*2];
void addedge(int u,int v,int c){
    tot++,to[tot]=v,w[tot]=c;
    nxt[tot]=head[u],head[u]=tot;
}
vector<int> ve[N];
int val[N];
long long ans[N];
int rk[N],d[N],pos[N];
bool cmp(int a,int b){
    if(rk[a]!=rk[b]) return rk[a]<rk[b];
    return d[a]<d[b];
}
int main(){
    n=read(),m=read();
    while(m--){
        int u=read(),v=read(),w=read();
        addedge(u,v,w);
    }
    fill(dis+2,dis+n+1,-1);
    queue<int> q; q.push(1);
    dis[1]=0;
    while(!q.empty()){
        int u=q.front(); q.pop();
        for(int i=head[u];i;i=nxt[i]){
            int v=to[i];
            if(dis[v]==-1) dis[v]=dis[u]+1,q.push(v);
        }
    }
    for(int i=1;i<=n;i++) mx=max(mx,dis[i]);
    for(int i=1;i<=n;i++)
        if(dis[i]>=0) ve[dis[i]].push_back(i); //收集每一层的所有节点
    fill(rk+2,rk+n+1,-1);
    for(int k=1;k<=mx;k++){
        for(int u:ve[k]) rk[u]=inf,d[u]=inf,pos[u]=-1;
        for(int u:ve[k-1]){
            for(int i=head[u];i;i=nxt[i]){
                int v=to[i];
                if(dis[v]!=k) continue;
                if(rk[u]<rk[v]||(rk[u]==rk[v]&&w[i]<d[v])) rk[v]=rk[u],d[v]=w[i],pos[v]=u; //转移
            }
        }
        for(int u:ve[k]) ans[u]=(ans[pos[u]]*10+d[u])%mod; //计算答案
        sort(ve[k].begin(),ve[k].end(),cmp);
        int cur=-1,rk1=-1,d1=-1;
        for(int u:ve[k]){
            if(rk[u]!=rk1||d[u]!=d1) cur++,rk1=rk[u],d1=d[u];
            rk[u]=cur;
        }
    }
    for(int i=2;i<=n;i++) printf("%lld\n",ans[i]%mod);
    return 0;
}
```

---

### 题解 14：题解：AT_abc481_f [ABC481F] Evil Shortest Path

- 作者：lsc_minxi（UID 1549479）
- 发布时间：2026-10-25 10:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/lxd240yn

首先一定有经过的边越少越优。

设 $d_i$ 表示从 $1$ 到 $i$ 至少要走多少条边才能到达，$dis_i$ 表示从 $1$ 到 $i$ 的最小数字。

那么对于一条边 $(u,v)$，当且仅当有 $d_u+1=d_v$ 时才会进行松弛操作。

于是先跑一遍 bfs 求出 $d_i$，然后再按 $d_i$ 将最终图分层，此时数字的位数对齐了。考虑 $dis_i$ 的松弛，易得对于边 $(u,v)$，若 $u$ 是最佳转移点，则 $dis_v=dis_u \times 10 +w$，$w$ 表示边 $(u,v)$ 的边权。

现在考虑一次松弛操作，设原本的最优点是 $b$，这次要松弛的边是 $(u,v)$，我们需要比较 $dis_b \times 10 +w_b$ 和 $dis_u \times 10 +w_u$，$w$ 是好比较的，重点在于 $dis$，由于位数相同，维护一个 $rk_i$ 表示到达点 $i$ 的最小数字在本层的字典序排名，这样只需要比较 $rk_b$ 和 $rk_u$ 就能得出结果。

每次转移以后考虑维护本层的 $rk$，可以通过上一层的 $rk$ 和最后一位数字 $w$ 在 $\mathcal{O}(k \log k)$ 的时间内维护，其中 $k$ 是本层节点数，综合时间复杂度为 $\mathcal{O}(n \log n)$。

:::success[Code]
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;

#define ll long long
#define the_end return 0;

const int N=2e5;
const ll inf=1e18;
const ll Mod=998244353;

struct Node{
	int v,w;
};

int n,m;
ll dis[N+10],diss[N+10];
ll rk[N+10],ans[N+10],ma[N+10];
vector<Node> G[N+10];
vector<int> NG[N+10];
queue<int> q;

bool cmp(int x,int y){
	if(rk[ans[x]]!=rk[ans[y]]) return rk[ans[x]]<rk[ans[y]];
	return ma[x]<ma[y];
}

int main(){

	ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);
	
	cin>>n>>m;
	for(int i=1;i<=n;i++){
		dis[i]=inf;
	}
	dis[1]=0;

	for(int i=1;i<=m;i++){
		int u,v,w;
		cin>>u>>v>>w;
		G[u].push_back({v,w});
	}

	q.push(1);
	while(!q.empty()){
		int u=q.front();
		q.pop();
		for(auto X:G[u]){
			int v=X.v;
			if(dis[v]==inf){
				dis[v]=dis[u]+1;
				q.push(v);
			}
		}
	}

	for(int i=1;i<=n;i++){
		NG[dis[i]].push_back(i);
	}

	rk[0]=1e9;

	for(int i=1;i<=n;i++){
		if(NG[i].size()==0) break;
		for(auto u:NG[i-1]){
			for(auto X:G[u]){
				int v=X.v,w=X.w;
				if(rk[ans[v]]>rk[u] || rk[ans[v]]==rk[u] && w<ma[v]){
					ans[v]=u;
					ma[v]=w;
				}
			}
		}

		sort(NG[i].begin(),NG[i].end(),cmp);

		int cnt=1;
		rk[NG[i][0]]=1;
		for(int j=1;j<NG[i].size();j++){
			int x=NG[i][j],la=NG[i][j-1];
			if(rk[ans[x]]!=rk[ans[la]] || ma[x]!=ma[la]){
				cnt++;
			}
			rk[x]=cnt;
		}

		for(auto x:NG[i]){
			diss[x]=(diss[ans[x]]*10+ma[x])%Mod;
		}
    //每次跑完就统计答案，后续不用考虑边 (u,v) 是否满足松弛条件，因为不满足一定已经统计过答案
	}

	for(int i=2;i<=n;i++){
		cout<<diss[i]<<endl;
	}

	the_end
}
```
:::

---

### 题解 15：AT_abc481_f

- 作者：Little_Cake_qwq（UID 1529169）
- 发布时间：2026-10-25 19:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/165frkbj

[原题](https://www.luogu.com.cn/problem/P9981)

可惜了又没打 /fn

肯定优先考虑最小化长度，接着最小化数。

最小化长度是简单的，直接拓扑排序即可。但最小化数怎么做呢？

我们回想比较数的方法：找到第一个不同的位，然后比较。那么就是找一个极长的等长前缀，那么就想到了倍增+哈希 $O(\log n)$ 找这个位置。

那么时间复杂度就是 $O(n\log n)$ 的。

---

### 题解 16：题解：AT_abc481_f [ABC481F] Evil Shortest Path

- 作者：lcliruiyan（UID 1337506）
- 发布时间：2026-10-25 08:47
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ms0hjic8

[题目传送门](https://www.luogu.com.cn/problem/AT_abc481_f)

## 题目大意

给出一张有向图，边权在 $1$ 到 $9$ 之间，求出从 $1$ 号点出发到其他每一个点的最小得分，得分的定义为从一个点走到另一个点按顺序将经过的边权依次拼接而成的数字。

## 题目思路

题目中的得分最小就等价于在得分位数最少的前提下，让得分的字典序最小。我们来思考一下一个字符串的字典序比另一个字符串小要满足什么条件。首先，若两字符串长度不相等，当前字符串的长度必须小于另一个字符串。若两字符串长度相等，将两字符串从高位到低位遍历时，当前字符串必有一位小于另一个字符串的对应位，且之前两字符串每一位都相等。

放到这道题目里面，条件就转化为：

1. 两点之间得分的位数必须最少。由于边权均为 $1$ 到 $9$ 的整数，所以得分的位数就是经过的边数，即两点之间经过的边数必须最少。
2. 在两点之间经过边数最少的情况下，每一条经过的边权都必须是最小的。

我们可以先处理第一个条件。可以从节点 $1$ 开始进行广搜，按照每个节点到 $1$ 号点的最短距离将图分层。路径所经过的每一条边就必须是跨层的边，否则这条路径一定不是经过边数最少的路径。

定义一个数组 $rk_v$ 表示到节点 $v$ 的最小得分在同层节点中的相对排名，每次我们要选择上一层中 $rk$ 值最小的节点做前驱节点。若有多个前驱节点 $rk$ 值相同，就选择那些节点中到当前节点边权最小的节点做前驱节点。这样，就解决了第二个条件。

## code

```cpp
#include<bits/stdc++.h>
using namespace std;
const int mod=998244353,inf=1e9;
int n,m,u,v,w,dis[200005],ans[200005],rk[200005],minrk[200005],minc[200005],maxd;
int head[200005],to[200005],nxt[200005],wei[200005],cnt;
vector<int>node[200005];
bool cmp(int a,int b){
    if(minrk[a]!=minrk[b])return minrk[a]<minrk[b];
    return minc[a]<minc[b];
}
void add(int u,int v,int w){
    nxt[++cnt]=head[u];
    head[u]=cnt;
    to[cnt]=v;
    wei[cnt]=w;
}
queue<int>q;
void bfs(int s){
    memset(dis,-1,sizeof(dis));
    dis[s]=0;
    q.push(s);
    while(!q.empty()){
        int u=q.front();
        q.pop();
        for(int i=head[u];i;i=nxt[i]){
            int v=to[i];
            if(dis[v]==-1){
                dis[v]=dis[u]+1;
                q.push(v);
            }
        }
    }
    maxd=0;
    for(int i=1;i<=200000;i++){
        if(dis[i]==-1)continue;
        node[dis[i]].push_back(i);
        maxd=max(maxd,dis[i]);
    }
}
void calc(){
    ans[1]=0;
    rk[1]=0;
    for(int k=0;k<maxd;k++){
        for(int u:node[k+1]){
            minrk[u]=inf;
            minc[u]=inf;
        }
        for(int v:node[k]){
            for(int i=head[v];i;i=nxt[i]){
                int u=to[i],w=wei[i];
                if(dis[u]!=dis[v]+1)continue;
                if(rk[v]<minrk[u]){
                    minrk[u]=rk[v];
                    minc[u]=w;
                    ans[u]=(1LL*ans[v]*10+w)%mod;
                }
                else if(rk[v]==minrk[u]){
                    if(w<minc[u]){
                        minc[u]=w;
                        ans[u]=(1LL*ans[v]*10+w)%mod;
                    }
                }
            }
        }
        sort(node[k+1].begin(),node[k+1].end(),cmp);
        int cur=0;
        rk[node[k+1][0]]=0;
        for(int i=1;i<node[k+1].size();i++){
            int u=node[k+1][i];
            int pre=node[k+1][i-1];
            if(minrk[u]!=minrk[pre]||minc[u]!=minc[pre])cur++;
            rk[u]=cur;
        }
    }
}
int main(){
    cin>>n>>m;
    for(int i=1;i<=m;i++)
        cin>>u>>v>>w,add(u,v,w);
    bfs(1);
    calc();
    for(int i=2;i<=n;i++)
        cout<<ans[i]<<'\n';
    return 0;
}
```

---

### 题解 17：题解：AT_abc481_f [ABC481F] Evil Shortest Path

- 作者：fuyixiang（UID 816393）
- 发布时间：2026-10-26 19:39
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/osyfgd9w

## 题意

给定一个 $n$ 个点 $m$ 条边的有向图，每条边上有一个边权 $w$，$w$ 是一个介于 $1$ 到 $9$ 的正整数。

定义一条路径的代价为将路径上边权按顺序连接起来的正整数。

输出 $n-1$ 个整数，表示从 $1$ 号点分别到其余节点的路径的代价的最小值，对 $998244353$ 取模。

$2 \le n \le 2 \times 10^5,n-1 \le m \le 2 \times 10^5$。

## 解题思路

首先，对于最终的代价，长度短的一定更优。

这启发我们使用 BFS 求解对于到达一个节点所经的最少边数。

其次，若长度相等，决定因素由指向此节点的节点的路径代价 `ans[u]` 和所对应的边权 `w[v]` 所构成。

由于未取模的 `ans[u]` 很大，已取模的 `ans[u]` 无法作为比较依据，可以比较其相对大小 `mp[u]`。

更形象地，决定因素是一个二元键值对 $(mp_u,w_v)$，以 `pair<int,int>` 类型存储并比较，对 `mp[v]` 和 `ans[v]` 的计算起决定性作用。

所以在处理 $v$ 节点时，指向它的节点 $u$ 必须完成处理，即 `ans[u]` 与 `mp[u]` 已知。

这启发我们以 `dis[u]` 为依据对图进行分层，并逐层处理。

## 代码实现

首先，做 BFS 以获取到达一个节点所经的最少边数 `dis[u]` 并将图进行分层。

然后，对于每一层，以二元键值对为依据对节点进行排序。

随后，以二元键值对为依据，对本层节点所对应的 `mp[u]` 进行赋值。

最后，对本层节点的指向节点进行二元键值对和 `ans[v]` 的处理。结束后对下一层重复上述操作。

## Code

```c++
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N=2e5+10;
const ll P=998244353;
const int INF=0x3f3f3f3f;
int n,m;
int dis[N];
bool vis[N];
vector<int> a[N];
vector<pair<int,int> > G[N];
void BFS(){
	queue<int> q;
	q.push(1),vis[1]=true;
	a[0].push_back(1);
	while(!q.empty()){
		int u=q.front();
		q.pop();
		for(auto v:G[u]){
			if(vis[v.first]) continue;
			vis[v.first]=true;
			dis[v.first]=dis[u]+1;
			a[dis[v.first]].push_back(v.first);
			q.push(v.first);
		}
	}
}
int mp[N];
pair<int,int> temp[N];
bool cmp(int x,int y){
	return temp[x]<temp[y];
}
ll ans[N];
int main(void){
	ios::sync_with_stdio(false);
	cin.tie(0);  cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=m;i++){
		int u,v,w;
		cin>>u>>v>>w;
		G[u].push_back({v,w});
	}
	BFS();
	for(int i=1;i<=n;i++) temp[i]={INF,INF};
	for(int i=0;i<n;i++){
		int nw=0;  sort(a[i].begin(),a[i].end(),cmp);
		for(int j=0;j<(int)a[i].size();j++){
			if(j>0&&temp[a[i][j]]!=temp[a[i][j-1]]) nw++;
			mp[a[i][j]]=nw;
		}
		for(auto u:a[i]){
			for(auto v:G[u]){
				if(dis[v.first]!=dis[u]+1) continue;
				pair<int,int> cur={mp[u],v.second};
				if(cur<temp[v.first]){
					temp[v.first]=cur;
					ans[v.first]=(ans[u]*10+v.second)%P;
				}
			}
		}
	}
	for(int i=2;i<=n;i++) cout<<ans[i]<<'\n';
	return 0;
}
```

---

### 题解 18：题解：AT_abc481_f [ABC481F] Evil Shortest Path

- 作者：_Weslie_（UID 511959）
- 发布时间：2026-10-26 20:13
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tfa2gugv

比 E 好一万倍！

我们考虑先把最小边数求出来，最终的答案一定只会在这个最小的边的集合中产生。

我们再考虑在这个新图上跑最短路。但是最短路是具有最短依赖性的，这个拼接后的数可能巨大，如果边做边对 $998244353$ 取模那单调性无法保证。我们如何处理呢？

这个新图有什么特点？它的特点是，从点 $1$ 到任意一个点，无论走哪条路，其长度均相等。记录从 $1$ 到一个点的路径长度相等的点组成的集合叫做一层。所以我们考虑分层去跑这个最短路。

我们考虑记录最短路状态：$(rnk,w,pos)$。很显然 $pos$ 就是我们下一步要转移到的点。$rnk$ 是上一步的点在这一层所有点中的数字排名顺序。$w$ 是这条边的边权。

由于数字拼接具有高位比低位重要的性质，因此我们的优先队列应该按照 $rnk$ 小为第一关键字，$w$ 小为第二关键字排序。

在具体实现上，我们应该在处理完一层之后再把这一层所有点的所有出边再加入优先队列里。

做完了。

::::success[Code]
```
#include<bits/stdc++.h>
#define ll long long
#define int long long
using namespace std;
const int N=500005;
struct Node{
	int u,v,nxt;
	int id;
	ll w;
}e[N<<1];
int head[N],cnt;
void add(int u,int v,ll w){
	e[++cnt].u=u;
	e[cnt].v=v;
	e[cnt].w=w;
	e[cnt].nxt=head[u];
	head[u]=cnt;
}
//int s;
struct node{
	int pos;ll dis;
	friend bool operator <(node _,node __){
		return _.dis>__.dis;
	}
};
node make_node(int pos,ll dis){
	node rrat;
	rrat.pos=pos;
	rrat.dis=dis;
	return rrat;
}
priority_queue<node>q;
int s;
bool vis[N];
ll dis[N];
void dj(){
	memset(dis,0x3f,sizeof dis);
	s=1;dis[s]=0;
	q.push(make_node(s,0));
	while(!q.empty()){
		node tmp=q.top();q.pop();
		int u=tmp.pos;
		if(vis[u])continue;
		vis[u]=1;
		for(int i=head[u],v;i;i=e[i].nxt){
			v=e[i].v;
			if(dis[v]>dis[u]+1){
				dis[v]=dis[u]+1;
				if(!vis[v])q.push(make_node(v,dis[v]));
			}
		}
	}
}
int n,m;
vector<pair<int,int> >g[N];
bool Vis[N];
ll ans[N];
#define fi first
#define se second
const int mod=998244353;
vector<int>p[N];
int rnk[N];
vector<pair<int,pair<int,pair<int,int> > > >f;
vector<pair<pair<int,int> ,int> >gg;
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>n>>m;
	ll w;
	for(int i=1,u,v;i<=m;i++){
		cin>>u>>v>>w;
		add(u,v,w); 
	}
	dj();
	for(int i=1;i<=cnt;i++){
		if(dis[e[i].v]==dis[e[i].u]+1){
			g[e[i].u].push_back(make_pair(e[i].v,e[i].w));
		}
	}
	for(int i=1;i<=n;i++){
		p[dis[i]+1].push_back(i);
	}
	f.push_back(make_pair(0,make_pair(0,make_pair(1,0))));
	for(int i=1;i<=n;i++){
		int tot=0;
		gg.clear();
		for(pair<int,pair<int,pair<int,int> > >tmp:f){
			if(Vis[tmp.se.se.fi])continue;
			Vis[tmp.se.se.fi]=1;
			ans[tmp.se.se.fi]=(10*ans[tmp.se.se.se]+tmp.se.fi)%mod;
			gg.push_back(make_pair(make_pair(tmp.fi,tmp.se.fi),tmp.se.se.fi));
		}
		sort(gg.begin(),gg.end());
		int lst=0;
		for(int i=0;i<gg.size();i++){
			if(i!=0&&gg[i].fi==gg[i-1].fi);
			else lst=i;
			rnk[gg[i].se]=lst;
		}
		f.clear();
		for(int u:p[i]){
			for(pair<int,int> tmp:g[u]){
				int v=tmp.fi,w=tmp.se;
				f.push_back(make_pair(rnk[u],make_pair(w,make_pair(v,u))));
			}
		}
		sort(f.begin(),f.end());
	}
	for(int i=2;i<=n;i++)cout<<ans[i]<<'\n';
	return 0;
}

```

::::

---

