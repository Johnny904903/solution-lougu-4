# AT_abc477_e [ABC477E] Wheel Distance

- 难度：提高+/省选−（difficulty=4）
- 标签：最短路, 前缀和, 分类讨论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc477_e

## 题目描述

给定一个带权无向图，该图有 $N+1$ 个顶点，编号为 $1$ 到 $N+1$。  
对于每个满足 $1 \leq i \leq N$ 的整数 $i$，存在一条权值为 $A_i$ 的边连接顶点 $i$ 和顶点 $(i \bmod N) + 1$。  
另外，对于每个满足 $1 \leq i \leq N$ 的整数 $i$，存在一条权值为 $B_i$ 的边连接顶点 $i$ 和顶点 $N+1$。除此之外没有其他边。

需要处理 $Q$ 次询问。每次询问给定 $S$ 和 $T$，请你求出从顶点 $S$ 到顶点 $T$ 的最短路径长度。

## 输入格式

输入从标准输入读入，格式如下：

> $N\ Q\ A_1\ A_2\ \ldots\ A_N\ B_1\ B_2\ \ldots\ B_N\ \mathrm{query}_1\ \mathrm{query}_2\ \vdots\ \mathrm{query}_Q$

每组询问 $\mathrm{query}_q$ 的格式为：

> $S\ T$

## 输出格式

输出 $Q$ 行，第 $q$ 行输出第 $q$ 个询问的答案。

## 样例

### 样例输入 #1

```text
5 3
1 3 4 2 5
5 2 4 3 7
2 5
5 6
1 4
```

### 样例输出 #1

```text
6
5
6
```

### 样例输入 #2

```text
10 12
95786828 55052989 7398452 90695030 73248844 120697567 77915140 68865651 15301338 68674005
690874817 21524935 244587369 529970100 736247510 757265588 993115119 576136368 21553212 219853538
5 6
5 8
2 6
3 7
1 3
3 4
8 11
1 10
2 6
6 8
8 9
5 8
```

### 样例输出 #2

```text
73248844
265090269
226395315
244911927
150839817
7398452
90418863
68674005
226395315
198612707
68865651
265090269
```

## 提示

### 样例解释 1

对于第一个查询，从顶点 $2$ 到顶点 $5$ 的一条最短路径为 $2 \to 1 \to 5$，路径长度为 $A_1 + A_5 = 1+5=6$。

### 约束条件

- $3 \leq N \leq 2 \times 10^5$
- $1 \leq Q \leq 2 \times 10^5$
- $1 \leq A_i, B_i \leq 10^9$
- $1 \leq S < T \leq N+1$
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 23 篇，已抓取 23 篇）

### 题解 1：题解：AT_abc477_e [ABC477E] Wheel Distance

- 作者：AC_AK_miao（UID 2046634）
- 发布时间：2026-09-28 12:44
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/h8xjotax

## 题目大意
在一个有 $N+1$ 个顶点的无向有权图中，顶点 $i$ 和顶点 $(i \mod N)+1$ 之间有一条边权为 $A_i$ 的边；顶点 $i$ 和顶点 $N+1$ 之间有一条边权为 $B_i$ 的边。给定 $Q$ 次查询，每次查询输出顶点 $S$ 到 $T$ 的最短路径。
## 思路
这题中的图是一个 $N$ 个顶点的环加上一个与顶点 $1 \sim N$ 直接连接的顶点 $N+1$。

由于顶点 $N+1$ 的特殊性，我们可以把询问分成两类。
#### 1. $T=N+1$，即求 $S$ 到顶点 $N+1$ 的最短路
这种情况就相当于源点为 $N+1$ 的单源最短路径，可以使用堆优化的 Dijkstra 算法计算所有顶点到 $N+1$ 的最短路。
#### 2. $T<N+1$，即求环上两个顶点之间的最短路
这种情况下，可能的路径以下有两种：

1. 经过顶点 $N+1$ 的路径，最短长度为 $S$ 到 $N+1$ 的最短路与 $T$ 到 $N+1$ 的最短路之和。
2. 不经过顶点 $N+1$ 的路径，一共有两条。其中一条不会经过 $(1,N)$ 这条边，长度可以用距离的前缀和维护。我们用 $pre_i$ 表示顶点 $1$ 到顶点 $i$ 不经过 $(1,N)$ 的距离，那么 $S$ 到 $T$ 不经过 $(1,N)$ 的路径长度就是 $pre_T-pre_S$。用环上所有边的长度和减去这个长度，可以得到另一条路径的长度。

以第一个样例的询问 `2 5` 为例，第一种路径中最短的是 $ 2\to6\to4\to5 $，第二种路径两条分别是 $2\to1\to5$（最短）和 $2\to3\to4\to5$。

## 代码
:::success[AC Code]
```cpp line-numbers
#include<bits/stdc++.h>
#define ll long long
#define pii pair<ll,ll>
using namespace std;
int n,q,a,s,t;
ll sum,pre[200005],dis[200005]; //sum 为环上所有边的长度和
vector<pii> g[200005];
priority_queue<pii,vector<pii>,greater<pii>> pq;
bool vis[200005];
int main(){
	cin>>n>>q;
	for(int i=1;i<=n;i++){
		cin>>a;
		g[i].push_back({i%n+1,a});
		g[i%n+1].push_back({i,a});
		if(i<n)pre[i+1]=pre[i]+a;
		sum+=a;
	}
	for(int i=1;i<=n;i++){
		cin>>a;
		g[i].push_back({n+1,a});
		g[n+1].push_back({i,a});
	}
    //Dijkstra 算法
	for(int i=1;i<=n;i++)dis[i]=1e18;
	pq.push({0,n+1});
	while(!pq.empty()){
		pii x=pq.top();
		pq.pop();
		int u=x.second;
		ll d=x.first;
		if(vis[u])continue;
		vis[u]=1;
		for(pii y:g[u]){
			int v=y.first,w=y.second;
			if(dis[v]>d+w){
				dis[v]=d+w;
				pq.push({dis[v],v});
			}
		}
	}
  
	for(int i=1;i<=q;i++){
		cin>>s>>t;
		if(t==n+1)cout<<dis[s]<<'\n';
		else cout<<min(min(pre[t]-pre[s],sum-(pre[t]-pre[s])),dis[s]+dis[t])<<'\n'; //三条路径取最短
	}
	return 0;
}
```
:::

---

### 题解 2：题解：AT_abc477_e [ABC477E] Wheel Distance

- 作者：ysw_2029（UID 1695715）
- 发布时间：2026-09-28 15:01
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/cyk7dz9c

从点 $n+1$ 开始跑一个 dijkstra。对于每次询问：

1. 如果其中一个点是 $n+1$ 号点，那么直接输出答案即可。
2. 如果 $x$、$y$ 间的最短路经过了点 $n+1$，答案显然就是点 $n+1$ 分别到点 $x$、$y$ 的最短路径之和。否则，从点 $x$ 到点 $y$ 的最短路只能从环上走，只有两条路径，容易前缀和求出。随后对这三种路径取最小值即可。

:::success[AC code]

```
#include<bits/stdc++.h>
#define int long long
using namespace std;
inline int read(){int x;cin>>x;return x;}
const int N=1000002;
int n,Q,a[N],sum[N],dis[N];
bool vis[N];
vector<pair<int,int> >G[N];
priority_queue<pair<int,int>,vector<pair<int,int> >,greater<pair<int,int> > >q;
inline void dij()
{
	memset(dis,0x3f,sizeof(dis));
	dis[n+1]=0,q.push({0,n+1});
	while(!q.empty())
	{
		int x=q.top().second;
		q.pop();
		if(vis[x])continue;
		vis[x]=1;
		for(auto i:G[x])if(dis[i.first]>dis[x]+i.second)
			dis[i.first]=dis[x]+i.second,q.push({dis[i.first],i.first});
	}
}
signed main()
{
	n=read(),Q=read();
	for(int i=1;i<=n;i++)
		a[i]=read(),sum[i]=sum[i-1]+a[i],
		G[i].push_back({(i%n)+1,a[i]}),G[(i%n)+1].push_back({i,a[i]});
	for(int i=1,x;i<=n;i++)x=read(),
		G[i].push_back({n+1,x}),G[n+1].push_back({i,x});
	dij();
	for(int i=1,l,r;i<=Q;i++)
	{
		l=read(),r=read();
		if(r==n+1)cout<<dis[l]<<'\n';
		else cout<<min({dis[l]+dis[r],sum[r-1]-sum[l-1],sum[n]-sum[r-1]+sum[l-1]})<<'\n';
	}
	return 0;
}
```

:::

---

### 题解 3：题解：AT_abc477_e [ABC477E] Wheel Distance

- 作者：ZBXAPCY（UID 1676730）
- 发布时间：2026-09-28 08:46
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/c0nubcam

首先我们可以先想想删除节点 $n+1$ 和与其相连的连边的情况，那么问题就变成了，给定一个带权简单环，询问两点的最短路径。

这很简单，因为环可以看成一条链首尾相连，而两点的路径只有两条：链上的路径、链上路径走过的边的补集形成的路径。

于是，不经过节点 $n+1$ 的情况的最短路径就算出来了，那么，怎么考虑经过节点 $n+1$ 的情况呢？

很显然，如果两点 $s \to t$ 的最短路径经过 $n+1$，一定可以拆分为 $s \to n+1$ 和 $n+1 \to t$ 两条路径，又因为题目给定的是无向图，一条 $u \to v$ 的路径也一定可以找到一条经过边相同的 $v \to u$ 的路径。所以这种情况下答案等价于 $n+1 \to s$ 和 $n+1 \to t$ 的最短路径权值之和。

发现这两条路径都有相同的起点 $n+1$，所以跑单源最短路 dijkstra 就可以了。

代码：

