# AT_abc422_f [ABC422F] Eat and Ride

- 难度：提高+/省选−（difficulty=4）
- 标签：动态规划 DP, 最短路
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc422_f

## 题目描述

有一个包含 $N$ 个顶点和 $M$ 条边的无向连通图，顶点编号为 $1,2,\ldots,N$，第 $i$ 条边（$1\le i\le M$）连接顶点 $u_i$ 和 $v_i$。

对于 $i=1,2,\ldots,N$，请解决以下问题：

初始时，高桥的体重为 $0$。

他乘车前往访问顶点 $1$，并向着顶点 $i$ 前进。当他访问顶点 $v$（$1\le v\le N$）时，他的体重会增加 $W_v$。

他所乘坐的汽车可以沿着边行驶。当他通过一条边时，假设此时体重为 $X$，则会消耗 $X$ 的燃料。

求他到达顶点 $i$ 时所需消耗的燃料的最小值。

## 输入格式

输入通过标准输入给出，格式如下：

>$N$ $M$
>
>$W_1$ $W_2$ $\ldots$ $W_N$
>
>$u_1$ $v_1$
>
>$u_2$ $v_2$
>
>$\vdots$
>
>$u_M$ $v_M$

## 输出格式

输出共 $N$ 行。第 $i$ 行（$1\le i\le N$）输出高桥到达顶点 $i$ 所需消耗的燃料值。

## 样例

### 样例输入 #1

```text
5 6
3 1 4 1 5
1 2
1 3
2 3
2 4
3 5
4 5
```

### 样例输出 #1

```text
0
3
3
7
10
```

### 样例输入 #2

```text
5 4
1000000000 1000000000 1000000000 1000000000 1000000000
1 2
2 3
3 4
4 5
```

### 样例输出 #2

```text
0
1000000000
3000000000
6000000000
10000000000
```

### 样例输入 #3

```text
10 20
74931 58277 33783 91022 53003 11085 65924 63548 78622 77307
1 8
3 6
5 10
4 6
1 3
1 7
2 6
7 10
8 9
3 4
4 4
4 6
6 6
5 10
1 7
4 5
1 2
3 7
2 3
5 8
```

### 样例输出 #3

```text
0
74931
74931
183645
213410
183645
74931
74931
213410
215786
```

## 提示

### 样例解释 1

给定的图如下所示：

