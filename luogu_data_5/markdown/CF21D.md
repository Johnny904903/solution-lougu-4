# CF21D Traveling Graph

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：500 ms
- 内存限制：64000 KB
- 题目链接：https://www.luogu.com.cn/problem/CF21D

## 题目描述

给定一个带权无向图，找到一个权值最小的环，从起点 $1$ 开始，至少遍历图上的每一条边各一次，最后回到 $1$ 点。图可能有重边与自环。

## 输入格式

输入第一行有两个整数 $n,m$，表示给定图的点数和边数。保证 $1\le n\le 15,0\le m\le 2000$。

接下来 $m$ 行每行 $3$ 个整数 $x,y,w$ 描述一条边。其中 $x,y$ 表示边的两个端点，$w$ 表示边权。保证 $1\le x,y\le n,1\le w\le 10000$。

## 输出格式

一行一个整数，表示权值最小的环的权值。如果不存在这样的环，输出 $-1$。

## 样例

### 样例输入 #1

```text
3 3
1 2 1
2 3 1
3 1 1
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
3 2
1 2 3
2 3 4
```

### 样例输出 #2

```text
14
```

## 提示

数据范围：

- $1\le x,y\le n\le 15$；
- $0\le m \le 2500$；
- $1\le w \le 10000$。

## 题解（共 15 篇，已抓取 15 篇）

### 题解 1：题解：CF21D Traveling Graph

- 作者：BurnDawn1012（UID 1656195）
- 发布时间：2026-06-17 20:22
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/34ns0dgr

## 前言

是好题的，我甚至不知道度数为偶是充分必要还是充分还是必要。

## 思路

照应上文，我们发现这个题就是求一个可重边欧拉回路，而存在欧拉回路的充分必要条件是，所有点度数为偶数。

感性理解一下，就是每个点被经过后就要出去，而起点第一次和最后一次也恰好形成了匹配。

然后我们刻画这个问题，就是在这个图上增加重边，使得每个点的度数都是偶数并且加的边权值最小。

注意到我们只关心这些度数的奇偶，于是我们将奇数看成一，偶数看成零，从而可以状压下来，设 $f_{S}$ 为度数状态达到 $S$ 的最小边权和，于是：

$$

f_{S \oplus 2^u \oplus 2^v} \leftarrow \min \{ f_{S \oplus 2^u \oplus 2^v}, f_{S} + w(u, v) \}

$$

其中 $(u, v) \in E$，$w(u, v)$ 表示 $u \rightarrow v$ 的边权，$\oplus$ 是异或操作，对应 `C/C++` 中的 `^`。

但是这个式子中的 $S \oplus 2^u \oplus 2^v$ 忽大忽小，该怎么处理呢。

于是此时我们往我们会不会选择度数已经是偶数的点有关的边进行操作这个方面想。

我们会发现大概率不会，但是有这么一个情况。

图上有三个点，$u$，$v$ 和 $k$，$w(u, v) = 1000$，$w(u, k) + w(k, v) < 1000$，那么我们肯定会选择以 $w(u, k) + w(k, v)$，而非 $w(u, v)$。

从而推广，对于一条路径 $u \rightarrow k_1 \rightarrow \cdots \rightarrow k_t \rightarrow v$，如果 $w(u, k_1) + w(k_1, k_2) + \cdots + w(k_{t - 1}, k_t) + w(k_t, v) < w(u, v)$ 时发生替换。

这也是唯一会让我们去选择已经度数为偶的点进行操作的形式。而且上面的操作一定不会更劣，原因是还是只有 $u$ 和 $v$ 的度数就行改变了。

那么我们考虑设 $d(u, v)$ 表示 $u \rightarrow v$ 的最短**路径**。

有下列转移方程：

$$

f_{S \oplus 2^i \oplus 2^j} \leftarrow \min \{ f_{S \oplus 2^i \oplus 2^j}, f_{S} + d(i, j) \}

$$

注意，其中 $d(i, j)$ 如果 $i$ 和 $j$ 之间没有连边，则为正无穷，并且 $i, j \in S$。

然后这个状态 $S$ 显然是在减小了，于是可以转移嘟嘟嘟。

## code

:::info[code]
```cpp
#include <bits/stdc++.h>
using namespace std;

#define ll long long
#define pii pair<int, int>
#define piii pair<pii, int>
#define pll pair<ll, ll>
#define plll pair<pll, ll>
#define fi first
#define se second
const int N = 16, M = 1 << 15;
const int inf = 1e9, mod = 998244353;
const ll INF = 1e18;

namespace ARIS0_0{
	int n, m, deg[N], p[N];
	ll g[N][N], dp[M];
	
	int find(int x){
		if (p[x] != x) p[x] = find(p[x]);
		return p[x];
	}
	void merge(int u, int v){
		int pu = find(u), pv = find(v);
		if (pu == pv) return ;
		p[pu] = pv;
	}
	
	void init(){
	}
	void solve(){
		cin >> n >> m;
		
		int pwp = 0;
		for (int i = 1; i <= n; i ++ )
			for (int j = 1; j <= n; j ++)
				g[i][j] = (i == j ? 0 : INF);
		for (int i = 1; i <= n; i++ ) p[i] = i;
		for (int i = 1; i <= m; i ++ ){
			int u, v, w; cin >> u >> v >> w;
			deg[u] ++, deg[v] ++, pwp += w, merge(u, v);
			g[u][v] = min(g[u][v], 1ll * w);
			g[v][u] = min(g[v][u], 1ll * w);
		}
		
		for (int i = 1; i <= n ;i ++ )
			if (find(1) != find(i) && deg[i]){
				cout << "-1\n";
				return ;
			}
		
		int cnt = 0, qwq = 0;
		for (int i = 1; i <= n; i ++ )
			if (deg[i] & 1)
				cnt ++, qwq |= (1 << i - 1);
		
		if (cnt & 1){
			cout << "-1\n";
			return ;
		}
		
		for (int k = 1; k <= n; k ++ )
			for (int i = 1; i <= n; i ++ )
				for (int j = 1; j <= n; j ++ )
					g[i][j] = min(g[i][j], g[i][k] + g[k][j]);
		
		for (int i = 0; i < (1 << n) ;i ++ ) dp[i] = INF;
		dp[qwq] = pwp;
		for (int mask = qwq; mask >= 0; mask -- )
			if (dp[mask] < INF / 2)
				for (int j = 0; j < n; j ++ )
					for (int k = 0; k < n; k ++ )
						if (((mask >> j) & 1) && ((mask >> k) & 1))
							dp[mask ^ (1 << j) ^ (1 << k)] = min(dp[mask ^ (1 << j) ^ (1 << k)], dp[mask] + g[j + 1][k + 1]);
		
		if (dp[0] >= INF / 2) dp[0] = -1;
		cout << dp[0] << "\n";
	}
	void single(){ init(), solve(); }
	void multi(){ init(); int T; cin >> T; while (T -- ) solve(); }
	void idmulti(){ init(); int id, T; cin >> id >> T; while (T -- ) solve(); }
};

signed main(){
	ios::sync_with_stdio(0); cin.tie(0); cout.tie(0);
	ARIS0_0::single();
}
```
:::

