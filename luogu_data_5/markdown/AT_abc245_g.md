# AT_abc245_g [ABC245G] Foreign Friends

- 难度：提高+/省选−（difficulty=5）
- 标签：最短路
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc245_g

## 题目描述

有 $N$ 个人和 $K$ 个国家，分别编号为人 $1$、人 $2$、$\ldots$、人 $N$ 以及国家 $1$、国家 $2$、$\ldots$、国家 $K$。每个人恰好属于一个国家，其中人 $i$ 属于国家 $A_i$。另外，有 $L$ 位“人气者”，具体为人 $B_1$、人 $B_2$、$\ldots$、人 $B_L$。最初，$N$ 个人中任意两个人都不是朋友。

作为神的高桥君，可以通过支付费用让 $M$ 对两人组成为朋友。具体来说，对于 $1\leq i\leq M$，支付费用 $C_i$ 可以让人 $U_i$ 和人 $V_i$ 成为朋友。

现在，对于每个 $1\leq i\leq N$，请回答下列问题：

> 高桥君是否可以让人 $i$ 与一个属于不同国家的“人气者”间接成为朋友？如果可以，请求出达成这一目标所需的最小总费用。这里，若存在某个非负整数 $n$ 和一列人 $(u_0, u_1, \ldots, u_n)$，满足 $u_0=s$，$u_n=t$，且对于所有 $0\leq i < n$，人 $u_i$ 和人 $u_{i+1}$ 是朋友，则称人 $s$ 和人 $t$ 间接为朋友。

## 输入格式

输入按以下格式从标准输入给出。

> $N$ $M$ $K$ $L$  
> $A_1$ $A_2$ $\cdots$ $A_N$  
> $B_1$ $B_2$ $\cdots$ $B_L$  
> $U_1$ $V_1$ $C_1$  
> $U_2$ $V_2$ $C_2$  
> $\vdots$  
> $U_M$ $V_M$ $C_M$

## 输出格式

定义 $X_i$ 为让人 $i$ 与属于不同国家的“人气者”间接成为朋友所需的最小费用。如果无法达成，则 $X_i=-1$。请将 $X_1,X_2,\ldots,X_N$ 以空格分隔输出在一行。

## 样例

### 样例输入 #1

```text
4 4 2 2
1 1 2 2
2 3
1 2 15
2 3 30
3 4 40
1 4 10
```

### 样例输出 #1

```text
45 30 30 25
```

### 样例输入 #2

```text
3 1 3 1
1 2 3
1
1 2 1000000000
```

### 样例输出 #2

```text
-1 1000000000 -1
```

## 提示

### 限制条件

- $2\leq N\leq 10^5$
- $1\leq M\leq 10^5$
- $1\leq K\leq 10^5$
- $1\leq L\leq N$
- $1\leq A_i\leq K$
- $1\leq B_1 < B_2 < \cdots < B_L\leq N$
- $1\leq C_i\leq 10^9$
- $1\leq U_i < V_i\leq N$
- 若 $i\neq j$，则 $(U_i, V_i)\neq (U_j, V_j)$
- 所有输入均为整数。

### 样例解释 1

人 $1$、人 $2$、人 $3$、人 $4$ 分别属于国家 $1$、国家 $1$、国家 $2$、国家 $2$，人气者为人 $2$、人 $3$ 共 $2$ 人。此时：

- 对于人 $1$，属于不同国家的人气者只有人 $3$。让人 $1$ 与人 $3$ 间接成为朋友的最小费用为 $15+30=45$（即先支付 $15$ 让人 $1$ 与人 $2$ 成为朋友，再支付 $30$ 让人 $2$ 与人 $3$ 成为朋友）。
- 对于人 $2$，属于不同国家的人气者只有人 $3$。直接支付 $30$ 让人 $2$ 与人 $3$ 成为朋友，费用最小。
- 对于人 $3$，属于不同国家的人气者只有人 $2$。直接支付 $30$ 让人 $2$ 与人 $3$ 成为朋友，费用最小。
- 对于人 $4$，属于不同国家的人气者只有人 $2$。让人 $4$ 与人 $2$ 间接成为朋友的最小费用为 $10+15=25$（即先支付 $10$ 让人 $1$ 与人 $4$ 成为朋友，再支付 $15$ 让人 $1$ 与人 $2$ 成为朋友）。

### 样例解释 2

对于人 $1$，虽然自己可以算作间接朋友，但由于没有属于不同国家的人气者，故不存在满足条件的对象。请注意“属于不同国家的人气者”的条件。

由 ChatGPT 4.1 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_abc245_g [ABC245G] Foreign Friends

- 作者：whisper_free_Evil（UID 1443420）
- 发布时间：2026-05-13 20:29
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/eyuyhc58

# [原题](https://atcoder.jp/contests/abc410/tasks/abc410_g)

## 题意

在一个无向图上，每个点都有一个颜色。图中有一些被标记为关键点的节点，我们需要对图中每一个点，求出离它最近、且颜色和它不同的关键点的距离。如果不存在这样的关键点，输出 $-1$。

## 思路