![](https://img.atcoder.jp/abc422/070ca7759e00a4745da87b3331be5c16.png)

例如，高桥可以按以下方式访问顶点 $5$：

-   访问顶点 $1$，体重增加 $3$，变为 $3$。
-   消耗 $3$ 单位燃料移动到顶点 $3$，体重增加 $4$，变为 $7$。
-   消耗 $7$ 单位燃料移动到顶点 $5$，体重增加 $5$，变为 $12$。

![](https://img.atcoder.jp/abc422/9aab83c1ebccad7294d7976f0ea277aa.png)

这样他可以消耗 $10$ 单位燃料到达顶点 $5$。不可能将燃料消耗降到 $9$ 或更少，所以请在第 $5$ 行输出 $10$。

### 样例解释 2

注意答案可能会超过 $2^{32}$。

### 数据范围

-   $1\le N\le5000$
-   $1\le M\le5000$
-   $1\le W_i\le10^9\ (1\le i\le N)$
-   $1\le u_i\le v_i\le N\ (1\le i\le M)$
-   给定的图是连通的。
-   所有输入数据均为整数。

由 ChatGPT 5 翻译

## 题解（共 14 篇，已抓取 14 篇）

### 题解 1：题解：AT_abc422_f Eat and Ride

- 作者：jianghz（UID 928326）
- 发布时间：2025-09-15 20:30
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/imyq3bwx

动态规划。

1. 发现性质：显然如果经过某一个点 $u$，去往另一个点 $v$，设两点间的距离为 $i$，则答案需要统计 $i$ 次的 $w_u$。
2. 状态定义：设 $dp_{x,i}$ 表示 $x$ 到终点还需要走 $i$ 步的最小花费。
3. Base Case：由于我们从一号结点开始走，所以 $\forall i,dp_{1,i}=w_1\times i$。
4. 状态转移：考虑倒着枚举每一个 $i$，对于每一个结点 $u$，他到达终点的距离是 $i$，下一个点 $v$ 到达终点的距离是 $i-1$。所以很容易得到：
   $$
   dp_{v,i-1}=\min\{dp_{u,i}+w_v\cdot(i-1)\}
   $$

代码
```cpp
#include <bits/stdc++.h>
using ll = long long;
constexpr int N = 5005;
std::vector < int > adj[N];
ll w[N], dp[N][N];

int main()
{
    int n, m; std::cin >> n >> m;
    for (int i = 1; i <= n; i++)
        std::cin >> w[i];
    for (int i = 1; i <= m; i++){
        int u, v; std::cin >> u >> v;
        adj[u].push_back(v); adj[v].push_back(u);
    }
    memset(dp, 0x3f, sizeof dp);
    for (int i = 0; i <= n; i++) dp[1][i] = i * 1ll * w[1];
    for (int i = n; i; i--) for (int u = 1; u <= n; u++)
        for (int v : adj[u])
            dp[v][i - 1] = std::min(dp[v][i - 1], dp[u][i] + w[v] * (i - 1));
    for (int i = 1; i <= n; i++) std::cout << dp[i][0] << std::endl;
}
```

---

### 题解 2：题解：AT_abc422_f Eat and Ride

- 作者：dongzirui0817（UID 905593）
- 发布时间：2025-09-14 14:58
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/4wmr1yul

显然是个 dp。注意到高桥按照一个路线在 $i$ 号点，距离终点只差 $j$ 步时，对油费的贡献是 $w_i \cdot (j-1)$。

于是考虑这么设状态。

- - -

**状态**：设 $dp_{i,j}$ 表示现在在 $i$ 号点，还要走 $j$ 步时的最小油费。

**初始化**：$dp_{1,j}=w_1 \cdot j$。

**转移**：$dp_{v,j} \gets \min_{u\in S_v} dp_{u,j+1}+w_v \cdot j$，其中 $S_v$ 表示从 $v$ 号点能去的点。

**答案**：到 $i$ 号点的最优油费为 $dp_{i,0}$。

- - -

然后就做完了，时间复杂度 $O(n(n+m))$。

[Submission](https://atcoder.jp/contests/abc422/submissions/69293666)

---

### 题解 3：题解：AT_abc422_f [ABC422F] Eat and Ride

- 作者：Hamburger999（UID 1045301）
- 发布时间：2026-06-29 00:01
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/7eogo4o4

:::info[无关内容]
竟然是 ABCF。

![](https://cdn.luogu.com.cn/upload/image_hosting/ry8ifqo5.png)
:::

感觉是一个类似于[这个题](https://www.luogu.com.cn/problem/P2365)的费用提前计算思想。

如果一个结点 $u$ 离终点还有 $k$ 条边，则结点 $u$ 增加的重量 $W_u$ 会对答案产生 $W_u \cdot k$ 的贡献。

直接设 $f_{u,j}$ 为当前到了结点 $u$，距离终点还要走 $j$ 条边时的最小代价。初始时 $f_{1,i}=0$。

转移：倒序枚举 $i=n,n-1,\cdots,1$，对于每条边 $(u,v)$，$f_{u,i-1} \gets \min(f_{u,i-1},f_{v,i}+W_v \cdot i),f_{v,i-1} \gets \min(f_{v,i-1},f_{u,i}+W_u \cdot i)$。

答案即为 $f_{1,0},f_{2,0},\cdots,f_{n,0}$。

时间复杂度为 $O(n \cdot (n+m))$。

[代码就在这里看吧。](https://atcoder.jp/contests/abc422/submissions/69132710)

---

### 题解 4：题解：AT_abc422_f Eat and Ride

- 作者：Rikka_Master（UID 1208619）
- 发布时间：2025-09-08 22:27
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/1hw73cuv

## 题意
有 $n$ 个点，$m$ 条边的无向联通图，初始体重为 $0$，从 $1$ 出发，每经过一个点（包括 $1$），体重加上该点点权 $w_i$，从 $i$ 到 $j$ 的代价为在 $i$ 点时的体重。求从 $1$ 到任意点的最小代价。
## 做法
考虑 dp。

本题的最大难点在于如何处理每一个点的体重 $w_i$ 在之后的行走中所贡献的代价。

于是想到，可以在状态中加入，该点在之后还需走的步数，这样就可以把每个点贡献的代价加入转移方程。

设 $f_{i,k}$ 表示当前在 $i$ 点，接下来还要走 $k$ 步所需要的代价。

容易得到以下转移方程：

$$f_{i,k}=\min(f_{i,k},f_{j,k+1}+k\cdot w_i)$$

其中 $j$ 为 $i$ 所有可以到达的点。

点 $i$ 答案即为 $f_{i,0}$，顺序输出即可。

边界：$f_{i,k}=+\infty$，$f_{1,k}=k\cdot w_1$。

由于只有两维，第二维对于 $j>n$ 之后一定不会是最优，不用考虑，所以时间复杂度为 $O(n^2)$，而 $n\le 5000$ 可过。

注意：边界初值需将 $f_{i,n+1}$ 赋值为 $+\infty$。

**特别注意**：需要开 long long！！！！！
## 附AC代码
```cpp
#include<bits/stdc++.h>
using namespace std;
long long n,m,w[5005];
long long dp[5005][5005];
vector<long long> g[5005];
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>m;
	for(long long i=1;i<=n;i++){
		cin>>w[i];
	}
	for(long long u,v,i=1;i<=m;i++){
		cin>>u>>v;
		g[u].push_back(v);
		g[v].push_back(u);
	}
	for(long long i=0;i<=n+1;i++){
		for(long long j=0;j<=n+1;j++){//注意第0行也要赋值
			dp[i][j]=92502500000000000;//初值
		}
	}
	for(long long j=n;j>=0;j--){
		dp[1][j]=w[1]*j;
		for(long long i=2;i<=n;i++){
			for(long long k=0;k<g[i].size();k++){
				long long jj=g[i][k];
				dp[i][j]=min(dp[i][j],dp[jj][j+1]+w[i]*j);
			}
		}
	}
	for(long long i=1;i<=n;i++){
		cout<<dp[i][0]<<'\n';
	}
	return 0;
}
```

---

### 题解 5：[ABC422F] Eat and Ride

- 作者：Alex_Wei（UID 123294）
- 发布时间：2025-09-13 18:51
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/s0wp77hu

### [ABC422F](https://atcoder.jp/contests/abc422/tasks/abc422_f)

首先考虑如何计算一条路径消耗的燃料。设路径经过的每个点的权值为 $w_1, \cdots, w_c$，前缀和为 $s_1, \cdots, s_c$，则消耗燃料 $\sum_{i = 1} ^ {c - 1} s_i$。

尝试让答案的计算和具体路径的形态无关。如果忽略掉路径具体经过了哪些边，那么为了有足够的信息往下扩展，需要记录：

- 当前所在的结点 $x$。
- 当前的权值总和 $s$。
- 当前消耗的燃料 $f$。

这样，考虑 $x$ 的所有出边 $y$，那么 $x\to y$，$f\to f + s$，$s\to s + W_y$。

题目要求最小化消耗的燃料数量。考虑动态规划，设 $f_{x, s}$ 表示对应答案，则 $s$ 范围太大，无法接受。

另一个维度的大小至多 $\mathcal{O}(n)$，这启发我们换一种 $f$ 的计算方式。如果我们不能直接记录前缀和数组，就必须在遍历每个点的时候直接统计它在未来产生的贡献。

一个点的总贡献为 $W_x$ 乘以剩余路径长度 $l$，而显然不会重复经过同一个点。于是解法很明显了：设 $f_{x, l}$ 表示当前在点 $x$，剩余路径长度为 $l$，此时已经经过的所有点（不含 $x$）的总贡献的最小值。转移即枚举邻边 $(x, y)$，$f_{x, l} + W_x \cdot l\to f_{y, l - 1}$。

答案即 $f_{i, 0}$。

时间 $\mathcal{O}(NM)$。

```cpp
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
constexpr int N = 5e3 + 5;
ll n, m, w[N], f[N][N];
vector<int> e[N];
int main() {
  cin >> n >> m;
  for(int i = 1; i <= n; i++) cin >> w[i];
  for(int i = 1; i <= m; i++) {
    int u, v;
    cin >> u >> v;
    e[u].push_back(v);
    e[v].push_back(u);
  }
  memset(f, 0x3f, sizeof(f));
  for(int j = 0; j <= n; j++) f[1][j] = 0;
  for(int j = n; j; j--) {
    for(int i = 1; i <= n; i++) {
      for(int it : e[i]) {
        f[it][j - 1] = min(f[it][j - 1], f[i][j] + w[i] * j);
      }
    }
  }
  for(int i = 1; i <= n; i++) cout << f[i][0] << "\n";
  return 0;
}
```

---

### 题解 6：AT_abc422_f [ABC422F] Eat and Ride 题解

- 作者：BennyT（UID 962598）
- 发布时间：2025-09-08 15:52
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/kqd0ywrf

# AT_abc422_f [ABC422F] Eat and Ride 题解
## 前言
好消息：场切了。

坏消息：没开 rated。
## 思路
注意到数据范围非常小，考虑暴力bfs。

设 $dis_i$ 为到达第 $i$ 个点的最小燃料，$w_i$ 为到达第 $i$ 个点时耗燃料最少时的体重。

如果有一条路径到达第 $i$ 个点时已经用了 $d$ 燃料，当前体重为 $w$，如果~有个人比你年轻还比你强~ $d > dis_i$ 且 $w>w_i$，即为用的燃料不是最少的，体重还超标，那么这条路径显然不如到达这个点的最短路，所以直接丢掉，否则需要保留。

同理可得，设 $w2_i$ 为到达当前点最小的体重，$dis2_i$ 为到达当前点体重最小时用的燃料，接下来就和上文一样，如果~有个人比你年轻还比你强~ $d > dis2_i$ 且 $w>w2_i$，即为体重不是最小的，用的燃料还超标，那么这条路径显然不如到达当前点最小的体重的路径，所以直接丢掉。

做完这两个优化后就可以轻松通过本题了，仅仅 [29ms](https://atcoder.jp/contests/abc422/submissions/69162452)。

## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
int n,m,c[5010];
struct N{
	ll y,v,w;
};
vector<int> e[5010];
ll dis[5010],w[5010],dis2[5010],w2[5010];
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cin>>n>>m;
	for(int i=1;i<=n;i++)cin>>c[i];
	for(int i=1,x,y;i<=m;i++){
		cin>>x>>y;
		e[x].push_back(y);//建图 
		e[y].push_back(x);
	}
	queue<N> q;
	memset(dis,0x3f,sizeof(dis));//初始化 
	memset(w2,0x3f,sizeof(w2));
	q.push({1,0,c[1]});
	while(!q.empty()){//bfs
		N t=q.front();
		q.pop();
		if(dis[t.y]>t.v){//如果这条路径更短 
			dis[t.y]=t.v;
			w[t.y]=t.w;
		}
		if(w2[t.y]>t.w){//如果当前体重更小 
			w2[t.y]=t.w;
			dis2[t.y]=t.v;
		}
		else if((dis[t.y]<t.v&&w[t.y]<t.w)||(dis2[t.y]<t.v&&w2[t.y]<t.w))continue;//舍去无用路径 
		for(int y:e[t.y]){
			q.push({y,t.v+t.w,t.w+c[y]});
		}
	}
	for(int i=1;i<=n;i++){
		cout<<dis[i]<<'\n';
	}
	return 0;
}
```

---

### 题解 7：题解：AT_abc422_f Eat and Ride

- 作者：_Leehom_（UID 994729）
- 发布时间：2025-09-09 13:17
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/icy6cwbk

抽象的动态规划，也许是一种套路？

设 $dp_{i, x}$ 为到 $i$ 还能走 $x$ 步的最小答案。

转移 $dp_{v, x - 1} = \min \{ dp_{u, x} + (x - 1) \times w_v \}$，就是从 $u \to v$，然后因为到了 $v$ 之后还能走 $x - 1$ 步所以直接把这个点会对答案产生夺少贡献也就是 $(x - 1) \times w_v$ 加上去，$i$ 点答案就是 $dp_{i, 0}$。

注意 $x$ 的拓扑序是从大到小的，实现是简单的，中上位绿吧。

```cpp
// 39 X 03

#include <bits/stdc++.h>

using namespace std;
using ll = long long;

const int N = 5e3 + 5;

int n, m, a[N];
ll dp[N][N];

vector<int> g[N];

int main() {
  ios :: sync_with_stdio(0), cin.tie(0);
  cin >> n >> m;
  for (int i = 1; i <= n; cin >> a[i++]) {
  }
  memset (dp, 0x3f, sizeof (dp)), dp[1][0] = 0;
  for (int i = 1, x, y; i <= m; ++i) {
    cin >> x >> y, g[x].push_back (y), g[y].push_back (x);
    dp[1][i] = dp[1][i - 1] + a[1];
  }
  for (int i = m; i; --i) {
    for (int j = 1; j <= n; ++j) {
      for (auto to : g[j]) {
        dp[to][i - 1] = min (dp[to][i - 1], dp[j][i] + 1ll * (i - 1) * a[to]);
      }
    }
  }
  for (int i = 1; i <= n; cout << dp[i++][0] << endl) {
  }
  return 0;
}
```

---

### 题解 8：题解：AT_abc422_f [ABC422F] Eat and Ride

- 作者：qurtle（UID 1058423）
- 发布时间：2026-12-23 20:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2w5q76q8

# [AT_abc422_f [ABC422F] Eat and Ride](https://www.luogu.com.cn/problem/AT_abc422_f)

是一道 DP。

## 思考
假设有一条线路已经确定，为 $v_0,v_1,v_2,v_3\cdots v_k$。每经过一条边都会消耗现在的体重，现在的体重为之前走过所有点的和。

则总花费为，
$$
\sum_{h=0}^{k-1} \sum_{cur=0}^{h} w[v_{cur}]
$$
化简一下，
$$
\sum_{h=0}^{k-1}w[v_h]\times (k-h)
$$

那么定义状态 $dp[u][j]$ 为，考虑到顶点 $u$，到终点还要走 $j$ 条边时，消耗燃料的最小值。

转移方程为，
$$
dp[v][j-1] = \min(dp[v][j-1], dp[u][j]+w[v]\times(j-1))
$$

最终我们需要的是每个 $dp[i][0]$。

## 初始化
```cpp
mems0x3f(dp);
fo (i, 0, m) dp[1][i] = w[1]*i;
```
即对于起始节点 $1$ 的初始化。

## 时间复杂度
最外层枚举到终点要走的边，根据我们的转移方程应是倒序枚举。内层循环中，枚举每个点，并且每条边被枚举到两次，故复杂度为 $O(M\cdot(N+M))$。

## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;

//#define map unordered_map
#define int long long
template<typename T> using minheap = priority_queue<T, vector<T>,greater<T>>;
template<typename T> using maxheap = priority_queue<T>;
#define ll long long
#define ui unsigned
#define rd read()
#define enter putchar('\n')
#define fo(a,b,c) for(int a = (b); a <= (c); ++a)
#define of(a,b,c) for(int a = (b); a >= (c); --a)
#define f(a,b) for (int a = 1; a <= (b); ++a)
#define fp(i,u) for (int i = head[u]; ~i; i = nxt[i])
#define fo_each(u, a) for (auto u:a)
#define pii pair<int,int>
#define pb push_back
#define fi first
#define se second
#define lowbit(x) (x&(-x))
#define IOS ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
#define Yes puts("Yes")
#define No puts("No")
#define YES puts("YES")
#define NO puts("NO")
#define f1 puts("-1")
#define pri printf
#define all(x) (x).begin(), (x).end()
#define mems0(a) memset(a, 0, sizeof a)
#define mems0x3f(a) memset(a, 0x3f, sizeof a)
#define memsf1(a) memset(a, -1, sizeof a)
#define mid ((l+r)>>1)
#define endl '\n'
#define INF 0x3f3f3f3f
#define llINF 0x3f3f3f3f3f3f3f3f
#define eps 1e-12
#define QWQ return 0;
#define qurtle signed main()
#define itn int
#define interesting int
#define asn ans
const int N = 5e3+7, M = 5e3+7;
// const int mod = 1e9+7;
// const int mod = 998244353;

int read() {
    int x=0,f=1; char ch = getchar();
    while (ch<'0' || ch>'9') {if (ch == '-')f=-1;ch=getchar();}
    while (ch>='0' && ch<='9') {x=x*10+ch-'0';ch=getchar();}
    return x*f;
}
int head[N], nxt[M*2], to[M*2], val[M*2], idx;
void add(int u, int v, int w) {
    nxt[idx] = head[u];
    to[idx] = v;
    val[idx] = w;
    head[u] = idx++;
}
int n, m;
int w[N];
void Input() {
    memsf1(head);
    n = rd, m = rd;
    fo (i, 1, n) {
        w[i] = rd;
    }
    fo (i, 1, m) {
        int u =rd, v =rd;
        add(u, v, 0); add(v, u, 0);
    }

}
int dp[N][N]; // dp[u][j] : 考虑到顶点u,到终点还要走j条边时，消耗燃料的最小值
void solve() {
    Input();
    mems0x3f(dp);
    fo (i, 0, m) dp[1][i] = w[1]*i;
    of (j, m, 1) fo (u, 1, n) fp (i, u) {
        int v = to[i];
        dp[v][j-1] = min(dp[v][j-1], dp[u][j]+w[v]*(j-1));
    }
    fo (i, 1, n) {
        pri("%lld\n", dp[i][0]);
    }
}
qurtle { solve(); QWQ }
```

---

### 题解 9：题解：AT_abc422_f Eat and Ride

- 作者：luckyclover（UID 918984）
- 发布时间：2025-09-09 11:26
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/a7km25hw

以下是赛时做法。

对于路径 $u_1,u_2,\dots,u_k$，第 $i$ 步 $u_i$ 对于在它之后的每一步都有贡献 $W_{u_i}$，对整条路径的贡献为 $(k-i)W_{u_i}$。因为权值为正，最短路不会走重复的点，所以 $k$ 最大为 $N$。于是可以从大到小枚举路径长进行 dp。

设 $f_{i,u}$ 表示从 $1$ 出发，当前在 $u$，这条路径**还剩** $i$ 个点没有走。从 $u$ 向邻居 $v$ 转移，不难得到 $f_{i-1,v}\leftarrow\min(f_{i-1,v},f_{i,u}+i\cdot W_u)$。初始化 $f_{i,1}=0$，其余为无穷大。答案即为 $f_{0,u}$。

时间复杂度 $O(N^2+NM)$。

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
template<typename T>inline void chmin(T &a,T b){if(a>b)a=b;}
const int N=5005;
int n,m;
ll f[N][N],w[N];
vector<int> G[N];
int main(){
	memset(f,0x3f,sizeof(f));
	ios::sync_with_stdio(0);
	cin.tie(0);
	cin>>n>>m;
	for(int i=1;i<=n;i++) cin>>w[i];
	for(int i=1;i<=m;i++){
		int u,v;
		cin>>u>>v;
		G[u].push_back(v);
		G[v].push_back(u);
	}
	for(int i=0;i<=n;i++) f[i][1]=0;
	for(int i=n;i>=1;i--)
		for(int j=1;j<=n;j++)
			for(int k:G[j])
				chmin(f[i-1][k],f[i][j]+w[j]*i);
	for(int i=1;i<=n;i++)
		cout<<f[0][i]<<'\n';
	return 0;
}
```

---

### 题解 10：题解：AT_abc422_f Eat and Ride

- 作者：Yoimiya_miii（UID 713343）
- 发布时间：2025-09-17 19:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/djgtdj5o

## 题解：AT_abc422_f Eat and Ride
一直在往图论建模方向思考，但是一直没有头绪。

由于我分层图最短路学的很差，因此~~在 VP 时偷偷瞄了一眼 tag~~之后想到了动态规划。

具体地，我们考虑记 $dp_{i,k}$ 表示在 $i$ 号节点**还能**走 $k$ 步的最短路长度，那么有：

$$dp_{v,k-1} = \min \{dp_{u,k}+ cost_{v} \times (k-1) \}$$

时间复杂度：$O(nm)$。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define inf 0x7f
const int maxn = 5e3+100;
int n,m,u,v,w[maxn+100],dp[maxn+100][maxn+100];
vector<int> G[maxn+100];

signed main(){
	ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
	cin >> n >> m;
	for(int i = 1;i <= n;i++) cin >> w[i];
	memset(dp,inf,sizeof(dp));
	dp[1][0] = 0;
    for(int i = 1;i <= m;i++) dp[1][i] = dp[1][i-1]+w[1];
	for(int i = 1;i <= m;i++){
		cin >> u >> v;
		G[u].push_back(v);
		G[v].push_back(u);
	}	
	for(int k = m;k >= 0;k--){
		for(int i = 1;i <= n;i++){
			for(int j = 0;j < G[i].size();j++){
				v = G[i][j];
				dp[v][k-1] = min(dp[v][k-1],dp[i][k]+(k-1)*w[v]);
			}
		}
	}
	for(int i = 1;i <= n;i++){
		cout << dp[i][0] << "\n";
	}
	return 0;
}


```

---

### 题解 11：题解：AT_abc422_f Eat and Ride

- 作者：CommandSR（UID 844860）
- 发布时间：2025-09-13 16:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5ouppc5u

## 题意

[link](https://www.luogu.com.cn/problem/AT_abc422_f)

## 题解

考虑从每条边的贡献角度转化这个问题，不难发现第一个遍历的点 $i$ 贡献为 $(n-1) \cdot w_i$。

考虑 dp，设 $f_{i,v}$ 为考虑到贡献系数为 $i$ 的点，当前在 $u$ 点的最小花费。有转移方程：

```
f[i][u] = min(f[i][u], f[i+1][v] + i * a[u]);
```

初始状态 $f_{i,1} = i\cdot a_1$，答案在 $f_{0,i}$。

## Code

```cpp
#include <bits/stdc++.h>
#define int long long
#define ll long long
#define pc putchar
#define gc getchar
#define sz(x) ((int)x.size())
#define F(i, a, b) for (int i = (a); i <= (b); ++i)
#define D(i, a, b) for (int i = (a); i >= (b); --i)
#define TM cerr<<fabs(&Med-&Mbe)/1048576.0<<"MB "<<1.0*clock()/CLOCKS_PER_SEC*1000<<"ms\n"
using namespace std;
inline ll rd() {
	ll x = 0; bool f = 1; char ch = gc();
	while (ch < '0' || ch > '9') { if (ch == '-') f = 0; ch = gc(); }
	while (ch >= '0' && ch <= '9') x = (x << 1) + (x << 3) + (ch ^ 48), ch = gc();
	return (f ? x : (-x));
}
inline void wr(ll x) {
	if (x < 0) pc('-'), x = -x;
	if (x > 9) wr(x / 10);
	pc(x % 10 + '0');
}
const int N = 5005;
int n, m, a[N], f[N][N];
vector<int> G[N];
signed main() {
	n = rd(), m = rd();
	F(i, 1, n) a[i] = rd();
	F(i, 1, m) {
		int u = rd(), v = rd();
		G[u].push_back(v), G[v].push_back(u);
	}
	memset(f, 0x3f, sizeof f);
	F(i, 0, n) f[i][1] = i * a[1];
	D(i, n-1, 0) F(u, 1, n) {
		for (int v : G[u]) {
			f[i][u] = min(f[i][u], f[i+1][v] + i * a[u]);
		}
	}
	F(i, 1, n) cout << f[0][i] << '\n';
	return 0;
}
```

---

### 题解 12：题解 AT_abc422_f Eat and Ride

- 作者：JuRuoOIer（UID 476093）
- 发布时间：2025-09-10 17:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/kgdxwnk9

# 题解 AT_abc422_f Eat and Ride

首先看数据范围想到分层图。

然后我先想到的是按当前的总重量分层，将点权转化到边上，然后直接堆优迪杰。但数据范围中 $W$ 是到 $10^9$ 的，显然行不通。

但是只要建分层图我们就还是得将点权转化到边上，毕竟本题的贡献是走边产生的嘛。既然没法处理前面的和，那只能想到将一个点的贡献一次性算完，但这意味着我们需要知道在经过该点后再走多少条边才能到终点。欸！『经过该点后再走多少条边才能到终点』是不超过 $n$ 的！所以每一层指定一个剩余的路径长度，每条边连向下一层即可。

然后就是对于每个 $i$ 求对于每个 $j$ 从第 $j$ 层的 $1$ 号点到第 $0$ 层的第 $i$ 个点即可。这需要跑 $n$ 个起点的最短路，但注意到建出来的图全是跨层边因此为 DAG，因此可以跑 DAG 上 DP（其实就是 BFS 一下）然后显然每层是只会跑一遍的然后复杂度就是对的了。

---

### 题解 13：题解：AT_abc422_f Eat and Ride

- 作者：Expert_Dream（UID 768530）
- 发布时间：2025-09-08 17:42
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8yrurtr8

这场竟然调时间到中午！没仔细看时间没打。。。但是 F 还是简单的啊。

相较于普通的最短路，他的边权值是走过路径的前缀。

那么每一次加法需要涉及到整一条路径的贡献，需要 $n^2$ 个状态，显然行不通。

但是如果反过来。每一次直接将这个边权加多遍，相当于为前面加了。这就好做了。

所以可以设状态 $dis_{i,j}$ 表示还剩 $i$ 步，走到 $j$ 的最短路。

那么直接按照步数分层，然后每一次 $O(m)$ 转移即可。

时间复杂度 $O(nm)$。

```cpp
int n,m;
int d[N];
int dis[N][N];
vector<int> mp[N];
void solve(){
    cin >> n >> m;
    For(i,1,n) cin >> d[i];
    For(i,1,m){
        int a,b;cin >> a >> b;
        mp[a].pb(b),mp[b].pb(a);
    }
    mem(dis,0x3f);
    For(i,0,n) dis[i][1] = i * d[1];
    For_(p,n-1,0)
        For(i,1,n)
            for(auto it:mp[i])
                dis[p][it] = min(dis[p+1][i] + p * d[it],dis[p][it]);      
    For(i,1,n)
        cout << dis[0][i] << endl;
}
```

---

### 题解 14：题解：AT_abc422_f Eat and Ride

- 作者：nAuX1y（UID 1041338）
- 发布时间：2025-09-08 22:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tp3x5dt9

## Solution

为什么我赛时没有想到？

设 $k_1, k_2 \dots k_p$ 是一个你经过的点的序列并且保证 $k_1 = 1$，那么这条路径的权值是 $\sum\limits_{i=1}^{p}(i\times W_{k_i})$。因此可以看作你现在有 $p$ 的一个什么东西，然后路过一个点总权值加上现在的 $p$ 乘上当前点的 $W$。又看到 $n, m \le 5000$，考虑一个 $O(nm)$ 的 dp。

状态设计 $f_{i, j}$ 表示当你现在 $j$，然后你之前是 $j\sim n$ 个东西，然后的最小总权值。

容易发现枚举一对边 $u$ 和 $v$，转移方程便是：

$$
f_{i, u} \gets \min(f_{i, u}, f_{i + 1, v} + i \times W_{v}) \\
f_{i, v} \gets \min(f_{i, v}, f_{i + 1, u} + i \times W_{u})
$$

初始值就是 $\forall i\in[1, n + 1]$，$f_{i, 1}=0$。

## Code

```cpp
#include <cstring>
#include <iostream>

using namespace std;
using ll = long long;

const int kMaxN = 5002;

ll n, m, w[kMaxN], f[kMaxN][kMaxN];
pair<int, int> e[kMaxN];

int main() {
  cin >> n >> m;
  for (int i = 1; i <= n; i++) {
    cin >> w[i];
  }
  for (int i = 1, u, v; i <= m; i++) {
    cin >> u >> v;
    e[i] = {u, v};
  }
  memset(f, 0x3f, sizeof f);
  e[++m] = {0, 1};
  f[n + 1][1] = 0;
  for (ll i = n; i >= 1; i--) {
    f[i][1] = 0;
    for (int j = 1; j <= m; j++) {
      auto [u, v] = e[j];
      f[i][u] = min(f[i][u], f[i + 1][v] + i * w[v]);
      f[i][v] = min(f[i][v], f[i + 1][u] + i * w[u]);
    }
  }
  for (int i = 1; i <= n; i++) {
    cout << f[1][i] << '\n';
  }
  return 0;
}
```

---