## 后记

:::info[如果你想看思考过程（写的有点抽象）]
```
/*
 * 
 * wo zhi dao ni zhe shi ou la tu dui ba (yan su lian
 * dan shi ke chong bian (yan su lian
 * yu shi wo men huo xu ke yi bian cheng, zneg jia yi xie chong bian
 * ran hou bu nan fa xian wo men zhi guan xin jia bian de ji ou xing
 * zhen de ma?
 * dan shi 
 * f[mask] -> ji ou xing wei mask
 * mei ju mei tiao bian, you
 * f[mask ^ (1 << u) ^ (1 << v)] = min ..., f[mask] + w
 * bu nan fa xian, yi tiao bian gai bian liang ge ji ou xing
 * zui hou xiang yao quan ou
 * ru guo kai shi, ji shu degree de shu liang wei ji shu -> -1
 * fou ze bi ding you jie
 * dan shi zhe bu dui a
 * mask ^ (1 << u) ^ (1 << v) > mask zen me ban
 * dan shi wo men zhen de hui qu bian li u shi de (mask >> u) & 1 == 0
 * you ke neng, yin wei wo men hui chu xian, u -> v -> w, u -> v + v -> w < u -> w
 * dan shi bu hui zai qi ta qing kuang chu xian dui ba
 * u -> v1 -> v2 -> v3 -> ... -> w
 * u -> v1 + v1 -> v2 + v2 -> v3 + ... + v[qwq] -> w < u -> w
 * that good
 * 
 */
```
:::

---

### 题解 2：CF21D题解

- 作者：黎明行者（UID 40004）
- 发布时间：2021-04-11 15:36
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/t0727wn5

【分析】

无向图欧拉回路的定理大家应该都知道了，存在欧拉回路的充要条件是不存在度数为奇数的点（以下简称奇点，非奇点称为偶点）。这道题要求一个“非欧拉回路”，也就是可以重复经过同一条边。

为了理解下面的东西，我们要先回顾一下欧拉回路定理的证明。对于一条欧拉回路，每一次“进入”一个点，一定对应着一次从这个点的“走出”。进去的时候走一条边，出来又走另外一条边，所以度数一定是偶数。

对于任意一个无向图，所有节点的度数和一定是偶数，所以奇点数一定是偶数。

考虑奇点是怎么来的：一个没有边的图，一定没有奇点。每增加一条边，这条边两端的两点的奇偶性会反转（奇点变偶点，偶点变奇点）。

如果一个图的所有**边**是联通的且没有奇点，那么答案显然就是所有边权值的和，因为答案就是欧拉回路。
如果存在奇点，那么一定是成对存在的。一个奇点连接的边当中至少有一条会被走两次，这一结论想一下欧拉回路定理的证明就不难理解了。

在有一条边走了两次的情况下，我们依旧可以把它转化成欧拉回路的问题。走了两次，就可以看作把这条边复制了一条副本出来，原件和副本各走了一遍。

这样一来，问题就转化成了：给这张图复制若干条边，使得它存在欧拉回路，同时要让复制的边的权重和尽可能小。

奇点周围的边至少要被复制一条，原来的奇点会变成偶点。被复制的那一条边的另一端的点如果原来是偶点，则变成奇点（这相当于奇点沿边移动了），如果另一个点是奇点，则两个奇点会一同变成偶点。要消除一个奇点，势必和另外一个奇点一并消除，而这一过程可以看作一个奇点沿着边走到了另外一个奇点那里。所以需要求最短路，对于这道题当然用Floyd最方便了。

然后就是暴力出奇迹。我们要让奇点成对消失，可以暴搜所有奇点配对方案。每一种方案的答案就是总边权加每一对之间的最短路长度之和。

【代码注意事项】

一定要判断边的连通性，可以在Floyd之后判断所有度数不为零的点是否可以和1连通，如果不连通则无解。

【代码】

```cpp
#include <bits/stdc++.h>

typedef long long ll;
const int N=21;
const ll INF=0x3f3f3f3fLL;
int n,m;
ll dist[N][N];
int deg[N],on[N],onp=0;
ll ans=INF,tans=0;
bool vis[N];
void init()
{
	memset(dist,0x3f,sizeof(dist));
	memset(deg,0,sizeof(deg));
	memset(vis,0,sizeof(vis));
}
bool floyd()
{
	for (int k=1;k<=n;k++)
		for (int i=1;i<=n;i++)
			for (int j=1;j<=n;j++)
				if (dist[i][j]>dist[i][k]+dist[k][j])
					dist[i][j]=dist[i][k]+dist[k][j];
	for (int i=2;i<=n;i++) if (deg[i] && dist[1][i]>=INF) return false;
	return true;
}

void solve(int x)
{
	if (x>onp) return (void)(ans=std::min(ans,tans));
	if (vis[x]) return (void)(solve(x+1));
	vis[x]=true;
	for (int i=1;i<=onp;i++) if (i!=x && !vis[i])
	{
		tans+=dist[on[x]][on[i]];
		vis[i]=true;
		solve(x+1);
		tans-=dist[on[x]][on[i]];
		vis[i]=false;
	}
	vis[x]=false;
}
int main()
{
	init();
	scanf("%d%d",&n,&m);
	for (int i=1;i<=n;i++) dist[i][i]=0;
	ll wsum=0;
	while (m--)
	{
		int a,b; ll c; scanf("%d%d%lld",&a,&b,&c);
		if (dist[a][b]>c) dist[a][b]=dist[b][a]=c;
		deg[a]++; deg[b]++;
		wsum+=c;
	}
	for (int i=1;i<=n;i++) if (deg[i]&1) on[++onp]=i;
	if (!floyd()) return printf("-1\n"),0;
	solve(1);
	ans+=wsum;
	printf("%lld\n",ans);
	return 0;
} 
```

---

### 题解 3：题解 CF21D 【Traveling Graph】

- 作者：forxlyq（UID 167431）
- 发布时间：2020-04-05 09:19
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/czskm7wt