题目需要求多个起点到所有点的最短路，如果对每个关键点单独跑最短路时间爆炸，会超时。

于是我们发现一个重要性质：

所有关键点都是起点，而且我们只需要最短距离，不需要区分来自哪个关键点。

所以可以把所有关键点同时放进队列，只跑一次最短路，就是一道多源 Dijkstra 板子题。

再看题目限制：我们只需要两种不同颜色的最短路就够了。

因为只要有一个和自己颜色不同，就能直接作为答案。

所以每个点最多存两个不同颜色的最短路，多了直接丢掉优化时间空间。

## 时空复杂度

时间复杂度：$O((n + m) \times \log n)$

空间复杂度：$O(n)$

## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

const int N = 1e5 + 5;

struct Node {
  int v, w;
};

struct Edge {
  int u, col;                                       //当前点 u, 颜色 col
  ll w;                                             // 距离 w
  
  bool operator < (const Edge& i) const {
    return w > i.w;                                 // 小根堆：距离小的优先
  }
};

int n, m, k, l, a[N];        // n 点数，m 边数，k 颜色数，l 关键点数
vector<Node> g[N];           // 邻接表存图
vector<Edge> ans[N];         // 每个点保存最多 2 个不同颜色的最短路
priority_queue<Edge> q;

void Dijkstra() {
  while (!q.empty()) {
    auto [u, col, w] = q.top();
    q.pop();
    if (ans[u].size() == 2 || (ans[u].size() == 1 && col == ans[u][0].col)) continue;    // 剪枝：已经存了 2 个颜色 或 当前颜色重复，直接跳过
    ans[u].push_back({u, col, w});
    for (auto &[v, w2] : g[u]) {
      q.push({v, col, w + w2});
    }
  }
}

int main() {
  ios::sync_with_stdio(0), cin.tie(0);
  cin >> n >> m >> k >> l;
  for (int i = 1; i <= n; i++) {
    cin >> a[i];
  }
  for (int i = 1, x; i <= l; i++) {
    cin >> x;
    q.push({x, a[x], 0});
  }
  for (int i = 1, u, v, w; i <= m; i++) {
    cin >> u >> v >> w;
    g[u].push_back({v, w}), g[v].push_back({u, w});
  }
  Dijkstra();
  for (int i = 1; i <= n; i++) {
    if (ans[i].empty() || (ans[i].size() == 1 && a[i] == ans[i][0].col)) {
      cout << -1 << " ";                                  // 没有答案 或 只有同色答案输出 -1
    } else {
      cout << ans[i][a[i] == ans[i][0].col].w << " ";     // 输出异色答案
    }
  }
  return 0;
}
```

---

### 题解 2：ABC245G题解

- 作者：tanyulin（UID 370005）
- 发布时间：2022-11-20 21:39
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/hgnh1gcl

似乎是经典套路？
先不考虑颜色限制，那么就直接把 $l$ 个关键点当作起点跑多源最短路就行了。

现在考虑颜色限制，有一种暴力的想法是枚举所有颜色，只把这种颜色的点当作起点，然后跑`dijkstra`，然后更新颜色不为这个的终点。
发现这样终点就被更新了很多次，考虑优化。

考虑枚举颜色的每个二进制位，把所有特殊点这一位上颜色是 $1$ 的加入起点，跑最短路，更新所有终点中这一位上颜色是 $0$ 的终点，然后倒过来，把所有特殊点这一位上颜色是 $0$ 的加入起点，跑最短路，更新所有终点中这一位上颜色是 $1$ 的终点。

由于两个颜色不同一定至少有一个二进制位不同，因此上述算法可以保证所有终点都被颜色不同的起点更新到。
复杂度 $\mathcal{O}(m\log n\log k)$。

---

### 题解 3：被原单杀了

- 作者：DegChuZm（UID 652972）
- 发布时间：2024-06-16 21:14
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/fygh7com

### 鲜花
vp 的时候看了，觉得是神仙图论，没做。

结果订正的时候发现跟某道最近才做过的 [题](https://www.luogu.com.cn/problem/P5304) 很像，遂秒之。

四舍五入订正了道原。

滚回来写 tj 了。

### sol
先不考虑特殊点，假设所有点都是特殊点该如何去做。

有一个非常暴力的做法，直接全源最短路。

那怎么优化呢。

枚举颜色的二进制位，对于第 $i$ 位为 $1$ 的放到起点点集，建立一个超级源点 $S$，从 $S$ 向起点点集里的点都连一条长度为 $0$ 的边，然后从 $S$ 开始跑最短路，更新不在起点点集里的点的答案。

$i$ 位为 $0$ 的同理。

对于特殊点的处理也很好做，就是在起点点集里的都只能是特殊点就一定保证是合法解了。

这是 $\log^2$ 的。

PS: 请注意扫完 $i$ 位为 $1$ 时再扫一遍为 $0$ 的，笔者就这样寄了一发

### code
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,m,t,k,l,head[200001],col[200001],x,y,cnt,b[200001],vis[200001],st[200001],ed[200001],dis[2000001],ans[200001],z,S,D;
struct dcz{
	int nex,to,val;
}a[40000001];
void add(int x,int y,int z){
	a[++cnt].nex=head[x];
	a[cnt].to=y;
	a[cnt].val=z;
	head[x]=cnt;
}
struct sbdcz{
	int u,d;
	bool operator<(const sbdcz & jjrt)const{
		return jjrt.d<d;
	}
};
priority_queue<sbdcz> q;
void dij(int o){
	memset(dis,0x3f,sizeof dis);
	dis[o]=0;
	q.push({o,0});
	while(q.size()){
		sbdcz xx=q.top();
		q.pop();
		int u=xx.u;
		int d=xx.d;
		if(dis[u]!=d) continue;
		for(int i=head[u];i;i=a[i].nex){
			int v=a[i].to,w=a[i].val;
			if(dis[v]>dis[u]+w) dis[v]=dis[u]+w,q.push({v,dis[v]});
		}
	}
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n>>m>>k>>l;
	cnt=0;
	for(int i=1;i<=n;i++){
		cin>>col[i];
	}
	for(int i=1;i<=l;i++){
		cin>>x;
		vis[x]=1;
	}
	for(int i=1;i<=m;i++){
		cin>>x>>y>>z;
		add(x,y,z);
		add(y,x,z);
	}
	for(int i=1;i<=n;i++){
		ans[i]=0x3f3f3f3f3f3f3f3f;
	}
	S=n+1;
	for(int i=0;i<=20;i++){
		int tot=0,ptt=0;
		for(int j=1;j<=n;j++){
			if(vis[j]&&(col[j]>>i&1)) st[++ptt]=j;
			else if(!(col[j]>>i&1)) ed[++tot]=j;
		}
		for(int j=1;j<=ptt;j++){
			add(S,st[j],0);
		}
		dij(S);
		for(int j=1;j<=tot;j++){
			ans[ed[j]]=min(ans[ed[j]],dis[ed[j]]);
		}
		S++;
		tot=0,ptt=0;
		for(int j=1;j<=n;j++){
			if(vis[j]&&(!(col[j]>>i&1))) st[++ptt]=j;
			else if((col[j]>>i&1)) ed[++tot]=j;
		}
		for(int j=1;j<=ptt;j++){
			add(S,st[j],0);
		}
		dij(S);
		for(int j=1;j<=tot;j++){
			ans[ed[j]]=min(ans[ed[j]],dis[ed[j]]);
		}
		S++;
	}
	for(int i=1;i<=n;i++){
		if(ans[i]==0x3f3f3f3f3f3f3f3f) cout<<-1<<' ';
		else cout<<ans[i]<<' ';
	}
	return 0;
}
```