```cpp
//赛后才调出来，比较丑。
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
using pii = pair<ll, int>;
int const N = 2e5 + 5;
int n, q;
ll s[N], dis[N];
bool vis[N];
struct node {
    int v; ll w;
};
vector<node> e[N];
void dijkstra() {
    priority_queue<pii, vector<pii>, greater<pii>> q;
    fill(dis, dis + N, 1e18);
    q.push({0, n + 1});
    dis[n + 1] = 0;
    while (!q.empty()) {
        ll w = q.top().first; 
        int x = q.top().second; q.pop();
        if (vis[x]) continue;
        vis[x] = 1;
        for (node i : e[x]) {
            if (dis[i.v] > dis[x] + i.w) {
                dis[i.v] = dis[x] + i.w;
                q.push({dis[i.v], i.v});
            }
        }
    }
}//dij板子。
signed main () {
    cin >> n >> q;
    for (int i = 1; i <= n; i++) {
        cin >> s[i + 1];
        e[i].push_back({i % n + 1, s[i + 1]});
        e[i % n + 1].push_back({i, s[i + 1]});
        s[i + 1] += s[i];//做前缀和，方便查询环上两点距离
    }
    for (int i = 1; i <= n; i++) {
        ll x; cin >> x;
        e[n + 1].push_back({i, x});
        //不需要i到n+1的边了，原因是走这些边一定更劣。
    }
    dijkstra();
    while (q--) {
        int ss, t;
        cin >> ss >> t;
        if (t == n + 1) {
            cout << dis[ss] << endl; continue;
        }//特判，注意s[n+1]不具有和节点n+1有关的意义。
        ll res = min(s[t] - s[ss], s[n + 1] - s[t] + s[ss]);//环上两种路径
        res = min(res, dis[ss] + dis[t]);//经过节点n+1的方案路径。
        cout << res << endl;
    }
    return 0;
}
```

该做法时间复杂度为 $O(n \log n)$，空间复杂度为 $O(n)$。

不过，因为题目图的特殊性，也可以用 $O(n)$ 的循环替代 dijkstra，但这不是我的赛时做法，就不详细讲了。

---

### 题解 4：ABC477 E题题解

- 作者：fenghaoyu7（UID 1492463）
- 发布时间：2026-09-27 10:16
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/y7wjkp95