**题意：**

给定$n$个点$m$条边的无向图

求从1点开始经过每条边至少一次最后回到1点的最小路程

显然就是找一条路径可重复的欧拉回路

**思路：**

首先对于欧拉回路的结论是：所有点的度数都为偶数

因为所有边至少经过一次，那么可以把题意转换成加最少多少条边使得图满足以上结论

而加的边目的是为了把奇度数转成偶度数，先floyd一下得到任意点间加边的最小花费

$dp[i]$表示状态i下度数都为偶数的最小花费。

状压$dp$，把$i$状态下，所有未选择的点中挑2个奇度数的转移即可。

**Code:**
```cpp
#include <cstdio>
#include <cstring>
#include <algorithm>
#include <vector>
#include <iostream>
#include <map>
#include <set>
#include <math.h>
using namespace std;
#define ll int
#define inf 1000000007
#define N 16
int dis[N][N], n, m;
void floyd(){
	for(ll k = 0; k < n; k++)
		for(ll i = 0; i < n; i++)
			for(ll j = 0; j < n; j++)
				dis[i][j] = min(dis[i][j], dis[i][k]+dis[k][j]);
	for(ll i = 0; i < n; i++)dis[i][i] = 0;
}
int du[N], ans, dp[1<<N];//dp[i] 表示加边使得i状态下的所有点都是偶度数的最小花费
ll work(){
	ll i, j, k;
	for(i = 1; i < n; i++)//如果i这个点有边连接，但点0又走不到这个点，说明和这个点相连的边是走不到的，即图不连通
		if(du[i] && dis[0][i]==inf)return -1;
 
	ll all = (1<<n)-1;
	for(i = 0; i <= all; i++)	dp[i] = inf;
	dp[0] = 0;
	for(k = 0; k <= all; k++) 
	{
		for(i = 0; i < n; i++)//找到一个奇度数的点i
			if((du[i]&1) && (k&(1<<i)))break;
		if(i==n)dp[k] = 0;
		for(i = 0; i < n; i++)// 枚举奇数度点i  
			if((du[i]&1) && !(k&(1<<i)))
				for(j = i+1; j < n; j++)// 枚举奇数度点j  
					if((du[j]&1) && !(k&(1<<j)) && dis[i][j]<inf)
						dp[k|(1<<i)|(1<<j)] = min(dp[k|(1<<i)|(1<<j)],dp[k]+dis[i][j]);
	}
	if(dp[all]>=inf)return -1;
	return ans + dp[all];
}
int main(){
	ll i, j, u, v, w;
	while(cin>>n>>m){
		for(i=0;i<n;i++)for(j=0;j<n;j++)dis[i][j] = inf;
		memset(du, 0, sizeof du);
		ans = 0;
		while(m--){
			cin>>u>>v>>w; u--; v--;
			dis[u][v] = dis[v][u] = min(dis[u][v], w);
			du[u]++; du[v]++;
			ans += w;
		}
		floyd();
		cout<<work()<<endl;
	}
	return 0;
}

```
原文链接：
[这里](https://blog.csdn.net/qq574857122/java/article/details/36180635)

---

### 题解 4：题解：CF21D Traveling Graph

- 作者：Y0uS1r（UID 556914）
- 发布时间：2025-11-28 11:04
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/a78pvhvx

## 题意
给定一张带权无向图，要求找一条从 $1$ 开始并以 $1$ 结束的回路，使得图上每条边都至少被经过一次，并求边权和最小的路径。$n\leq 15,m\leq 2000$。
## 分析
原题等价于将一些边复制若干次使得存在欧拉回路。存在欧拉回路的充要条件是 $\forall i,2\mid deg_i$。所以再转化一下题目，就是：每个点初始时有个 $01$ 点权 $d_i$，每次可以花费 $w(u,v)$ 使得 $d_u$ 和 $d_v$ 异或 $1$，最终使得所有点权都为 $0$ 的最小代价。

注意到 $n$ 非常小，考虑状压。设 $f_S$ 表示点权状态为 $S$ 的最小代价。转移显然是 $f_{S'}\leftarrow min(f_{S'},f_S+w(u,v))$，其中 $S'$ 是 $S$ 改变了 $u,v$ 点权的状态。这样转移显然有后效性，只能用最短路做，时间复杂度 $\mathcal O(2^nm\log(2^nm))$，过不去。

考虑如何优化掉那个 $\log$。注意到这样一个事：对于添加的一条路径 $s\rightarrow i_1\rightarrow i_2\rightarrow \cdots i_n\rightarrow t$，中间的点 $i_1,i_2\cdots i_n$ 都会被异或两次，不会对点权产生影响，因此整个添加的路径只会改变 $s,t$ 的点权。那么我们在 dp 过程中，如果添加了 $(s,i_1)$ 且添加前满足 $d_{i_1}=0$，那么必然在之后的某一时刻添加 $(i_1,i_2)$，同理，若 $d_{i_2}=0$，则必然添加 $(i_2,i_3)$。重复如下操作，必然存在添加的某一路径 $(s,i_1),(i_1,i_2)\cdots (i_n,t)$，满足 $d_s=d_t=1,d_{i_1}=d_{i_2}=\cdots d_{i_n}=0$。也就是说，转移的时候是需要找到两个点权都是 $1$ 的点，花费它们之间最短路的代价改变点权即可。

直接 Floyd 预处理两点之间最短路并暴力转移即可。时间复杂度 $\mathcal O(2^nn^2)$。

注意特判图不连通的情况，即不能到达一个非零度点，这个时候就无解。

## 代码
```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 16; int n, m, dis[N][N], f[1<<N], ans; bool d[N], ok[N];
int main() {
	scanf("%d%d", &n, &m); memset(dis, 0x3f, sizeof dis);
	for(int i = 1; i <= n; i++) dis[i][i] = 0;
	while(m--) {
		int u, v, w; scanf("%d%d%d", &u, &v, &w);
		dis[u][v] = min(dis[u][v], w); dis[v][u] = min(dis[v][u], w);
		d[u] ^= 1, d[v] ^= 1, ok[u] = 1, ok[v] = 1, ans += w;
	}
	for(int k = 1; k <= n; k++) 
		for(int i = 1; i <= n; i++)
			for(int j = 1; j <= n; j++)
				dis[i][j] = min(dis[i][j], dis[i][k] + dis[k][j]);
	for(int i = 1; i <= n; i++) if(ok[i] && dis[1][i] >= 0x3f3f3f3f) return printf("-1\n"), 0;
	memset(f, 0x3f, sizeof(f));
	int st = 0; for(int i = 1; i <= n; i++) st |= (d[i] << (i - 1));
	f[st] = 0;
	for(int mask = st; mask; mask--) {
		if(f[mask] == 0x3f3f3f3f) continue ;
		for(int i = 1; i <= n; i++) {
			if(!((mask >> (i - 1)) & 1)) continue ;
			for(int j = i + 1; j <= n; j++) {
				if(!((mask >> (j - 1)) & 1)) continue ;
				int nw = (mask ^ (1 << (i - 1))) ^ (1 << (j - 1));
				f[nw] = min(f[nw], f[mask] + dis[i][j]);
			}
		}
	}
	if(f[0] >= 0x3f3f3f3f) printf("-1\n"); else printf("%d\n", f[0] + ans);
	return 0;
}
```