---

### 题解 4：题解：AT_abc245_g [ABC245G] Foreign Friends

- 作者：Ydch（UID 1439700）
- 发布时间：2026-06-15 15:14
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/g2jqg0en

## 题目简述

有 $n$ 个点，每个点属于 $k$ 个国家中的一个国家，还有 $l$ 个点当做起点，给出 $m$ 条边，问对于每个节点，该节点可以到达的，距离它最近的，与该点国家不同的起点的距离。

## 题目思路

多源 Dijkstra，将这 $l$ 个节点都加入处理队列，跑一次 Dijkstra，每个点维护两种颜色不同的最短路，取一种颜色与自己不同的最短路输出即可，如果颜色相同输出 $-1$。

## AC Code

```cpp line-numbers
#include <bits/stdc++.h>
#define int long long
using namespace std;

struct Node {
    int v, w;
};

struct node {
    int u, d, cnt;
    bool operator < (const node &a) const {
        return d > a.d;
    }
};

struct Ans {
    int dis = -1, cnt = -1;
};

int n, m, k, l;
vector<int> a(100005, 0);
vector<pair<Ans, Ans> > dis(100005);
vector<vector<Node> > g(100005);
priority_queue<node> q;

inline void Dijkstra() {
    while (!q.empty()) {
        auto [u, d, cnt] = q.top(); q.pop();
        if (!((dis[u].first.dis == d && dis[u].first.cnt == cnt) || (dis[u].second.dis == d && dis[u].second.cnt == cnt)))
            continue;
        for (auto [v, w] : g[u])
            if (dis[v].first.dis == -1 || dis[v].first.dis > d + w) {
                if (dis[v].first.cnt == cnt) {
                    dis[v].first.dis = d + w;
                    q.push({v, d + w, cnt});
                } else {
                    dis[v].second = dis[v].first, dis[v].first = {d + w, cnt};
                    q.push({v, d + w, cnt});
                }
            } else if (d + w >= dis[v].first.dis && (dis[v].second.dis == -1 || dis[v].second.dis > d + w) && cnt != dis[v].first.cnt) {
                dis[v].second.dis = d + w, dis[v].second.cnt = cnt;
                q.push({v, d + w, cnt});
            }
    }
}

signed main() {
    cin >> n >> m >> k >> l;
    for (int i = 1; i <= n; i++)
        cin >> a[i];
    for (int i = 1, S; i <= l; i++) {
        cin >> S;
        dis[S].first.dis = 0, dis[S].first.cnt = a[S];
        q.push({S, 0, a[S]});
    }
    for (int i = 1, u, v, w; i <= m; i++) {
        cin >> u >> v >> w;
        g[u].push_back({v, w}), g[v].push_back({u, w});
    }
    Dijkstra();
    for (int i = 1; i <= n; i++) {
        if (dis[i].first.cnt != a[i])
            cout << dis[i].first.dis << ' ';
        else if (dis[i].second.cnt != a[i])
            cout << dis[i].second.dis << ' ';
        else
            cout << -1 << ' ';
    }
    return 0;
}
```