[题目传送门（洛谷）](https://www.luogu.com.cn/problem/AT_abc477_e)

[题目传送门（AT）](https://atcoder.jp/contests/abc477/tasks/abc477_e)

纪念本蒟蒻第一次 AC E题。
## 题目大意
给出点 $i$ 到点 $(i\operatorname{mod}N)+1$ 的距离 $a_i$，又给了点 $i$ 到点 $N+1$ 的距离 $b_i$，处理 $Q$ 次询问，每次询问给出 $S$ 和 $T$，求 $S$ 到 $T$ 的最短距离。
## 思路
由于我的语文不好，在下面的语言描述中，将点 $1\sim N$ 表示为地面，将点 $N+1$ 表示为天空，将点 $i$ 到点 $N+1$ 的边表示为桥。

不难发现，$S$ 到 $T$ 的最短距离为一直在地面上走和搭两次桥这两种的最小值。（仅限于 $S,T\neq N+1$）

那为什么不是搭四次、六次、八次桥呢？因为我们只需要第一个走到 $N+1$ 点的桥和最后一个 $N+1$ 点走到地面的桥，中间的所有桥都是浪费的，所以这些一定不是最优。

首先我们来解决第一种：一直在地面上走的情况。因为地面是一个环，我们又有两种走法：编号大的点走到编号小的点、编号小的点走到编号大的点。

编号大的点走到编号小的点很好解决，可以令 $sum_i$为 $i$ 点走到 $i-1$、$i-2$、$\cdots$、$1$ 点的路程长度，则这种情况答案就是
$$
sum_{\max(S,T)}-sum_{\min(S,T)}
$$
$sum$ 也很好求，利用递推，$sum$ 就是
$$
sum_i=sum_{i-1}+a_{i-1}
$$
其中 $sum_1=0$。

编号小的点走到编号大的点也很好求，可以发现
$$
sum_n+a_n=\sum_{i=1}^{n-1}a_i+a_n=\sum_{i=1}^{n}a_i
$$
所以这里的答案就是
$$
sum_n+a_n-(sum_{\max(S,T)}-sum_{\min(S,T)})
$$

这些都可以用一个 `dist` 函数封存起来。

上面的完美解决了，我们来看第二种：搭两次桥。

为了方便后续打代码，我们先搞两个数组：`nxt` 和 `lft`，即下一个和上一个，具体构造方法如下：
```cpp
for(int i=1; i<=n-1; i++) nxt[i]=i+1;
nxt[n]=1;
for(int i=2; i<=n; i++) lft[i]=i-1;
lft[1]=n;
```
我们定义一个数组 `dp`，$dp_i$ 指 $i$ 点到 $N+1$ 点的最短距离。

接下来只需要找 $b_i$ 最小的点，向左和向右更新就行了。然而，本蒟蒻的脑子里蹦出来了几个问题，来搞一个 FAQ：

Q1：为什么要找 $b_i$ 最小的点更新，不能用 1 点更新？

A1：用 1 点更新，有可能 1 点的最短距离不是 $b_1$，而是在地面上走一会儿再搭桥上去，那么 $dp_1$ 不是最优的，就导致所有的 `dp` 全部错误，而找 $b_i$ 最小的点更新，自己的最短路径一定是 $b_i$，`dp`一定都是对的了。

Q2：为什么要向左和向右更新，不能只向一个方向更新么？

A2：因为一个点的最短路径两个方向都有可能，所以要两个方向更新。

FAQ 搞完了，那`dp`的递推式是什么呢？

向左更新时，点 $i$ 的下一位 $nxt_i$ 要已经更新完毕了，那么答案也显而易见了：
$$
dp_i=\min(dp_i,dp_{nxt_i}+a_i)
$$
向有更新时，点 $i$ 的上一位 $lft_i$ 要已经更新完毕了，那么答案也显而易见了：
$$
dp_i=\min(dp_i,dp_{lft_i}+a_{lft_i})
$$

这种类型的答案也显而易见了，就是 $dp_S+dp_T$。

以上全部操作，均可 $O(n)$ 预处理出来。

最终答案就是一直在地面上走和搭两次桥这两种的最小值了。

不对，样例都没 AC，甚至出现了负数，上面讲的仅限于 $S,T\neq N+1$，所以我们只需要特判一下 $S=N+1$ 和 $T=N+1$ 的情况就行了，这种的答案非常简单，就是非 $N+1$ 值的`dp`值了。

预处理时间复杂度：$O(N)$。

询问单次时间复杂度：$O(1)$。

全部询问时间复杂度：$O(Q)$。

总时间复杂度：$O(N+Q)$。

足够 AC 此题。
## code
赛时代码有些奇怪的地方，但还是能 AC，本代码为第二天更改过的代码。

[AC 记录（无注释）](https://atcoder.jp/contests/abc477/submissions/79575911)

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long//一定要开 long long！
const int N=200010;
int n,q;
int a[N],b[N],sum[N],lft[N],nxt[N],dp[N];
int dist(int x,int y){//第一种情况：在地面上走
	if(x>y) swap(x,y);//交换顺序，以便后续计算
	return min(sum[y]-sum[x],sum[n]-(sum[y]-sum[x])+a[n]);
}
signed main(){
	cin >> n >> q;
	for(int i=1; i<=n; i++) cin >> a[i];
	for(int i=1; i<=n; i++) cin >> b[i];
	for(int i=1; i<=n; i++) sum[i]=sum[i-1]+a[i-1];//前缀和
	for(int i=1; i<=n-1; i++) nxt[i]=i+1;
	nxt[n]=1;
	for(int i=2; i<=n; i++) lft[i]=i-1;
	lft[1]=n;
	for(int i=1; i<=n; i++) dp[i]=b[i];//设初值
	int mnid=0,mn=LONG_LONG_MAX;
	for(int i=1; i<=n; i++){//求b[i]最小的点
		if(b[i]<mn) mn=b[i],mnid=i;
	}
	for(int i=lft[mnid]; i!=mnid; i=lft[i]) dp[i]=min(dp[i],dp[nxt[i]]+a[i]);//向左更新（一定是从lft[mnid]开始）
	for(int i=nxt[mnid]; i!=mnid; i=nxt[i]) dp[i]=min(dp[i],dp[lft[i]]+a[lft[i]]);//向右更新（一定是从nxt[mnid]开始）
	while(q--){
		int l,r;
		cin >> l >> r;
		if(l==n+1||r==n+1){//特判
			if(l==n+1) cout << dp[r] << '\n';
			else cout << dp[l] << '\n';
			continue;
		}
		cout << min(dist(l,r),dp[l]+dp[r]) << '\n';
	}
	return 0;
}
```

---

### 题解 5：题解：AT_abc477_e [ABC477E] Wheel Distance

- 作者：manboo（UID 1276888）
- 发布时间：2026-09-28 06:54
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/syasxhit

$1 \sim n$ 顺次构成一个长度为 $n$ 的带权无向环，其中 $i$ 与 $i \bmod n + 1$ 之间连边，边权为 $a_i$。同时，$i$ 与 $n + 1$ 之间连边，边权为 $b_i$。怎么像车轮状物？

每次询问 $s$ 到 $t$ 的最短路。肯定可以只走环边，这部分的答案可以预处理出来。推广一下，设 $f(s, t)$ 表示 $s$ 和 $t$ 只走环边的最短路，预处理前缀和即可 $O(1)$ 求出。

然后就是走连向 $n + 1$ 的边了。有如下结论：从 $s$ 到 $t$ 的最短路上，必然只经过 $n + 1$ 至多一次。

证明是简单的，假设经过 $n + 1$ 了 $k(k > 1)$ 次，路径必然为：$s \rightarrow p_1 \rightarrow n + 1 \rightarrow p_2 \rightarrow p_3 \rightarrow n + 1 \rightarrow \dots \rightarrow p_{2k} \rightarrow t$。

那么，这必然是不如 $s \rightarrow p_1 \rightarrow n + 1 \rightarrow p_{2k} \rightarrow t$ 优秀的，因为中间那段路可以省略掉。

换个角度想，$s \rightarrow p_1 \rightarrow n + 1$ 其实就是 $s$ 到 $n + 1$ 的最短路，$n + 1 \rightarrow p_{2k} \rightarrow t$ 其实就是 $n + 1$ 到 $t$ 的最短路。

因此，以 $n + 1$ 为起始点跑一遍 Dijkstra，设其到每个点的最短路为 $dis_u$，那么 $s$ 到 $t$ 的最短路就是 $\min(f(s, t), dis_s + dis_t)$。

```cpp
#define int long long
#define pir pair<int, int>
const int N = 400005, inf = 0x3f3f3f3f3f3f3f3f;
int n, q;
int a[N], b[N], sum[N << 1];
struct SON{
	int ver, val, nxt;
}o[N << 2];
int tot, head[N];
inline void add_edge(int u, int v, int w){
	o[++tot] = SON{v, w, head[u]};
	head[u] = tot;
}
int dis[N], from[N];
bool vis[N];
inline void Dijkstra(int st){
	for(int i = 1; i <= n + 1; i++) dis[i] = inf;
	priority_queue<pir, vector<pir>, greater<pir>> q;
	q.push({dis[st] = 0, st});
	while(!q.empty()){
		int u = q.top().second; q.pop();
		if(vis[u]) continue;
		vis[u] = true;
		for(int i = head[u]; i; i = o[i].nxt){
			int v = o[i].ver, w = o[i].val;
			if(dis[v] > dis[u] + w) from[v] = u, q.push({dis[v] = dis[u] + w, v});
		}
	}
}
inline int f(int s, int t){
	int x = sum[t - 1] - sum[s - 1];
	int y = sum[s + n - 1] - sum[t - 1];
	return min(x, y);
}
signed main(){
	n = read(), q = read();
	for(int i = 1; i <= n; i++){
		a[i] = read(), sum[i] = sum[i - 1] + a[i];
		add_edge(i, (i % n) + 1, a[i]);
		add_edge((i % n) + 1, i, a[i]);
	}
	for(int i = 1; i <= n; i++) sum[i + n] = sum[i + n - 1] + a[i];
	for(int i = 1; i <= n; i++){
		b[i] = read();
		add_edge(i, n + 1, b[i]);
		add_edge(n + 1, i, b[i]);
	}
	Dijkstra(n + 1);
	for(int i = 1; i <= q; i++){
		int s = read(), t = read();
		if(s == n + 1 || t == n + 1) print(dis[s] + dis[t]), putchar('\n');
		else print(min(f(s, t), dis[s] + dis[t])), putchar('\n');
	}
	return 0;
}
```

注意：特判 $s = n + 1$ 或 $t = n + 1$ 的情况，此时只能是 $dis_s + dis_t$。不然又会像我一样吃一发罚时。

---

### 题解 6：ABC 477 E

- 作者：CDSuperDuo（UID 1605052）
- 发布时间：2026-09-27 14:29
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/5medift1

最短路怎么又写错了，调了很久。

:::info[题目大意]
这道题就是按照题目要求，先按照 $a$ 数组构建出一个“环”，然后在环中间加一个结点 $n+1$ 连接所有点，并知道所有边的边权，最后问你任意两个结点的最短路。
:::

:::info[如何建图]
所以实现很简单，先按照题目要求把图给构建出来，代码如下：
```cpp
for(int i=1;i<=n;i++){
    int j=i%n+1;
	g[i].push_back({j,a[i]});
    g[j].push_back({i,a[i]});
    g[i].push_back({n+1,b[i]});
    g[n+1].push_back({i,b[i]});
}
```
:::

::::success[分类讨论最短路情况]
然后就分三种情况求最小值：

- 第一种顺时针沿着环走。自然从 $u$ 走到 $v$ 的代价就应该是 $pre_v-pre_u (u \le v)$。当然减的时候要大节点减去小节点。$pre$ 指的是环的边权的前缀和。
- 第二种逆时针沿环走。答案为环的总长减去第一种顺时针的长度，即 $s-(pre_v-pre_u)$。同样也是结点大的减去小的。
- 第三种就是把 $n+1$ 当作中转点再走过去，距离为 $dis_u+dis_v$，其中 $dis_x$ 是 $x$ 到 $n+1$ 的最短路。当然为了不 TLE，我们这里必须采用堆优化。

然后我们特判一下如果终点是中心点时，不需要考虑环上路径，直接输出 $dis_s$ 即可。$s$ 是终点。
::::

::::warning[小心踩坑]
十年 OI 一场空，不开 long long 见祖宗。
::::

::::success[AC Code]
代码就没什么好说的了。

```
#include<bits/stdc++.h>
#define int long long
#define PII pair<int,int>
using namespace std;
const int N=2e5+10;
int n,q;
int a[N],b[N],pre[N],dis[N],s;
bool f[N];
vector<pair<int,int>> g[N];
priority_queue<PII,vector<PII>,greater<PII>> pq;
signed main(){
	ios::sync_with_stdio(false);cin.tie(0);
    cin>>n>>q;
    for(int i=1;i<=n;i++) cin>>a[i];
    for(int i=1;i<=n;i++) cin>>b[i];
    for(int i=1;i<=n;i++){
        int j=i%n+1;
        g[i].push_back({j,a[i]});
        g[j].push_back({i,a[i]});
        g[i].push_back({n+1,b[i]});
        g[n+1].push_back({i,b[i]});
    }
    memset(dis,0x3f,sizeof(dis));
    dis[n+1]=0;pq.push({0,n+1});
    while(pq.size()){
        auto [c,u]=pq.top();pq.pop();
        if(f[u]) continue;
        f[u]=1;
        for(auto [v,w]:g[u]){
            if(dis[u]+w<dis[v]) dis[v]=dis[u]+w,pq.push({dis[v],v});
		}
    }
    for(int i=1;i<=n;i++) pre[i+1]=pre[i]+a[i];
    s=pre[n+1];
    while(q--){
        int u,v;cin>>u>>v;
        if(v==n+1) cout<<dis[u]<<"\n";
        else{
            int d=pre[v]-pre[u];
            cout<<min({d,s-d,dis[u]+dis[v]})<<"\n";
        }
    }
}
```

::::

:::info[后言]
感谢大家的阅读，能留下一个免费的赞吗？

如果你也喜欢这种写法，欢迎加入我们的团队：[新概念题解组](https://www.luogu.com.cn/team/126621)。

---

### 题解 7：题解：AT_abc477_e [ABC477E] Wheel Distance

- 作者：Lovya（UID 555868）
- 发布时间：2026-09-28 11:08
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/adykp33w

:::info[题目大意]{open}

有一个 $N+1$ 个顶点的带权无向图：

- 顶点 $1 \sim N$ 构成一个环。对于每个 $i$，顶点 $i$ 和顶点 $(i \bmod N)+1$ 之间有一条边，权值为 $A_i$。
- 另外有一个中心点 $N+1$。对于每个 $i$，顶点 $i$ 和中心点 $N+1$ 之间有一条边，权值为 $B_i$。
- 没有其他边。

现在有 $Q$ 个询问，每次给出 $S,T$，求从 $S$ 到 $T$ 的最短路径长度。

:::

图的结构很特殊，由环和一个中心点构成。任意两点之间的最短路只有两种可能：

1. 不经过中心点

   如果两个点都在环上，那么只能沿着环走。环上两点之间有两条路径，取较短的那条即可。

2. 经过中心点

   从起点到中心，再从中心到终点。  

   设 $dist_i$ 表示从中心点 $N+1$ 到环上点 $i$ 的最短距离。  

   那么经过中心的路径长度就是 $dist_x+dist_x$。

所以对于两个环上的点 $x,y$，答案是环上 $x,y$ 之间的最短距离与 $dist_x+dist_x$ 的最小值。

如果其中一个点是中心点 $N+1$，答案直接取最短路的结果。

先预处理环的前缀和。令 $pre_i=\sum \limits_{j=1}^i A_j$。

令 $d=pre_{max(x,y)-1}-pre_{min(x,y)-1}$，环上两点之间的最短距离就是：

$$
\min(d,C-d)
$$

$dist_i$ 就是从中心点 $N+1$ 出发到点 $i$ 的最短距离。  

直接把 $N+1$ 作为源点，跑一遍 Dijkstra 即可。
 
用邻接表存图，优先队列优化，复杂度 $O(N \log N)$。

对于每个询问 $x,y$：

- 如果 $x=N+1$，输出 $dist_y$
- 如果 $y=N+1$，输出 $dist_x$
- 否则：
  $$
  \text{ans} = \min(d,C-d,dist_x+dist_y)
  $$

Dijkstra 的时间复杂度是 $\Omicron(N \log N)$ 的，每个查询的时间复杂度是 $\Omicron(1)$ 的，总时间复杂度的时间复杂度是 $\Omicron((N+Q) \log N)$ 的。

:::info[code]

```cpp line-numbers
#include<iostream>
#include<cstdio>
#include<queue>
#include<cmath>
using namespace std;
int n,m,t,x,y,w_head[200005];
long long w_ans,a[200005],b[200005],w_dist[200005];
priority_queue<pair<long long,int> > q;
pair<long long,int> w_now;
struct node{
	int w_next,w_to;
	long long w;
}w_edge[800005];
void w_add(int u,int v,long long w)
{
	w_edge[++m]={w_head[u],v,w};
	w_head[u]=m;
}
int main()
{
	scanf("%d %d",&n,&t);
	for(int i=1;i<=n;i++)
	{
		w_dist[i]=1e16;
		scanf("%lld",&a[i]);
		w_add(i,i%n+1,a[i]);
		w_add(i%n+1,i,a[i]);
	}
	for(int i=1;i<=n;i++)
	{
		scanf("%lld",&b[i]);
		w_add(i,n+1,b[i]);
		w_add(n+1,i,b[i]);
	}
	q.push({0,n+1});
	while(!q.empty())
	{
		w_now=q.top();
		q.pop();
		if(w_dist[w_now.second]!=w_now.first)
			continue;
		for(int i=w_head[w_now.second];i;i=w_edge[i].w_next)
		{
			if(w_dist[w_edge[i].w_to]>w_dist[w_now.second]+w_edge[i].w)
			{
				w_dist[w_edge[i].w_to]=w_dist[w_now.second]+w_edge[i].w;
				q.push({w_dist[w_edge[i].w_to],w_edge[i].w_to});
			}
		}
	}
	for(int i=1;i<=n;i++)
		a[i]+=a[i-1];
	while(t--)
	{
		scanf("%d %d",&x,&y);
		if(x==n+1)
			w_ans=w_dist[y];
		else if(y==n+1)
			w_ans=w_dist[x];
		else
		{
			w_ans=a[max(x,y)-1]-a[min(x,y)-1];
			w_ans=min(w_ans,a[n]-w_ans);
			w_ans=min(w_ans,w_dist[x]+w_dist[y]);
		}
		printf("%lld\n",w_ans);
	}
	return 0;
}
```
:::

---

### 题解 8：题解：AT_abc477_e [ABC477E] Wheel Distance

- 作者：MaxBlazeResFire（UID 350880）
- 发布时间：2026-09-29 10:57
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/dyxxdy1i

如果一次询问不经过中心点，则显然我们倍长序列之后前缀和就可以轻松求得这样的最短路。

否则显然一次询问的路径必然形如 $u\rightarrow u_0\rightarrow n+1\rightarrow v_0\rightarrow v$，其中 $u_0,v_0$ 可以等于 $u,v$。仍然取圈上的前缀和，不难发现 $u\rightarrow u_0\rightarrow v$ 的路径长度就是

$$
|s_{u_0}-s_u|+b_{u_0}
$$

你发现绝对值一拆，这不就变成前后缀 $\min$ 了吗？扫两遍就行了。

对每个点求出最小的上述值，询问的答案就是 $f_u+f_v$。复杂度是 $O(n)$。

::::success[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;

#define int long long
#define MAXN 400005
#define INF (int)1e18

int n,q,A[MAXN],B[MAXN],s[MAXN],f[MAXN];

inline int to( int x ){ return x > n ? x - n : x; }

inline void solve(){
	scanf("%lld%lld",&n,&q);
	for( int i = 1 ; i <= n ; i ++ ) scanf("%lld",&A[i]),A[i + n] = A[i],f[i] = INF;
	for( int i = 1 ; i <= n ; i ++ ) scanf("%lld",&B[i]),B[i + n] = B[i];
	for( int i = 1 ; i < 2 * n ; i ++ ) s[i + 1] = s[i] + A[i];
	int minn = INF;
	for( int T = 1 ; T <= 2 * n ; T ++ ){
		minn = min( minn , B[T] - s[T] );
		f[to( T )] = min( f[to( T )] , s[T] + minn );
	}
	minn = INF;
	for( int T = 2 * n ; T >= 1 ; T -- ){
		minn = min( minn , B[T] + s[T] );
		f[to( T )] = min( f[to( T )] , minn - s[T] );
	}
	//f[u] 表示从某点到中心再到 u 的最短距离
	for( int i = 1 ; i <= q ; i ++ ){
		int S,T; scanf("%lld%lld",&S,&T);
		if( S > T ) swap( S , T );
		if( T <= n ){
			int nea = min( { abs( s[S] - s[T] ) , abs( s[S + n] - s[T + n] ) , abs( s[S + n] - s[T] ) , abs( s[S] - s[T + n] ) } );
			printf("%lld\n",min( { nea , f[S] + f[T] , B[S] + f[T] , B[T] + f[S] , B[S] + B[T] } ));
		}
		else{
			printf("%lld\n",min( { B[S] , f[S] } ));
		}
	}
}

signed main(){
	int t = 1;
	while( t -- ) solve();
	return 0;
}
```
::::

---

### 题解 9：题解：AT_abc477_e [ABC477E] Wheel Distance

- 作者：NoctMote（UID 948249）
- 发布时间：2026-09-28 12:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/s2m8jo5b

# [$\color{#ff9a9e}{\text{my}}\ \color{#a18cd1}{\text{ blog}}$](https://www.cnblogs.com/tkm2013/p/23046331)

### 题解

- 前置知识：单源最短路，前缀和。

可以发现，题目给定的图其实就是一个环中间有一个点，如图：

![图.png](https://cdn.luogu.com.cn/upload/image_hosting/r8cvske3.webp)

因此，从一个点到另一个点只有两种方式：

- 经过中间的节点 $n+1$
- 走旁边的弧

所以我们分别求出两种路径取最小值即可。

首先是第一种情况，我们求出从节点 $n+1$ 到其他点的最短路（记为 $dis$），那么对于路径 $s,t$，答案就是 $dis_s+dis_t$。

然后是第二种情况，环上的距离更好求：用一个前缀和统计从 $1$ 出发顺时针走到当前节点的距离，求答案时相减即可。

# [code](https://www.cnblogs.com/tkm2013/p/23046331)

---

### 题解 10：Wheel Distance

- 作者：Zr_Climber（UID 1031718）
- 发布时间：2026-09-26 21:59
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/g6a5pgmf

作出此图，发现点 $N+1$ 连接其余点，具有特殊性，故记此点为 $S$。为方便表述，定义 $d(u,v)$ 为 $u,v$ 之间最短路长度，且每组询问将有两个数 $u,v$。

结合样例一，每组询问将有以下情况：

* 两个点中有一个点是 $S$，记另一点为 $x$。则答案为 $d(S,x)$。
* 两个点都不是 $S$，那么又分为两种情况：

  - 最短路经过 $S$。这将产生 $d(S,u)+d(S,v)$ 的贡献。
  
  - 最短路经过外环。则只要求外环上两点间最短距离，**需要注意有两种走法**。
 
综上，若记 $B_i=\sum_{j=1}^i A_j$，则每组询问的答案是：

$$

\begin{cases}
d(S,u)   & \text{ if } v=S \\
d(S,v)   & \text{ if } u=S \\
\min\{d(S,u)+d(S,v),B_N-|B_{v-1}-B_{u-1}|\}  & \text{ otherwise }
\end{cases}
$$

结合上式，现只需以 $S$ 为源点跑最短路即可。

若采用 Dijkstra，则总时间复杂度是 $O(N \log N + Q)$。

[赛时记录](https://atcoder.jp/contests/abc477/submissions/79531472)
::::info[题外]
![](https://tetrio.wiki.gg/images/Messy.png?803f1c&format=original)
::::

---

### 题解 11：题解：AT_abc477_e [ABC477E] Wheel Distance

- 作者：Debug618（UID 558147）
- 发布时间：2026-09-28 08:08
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/500auf2n

本文中，题目给的 $n+1$ 号点被称作 $t$，所有 $n+1$ 号点都**不指代** $t$。

---

一种有点麻烦的线性做法。

## 思路

显然如果直接建图，每次暴力跑 dij 会 T 飞。

可以考虑最短路径会长什么样。

设起点为 $x$，终点为 $y$，钦定 $x<y$，则：

- $y=t$ 时，可以从 $x$ 走到某个点 $p$，然后从 $p$ 走到 $t$。
- $y\not=t$ 时，有两种不同的方案：
- - 从 $x$ 走环上的边到 $y$。可以选择两个方向。
- - 从 $x$ 沿环路到某个点 $p$，再到 $t$，然后到某个点 $q$，最后沿环路从 $q$ 到 $y$。

可以证明，一条最短路径一定不会经过两次 $t$，因为在经过 $t$ 时，下一步可以走到任意节点，所以可以第一次经过 $t$ 后直接走到某个多次经过 $t$ 的方案的最短路径中，最后一次从 $t$ 走出去的点，中间可以省掉许多条边。

由于是环上问题，所以断环为链（这里我将 $n$ 和 $1$ 断开。注意，$n$ 到 $1$ 的边是保留的，只是实际上 $n$ 连向了 $n+1$）并将 $a,b$ 倍长。这里我倍长到原本的三倍而非通常的两倍，可能更好处理一些（原因后面讲）。

设 $s_i=\sum\limits_{j=1}^i a_i$。

先考虑 $y\not=t$ 的情况。

如果只走环路，那么最短路长度为 $\min(s_{y-1}-s_{x-1},s_{x+n-1}-s_{y-1})$，即从 $x$ 直接往右边走到 $y$，或 $x$ 向左边走，跨过被断开的边走到 $y$（相当于从 $x+n$ 走到 $y$）。（这里 $-~1$ 是因为节点 $x$ 前面的边实际上是第 $x-1$ 条边）。

如果前后各走一段环路，中间走一次 $t$，假设顺序为 $x\rightarrow p\rightarrow t\rightarrow q\rightarrow y$，则最短路长度 $d=|s_{p-1}-s_{x-1}|+b_p+b_q+|s_{q-1}-s_{y-1}|$。这里有个绝对值不太好算，那么可以考虑拆开绝对值，分类讨论。

当 $s_{x-1}\le s_{p-1},s_{y-1}\le s_{q-1}$ 时：

$$
d=s_{p-1}-s_{x-1}+b_p+b_q+s_{q-1}-s_{y-1}
$$

整理一下得到：

$$
d=(b_p+s_{p-1})+(b_q+s_{q-1})-s_{x-1}-s_{y-1}
$$

如果是其他情况，例如 $s_{x-1}>s_{p-1},s_{y-1}\le s_{q-1}$，和刚刚的式子不一样的仅仅是 $s_{p-1}$ 和 $s_{x-1}$ 前面的符号，即：

$$
d=(b_p-s_{p-1})+(b_q+s_{q-1})+s_{x-1}-s_{y-1}
$$

由于 $x,y$ 给定，所以后面的 $s_{x-1}$ 和 $s_{y-1}$ 是常数，那么只要考虑前面部分的最小值。又因为 $p,q$ 互相独立，实际上只要求出 $b_p-s_{p-1}$、$b_p+s_{p-1}$ 这两个式子的最小值即可。

于是可以预处理出：

$$
pre_i=\min_{j=2}^i (b_j-s_{j-1})\\
suf_i=\min_{j=i}^{3n-1} (b_j+s_{j-1})\\
$$

（$pre$ 只预处理到 $2$ 和 $suf$ 只预处理到 $3n-1$ 的原因后面再讲）

这样，可以通过 $pre_x$ 直接得到 $s_{p-1}\ge s_{x-1}$ 时，$b_p-s_{p-1}$ 的最小值（因为边权为正，所以 $s$ 单调递增，下标大小关系可以直接得到 $s$ 对应元素大小关系）。

同理，查询 $suf_x$ 可以得到 $s_{x-1}\ge s_{p-1}$ 时，$b_p+s_{p-1}$ 的最小值。得到的这两个值刚好对应了刚才分讨时，我们需要求出的结果（$b_p-s_{p-1}$、$b_p+s_{p-1}$）。（这里都取等对结果是没有影响的，总有一个最优解会被覆盖）

由于 $p$ 可能在 $x$ 左边、$q$ 可能在 $y$ 右边，所以需要将数组倍长到三倍，这样让 $x,y$ 处于中间的一块，就能很方便地处理左右同时跨过断开的边的情况了。

::::info[pre 只预处理到 $2$ 和 $suf$ 只预处理到 $3n-1$ 的原因]

$pre_1$ 永远也不会成为更优的最小值，因为即使最左边的 $x$（即 $x=n+1$）走到 $1$ 也相当于在原图从 $1$ 走回了 $1$，多绕了一圈，显然是不优的。$suf$ 只预处理到 $3n-1$ 同理。

::::

那么就可以讨论 $p,q$ 分别相对 $x,y$ 在左还是右的四个不同情况，用查询到的最小值加上后面的常数 $s_{x-1}$ 和 $s_{y-1}$（注意符号要和讨论的情况对应），$\min$ 上只走环路的情况，就能得到最短路长度了。

还剩下一个 $y=t$ 的情况。假设路径为 $x\rightarrow p\rightarrow t$，这时最短路径长度为 $|s_{p-1}-s_{x-1}|+b_p$，和刚刚差不多，分讨 $p$ 相对 $x$ 在左还是右两种情况即可。

预处理只需要前后缀最小值，时空复杂度都是 $O(n)$。查询 $O(1)$，总共 $O(n+q)$。~~毫无意义的时空复杂度分析~~

写得可能有点抽象，或许自己画画图理解一下好点？~~我不画绝对不是因为我懒得画~~

::::info[Code]

```cpp
#include <bits/stdc++.h>
using namespace std; 

int main () {
	
	// freopen("std.in", "r", stdin); 
	// freopen("std.out", "w", stdout); 
	
	ios::sync_with_stdio(false); 
	cin.tie(nullptr); 
	
	int n, q, x, y; 
	cin >> n >> q; 
	vector<long long> sums(n * 3 + 1); 
	vector<int> a(n * 3 + 1); 
	for (int i = 1; i <= n; i++) {
		cin >> sums[i]; 
		sums[n + i] = sums[(n << 1) + i] = sums[i]; // 三倍倍长
	}
	for (int i = 1; i <= n; i++) {
		cin >> a[i]; 
		a[n + i] = a[(n << 1) + i] = a[i]; 
	}
	for (int i = 1; i <= n * 3; i++) sums[i] += sums[i - 1]; 
	vector<long long> pre(n * 3 + 1), suf(n * 3 + 2); 
	pre[0] = suf[n * 3] = 4e18; 
	for (int i = 1; i < n * 3; i++) pre[i] = min(a[i + 1] - sums[i], pre[i - 1]); 
	// 这边下标写的 i+1 和 i 而非题解里写得 i 和 i-1，
	// 实际上是将 pre 和题解里说的偏移一格，因为之后我的写法这样预处理比较方便。suf 同理。
	for (int i = n * 3 - 1; i; i--) suf[i] = min(a[i + 1] + sums[i], suf[i + 1]); 
	while (q--) {
		cin >> x >> y; 
		if (x == n + 1) swap(x, y); 
		if (y == n + 1) {
			// 加上 n - 1，把 x 移到倍长数组中间的一段。
			// 由于式子中 x 都要 - 1，就直接 - 1 了
			x += n - 1; 
			// 分讨 p 在 x 左边还是右边
			long long prex = pre[x], sufx = suf[x]; 
			cout << min(prex + sums[x], sufx - sums[x]) << '\n'; 
		} else {
			if (x > y) swap(x, y); x += n - 1; y += n - 1; 
			// 分讨 p q 和 x y 的相对方位
			long long prex = pre[x], prey = pre[y], sufx = suf[x], sufy = suf[y]; 
			cout << min({prex + sums[x] + prey + sums[y], sufx - sums[x] + prey + sums[y], 
					prex + sums[x] + sufy - sums[y], sufx - sums[x] + sufy - sums[y], sums[x + n] - sums[y], sums[y] - sums[x]}) << '\n'; 
		}
	}
	return 0; 
}

```

::::

## 闲话

怎么又是一场 shit E + 板子 F 啊（悲），被 E 肘飞了~~可能是我的线性做法有点 shit~~。

---

### 题解 12：题解：AT_abc477_e [ABC477E] Wheel Distance

- 作者：WASETL（UID 1367045）
- 发布时间：2026-09-28 08:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/fjdxwy66

其实问题可以线性时间复杂度内解决。

我们记 $u$ 到 $N + 1$ 的距离为 $dis(u)$。记 $S_i =
\sum_{j = 1}^i a_i$。计算取以下四种情况的最小值。分别考虑路径上在 $N + 1$ 之前的点与 $u$ 的位置关系，以及路径的方向为顺时针或逆时针。

- $\min\limits_{i = 1}^u B_i + S_{u - 1} - S_{i - 1}$
- $\min\limits_{i = 1}^u B_i + S_N - S_{u - 1} + S_{i - 1}$
- $\min\limits_{i = u}^N B_i + S_{i - 1} - S_{u - 1}$
- $\min\limits_{i = u}^N B_i + S_N - S_{i - 1} + S_{u - 1}$

$O(N)$ 预处理四个前缀或后缀最小值数组即可 $O(1)$ 计算 $dis(u)$。

计算 $S$ 到 $T$ 的最短路时。可以分经过和不经过 $N + 1$ 考虑。不经过的话，那么最短路就是 $\min \{S_{T - 1} - S_{S - 1}， S_{S - 1} + S_N - S_{T - 1}\}$。如果经过 $N + 1$，则最短路为 $dis(S) + dis(T)$。两种情况取最小值即可。总时间复杂度 $O(N + Q)$。

::::success[代码]
```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 2e5 + 7;
typedef long long ll;
int n, q;
ll a[N], b[N], S[N], Sa[N], S1[N], S2[N], S3[N];
ll dis0(int x) {
	if(x == n + 1) return 0;
	ll val = S[x] - Sa[x - 1];
	val = min(val, Sa[x - 1] + S1[x]);
	val = min(val, Sa[x - 1] + S2[x]);
	val = min(val, Sa[n] - Sa[x - 1] + S3[x]);
	return val;
}
int main() {
	ios :: sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
	cin >> n >> q;
	for(int i = 1; i <= n; i ++) cin >> a[i], Sa[i] = Sa[i - 1] + a[i];
	for(int i = 1; i <= n; i ++) cin >> b[i];
	S[n + 1] = S1[n + 1] = 1e16;
	for(int i = n; i; i --) {
		S[i] = min(S[i + 1], Sa[i - 1] + b[i]);
		S1[i] = min(S1[i + 1], Sa[n] - Sa[i - 1] + b[i]);
	}
	S2[0] = S3[0] = 1e16;
	for(int i = 1; i <= n; i ++) {
		S2[i] = min(S2[i - 1], b[i] - Sa[i - 1]);
		S3[i] = min(S3[i - 1], Sa[i - 1] + b[i]);	
	}
	while(q --) {
		int s, t; cin >> s >> t;
		ll ans = dis0(s) + dis0(t);
		if(t == n + 1) {
			cout << ans << '\n';
			continue;
		}
		ans = min(ans, Sa[t - 1] - Sa[s - 1]);
		ans = min(ans, Sa[s - 1] + Sa[n] - Sa[t - 1]);
		cout << ans << '\n';
	}
	return 0;
}
```
::::

---

### 题解 13：题解：AT_abc477_e [ABC477E] Wheel Distance

- 作者：Sjdjcook（UID 1082433）
- 发布时间：2026-09-28 07:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8sdso60t

## 题意

给你一个 $n+1$ 个点的图，图的形状为 $n+1$ 在中间其他 $n$ 个点在外面围一圈的轮图，外围每个点 $i$ 向 $i \bmod n + 1$ 连一条边，每个点向 $n+1$ 连一条边，所有边带权。

给出若干询问，你需要回答图上两个点之间的最短路径。

因为本题图的特殊性，考虑每个点到达另一个点只可能经过 $n+1$ 或不经过 $n+1$，对于前者可以预处理环上路径前缀和 $O(1)$ 回答，对于后者可以以 $n+1$ 为起点跑一边单源最短路，对于路径 $[S,T]$ 经过 $n+1$ 的贡献就是 $dis_{T}+dis_{S}$，与前者取一个最小值即可。

$n,m,q$ 同阶，主要复杂度在于 dij，约为 $O(n\log n)$。

Code：

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define N 500010
const ll INF=1e18;
int n, q;
ll A[N], B[N];
vector<pair<int, ll>> adj[N];
ll distC[N];
ll pos[N];
ll total;
ll ring_dist(int u,int v){
    ll d1=(pos[u]>pos[v])?pos[u]-pos[v]:pos[v]-pos[u];
    ll d2=total-d1;
    return min(d1,d2);
}
int main(){
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin>>n>>q;
    for(int i=1;i<=n;i++) cin>>A[i];
    for(int i=1;i<=n;i++) cin>>B[i];
    for(int i=1;i<=n;i++){
        int u=i;
        int v=i%n+1;
        ll w=A[i];
        adj[u].push_back({v,w});
        adj[v].push_back({u,w});
        adj[u].push_back({n+1,B[i]});
        adj[n+1].push_back({u,B[i]});
    }
    for(int i=1;i<=n+1;i++) distC[i]=INF;
priority_queue<pair<ll,int>,vector<pair<ll,int>>,greater<pair<ll, int>>> pq;
    distC[n+1]=0;
    pq.push({0,n+1});
    while(!pq.empty()){
        auto [d,u]=pq.top();
        pq.pop();
        if(d!=distC[u]) continue;
        for(auto [v,w]:adj[u]){
            if(distC[v]>d+w){
                distC[v]=d+w;
                pq.push({distC[v],v});
            }
        }
    }
    pos[1]=0;
    for(int i=1;i<n;i++){
        pos[i+1]=pos[i]+A[i];
    }
    total=pos[n]+A[n];
    while(q--){
        int S,T;
        cin>>S>>T;
        ll ans;
        if(S==n+1){
            ans=distC[T];
        }else if(T==n+1){
            ans=distC[S];
        }else{
            ll d_ring=ring_dist(S, T);
            ll d_center=distC[S]+distC[T];
            ans=min(d_ring,d_center);
        }
        cout<<ans<<'\n';
    }
}
```

---

### 题解 14：ABC477E

- 作者：signed_long_long（UID 741314）
- 发布时间：2026-09-26 21:32
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/h5gc6h8m

题目给出的图跟个轮胎一样，所以下文中把点 $n+1$ 称作中心点。而不难发现从 $S$ 到 $T$ 最多只会去一次中心点。

:::info[证明]
说不明白，看图片：

![](https://cdn.luogu.com.cn/upload/image_hosting/4gf36hob.webp)

蓝色路径一定比红色路径短（红色路径多绕了一圈）。
:::

那么，我们可以枚举 $i,j$ 作为去中间的“跳板”，答案就是最小的 $dis_{S,i}+b_i+dis_{T,j}+b_j$。同时枚举这两个的时间复杂度是 $O(n^2q)$ 的。

不难发现，上面的式子可以把左边两项和右边两项拆开，各自找到最小值在加在一起，时间复杂度 $O(nq)$。

发现 $dis_{x,y}+b_y$ 的最小值就是从点 $x$ 到中心点的最短路。因为是无向边，路径可逆，那么我们可以在最开始的时候从中心点跑最短路，中心点到各个点的最短路就是各个点到中心的最短路。这样可以做到 $O(1)$ 的查询。最后记得跟直接走，不过中心点的路径长度比较一下，就是答案。时间复杂度 $O(n \log n+q)$。

:::success[代码]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=5e5+10;
struct edge{int v,w;};
vector<edge>g[N];
int n,Q;
int a[N],b[N];
int s[N];
int dis[N];
bool operator <(edge a,edge b){return a.w>b.w;} 
priority_queue<edge>q;
int vis[N];
int ds(int x,int y){
	if(x==n+1||y==n+1) return 1e18;
	if(x>y) swap(x,y);
	return min(s[y]-s[x],s[x+n]-s[y]);
}
signed main(){
	cin>>n>>Q;
	for(int i=1;i<=n;i++){
		cin>>a[i];
		int j=i%n+1;
		g[i].push_back({j,a[i]});
		g[j].push_back({i,a[i]});
	}
	for(int i=1;i<=2*n;i++){
		s[i+1]=s[i]+a[(i-1)%n+1];
	}
	for(int i=1;i<=n;i++) {
		cin>>b[i];
		g[i].push_back({n+1,b[i]});
		g[n+1].push_back({i,b[i]});
	}
  //------dijkstra------
	memset(dis,0x3f,sizeof dis);
	dis[n+1]=0;
	q.push({n+1,0});
	while(!q.empty()){
		int u=q.top().v;
		q.pop();
		if(vis[u]) continue;
		vis[u]=1;
		for(auto t:g[u]){
			if(dis[t.v]>dis[u]+t.w){
				dis[t.v]=dis[u]+t.w;
				q.push({t.v,dis[t.v]});
			}
		}
	}
  //----------
	while(Q--){
		int l,r;
		cin>>l>>r;
		cout<<min(ds(l,r),dis[l]+dis[r])<<"\n";
	}
	return 0;
} 
```
:::

---

### 题解 15：ABC477E solution

- 作者：firefly_szy（UID 1386224）
- 发布时间：2026-09-27 13:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ogkq5eu1

糖题，早知道先开 E 了。
## 思路

我们称第 $n+1$ 个点为中心点。

容易发现，询问有两种情况。

- $s$ 或 $t$ 是中心点：  
 答案就是从中心点到另一个点的最短路长度。
- $s,t$ 都不在中心：
  - 经过中心：$s \to$ 中心 $\to t$。
  - 不经过中心：环上较短弧长。
    
考虑以中心为源点跑一次 Dijkstra，点 $i$ 到中心的最短距离 `dis[i]`。这样两种情况都统一了。

对于第二种情况，额外记录环上的前缀和，取较小值即为答案。

## 代码

::::success[code]
```cpp
// code by Umbrella.
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define rep(i,l,r) for(int i=(l);i<=(r);i++)
#define per(i,r,l) for(int i=(r);i>=(l);i--)
#define pii pair<int,int>
#define fir first
#define sec second
#define pb push_back
namespace Umbrella{
	const int inf=1e18;
	int n,q;
	vector<pii> e[200005];
	int dis[200005];
	int h[200005];
	void dijkstra(){
		rep(i,1,n+1) dis[i]=inf;
		priority_queue<pii,vector<pii>,greater<pii> > pq;
		dis[n+1]=0;
		pq.push({0,n+1});
		while(pq.size()){
			auto [d,u]=pq.top();
			pq.pop();
			if(d!=dis[u]) continue;
			for(auto [v,w]:e[u]){
				if(dis[v]>d+w){
					dis[v]=d+w;
					pq.push({dis[v],v});
				}
			}
		}
	}
	int sum;
	inline void solve(){
		cin>>n>>q;
		int pre=0;
		rep(i,1,n){
			int x; cin>>x;
			h[i]=pre;
			pre+=x;
			sum=pre;
			e[i].pb({(i%n)+1,x});
			e[(i%n)+1].pb({i,x});
		}
		rep(i,1,n){
			int x; cin>>x;
			e[i].pb({n+1,x});
			e[n+1].pb({i,x});
		}
		dijkstra();
		while(q--){
			int s,t; cin>>s>>t;
			if(t==n+1){
				cout<<dis[s]<<'\n';
			}else{
				cout<<min(dis[s]+dis[t],min(h[t]-h[s],sum-(h[t]-h[s])))<<'\n';
			}
		}
	}
}
signed main(){
//	freopen(".in","r",stdin);
//	freopen(".out","w",stdout);
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int _T=1;
//	cin>>_T;
	while(_T--){
		Umbrella::solve();
	}
	return 0;
}
```
::::

---

### 题解 16：ABC477E Dijkstra+环上前缀和+分类讨论

- 作者：cspjtos（UID 1772394）
- 发布时间：2026-09-27 17:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8fdvu834

## 背景

看到题想到 Dijkstra，分类讨论后却忘了可以直接跑最短路，于是有半个小时想偏了……还有救吗？

更多背景见[这里](https://www.luogu.com.cn/article/jecidffk)。

本题解适合想要保留部分独立思考的选手。

本题解适合想要保留部分独立思考的选手。再推出写法 V3 的后一天，我推出了 V4。这是我的折叠框写法 V4。


## 正文

:::info[Question 1]
题目要求求最短路，但询问量很大，所以必然要预处理。

然而全源最短路和单源最短路都无法直接解决问题，怎么办？
:::

:::warning[Hint 1 观察]
尝试把样例一的图画出来，然后考虑询问有哪些情况。
:::

:::success[Solution 1]
画出来会发现这是一个轮形图。在图上选两个点，无非两种情况：

- 一个中心顶点和一个外圈顶点；
- 两个外圈顶点。
:::

:::info[Question 2]
分类讨论完之后，怎么分别求这两种情况的答案？
:::

:::warning[Hint 2 分析]
全源最短路的时间和空间复杂度都不允许，所以考虑单源最短路。

有哪种情况可以直接求解吗？
:::

:::success[Solution 2]
一个中心顶点和一个外圈顶点的情况，可以通过跑一次 Dijkstra，预处理出中心顶点到任意外圈顶点的距离，直接求解。
:::

:::info[Question 3]
另一种情况，也就是两个外圈顶点之间的最短距离，怎么求？
:::

:::warning[Hint 3 计算]
再次分类讨论。
:::

:::success[Solution 3]
![](https://cdn.luogu.com.cn/upload/image_hosting/op3ms6kv.webp)

从 $A$ 到 $B$ 只有三种走法：

- 环上顺时针从 $A$ 走到 $B$；
- 环上逆时针从 $A$ 走到 $B$；
- 先从 $A$ 到中心顶点，再从中心顶点到 $B$。

发现前两种可以用环上前缀和，最后一种直接用前面 Dikstra 求的结论就好。
:::


## 实现

:::warning[实现细节]
环上前缀和直接写 `qzh[i+1] = qzh[i] + d;` 就行，不需要任何偏移。另一个方向用环总权值 $sum$ 减一下即可。

另外：不开 long long 见祖宗。
:::

:::success[AC Code]
这份代码把考场写的 `#define int long long` 改掉了。

```cpp
#include<iostream>
#include<queue>
#include<cstring>
#define LL long long
#define F(i,k,n) for(int i=(k);i<=(n);++i)
#define RF(i,k,n) for(int i=(k);i>=(n);--i)
using namespace std;
int a[200005];
int b[200005];
LL dis[200005];
struct node{
	int v;
	int d;
};
vector<node>mp[200005];
LL qzh[200005];
signed main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	int n,q;
	cin>>n>>q;
	priority_queue<pair<LL,int>,
	vector<pair<LL,int>>,greater<pair<LL,int>>>hq;
	LL sum=0;
	F(i,1,n){
		int d;
		cin>>d;
		sum+=d;
		qzh[i+1]=qzh[i]+d;
		mp[i].push_back({i%n+1,d});
		mp[i%n+1].push_back({i,d});
	}
	F(i,1,n){
		int d;
		cin>>d;
		mp[n+1].push_back({i,d});
		mp[i].push_back({n+1,d});
	}
	memset(dis,0x3f,sizeof(dis));
	dis[n+1]=0;
	hq.push({0,n+1});
	while(!hq.empty()){
		if(hq.top().first!=dis[hq.top().second]){
			hq.pop();
			continue;
		}
		int x=hq.top().second;
		hq.pop();
		for(auto it:mp[x]){
			if(dis[it.v]>dis[x]+it.d){
				dis[it.v]=dis[x]+it.d;
				hq.push({dis[it.v],it.v});
			}
		}
	}
	/*F(i,1,n){
		cout<<i<<' '<<dis[i]<<'\n';
	}*/
	while(q--){
		int s,t;
		cin>>s>>t;
		if(t==n+1){
			cout<<dis[s]<<'\n';
		}else{
			LL minn=dis[s]+dis[t];
			LL as=abs(qzh[t]-qzh[s]);
			minn=min(minn,min(as,sum-as));
			cout<<minn<<'\n';
		}
	}
	return 0;
}
/*
5 3
1 3 4 2 5
5 2 4 3 7
2 5
5 6
1 4

*/
```

[考场 define 提交记录](https://atcoder.jp/contests/abc477/submissions/79560377)

[考后修改提交记录](https://atcoder.jp/contests/abc477/submissions/79584889)
:::

---

## 附记

预期难度：中位绿（最短路 + 分类讨论 + 环上前缀和）。

AI：本文部分 LaTeX 和语言经过 DeepSleep 处理。

---

### 题解 17：题解：AT_abc477_e [ABC477E] Wheel Distance

- 作者：hlb44（UID 1027430）
- 发布时间：2026-09-28 22:17
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/2dkmfu9s

思考发现图中任意两点 $s$ 和 $t$ 之间的路径只有以下几种可能：
1. **不经过圆心**：只沿着圆环走。圆环上两点有顺时针和逆时针两条弧，取较短的那条即可。
2. **经过圆心**：从 $s$ 走到圆心，再从圆心走到 $t$。距离为 $B_s + B_t$。
3. **混合路径**：先从 $s$ 沿圆环走到某个站点 $u$，再从 $u$ 走到圆心，最后从圆心走到 $t$。或者反过来，先从 $s$ 走到圆心，再从圆心走到某个站点 $v$，最后沿圆环走到 $t$。

实际上，最后一种情况始终最劣，可以排除。读者可以自己画图理解。

### 预处理

为了快速计算圆环上的距离，我们定义：

- $P_i$：从站点 $1$ 沿顺时针到站点 $i$ 的距离（$P_1 = 0$）。则圆环总长 $W = P_N + A_N$。
- 圆环上两点 $s$ 和 $t$ 的顺时针距离为 $|P_s - P_t|$，逆时针距离为 $W - |P_s - P_t|$，取两者较小值即为纯圆环路径的距离。

我们可以预处理出两个数组：

- `pre[i]`：从站点 $1$ 到站点 $i$ 的某个最优 $u$ 的 $B_u - P_u$ 的最小值。
- `suf[i]`：从站点 $i$ 到站点 $N$ 的某个最优 $u$ 的 $B_u + P_u$ 的最小值。

因此，对于任意站点 $s$，从 $s$ 出发经圆心到 $N+1$ 的最短距离为

$$g[s] = \min\left( \min_{u \ge s} (B_u - P_u) + P_s,\ \min_{u \le s} (B_u + P_u) - P_s \right)$$

其中第一项对应 $u$ 在 $s$ 的顺时针方向（$u \ge s$），第二项对应 $u$ 在 $s$ 的逆时针方向（$u \le s$）。为了处理环形，我们断环成链，将数组复制一倍。

最终，对于询问 $s, t$：

- 如果 $t = N+1$，答案就是 $g[s]$。
- 否则，答案就是 $\min(\text{cal}(s, t),\ g[s] + B_t)$。

其中，$\text{cal}(s, t)$ 表示 $s$ 到 $t$ 的纯圆环距离。

## 代码实现

```cpp
#include<bits/stdc++.h>
using namespace std;
#define fo(i,begin,end) for(int i=begin;i<=end;++i)
#define ll long long
const int N=2e5+5;
const ll INF=4e18;
int n,q,s,t;
ll a[N],b[N],p[N],f[N],x[N*2],v[N*2],pre[N*2],suf[N*2],suf2[N];
int main() {
    ios::sync_with_stdio(0);
    cin.tie(0), cout.tie(0);
    cin>>n>>q,p[1]=0;
    fo(i,1,n) cin>>a[i];
    fo(i,1,n) cin>>b[i];
    fo(i,2,n) p[i]=p[i-1]+a[i-1];
    ll w=p[n]+a[n];
    fo(i,1,n) x[i]=p[i],v[i]=b[i];
    fo(i,1,n) x[i+n]=p[i]+w,v[i+n]=b[i];
    pre[1]=v[1]-x[1];
    fo(i,2,2*n) pre[i]=min(pre[i-1],v[i]-x[i]);
    suf[2*n]=v[2*n]+x[2*n];
    for(int i=2*n-1; i>=1; --i) suf[i]=min(suf[i+1],v[i]+x[i]);
    suf2[n+1]=INF;
    for(int i=n; i>=1; --i) suf2[i]=min(suf2[i+1],v[i]-x[i]);
    fo(i,1,n) f[i]=min({pre[i]+x[i], suf[i]-x[i], x[i]+w+suf2[i+1]});
    while(q--) {
        cin>>s>>t;
        if(t==n+1) {cout<<f[s]<<"\n";continue;}
        ll d=llabs(p[s]-p[t]);
        d=min(d,w-d);
        cout<<min(d,f[s]+f[t])<<"\n";
    }
    return 0;
}
```

---

### 题解 18：AT_abc477_e Wheel Distance 题解

- 作者：Mr_RedStone（UID 766436）
- 发布时间：2026-09-27 10:05
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/b91mar9s

## 思路

~~题有点糖。~~

显然是一道最短路题。观察发现题目给的图具有良好的性质：该图由一个 $1\sim n$ 构成的环，与 $n$ 条连向 $n+1$ 的边构成。

这说明对于 $S<T,S\neq n+1,T\neq n+1$，只有以下两种路径：

1. 不经过 $n+1$，仅走环。
2. 经过 $n+1$ 中转。

于是可以想到处理出以 $n+1$ 为源点的单源最短路，然后对于 $S,T$ 直接比较这两种路径的长度，取最小值输出。

对于环上路径的处理，预处理出 $A$ 的前缀和 $s$，则走环的最短路为 `min(s[T-1]-s[S-1],n-(s[T-1]-s[S-1]))`。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
const int NR=2e5+5;
int n,q;
int a[NR],b[NR];
long long s[NR];
struct Edge{
	int v,w;
};
vector<Edge> g[NR];
long long dis[NR];
bool vis[NR];
struct Node{
	int x;
	long long d;
	friend bool operator <(const Node& a,const Node& b){
		return a.d>b.d;
	}
};
void dj(){
	memset(dis,0x3f,sizeof(dis));
	dis[n+1]=0;
	priority_queue<Node> q;
	q.push({n+1,0});
	while(!q.empty()){
		auto [x,d]=q.top();
		q.pop();
		if(vis[x]) continue;
		vis[x]=1;
		for(auto [y,w]:g[x]){
			if(dis[x]+w<dis[y]){
				dis[y]=dis[x]+w;
				q.push({y,dis[y]});
			}
		}
	}
}
int main(){
	scanf("%d %d",&n,&q);
	for(int i=1;i<=n;i++){
		scanf("%d",&a[i]);
		s[i]=s[i-1]+a[i];
	}
	for(int i=1;i<=n;i++){
		scanf("%d",&b[i]);
	}
	for(int i=1;i<=n;i++){
		g[i].push_back({n+1,b[i]});
		g[n+1].push_back({i,b[i]});
		int t=(i==n?1:i+1);
		g[i].push_back({t,a[i]});
		g[t].push_back({i,a[i]});
	}
	dj();
	while(q--){
		int x,y;
		scanf("%d %d",&x,&y);
		if(y==n+1) printf("%lld\n",dis[x]);
		else{
			long long lcz=s[y-1]-s[x-1];
			printf("%lld\n",min({lcz,s[n]-lcz,dis[x]+dis[y]}));
		}
	}
	return 0;
}
```

---

### 题解 19：题解：AT_abc477_e [ABC477E] Wheel Distance

- 作者：Tiger_Rory（UID 680295）
- 发布时间：2026-09-28 11:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/74kl6sbn

容易发现 $S$ 到 $T$ 可能的最短路径很少，直接考虑最短路径的组成：

- 若 $S\ne n+1$ 且 $T \ne n+1$，可以只走 $A$ 序列表示的环，这样只有两种路径，取其中小的那条即可。前缀和预处理就能直接算。
- 可以先从 $S$ 走到 $n+1$，再走到 $T$，直接从 $n+1$ 往其他点连边，再把 $i$ 和 $i \bmod n + 1$ 连边，以 $n+1$ 为起点对每个点跑单源最短路，求出 $n+1$ 到 $S,T$ 的最短路径 $dis_S,dis_T$，答案就是 $dis_S+dis_T$。

若需要讨论两种情况，取答案小的那种即可。

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
template<typename Ty> inline void rd(Ty &x) {
    char c = getchar(); x = 0; Ty b = 1;
    for(; !isdigit(c); c = getchar()) if(c == '-') b = -1;
    for(; isdigit(c); x = (x << 3) + (x << 1) + c - '0', c = getchar());
    return x *= b, void();
}
template<typename Ty> inline void wt(Ty x) {
    static int top = 0, sk[70]; if(x < 0) putchar('-'), x = -x;
    do { sk[++top] = x % 10, x /= 10; } while(x);
    while(top) putchar(sk[top--] ^ 48); return;
}
const int N = 2e5 + 5;
int n, q, a[N], b[N], pre[N], S, T, d[N]; 
struct node {
    int dis, id; 
    bool operator < (const node &rhs) const {
        return dis > rhs.dis;
    }
};
vector< pair<int, int> > g[N];
priority_queue<node> qu;
int vis[N];
void dij(int s) {
    memset(d, 0x3f, sizeof(d)); 
    qu.push({0, s}); d[s] = 0;
    while(!qu.empty()) {
        int pos = qu.top().id; qu.pop(); 
        if(vis[pos]) continue; 
        vis[pos] = 1;
        for(auto [i, w] : g[pos]) {
            if(i == pos) continue; 
            if(d[i] > d[pos] + w) {
                d[i] = d[pos] + w; 
                qu.push({d[i], i}); 
            }
        }
    } 
    return; 
}
signed main() {
    rd(n), rd(q); 
    for(int i = 1; i <= n; i++) 
        rd(a[i]), 
        pre[i] = pre[i - 1] + a[i], 
        g[i].push_back({i % n + 1, a[i]}), g[i % n + 1].push_back({i, a[i]});  
    for(int i = 1; i <= n; i++) 
        rd(b[i]), 
        g[n + 1].push_back({i, b[i]}); 
    dij(n + 1); 
    while(q--) {
        rd(S), rd(T); 
        int ans = 0x3f3f3f3f3f3f3f3f;
        if(T <= n) ans = pre[T - 1] - pre[S - 1], ans = min(ans, pre[n] - ans); 
        ans = min(ans, d[S] + d[T]);  
        wt(ans), putchar('\n'); 
    }
    return 0;
}
```

---

### 题解 20：题解：AT_abc477_e [ABC477E] Wheel Distance

- 作者：Nake_fu（UID 727172）
- 发布时间：2026-09-28 10:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/x1iqd4z5

这道题在这个位置上，算得上是比较简单的，题意比较好理解，这里不过多赘述。

# 思路

对于普通的图来说，双源最短路应该只能用 $Floyd$ 算法，但是时间复杂度是 $O(n^3)$ 的。

所以考虑这个题的特殊性质，这是一个环，并且环上每个点顺次相接，都与 $N+1$ 这个点连接。

下文中，我会将 $N+1$ 这个点用**原点**代述。

我们考虑将两点之间的最短路分成两部分，一部分是**经过原点**的路径，另一部分是**不经过原点**的路径。

对于经过原点的路径，我们来思考一下，是否存在两点间的最短路会多次经过原点。显然不可能，因为这样会多算其他点到原点的代价和一些不必要的不经过原点的路径。所以我们只需要处理出来原点到其他点的单源最短路就行。

那么是否所有最短路都经过原点呢？显然不是的。一定存在**完全不经过原点**的路径，对于这一部分，我们考虑分类为**顺时针跑**和**逆时针跑**两种情况，我们用前缀和来处理就行。

最后只需要将上述三部分情况取最小值就行了。

# [ACcode](https://atcoder.jp/contests/abc477/submissions/79554010)

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
typedef long long ll;
const int N=4e5+10;
const ll INF=1e18;
int n,q;
int a[N],b[N];
vector<pair<int,int>> e[N];
ll dis[N];
int sum[N]; 
bool vis[N];
priority_queue<pair<ll,int>,vector<pair<ll,int>>,greater<>>p;
void dij()
{
    for(int i=1;i<=n;i++) dis[i]=INF;
    for(int i=1;i<=n;i++) vis[i]=0;
    dis[n+1]=0;
    p.emplace(0,n+1);
    while(!p.empty())
    {
        auto [d,u]=p.top();
        p.pop();
        if(vis[u]) continue;
        vis[u]=1;
        for(auto [v,w]:e[u])
        {
            if(dis[v]>d+w)
            {
                dis[v]=d+w;
                p.emplace(dis[v],v);
            }
        }
    }
}
signed main()
{
    cin>>n>>q;
    for(int i=1;i<=n;i++) cin>>a[i];
    for(int i=1;i<=n;i++) cin>>b[i];
    for(int i=1;i<=n;i++)
    {
        int j=i%n+1;
        e[i].emplace_back(j,a[i]);
        e[j].emplace_back(i,a[i]);
    }
    for(int i=1;i<=n;i++)
    {
        e[i].emplace_back(n+1,b[i]);
        e[n+1].emplace_back(i,b[i]);
    }
    dij();
    sum[0]=0;
    for(int i=1;i<=n;i++) sum[i]=sum[i-1]+a[i];
    ll total=sum[n];
    while(q--)
    {
        int s,t;
        cin>>s>>t;
        if(t==n+1)
        {
            cout<<dis[s]<<endl;
        }
        else
        {
            ll d1=sum[t-1]-sum[s-1];
            ll d2=total-d1;
            ll num=dis[s]+dis[t];
            ll ans=min({d1,d2,num});
            cout<<ans<<endl;
        }
    }
    return 0;
}

```

---

### 题解 21：abc477e

- 作者：zcEscortJ（UID 1159681）
- 发布时间：2026-09-27 20:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5g6fka72

通过题目描述可知，这道题的图是一个环加一个点组成的，这就有点像[道路修复](https://www.luogu.com.cn/problem/P14362)了。~~通过回忆去年被虐的经历~~，路径可以分为过 $n+1$ 和不过两种。答案是这两种路径求的答案的较小值。

如果要走 $n+1$ 号点，我们一定只经过 $n+1$ 号点 $1$ 次，因此 $s \to t$ 的路径就可以拆分成 $s \to n+1 $ 和 $n+1 \to t$ 两条。题目给的是双向边，因此 $n+1 \to t$ 与 $t \to n+1$ 的答案相同。问题转化为了求 $n+1$ 到 $s,t$ 的最短路问题。

边权均不为负，所以直接可以用 dijkstra 求 $n+1$ 出发单源最短路就行。注意某个点到 $n+1$ 的最短距离**不是**与 $n+1$ 的连边的边权，它可以先到附近的一个点，再去到 $n+1$ 处，距离会更近。

如果 $s \to n+1 \to t$ 不优，那么最优路径就不会经过 $n+1$ 号点，也就只能在环上移动。环上两点的最短路很简单，直接走 $s,t$ 之间的劣弧就行了。

最后注意判断 $t=n+1$ 的情况。

时间复杂度的瓶颈是 dijkstra 的 $O(n \log n)$。

::::info[code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N = 3e5+5 , base = 13331 , mod = 998244353 ;
int d[N] , n , Q , aa[N] ;
vector < pair<int,int> > a[N] ;
priority_queue < pair<int,int> , vector< pair<int,int> > , greater< pair<int,int> > > q ;
void dij()
{
    q.push( { 0 , n+1 } ) ;
    while( !q.empty() )
    {
        int x = q.top().second , val = q.top().first ;
        q.pop() ; 
        if( d[x] != val ) continue ;
        for( int i = 0 ; i < a[x].size() ; i ++ )
        {
            int v = a[x][i].first , w = a[x][i].second ;
            if( d[v] > d[x]+w )
            {
                d[v] = d[x]+w ;
                q.push( { d[v] , v } ) ;
            }
        }
    }
}
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);
    cin >> n >> Q ;
    int val , sum = 0 ;
    for( int i = 1 ; i <= n ; i ++ )
    {
        cin >> aa[i] ;
        val = aa[i] , sum += aa[i] ;
        a[i].push_back( { i%n+1 , val } ) ;
        a[i%n+1].push_back( { i , val } ) ;
    }
    for( int i = 1 ; i <= n ; i ++ )
    {
        cin >> val ;
        a[i].push_back( { n+1 , val } ) ;
        a[n+1].push_back( { i , val } ) ;
    }
    for( int i = 2 ; i <= n ; i ++ ) aa[i] += aa[i-1] ;
    memset( d , 0x3f , sizeof( d ) ) ;
    d[n+1] = 0 ;
    dij() ;
    for( int i = 1 ; i <= Q ; i ++ )
    {
        int s , t ;
        cin >> s >> t ;
        if( t == n+1 )
        {
            cout << d[s] << "\n" ;
            continue ;
        }
        int dis = abs( aa[t-1]-aa[s-1] ) ;
        cout << min( { dis , sum-dis , d[s]+d[t] } ) << "\n" ;
    }
    return 0;
}
```
::::

---

### 题解 22：E

- 作者：Chegada_（UID 1837172）
- 发布时间：2026-09-27 09:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/mztv8tsp

太坑了！！！
## Solution
对于 $1\le i\le n$ 的元素  相邻元素两两相连，形成环，且每个元素均与 $n+1$ 有一条边。拿 $n=5$ 为例子：
![](https://cdn.luogu.com.cn/upload/image_hosting/fyqooowy.webp)

那么从一个点到另外一个点有一下几种方式：

  - 直接走环上最近的路（有两种可能）。
  - 走到 $n+1$ 再走到另一个节点（不一定是终点），再走它到终点最近的路（仍有以上两种情况）。

对于第一种情况，很好想，维护一个前缀和就可以了。

对于第二种情况，我们可以做一个预处理，用一个数组维护每个节点到 $n+1$ 号节点的最短路：
对于相邻的两个数，在它右边的数：
$d_r=\max(d_r,d_l+a_l)$。注意要做两遍，**因为这是一个环**。

然后还要倒着做两遍：$d_l=\max(d_l,d_r+a_l)$。

至此预处理结束，下面就简单了。
::::success[code]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=200010;
int n,q,x,y,i,j,a[N],d[N],sum[N],len,ans;
signed main(){
	ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
	cin>>n>>q;
	for(i=1;i<=n;i++)
	{
		cin>>a[i];
		sum[i]=sum[i-1]+a[i];
	}
	for(i=1;i<=n;i++)cin>>d[i];
	for(j=1;j<=2;j++)
	{
		for(i=1;i<=n;i++)
		{
			x=i%n+1;
			d[x]=min(d[x],d[i]+a[i]);
		}
	}
	for(j=1;j<=2;j++)
	{
		for(i=n;i>=1;i--)
		{
			x=i%n+1;
			d[i]=min(d[i],d[x]+a[i]);
		}
	}
	while(q--)
	{
		cin>>x>>y;
		if(y==n+1)
		{
			cout<<d[x]<<"\n";
			continue;
		}
		len=sum[y-1]-sum[x-1];
		ans=min(len,sum[n]-len);
		ans=min(ans,d[x]+d[y]);
		cout<<ans<<"\n";
	}
}
```
::::

---

### 题解 23：题解：AT_abc477_e [ABC477E] Wheel Distance

- 作者：_硕学鸿儒_（UID 1373513）
- 发布时间：2026-09-26 22:00
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ta97dye0

## 思路

直接在原图上跑最短路肯定超时。不妨把 $i$ 到 $j$ 的最短路记作 $d(i, j)$，把 $x$ 到 $n + 1$ 的最短路记作 $f(x)$，容易得出如果 $d(i, j)$ 对应的最短路不经过 $n + 1$ 这个点，那么经过的边均为题目中建的第一种边，否则经过点 $n + 1$ 只需要预处理所有合法的 $d(n + 1, k)$ 即可。经过的边均为题目中建的第一种边，只需要对 $A$ 数组做前缀和即可，注意有从 $n$ 到 $1$ 的边，所以可以维护前缀和到 $n \cdot 2$ 即可。

## *Code*

```cpp
#include <bits/stdc++.h>
using namespace std;

#define int long long

int a[400005];
vector<pair<int, int> > conn[200005];
int f[200005];

void dijkstra(int st)
{
    memset(f, 0x7f, sizeof(f));
    priority_queue<pair<int, int>, vector<pair<int, int> >, greater<pair<int, int> > > pq;
    pq.emplace(0, st);
    f[st] = 0;
    while(!pq.empty())
    {
        auto [w, u] = pq.top();
        pq.pop();
        for(auto [v, ww] : conn[u])
            if(f[v] > f[u] + ww)
            {
                f[v] = f[u] + ww;
                pq.emplace(f[v], v);
            }
    }
}

signed main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);
    
    int n, q;
    cin >> n >> q;
    for(int i = 1; i <= n; i++)
    {
        cin >> a[i];
        conn[i].emplace_back(i % n + 1, a[i]);
        conn[i % n + 1].emplace_back(i, a[i]);
    }
    for(int i = n + 1; i >= 1; i--)
    {
        a[i] = a[i - 1]; //a[i] 转为 1 到 i 的距离，a[n + 1] 为从 n 到 1的距离
    }
    for(int i = 1; i <= n + 1; i++)
    {
        a[i] += a[i - 1]; //预处理前缀和
    }
    for(int i = n + 2; i <= 2 * n; i++)
        a[i] += a[i - 1] + (a[i - n] - a[i - n - 1]); //预处理经过从 n 到 1 的边的前缀和
    for(int i = 1; i <= n; i++)
    {
        int b;
        cin >> b;
        conn[i].emplace_back(n + 1, b);
        conn[n + 1].emplace_back(i, b);
    }    
    dijkstra(n + 1); //预处理从 n + 1 经过到其他点的最短路，如从 i 经过 n + 1 到 j 的最短路为 f[i] + f[j]
    while(q--)
    {
        int s, t;
        cin >> s >> t;
        if(t == n + 1)
        {
            cout << f[s] << '\n';
            continue;
        }
        int ans = min({a[t] - a[s], a[s + n] - a[t], f[s] + f[t]});
        cout << ans << '\n';    
    }
    return 0;
}
```

---