---

### 题解 5：题解：CF21D Traveling Graph

- 作者：underthetime（UID 680855）
- 发布时间：2024-06-08 19:04
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/18ooc0ho

## 题意

> 给定一张 $n$ 个点 $m$ 条边的带权无向图，要求从 $1$ 出发，经过每条边至少一次后回到 $1$。求最小的经过的边权的和。
>
> $1\le n\le 15$，$1\le m\le 2\times 10^3$。

## 解法

如此大的 $m$ 显然不能直接进行状压，考虑把点的信息作为状态。因为每条边都至少经过了一次，所以图一定要求连通。注意到题目求的是一条可以重复经过边的欧拉回路，如果将欧拉回路重复经过的边视为重边，则原图会变成一个欧拉图，即每个节点度数都是偶数。反过来说，每个节点度数都是偶数的图，一定存在着这样一条欧拉回路。

于是我们只需要在原图上将若干边变成重边，使原图变成一张欧拉图。而边权和最小的这样的欧拉图的边权和即为所求。考虑将每个节点的度数奇偶性用一个二进制数 $S$ 表示，我们令 $f(S)$ 表示使每个节点奇偶性变为 $S$ 时所需的最小边权和。如果 $S$ 二进制第 $i$ 位上为 $1$ 表示第 $i$ 个点是偶数，反之则不是。转移时考虑枚举每一条边，将这条边进行复制，则对于边 $(u,v)$（其边权记为 $w(u,v)$），设新的状态为 $S'$（即 $u,v$ 两点奇偶性发生改变后的状态），转移方程即为
$$
f(S')\gets\min(f(S)+w(u,v),f(S'))
$$
可是这种做法无法保证 dp 的**无后效性**，即转移后的 $S'$ 有可能比 $S$ 更小。此时如果使用 Dijkstra 的方法计算，复杂度多了一个 $\log$ 就会超时。

对于两条边 $(u,v),(v,z)$，当它们同时发生复制时，$u$ 和 $z$ 将改变奇偶性而 $v$ 却不会。而 $v$ 的选择作用相同，欲使 $u,z$ 奇偶性发生改变，最优的方案显然是选择 $w(u,v)+w(v,z)$ 最小的 $v$。进一步推广得到：对于任意两个点 $u,v$​，最优方案就是复制整条最短路径上经过的边。

于是做法就出来了：对于每个状态，我们找到其中的两个度数仍为奇数的点，复制它们的最短路使它们变成偶数。这样一来目标状态的偶数度数的点就会更多，满足无后效性。最后答案取全是偶数的情况即可。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
const int maxn = 17;
#define ll long long
ll g[maxn][maxn], f[1 << (maxn - 2)], ans;
int d[maxn], n, m;
const ll inf = 2e18;
int main() {
    scanf("%d%d",&n,&m);
    for (int i = 0;i < n;i ++) 
        for (int j = 0;j < n;j ++)
            g[i][j] = (i == j ? 0 : inf);
    for (int i = 1,u,v,w;i <= m;i ++) {
        scanf("%d%d%d",&u,&v,&w), u --, v --;
        // 每条边都需要经过，于是先把最基本的边权和算出来
        // 重边中取最小的
        ans += w, g[u][v] = g[v][u] = min(g[u][v],1ll * w);
        d[u] ++, d[v] ++;
    }
    // Floyd
    for (int k = 0;k < n;k ++)
        for (int i = 0;i < n;i ++)
            for (int j = 0;j < n;j ++)
                g[i][j] = min(g[i][j],g[i][k] + g[k][j]);
    d[0] &= 1; 
    // 判无解
    for (int i = 1;i < n;i ++) {
        // 即如果该点周围有边，但出发点 0 到不了，就为无解。
        if (g[0][i] >= inf && d[i]) return puts("-1"), 0;
        d[i] &= 1; // 这里 &= 1 是因为我们只关心度数的奇偶性
    }
    int beg = 0, end = (1 << n) - 1;
    for (int i = 0;i < n;i ++)
        beg |= ((d[i] ^ 1) << i);
    // 起点状态与终点状态
    for (int i = 0;i <= end;i ++) 
        f[i] = inf;
    f[beg] = 0;
    for (int S = beg;S < (1 << n);S ++) {
        if ((beg | S) != S) continue; // 如果出现了“想让其变为奇数，但它已是偶数”的情况直接跳过
        for (int i = 0;i < n;i ++)
            if (!(S & (1 << i)) && d[i]) // 枚举一个“想让其变为奇数，它也的确是奇数”的两个点
                for (int j = 0;j < n;j ++)
                    if (i != j && !(S & (1 << j)) && d[j]) { // 注意两个点不能相同
                        int T = (S | (1 << i) | (1 << j));
                        f[T] = min(f[T],f[S] + g[i][j]);
                    }
    }
    if (f[end] >= inf) puts("-1");
    else printf("%lld",ans + f[end]);
    return 0;
}
```

---

### 题解 6：题解：CF21D Traveling Graph

- 作者：Ericnoi（UID 1188482）
- 发布时间：2026-11-12 16:29
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3nv2d7uo

## CF21D Traveling Graph

一道图论好题，DP 部分因为比较简单倒在其次。

我们发现题目要求我们走出的路径类似一条欧拉回路，但是欧拉回路是不允许重复经过边的。怎么办？我们把问题转化成**额外加入**若干条边后走不重复边的欧拉回路，显然，我们要最小化加入的边的边权之和。

考虑一个图存在欧拉回路的充分必要条件？这太简单了，所有点度数均为偶数即可。考虑到加一条边意味着两端点度数 $+1$，我们可以想到一个朴素想法：把那些奇度点两两配对连边（显然奇度点有偶数个）。

但是我们只能加入原来就有的边，因为本质上“加边”还是重复经过已有的边。但是两条原图中不相邻的边真的就无法配对了吗？我们可以找到连接这两条边的最短路径，因为路径中间的点度数 $+2$，所以不会改变奇偶性。又注意到即使两个点原图上相邻，如果有更短的经过其它点的路径，仍应该选择最短路径。所以相不相邻根本就不重要，连接两个点的代价就是它们之间的最短路径。用 Floyd 算法容易预处理。

到这一步应该很容易 DP 出最优方案。把原图中的所有奇度点单独挑出来，令 $dp_{S}$ 为当已经配对上的点集为 $S$ 时，所花的最小代价。显然 $dp_{\varnothing} = 0$，转移方程为：

$$
\mathrm{dp}[S]
=
\min_{j\in S\setminus\{i\}}
\left\{
\mathrm{dp}\big[S\setminus\{i,j\}\big]+d(i,j)
\right\},
\qquad
i=\min S
$$

其中 $d(i,j)$ 为两点间最短路长度。

代码实现较为平凡，从略。

---

### 题解 7：CF21D Traveling Graph 题解

- 作者：_qzc（UID 953181）
- 发布时间：2026-07-02 22:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/i7n9cq9t

虽然是远古题，但挺牛的。

题意：欧拉回路但是可以走重边，求最小权值和。

对于一个度数均为偶数的图，即有欧拉回路，直接输出所有边的权值和即可。可是如果有度数为奇数的点，我们要找到欧拉回路，就需要添加重边以改变其度数的奇偶性。

注意到 $n\le 15$，因此考虑状压，记 $s$ 为那些点的度数为奇数，则 $f_{s\oplus 2^i \oplus 2^j}$ 可由 $f_s + w(i,j)$ 转移而来。然而状态不具有拓扑序，类似 [P4784	[BalticOI 2016] 城市 (Day2)](https://www.luogu.com.cn/problem/P4784)，可以考虑用类最短路暴力转移，但是太懒就不写代码了。

进一步去考虑能不能去优化。如果说一个点 $a$ 度数本来为偶，如果选择跟 $a$ 有关的边 $(a,b)$，则必然需要再选择一条边 $(a,c)$，否则 $a$ 的度数就为奇数，可以发现选择这两条边的唯一可能用处是改变 $b,c$ 的度数的奇偶性，即 $a$ 作为一个中转站，同时改变了 $b,c$ 的奇偶性，且代价 $w(a,b) + w(a,c)$ 可能优于 $w(b,c)$。更进一步，再多加几个中转站也是可以的（路径中的其他点的奇偶性都是没有改变的），因此同时改变 $b,c$ 的度数的奇偶性的代价为 $b,c$ 间的最短路径 $d(b,c)$。而 $b,c$ 中如果存在度数为偶数的，同理可知是不优的，所以每次改变的两个点的度数一定是奇数，那么这样状态每次都只会变小了，可以 DP。

另一种理解方式：需要把所有度数为奇数的点变掉，一个 naive 的想法是把所有的奇点两两之间连边，求最小值。显然是不对的，两点间的最短路径不一定是两点间直接连的边，进一步可以发现路径中的点的奇偶性不会改变，于是就好了。

::::success[代码]
```cpp
#include <bits/stdc++.h>