---

### 题解 5：ABC245G题解

- 作者：cool_milo（UID 254688）
- 发布时间：2023-08-03 08:43
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/hxk1b6dw

这题被 [bot](https://www.luogu.com.cn/user/370005) 秒了 /bx 

来一发单 $\log$ 题解。

如果没有颜色限制，那么问题等价于多源最短路。

现在规定集合内的点必须由集合外的点更新而来，根据经典套路我们可以考虑记录最短路 $s1$ 和**起点与最短路的起点不在同一集合内的最短路** $s2$ 。可以发现这两者中间必然有一个是答案。  
这样跑一遍多源 dijkstra ，每次弹出一个堆顶元素。如果它是最短路，那么就记录下来，如果它和当前最短路所属集合不同，那么也记录下来。我们发现如果一条路径是 $s2$ ，那么它经过的所有点中，它要么是 $s1$ ，要么是 $s2$ ，那么正确性也没问题了。

最后注意一个细节，在更新 $s2$ 的时候，不能把 $s2_j < nowdis + w_{i,j}$ 作为入队的依据，而是只要目标点没有被标记为被到达过两次，都应该入队。而 $s2$ 应该在出队的时候再更新。这是因为你当前以为可以当做 $s2$ 的路径，会因为和 $s1$ 所属集合相同而被淘汰，可是 $s2$ 的长度已经被错误地更新了。

容易发现每个点只会更新周围的点两次，复杂度 $\Theta((n + m) \log m)$

代码改来改去了很多次，有点混乱，这里就不放了。

---

### 题解 6：ABC245G Sol

- 作者：CarroT1212（UID 319803）
- 发布时间：2023-12-17 18:47
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/s5go2c21

+ 关键词：最短路，二进制

如果之前没见过这个套路的话应该挺难想的。

直接枚举从哪个颜色的点开始然后全部扔进队里跑多源最短路是会死的。那怎么保证颜色不重呢？

发现你只需要让起终点的颜色不一样就够了，不需要知道它们到底怎么不一样。

所以考虑用最少的次数把所有不同颜色的情况覆盖掉。这肯定至少有个 $\log$，那就枚举二进制位跑。令起终点的颜色的二进制位表示下枚举的这一位不同，那么分两层再跑最短路即可，两层分别表示从一个颜色编号在枚举的二进制位上是 $0/1$ 的起始位置出发的最短路。

这是显然可以覆盖所有不同的情况的。$O(m\log n\log k)$。

```cpp
ll n,m,k,l,a[N],b[N],dis[N][2],vis[N][2],ans[N];
vector<pll > e[N];
int main() {
	memset(ans,20,sizeof(ans));
	scanf("%lld%lld%lld%lld",&n,&m,&k,&l);
	for (ll i=1;i<=n;i++) scanf("%lld",&a[i]);
	for (ll i=1;i<=l;i++) scanf("%lld",&b[i]);
	for (ll i=1,x,y,z;i<=m;i++) scanf("%lld%lld%lld",&x,&y,&z),e[x].pb({y,z}),e[y].pb({x,z});
	for (ll i=0;i<31;i++) {
		memset(dis,20,sizeof(dis)),memset(vis,0,sizeof(vis));
		priority_queue<pair<ll,pll > > q;
		for (ll j=1;j<=l;j++) q.push({dis[b[j]][a[b[j]]>>i&1]=0,{b[j],a[b[j]]>>i&1}});
		while (!q.empty()) {
			ll p=q.top().second.first,pp=q.top().second.second;
			q.pop();
			if (vis[p][pp]) continue;
			vis[p][pp]=1;
			if (pp!=(a[p]>>i&1)) ans[p]=min(ans[p],dis[p][pp]);
			for (pll j:e[p]) if (dis[j.first][pp]>dis[p][pp]+j.second)
				q.push({-(dis[j.first][pp]=dis[p][pp]+j.second),{j.first,pp}});
		}
	}
	for (ll i=1;i<=n;i++) cout<<(ans[i]>J?-1:ans[i])<<" ";
	return 0;
}
```

---

### 题解 7：题解：AT_abc245_g [ABC245G] Foreign Friends

- 作者：wangziming1202（UID 1701545）
- 发布时间：2026-08-07 23:56
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/9qxmf6tb

## [题目详情](https://www.luogu.com.cn/problem/AT_abc245_g)
### 题目大意
给一张 $n$ 个点、$m$ 条边的无向带权图。
- 每个点 $i$ 有一个颜色/国家 $a_i$。
- 有 $𝑙$ 个特殊点。
- 对于每个点 $i$，要求它到最近的、颜色和 $a_i$ 不同的特殊点的最短距离。
- 如果不存在这样的特殊点，输出 -1。
也就是说
$$
  ans_i = \min_{b是特殊点且a_i\ne b_i} dis(i,b)
### 题目思路
这题可以看成一个**多源最短路问题**。

本题的次短路为来源颜色不同的第二短状态。

关于“次短路”更新：
1. 可以更新第一短
2. 可以更新第二短
::::info[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N = 1e5+10, M = 2e5+10, INF = 0x3f3f3f3f3f3f3f3f;
int n,m,k,l,cnt,pre[N],dis1[N],dis2[N],c1[N],c2[N],a[N],b[N];
struct Edge{
    int from,to,next,val;
}edge[M];
void addEdge(int u, int v, int val){
    cnt++;
    edge[cnt].from = u;
    edge[cnt].to = v;
    edge[cnt].val = val;
    edge[cnt].next = pre[u];
    pre[u] = cnt;
}
struct Node{
    int x,d,col;
    friend bool operator < (Node A, Node B){
        return A.d > B.d;
    }
};
priority_queue<Node> pq;
void Insert(int x, int d, int color){
    if(d < dis1[x]){
        if(color==c1[x]){
            dis1[x] = d, c1[x] = color;
        }
		else{
            dis2[x] = dis1[x], c2[x] = c1[x];
            dis1[x] = d, c1[x] = color;
        }
        pq.push({x,d,color});
    }
	else if(d<dis2[x]){
        if(color==c1[x]) return;
        else{
            dis2[x]=d, c2[x] = color;
            pq.push({x,d,color});
        }
    }
}
void Dijkstra(){
    memset(dis1,0x3f,sizeof(dis1));
    memset(dis2,0x3f,sizeof(dis2));
    for(int i=1;i<=l;i++) Insert(b[i], 0, a[b[i]]);
    while(!pq.empty()){
        Node nowP = pq.top(); pq.pop();
        int d = nowP.d, cur = nowP.x, col = nowP.col;
        bool valid = false;
        if(c1[cur]==col && dis1[cur]==d) valid = true;
        if(c2[cur]==col && dis2[cur]==d) valid = true;
        if(!valid) continue;
        for(int j = pre[cur];j;j=edge[j].next){
            int to = edge[j].to;
            Insert(to,d+edge[j].val, col);
        }
    }
}
signed main(){
    cin>>n>>m>>k>>l;
    for(int i=1;i<=n;i++) 
		cin>>a[i];
    for(int i=1;i<=l;i++) 
		cin>>b[i];
    for(int i=1,x,y,z;i<=m;i++){
        cin>>x>>y>>z;
        addEdge(x,y,z);
        addEdge(y,x,z);
    }
    Dijkstra();
    for(int i=1;i<=n;i++){
        int ans = INF;
        if(c1[i]!=0 && c1[i]!=a[i]) ans = dis1[i];
        else if(c2[i]!=0 && c2[i]!=a[i]) ans = dis2[i];
        if(ans == INF) cout<<-1<<' ';
        else cout<<ans<<' ';
    }
    return 0;
}
```

::::

---

### 题解 8：题解：AT_abc245_g [ABC245G] Foreign Friends

- 作者：Eddie08012026（UID 958228）
- 发布时间：2025-12-24 11:35
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ggduzzmp

### 简要题面：

给你一张带权无向图，每个点有颜色，有 $L$ 个重点，问你每个点到与自己颜色不同的重点的最短距离。

## 分析

先考虑如果可以走到自己颜色的重点怎么做，直接连一个 $0$ 虚点连向所有重点一条 $0$ 边，再对 $0$ 跑 dij 即可。

如果有颜色条件，这是一个经典 trick，考虑二进制拆位，对于两种不同颜色必定有一位二进制位不同。拆位后，枚举位数 $i$，将所有**点**按颜色的第 $i$ 为是否为 $0$ 分成两组重点 $A,B$。

将 $0$ 连向 $A$ 中所有**重点**跑 dij，并将结果贡献给所有 $B$ 中所有点；同样的，重新将 $0$ 连向 $B$ 中所有**重点**跑 dij，并将结果贡献给所有 $A$ 中所有点。

这样，重点一定会贡献给不是自己颜色的点，而绝不会贡献给是自己颜色的点，这样复杂度 $O(n\log n\log C)$，可以通过。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long 
int n,m,k,l,a[100005],b[100005],vis[100005];
long long d[100005],ans[100005];
vector<pair<int,int>>z[100005]; 
void dij(int x,int y){
//	cout<<x<<" "<<y<<" "; 
	priority_queue<pair<long long,int>,vector<pair<long long,int>>,greater<pair<long long,int>>>q;
	for(int i=0;i<=n;i++)d[i]=1e18,vis[i]=0;
	d[0]=0;
	q.push({0,0});
	while(!q.empty()){
		int b=q.top().second;
		q.pop();
		if(vis[b])continue;
//		cout<<b<<endl;
		vis[b]=1;
		for(auto i:z[b]){
			int v=i.first,w=i.second;
			if(d[b]+w<d[v]){
				d[v]=d[b]+w;
				q.push({d[v],v});
			}
		}
	}
	for(int i=1;i<=n;i++)if((a[i]&x)==y)ans[i]=min(ans[i],d[i]);
//	cout<<"\n"; 
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>m>>k>>l;
	for(int i=1;i<=n;i++)cin>>a[i],ans[i]=1e18; 
	for(int i=1;i<=l;i++)cin>>b[i];
	for(int i=1;i<=m;i++){
		int u,v,w;
		cin>>u>>v>>w;
		z[u].push_back({v,w});
		z[v].push_back({u,w});
	}
	for(int i=0;i<=__lg(k);i++){
		z[0].clear();
		for(int j=1;j<=l;j++){
			if(a[b[j]]&(1<<i)){
				z[0].push_back({b[j],0}); 
			}
		}
		dij((1<<i),0);
		z[0].clear();
		for(int j=1;j<=l;j++){
			if(!(a[b[j]]&(1<<i))){
				z[0].push_back({b[j],0});
			}
		}
		dij((1<<i),(1<<i));
	}
	for(int i=1;i<=n;i++)cout<<(ans[i]==1e18?-1:ans[i])<<" "; 
	return 0;
}
```

---

### 题解 9：[ABC245G] Foreign Friends 题解

- 作者：Moyou（UID 597798）
- 发布时间：2023-10-11 23:13
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/zdauqozg

# [ABC245G] Foreign Friends 题解

## 想法

考虑所有颜色相同的弱化版。

这种情况下，只需要把所有特殊点都推入队列之后跑多源 Dijkstra 即可。

## 思路

正解与上述做法大致相同。

如果有颜色限制，那么可以考虑这个神仙思路：

把所有特殊点的颜色用二进制表示，对于每一位，这一位是 $0$ 的特殊点作为源点跑 Dijkstra，只更新这一位是 $1$ 的点，对于这一位是 $1$ 的特殊点同理，这样就对每一个特殊点统计了它与这一位颜色不同的点的距离。

这样一定可以迭代找到最短的距离，因为如果存在一个这样的路径，那么当前点和路径端点的颜色的二进制表示一定有一位不相同，因此它们的距离已经被统计过了，所以上述算法一定能够找到最优解。

时间复杂度：$O(m\log m\log k)$。

```cpp
#include <iostream>
#include <cstring>
#include <algorithm>
#include <queue>
#define int long long
#define x first
#define y second
using namespace std;
using PII = pair<int, int>;
const int N = 2e5 + 10;

int n, m, k, l, c[N], dist[N], f[N];
vector<PII> g[N];
vector<int> sp;
bool st[N];

priority_queue<PII, vector<PII>, greater<PII> > heap;
void dijkstra(int x, int o) {
	memset(st, 0, sizeof st);
	while(heap.size()) {
		int t = heap.top().y; heap.pop();
		if(st[t]) continue;
		st[t] = 1;
		for(auto v : g[t]) {
			if(dist[v.x] > dist[t] + v.y) {
				dist[v.x] = dist[t] + v.y;
				if((c[v.x] >> x & 1) == o) f[v.x] = min(f[v.x], dist[v.x]);
				heap.push({dist[v.x], v.x});
			}
		}
	}
}

signed main() {
	ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
	cin >> n >> m >> k >> l;
	for(int i = 1; i <= n; i ++) cin >> c[i];
	for(int i = 1, x; i <= l; i ++) cin >> x, sp.push_back(x);
	for(int i = 1, a, b, c; i <= m; i ++) {
		cin >> a >> b >> c;
		g[a].push_back({b, c}), g[b].push_back({a, c});
	}
	memset(f, 0x3f, sizeof f);
	for(int i = 0; i <= 17; i ++) {
		while(heap.size()) heap.pop();
		memset(dist, 0x3f, sizeof dist);
		for(int u : sp) if(c[u] >> i & 1) heap.push({0, u}), dist[u] = 0;
		dijkstra(i, 0);
		while(heap.size()) heap.pop();
		memset(dist, 0x3f, sizeof dist);
		for(int u : sp) if((c[u] >> i & 1) == 0) heap.push({0, u}), dist[u] = 0;
		dijkstra(i, 1);
	}
	for(int i = 1; i <= n; i ++) {
		if(f[i] <= 4e18) cout << f[i] << ' ';
		else cout << -1 << ' ';
	}
	
	return 0;
}
```

---

### 题解 10：「ABC245G」 Foreign Friends

- 作者：run_away（UID 964089）
- 发布时间：2024-06-18 16:55
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/uflaixtl

## 题意

一张 $n$ 个点，$m$ 条边的图，每个点都有给定的颜色 $col_i$。给定 $l$ 个点作为“特殊点” ，求出每个点到最近的颜色不同“特殊点” 的距离。

## 分析

学校里定时训练的 abc 套题，赛时直接跳了。

赛后看，结果是一个套路题。

枚举的二进制位，类似 [旅行者](https://www.luogu.com.cn/problem/P5304)，然后比对 $col_i$ 二进制当前位的数字，在跑最短路时更新答案。

注意每一位都要跑两次最短路，一次以所有当前位为 $0$ 的做起点；一次以当前位为 $1$ 的做起点。

具体实现可以看代码（做这个题的人应该看得懂吧）。

因为枚举二进制，所以用 dijkstra 跑最短路时间复杂度有两个 $\log$，是 $O(m\log n\log k)$。

## Code

```cpp
#include<bits/stdc++.h>
typedef long long ll;
using namespace std;
#define dbg(x) cout<<#x<<": "<<x<<"\n"
inline ll read(){ll x=0,f=1;char c=getchar();while(c<48||c>57){if(c==45)f=0;c=getchar();}while(c>47&&c<58)x=(x<<3)+(x<<1)+(c^48),c=getchar();return f?x:-x;}
const ll mod=1e9+7,maxn=2e5+5,maxt=505;
ll n,m,k,l,col[maxn],ans[maxn],dis[maxn],vis[maxn];
vector<ll>ts;
vector<pair<ll,ll> >son[maxn];
priority_queue<pair<ll,ll>,vector<pair<ll,ll> >,greater<pair<ll,ll> > >q;
inline void dijkstra(ll s,ll val){
    memset(vis,0,sizeof(vis));
    while(!q.empty()){
        ll u=q.top().second;q.pop();
        if(vis[u])continue;
        vis[u]=1;
        for(auto to:son[u]){
            ll v=to.first,d=to.second;
            if(dis[u]+d<dis[v]){
                dis[v]=dis[u]+d;
                if((col[v]>>s&1)==val)ans[v]=min(ans[v],dis[v]);
                q.push({dis[v],v});
            }
        }
    }
}
inline void solve(){
    n=read(),m=read(),k=read(),l=read();
    for(ll i=1;i<=n;++i)col[i]=read();
    for(ll i=1;i<=l;++i){
        ts.push_back(read());
    }
    for(ll i=1;i<=m;++i){
        ll u=read(),v=read(),w=read();
        son[u].push_back({v,w});
        son[v].push_back({u,w});
    }
    memset(ans,0x3f,sizeof(ans));
    for(ll i=0;i<=17;++i){
        while(!q.empty())q.pop();
        memset(dis,0x3f,sizeof(dis));
        for(auto u:ts){
            if(col[u]>>i&1)q.push({0,u}),dis[u]=0;
        }
        dijkstra(i,0);
        while(!q.empty())q.pop();
        memset(dis,0x3f,sizeof(dis));
        for(auto u:ts){
            if((col[u]>>i&1)==0)q.push({0,u}),dis[u]=0;
        }
        dijkstra(i,1);
    }
    for(ll i=1;i<=n;++i){
        if(ans[i]>=1e14)printf("-1 ");
        else printf("%lld ",ans[i]);
    }
}
signed main(){
    ll t=1;
    while(t--){
        solve();
    }
    return 0;
}
```

---

### 题解 11：ABC245G Foreign Friends 题解

- 作者：Sorato_（UID 752619）
- 发布时间：2024-09-24 16:21
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xcrf3yyu

# ABC245G Foreign Friends 题解

回顾一下二进制分组。

## 题目大意

给定一张 $N$ 个点 $M$ 条边的无向图，及 $L$ 个特殊点。每个点有颜色 $C_i$。求每个点到离他最近的与他颜色不同特殊点的距离。

## Solve

两个点颜色不同，等价于他们的颜色在二进制下至少有一位不同。

所以我们考虑把所有点按颜色二进制分组。枚举位数 $x$，把颜色第 $x$ 位上是 $1$ 的和是 $0$ 的点分为两组。

跑两次多源最短路，第一次把第 $x$ 位上是 $1$ 的那一组里的特殊点作为源点去跑，然后用求得的最短路去更新第 $x$ 位上是 $0$ 的那一组里的点的答案。

第二次反过来，把第 $x$ 位上是 $0$ 的特殊点作为源点，更新 $1$ 组的答案。

多源最短路也可以用超级源点代替。

## Code

```c++
#include<bits/stdc++.h>
using namespace std;
#define int long long
inline int read()
{
	short f=1;
	int x=0;
	char c=getchar();
	while(c<'0'||c>'9')	{if(c=='-')	f=-1;c=getchar();}
	while(c>='0'&&c<='9')	x=(x<<1)+(x<<3)+(c^48),c=getchar();
	return x*f;
}
const int N=1e5+10,inf=1e18;
int n,m,dis[N],k,l,a[N],ans[N];
typedef pair<int,int> PII;
vector<PII>e[N];
priority_queue<PII,vector<PII>,greater<PII>>q;
inline void dij(int s)
{
	for(int i=1;i<=n;i=-~i)	dis[i]=inf;
	q.push({dis[s]=0,s});
	while(!q.empty())
	{
		int u=q.top().second,d=q.top().first;q.pop();
		if(d>dis[u])	continue;
		for(PII i:e[u])
			if(dis[i.first]>d+i.second)
				q.push({dis[i.first]=d+i.second,i.first});
	}
}
bool tag[N];
inline void solve(int x,bool op)
{
	e[0].clear();
	for(int i=1;i<=n;i=-~i)
		if((a[i]>>x&1)==op&&tag[i])	e[0].push_back({i,0});
	dij(0);
	for(int i=1;i<=n;i=-~i)
		if((a[i]>>x&1)^op)	ans[i]=min(ans[i],dis[i]);
}
signed main()
{
	n=read();m=read();k=read();l=read();
	for(int i=1;i<=n;i=-~i)	a[i]=read(),ans[i]=inf;
	for(int i=1;i<=l;i=-~i)	tag[read()]=1;
	for(int i=1,u,v,w;i<=m;i=-~i)
		u=read(),v=read(),w=read(),
		e[u].push_back({v,w}),e[v].push_back({u,w});
	for(int i=0;i<20;i=-~i)	solve(i,0),solve(i,1);
	for(int i=1;i<=n;i=-~i)
		printf("%lld ",ans[i]<inf?ans[i]:-1);
	return 0;
}
```

---

### 题解 12：题解：AT_abc245_g [ABC245G] Foreign Friends

- 作者：Take_A_Single_6（UID 305895）
- 发布时间：2024-09-23 19:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/iotjvkrw

很典的拆位，但是很神奇的运用。  
先不考虑颜色限制，是一个关键点最短路，考虑堆优化的意义，直接把关键点全部塞进优先队列就可以求得一个点到最近的关键点的最短距离。  
对于颜色限制，发现 $1\le k \le 10^5$，显然每种颜色跑一遍最短路会超时。这种方法在维护不同的颜色时所使用的信息太多了，复杂度为 $O(km\log n)$。  
显然，只要一个二进制位不同，两个数就不相同。那么我们直接对颜色拆位，关键点颜色此位为 $1$ 的入队，更新此位为 $0$ 的点。**注意，还需要反过来跑一遍，否则会漏掉情况。** 复杂度$O(m\log n\log k)$，可以通过本题。  
```cpp
#include<bits/stdc++.h>
#define int long long
#define db double
#define maxn 1000005
#define mod 1000000007
#define fir first
#define sec second
#define pr pair<int,int>
#define mk make_pair
#define inf 10000000000000000
using namespace std;
inline int read()
{
    int SS=0,WW=1;
    char ch=getchar();
    while(ch<'0'||ch>'9')
	{
        if(ch=='-')WW=-1;
        ch = getchar();
    }
    while(ch>='0'&&ch<='9')
	{
        SS=(SS<<1)+(SS<<3)+(ch^48);
        ch=getchar();
    }
    return SS*WW;
}
inline void write(int XX)
{
    if(XX<0)putchar('-'),XX=-XX;
    if(XX>9)write(XX/10);
    putchar(XX% 10 + '0');
}
struct edge
{
	int to,val,nxt;
}e[maxn];
int n,m,k,l,a[maxn],c[maxn],cnt,head[maxn],dis[maxn],ans[maxn];
bool vis[maxn];
void add(int x,int y,int z)
{
	e[++cnt].to=y;
	e[cnt].val=z;
	e[cnt].nxt=head[x];
	head[x]=cnt;
}
priority_queue<pr,vector<pr >,greater<pr > >q;
void dij()
{
	int u,w;
	while(q.size())
	{
		u=q.top().sec,q.pop();
		if(vis[u])continue;
		vis[u]=1;
		for(int i=head[u];i;i=e[i].nxt)
		{
			int v=e[i].to;
			if(dis[v]>dis[u]+e[i].val)dis[v]=dis[u]+e[i].val,q.push(mk(dis[u]+e[i].val,v));
		}
	}
}//最短路板子
signed main()
{
	int x,y,z;
	n=read(),m=read(),k=read(),l=read();
	for(int i=1;i<=n;i++)c[i]=read(),ans[i]=inf;
	for(int i=1;i<=l;i++)a[i]=read();
	for(int i=1;i<=m;i++)x=read(),y=read(),z=read(),add(x,y,z),add(y,x,z);
	for(int i=0;i<=20;i++)
	{
		for(int j=1;j<=n;j++)dis[j]=inf,vis[j]=0;//初始化
		for(int j=1;j<=l;j++)if((c[a[j]]>>i)&1)q.push(mk(0,a[j])),dis[a[j]]=0;//入该位为1的
		dij();
		for(int j=1;j<=n;j++)if(((c[j]>>i)&1)==0)ans[j]=min(ans[j],dis[j]);//更新该位为0的
	}
	for(int i=0;i<=20;i++)//反过来跑一遍
	{
		for(int j=1;j<=n;j++)dis[j]=inf,vis[j]=0;
		for(int j=1;j<=l;j++)if(((c[a[j]]>>i)&1)==0)q.push(mk(0,a[j])),dis[a[j]]=0;
		dij();
		for(int j=1;j<=n;j++)if((c[j]>>i)&1)ans[j]=min(ans[j],dis[j]);
	}
	for(int i=1;i<=n;i++)write(ans[i]==inf?-1:ans[i]),putchar(' ');//是否能被关键点更新到
	return 0;
}
```

---