using namespace std;

const int N = 16, inf = 0x3f3f3f3f;
int n, m, S, ans, d[N][N], deg[N], f[1 << N];
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr); cout.tie(nullptr);

    cin >> n >> m;
    if (m == 0) cout << 0 << "\n", exit(0);
    for (int i = 0;i < n;i++)
        for (int j = 0;j < n;j++) if (i != j)
            d[i][j] = inf;
    for (int i = 1, u, v, w;i <= m;i++) {
        cin >> u >> v >> w, ans += w, u--, v--;
        d[u][v] = d[v][u] = min(d[u][v], w);
        deg[u]++, deg[v]++;
    }
    for (int k = 0;k < n;k++)
        for (int i = 0;i < n;i++)
            for (int j = 0;j < n;j++)
                d[i][j] = min(d[i][j], d[i][k] + d[k][j]);
    for (int i = 0;i < n;i++) if (deg[i] != 0 && d[0][i] == inf)
        cout << -1 << "\n", exit(0);
    for (int i = 0;i < n;i++) if (deg[i] & 1)
        S |= (1 << i);
    memset(f, inf, sizeof(f));
    f[S] = 0;
    for (int s = S;s >= 0;s--)
        for (int i = 0;i < n;i++) if ((deg[i] & 1) && (s & (1 << i)))
            for (int j = 0;j < n;j++) if ((deg[j] & 1) && (s & (1 << j)))
                f[s ^ (1 << i) ^ (1 << j)] = min(f[s ^ (1 << i) ^ (1 << j)], f[s] + d[i][j]);
    cout << f[0] + ans << "\n";

    return 0;
}

```
::::

---

### 题解 8：CF21D Traveling Graph 题解

- 作者：fuyixiang（UID 816393）
- 发布时间：2026-06-24 16:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/0xn18z0q

## 前言

大部分题解好像都是在加边以构成欧拉回路，感觉是比较难想的。本文章会提供一个**不太一致**的引入和看法，且相较于其它题解此思路会更加简单，对新手更为友好，但最后也是殊途同归。

## 分析

首先，我们对下图进行观察：

![](https://cdn.luogu.com.cn/upload/image_hosting/8msku3kh.png)

不难发现，为完成题目要求，经过每条边的次数最多为 $2$。

:::success[简单小证明]
我们考虑从 $1$ 号点开始 DFS。

设已经搜索到了 $u$ 节点。

将从 $u$ 节点开始搜索的被搜索到的点的连接它们的边构成边集 $E$。

对接下来被搜索到的点重复上述过程。

易知边集中每一条边至多有从一点到另一点与从一点回到另一点的过程，即对每条边至多经过 $2$ 次。
:::

接下来，我们需要思考什么边可以只经过 $1$ 次。

此时，我们可以联想到欧拉回路。因为欧拉回路的特点为可以从一个点开始每条边只走一次回到此点。

因而，我们可以在图上找到一个包含 $1$ 号点且是欧拉回路的子图，其它节点像叶子一样挂在上面。可知该子图所包含的所有路径均只需经过一次。所以为了让答案更小，我们需要找到路径权值总和最大的此类子图。

设全图集合为 $S$，该类最大子图为 $T$，边为 $e$。

我们所求的答案为 $2 \times \sum_{e \in S} w_e - \sum_{e \in T} w_e$。

## 代码构建

**这里只给出代码构建的方法，不给出具体代码。**

这里给出两种构建的方法：

1. 使用 Floyd 算法和状态压缩动态规划
2. 使用 BFS 算法（难以构建）

---

### 题解 9：题解：CF21D Traveling Graph

- 作者：LightSpot（UID 685183）
- 发布时间：2025-10-16 09:40
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ng55mi8q

**题意：**

给定一个带权无向图，求从节点 $1$ 开始遍历图上所有的边至少一次并回到 $1$ 的边权最小值。无解输出 $-1$。图中可能有重边与自环。$n \leq 15,m \leq2000,1\leq w\leq10000$。

**题解：**

首先显然题意可以转化为求一条边权最小的路径可重的欧拉回路。

考虑对于简单的无向图，其存在欧拉回路的充要条件为图中不存在偶度点。考虑把这个结论搬到本题上，发现如果把重复经过同一条边看作把这条边复制了一遍再走复制后的新边，那么我们最终走的路径就是普通的欧拉回路了。于是问题转化为：在原图上复制若干条边，使得复制的边权最小且图中存在欧拉回路。

此时我们就能够运用刚刚的结论了。我们考虑把偶点的状态看成 $0$，把奇点的状态看成 $1$，于是复制一条边的贡献就是把该边连接的两点的状态异或了 $1$。我们需要把图中所有点的状态全部变为 $0$。注意到如果我们复制了图中的一条链，那么这条链只会对链的两个端点的状态产生贡献，所以我们直接先用 $Floyd$ 求出所有点对间的最短路，然后直接暴力枚举所有能完全将状态为 $1$ 的点配对的方案，一个方案的答案就是原图中所有边权加上所有配对点间的最短路，求出所有方案的最小值即可。

注意一定是能完全匹配上的，因为奇点的个数一定是偶数。证明可以考虑每一条边都会使全图度数和加二，所以全图度数和是偶数，进而容易得到全图所有奇点的度数和也是偶数。故奇点的个数是偶数。

判断无解是简单的。

---

### 题解 10：Solution of CF21D Traveling Graph

- 作者：CyberPrisoner（UID 542567）
- 发布时间：2023-10-02 19:48
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/bg6kklwu

解决本题的一个重要知识：**欧拉路径**。

在这里简单介绍一下欧拉路径，我们定义一个点连接它的边的数量为它的度，定义度数为奇数的点为奇点，度数为偶数的点为偶点。对于一个无向图 $G$，奇点个数为 $2$ 时为**欧拉路**，从任意奇点出发可以遍历所有边，最后走到另一个奇点；奇点的个数为 $0$ 时为**欧拉回路**,此时从任意一个点出发可以遍历所有的点，最后回到出发点，所有的边都只经过一遍，其余情况都无法一遍走完所有边。

那么对于本题，我们要从 $1$ 出发最后回到 $1$ ,如果此时的图构成了欧拉回路，那么直接把所有边的权值加起来即可。如果不是欧拉回路，我们需要重复经过一些边才能回到出发点，其实把重复经过的边算到原图上，就相当于把原图变成了欧拉回路。再回到欧拉回路的定义，这就相当于我们要把度数为奇数的点的度数变成偶数。

具体要怎样实现呢？我们很容易发现，每连一条边可以让两个点的度数 $+1$,那么我们每次选两个奇点，把它们之间最短的路径再走一遍，最后把所有奇点都考虑到。对于选取的方案，我们发现本题的数据范围非常小，可以考虑状态压缩。令当前已经选取的奇点集合为 $S$,有 
$$dp_{S \cup \{j,k\}}=\min _{j,k\notin S }(dp_S+dis_{jk})$$
最后的 $dp_S$ 就是回到 $1$ 所需要重复经过的边的总长度。

 _code_ 
 ```
#include<bits/stdc++.h>
using namespace std;
const int N=1e5+10,inf=1e9;
int d[40][40];//d表示两点的距离 
int deg[35],f[1<<21];//deg表示点的度数，f为重复经过的边 
int n,m,cnt,ans,tot,a[40];//a为奇点的集合 
void floyed(){
	for(int k=1;k<=n;k++){
		for(int i=1;i<=n;i++){
			for(int j=1;j<=n;j++){
				if(i!=j&&i!=k&&j!=k){
					d[i][j]=min(d[i][k]+d[k][j],d[i][j]);
				}
			}
		}
	}
} 
int cc(int num){
	int res=0;
	while(num){
		num>>=1;
		res++;
	}
	return res;
}
signed main(){
	cin>>n>>m;
	for(int i=1;i<=n;i++){
		for(int j=1;j<=n;j++){
			d[i][j]=inf;
		}
	}
	for(int i=1,x,y,w;i<=m;i++){
		cin>>x>>y>>w;
		if(x!=y){
			d[x][y]=min(d[x][y],w);//重边只考虑最小的 
			d[y][x]=d[x][y];
		}
		deg[x]++,deg[y]++;
		ans+=w;
	}
	floyed();//n^3处理每两个点的距离
	for(int i=2;i<=n;i++){
		if(deg[i]&&d[1][i]==inf){//非连通图且那个点连的有边 
			cout<<-1;
			return 0;
		}
	}
	for(int i=1;i<=n;i++){
		if(deg[i]&1)a[++tot]=i;
	}
	f[0]=0,cnt=(1<<tot)-1;
	for(int i=1;i<=cnt;i++){
		f[i]=inf;
		if(cc(i)&1)continue;//奇点的个数一定为偶数 
		for(int j=1;j<=tot;j++){
			if((i&1<<(j-1))==0)continue;
			for(int k=j+1;k<=tot;k++){
				if((i&1<<(k-1))==0)continue;
				int s=i^(1<<(j-1))^(1<<(k-1));
				f[i]=min(f[s]+d[a[j]][a[k]],f[i]);
			}
		}
	}
	cout<<ans+f[cnt];//end 
	return 0;
}
```

---

### 题解 11：CF21D 题解

- 作者：王熙文（UID 353688）
- 发布时间：2023-05-02 14:47
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/p6o771yg

我感觉这道题的证明比较有趣，但是其他题解都没写，因此我写一篇。

## 思路

以下称度数为偶数的点为偶点，否则为奇点。

首先，如果这个图中有一条欧拉回路，则答案一定为所有边权的总和。存在欧拉回路当且仅当所有点都是偶点且图连通。如果图不连通则答案一定是无解，可以直接判断掉。现在考虑图连通的情况。

考虑把重复走的边想象成添加的边，那么现在可以把问题转化成：需要填多少条边，使得添加的边权最小且没有奇点。

想将一个奇点变成偶点就得在它周围添加一条边，而如果这条边的另外一个点之前是偶点，现在就变成了奇点，需要继续添加。直到遇到了添加的边的另外一个点也是奇点才能结束。因此消除奇点的过程本质是在两个奇点之间添加一条路径。

这样就可以想到一个算法：暴力匹配奇点并消除，代价为两个奇点之间的最短路的长度。

但是这个算法是对的吗？可以发现，如果两对奇点的最短路上有重复的边，则这条边被添加了两遍，和没添加一样（因此添加两遍奇偶性不变），代价会算多。

但是，如果出现了这种情况，可以换一种匹配，使得路径之间没有重复的边。如下图：

![](https://cdn.luogu.com.cn/upload/image_hosting/09vsql25.png?x-oss-process=image/resize,m_lfit,h_1700,w_2250)

因此我们猜想，上面这个算法是对的。想要证明这个算法的正确性，只需要证明，任意有重复边的最短路匹配方式和任意不按最短路连边的方式都劣于无重复边的最短路匹配方式。

对于有重复边的最短路匹配方式，如上图，可以换一条路，并把新增的路径换成它们之间的最短路（上图中把 $1,2$ 和 $3,4$ 之间的路径换成最短路），这样一定更优。对于不按最短路连边的方式，可以把一对不是最短路的换成最短路，这样也一定更优。

因为每一次换路会使答案更优，所以这样的换路是有限的，不会死循环。最终上面两种方式一定会变成无重复边的最短路匹配方式。因此计算所有无重复边的最短路匹配方式的代价最小值即可。

而且，因为有重复边的匹配方式劣于无重复边的，所以统计的时候并不需要判断是否有重复边，直接取最小值即可。

那最开始提到的算法怎么实现呢？在这道题中，暴力搜索或状压 dp 都可以通过，对于更大的数据应该可以使用二分图最大权匹配。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,m;
int dis[20][20];
int in[20];
int tot=0,odd[20];
int dp[1<<15];
int main()
{
	memset(dis,0x3f,sizeof(dis));
	cin>>n>>m;
	int sum=0;
	for(int i=1; i<=m; ++i)
	{
		int u,v,w; cin>>u>>v>>w;
		sum+=w;
		dis[u][v]=dis[v][u]=min(dis[u][v],w);
		++in[u],++in[v];
	}
	for(int k=1; k<=n; ++k)
	{
		for(int i=1; i<=n; ++i)
		{
			for(int j=1; j<=n; ++j)
			{
				dis[i][j]=min(dis[i][j],dis[i][k]+dis[k][j]);
			}
		}
	}
	for(int i=1; i<=n; ++i)
	{
		if(in[i]!=0 && dis[1][i]>=1e9) return cout<<-1,0;
	}
	for(int i=1; i<=n; ++i)
	{
		if(in[i]%2==1) odd[++tot]=i;
	}
	for(int i=1; i<(1<<tot); ++i)
	{
		if(__builtin_popcount(i)%2==1) continue;
		dp[i]=1e9;
		for(int j=1; j<=tot; ++j)
		{
			if((i>>j-1&1)==0) continue;
			for(int k=j+1; k<=tot; ++k)
			{
				if((i>>k-1&1)==0) continue;
				dp[i]=min(dp[i],dp[i^(1<<j-1)^(1<<k-1)]+dis[odd[j]][odd[k]]);
			}
		}
	}
	cout<<sum+dp[(1<<tot)-1];
	return 0;
}
```

---

### 题解 12：题解：CF21D Traveling Graph

- 作者：vector_returning（UID 507348）
- 发布时间：2026-08-26 21:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/vw13utza

本题本质上相当于允许走重复边的欧拉回路。  

但是，我们肯定还是希望能使用欧拉回路相关的性质。  

考虑构造出一组边集，使得这个边集存在欧拉回路的同时，每条边都能对应一条原图上的路径。  

欧拉回路的存在性判定是每个点的度数是偶数，那么 DP 状态需要存储每个点的度数的奇偶性信息。  

令 $f_u$ 表示，度数为偶数的点的集合是 $u$，此时当前加边的权值最小总和。  

状态转移的话，每个状态枚举新加的边。  

然后就做完了。

---

### 题解 13：题解：CF21D Traveling Graph

- 作者：AnotherDream（UID 1208546）
- 发布时间：2026-06-16 19:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/idui4rp3

## 题意简述
一个无向带权图，要构造一条从 $1$ 开始的回路，经过每条边至少一次，求最小的权。

## 思路
很巧妙的一个题。

根据判断[欧拉回路](https://oi-wiki.org/graph/euler/)的充要条件，如果说一个图能被一笔画，当且仅当存在以下条件：

- 除去孤立点，所有点都连通。
- 每个点的度均为偶数。

我们不妨把重复经过边改成加边，使得存在欧拉回路，而两点之间加边的代价是两点间的最短路，剩下的就是简单状压。

注意最后的答案要再加上原图的权值和。

## 代码

:::success[Code]
``` cpp
#include <bits/stdc++.h>
using namespace std;
#define debug cerr<<"The code runs successfully.\n";
#define endl '\n'
#define TRACE 1
#define tcout TRACE && cout
#define fst ios::sync_with_stdio(false); cin.tie(0); cout.tie(0);
#define int long long
#define fir first
#define sec second
const int P = 998244353;
const int Base = 33331;
#ifdef int
const int INF = 0x3f3f3f3f3f3f3f3f;
#else
const int INF = 0x3f3f3f3f;
#endif
const int N = 15 + 10, M = (1 << 15) + 10;
int f[N][N],du[N],dp[M],res;
int n,m;
signed main() {
	fst;
	cin>>n>>m;
	for(int i=0;i<n;i++) {
		for(int j=0;j<n;j++) {
			if(i!=j) f[i][j]=INF;
		}
	}
	for(int i=1;i<=m;i++) {
		int u,v,w;
		cin>>u>>v>>w;
		u--,v--;//0-index
		res+=w;
		du[u]++,du[v]++;
		f[u][v]=f[v][u]=min(f[u][v],w);
	}
	//floyd
	for(int k=0;k<n;k++) {
		for(int i=0;i<n;i++) {
			for(int j=0;j<n;j++) {
				f[i][j]=min(f[i][j],f[i][k]+f[k][j]);
			}
		}
	}
	for(int i=0;i<n;i++) if(f[0][i]==INF&&du[i]) {//有不是孤点的，和1不连通
		cout<<-1<<endl;
		return 0;
	}
	for(int i=0;i<(1<<n);i++) dp[i]=INF;
	int st=0;//初始状态
	for(int i=0;i<n;i++) {
		if(du[i]%2==0) st^=(1<<i);//0代表奇点
	}
	dp[st]=0;
	for(int i=0;i<(1<<n);i++) {
		if(dp[i]==INF) continue;
		for(int j=0;j<n;j++) {
			if(i>>j&1) continue;
			for(int k=j+1;k<n;k++) {
				if(i>>k&1) continue;
				dp[i^(1<<j)^(1<<k)]=min(dp[i^(1<<j)^(1<<k)],dp[i]+f[j][k]);//找两个当前的奇点转移
			} 
		}
	}
	cout<<res+dp[(1<<n)-1]<<endl;
	return 0;
}


```
:::

---

### 题解 14：题解：CF21D Traveling Graph

- 作者：Kqixyurol（UID 1147171）
- 发布时间：2025-02-28 16:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ueke5j8j

# Solution
发现 $n$ 最大只有 $15$，但是 $m$ 却很大，考虑如何将问题转换到 $n$ 上面。

根据欧拉回路可以知道，我们这道题要处理的其实就是度数为奇数的点，然后进行**连边**。

考虑连边的边权，其实就是当前 $2$ 个度数为奇数的点（假设为 $x, y$）连上一条权值为 $G_{x, y}$ 的边（$G_{x, y}$ 为 $2$ 点的最短距离）。

那么答案的构成就是由**输入**所有的边权的和加上度数为奇数的点两两配对的最小值。

为了方便我们将所有的点编号少一。

定义 $s$ 的第 $i$ 位二进制上如果是 $1$ 则代表 $i$ 的度数是奇数。

问题就转换成了在 $1$ 中互相匹配变成 $0$，使得 $s$ 变成 $0$。

直接搜索即可，但是发现会超时。

定义 $f_s$ 表示 $s$ 到 $0$ 最小需要变换成功的权值。

然后记忆化即可。
# code
```
#include <bits/stdc++.h>
#define int long long
using namespace std;
constexpr int N = 1e1 + 6;
int n, m, u, v, w, G[N][N], deg[N], s, f[1 << N], sum, dist[N][N];
int dfs (int s) {
	if (!s) return 0;
	if (f[s] >= 0) return f[s];
	f[s] = 1e18;
	for (int i = 0; i < n; i ++)
		if (s >> i & 1) {
			for (int j = i + 1; j < n; j ++)
				if (s >> j & 1) {
					int k = dfs (s - (1 << i) - (1 << j)) + G[i][j];
					if (f[s] > k) f[s] = k;
				}
		}
	return f[s];
}
signed main () {
	*cin.tie (nullptr) << fixed << setprecision (20);
	cout.tie (nullptr) -> ios_base :: sync_with_stdio (false);
	
//	while (cin >> n && n) {
		cin >> n >> m, sum = 0, memset (f, -1, sizeof f), memset (deg, 0, sizeof deg), memset (G, 0x3f, sizeof G);
		memset (G, 0x3f, sizeof G), memset (dist, 0, sizeof dist);
		for (int i = 0; i < n; i ++) G[i][i] = 0;
		for (int i = 1; i <= m; i ++) {
			cin >> u >> v >> w, u --, v --;
			G[u][v] = G[v][u] = min (G[u][v], w), deg[u] ++, deg[v] ++;
			dist[u][v] += w, dist[v][u] += w;
		}
		for (int i = 0; i < n; i ++)
			for (int j = 0; j < n; j ++)
				sum += dist[i][j];
		sum /= 2;
		s = 0;
		for (int k = 0; k < n; k ++)
			for (int i = 0; i < n; i ++)
				for (int j = 0; j < n; j ++)
					G[i][j] = min (G[i][j], G[i][k] + G[k][j]);
		for (int i = 0; i < n; i ++)
			if (deg[i] % 2)
				s |= 1 << i;
		cout << sum + dfs (s) << '\n';
//	}
	return 0;
}
```

---

### 题解 15：题解：CF21D Traveling Graph

- 作者：CMWabc123（UID 1260931）
- 发布时间：2026-06-18 22:32
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fj82j6sc

[题目传送门](https://www.luogu.com.cn/problem/solution/CF21D)

一笔画当且仅当度数都为偶数。

那么对于奇点，考虑两两匹对，建边，成为偶点。

由于状态极少，考虑状压。

每个状态 $t$ 比原状态 $s$ 多的点对 $(u,v)$ 对答案的额外贡献为 $dis_{u,v}$。所以可以 Floyd 跑一遍，求出任意两点距离。

然后特判不连通就行了。

:::info[代码]
```cpp
#include <bits/stdc++.h>
using namespace std;
const int N=20;
const int INF=0x3f3f3f3f;
int n,m;
struct Edge{
    int u,v,w;
}e[N];
int dis[N][N];
bool vis[N];
int deg[N];
int s,ans;
int dp[1<<N];
int main(){
    cin>>n>>m;
    memset(dis,0x3f,sizeof(dis));
    memset(dp,0x3f,sizeof(dp));
    for(int i=1;i<=m;i++){
        int u,v,w;
        cin>>u>>v>>w;
        deg[u]++;
        deg[v]++;
        dis[u][v]=min(dis[u][v],w);
        dis[v][u]=min(dis[v][u],w);
        vis[u]=vis[v]=1;
        ans+=w;
    }
    for(int k=1;k<=n;k++){
        for(int i=1;i<=n;i++){
            if(dis[i][k]==INF)continue;
            for(int j=1;j<=n;j++){
                dis[i][j]=min(dis[i][j],dis[i][k]+dis[k][j]);
            }
        }
    }
    for(int i=1;i<=n;i++){
        if(vis[i]&&dis[1][i]>=INF){
            return cout<<-1,0;
        }
    }
    for(int i=1;i<=n;i++){
        s|=((deg[i]&1)<<(i-1));
	}
    dp[s]=0;
    for(int mask=(1<<n)-1;mask>=0;mask--){
        if(dp[mask]==INF)continue;
        for(int i=1;i<=n;i++){
            for(int j=1;j<=n;j++){
                if((mask>>(i-1))&&(mask>>(j-1))){
                    dp[mask^(1<<(i-1))^(1<<(j-1))]=min(dp[mask^(1<<(i-1))^(1<<(j-1))],dp[mask]+dis[i][j]);
                }
            }
		}
    }
    if(dp[0]>=INF){
        cout<<-1;
    }else{
        cout<<dp[0]+ans;
    }
    return 0;
}
```
:::

---

