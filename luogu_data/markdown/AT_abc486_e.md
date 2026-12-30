# AT_abc486_e [ABC486E] Increasing Walk

- 难度：提高+/省选−（difficulty=4）
- 标签：动态规划 DP, 图论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc486_e

## 题目描述

頂点に  $ 1 $  から  $ N $  の番号がついた  $ N $  頂点  $ M $  辺のグラフがあります。  
 $ i $  番目の辺は頂点  $ U_i $  と頂点  $ V_i $  を結ぶ無向辺で、重みは  $ C_i $  です。

このグラフにおいて、辺の重みが狭義単調増加する歩道に対する、辺の重みの総和の最大値を求めてください。

 $ T $  個のケースが与えられるので、それぞれについて答えを求めてください。

歩道とは頂点と辺を交互に並べた列  $ (v_0,e_1,v_1,e_2,\dots,e_k,v_k) $  であって、以下の条件を満たすものを歩道という。 - 全ての  $ i $  について、  $ e_i $  は  $ v_{i-1} $  と  $ v_i $  を結ぶ

## 输入格式

入力は以下の形式で標準入力から与えられる。

> $ T $  $ \mathrm{case}_1 $  $ \mathrm{case}_2 $  $ \vdots $  $ \mathrm{case}_T $

各テストケースは以下の形式で与えられる。

> $ N $   $ M $  $ U_1 $   $ V_1 $   $ C_1 $  $ U_2 $   $ V_2 $   $ C_2 $  $ \vdots $  $ U_M $   $ V_M $   $ C_M $

## 输出格式

$ T $  行出力せよ。  $ i $  行目には  $ i $  番目のテストケースに対する答えを出力せよ。

## 样例

### 样例输入 #1

```text
2
6 9
1 2 10
1 3 10
2 3 20
2 4 40
2 5 30
3 5 40
3 6 50
4 5 50
5 6 50
4 6
1 3 1
3 4 1
2 3 1
1 2 1
2 4 1
1 4 1
```

### 样例输出 #1

```text
150
1
```

## 提示

### Sample Explanation 1

$ 1 $  番目のテストケースについて、下図のとおり  $ 1 \to 3 \to 2 \to 5 \to 3 \to 6 $  と移動する歩道に含まれる辺の重みの総和は  $ 10+20+30+40+50=150 $  です。

辺の重みが狭義単調増加する歩道であって、重みの総和がこれより大きくなるものは存在しないため、答えは  $ 150 $  となります。

![図](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc486_e/c79bec8809569cbe98bb931141b42510f86ff0d458eae1236006fa7770b54b77.png)

### Constraints

- $ T \geq 1 $
- $ 2 \leq N \leq 2\times 10^5 $
- $ 1 \leq M \leq 2\times 10^5 $
- $ 1 \leq U_i < V_i \leq N $
- $ 1 \leq C_i \leq 10^9 $
- $ (U_i,V_i) $  は相異なる
- $ T $  個のケースにわたる  $ N $  の総和は  $ 2\times 10^5 $  以下
- $ T $  個のケースにわたる  $ M $  の総和は  $ 2\times 10^5 $  以下
- 入力は全て整数

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：ABC486E！？走走？！

- 作者：hlw7902（UID 970712）
- 发布时间：2026-12-02 11:17
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/32anpgrj

和 CF459E 本质相同。

遇到这种找一个 walk 的长度，肯定是 DP。但是边权有 $M$ 种，不能直接维护。于是我们考虑从小到大往这个图里面不断加边，每次加边的时候更新状态。

设 $dp_i$ 表示当前 walk 终点在 $i$，最长的 walk 长度。把边按边权从小到大排序。处理到某个边权的时候，对于所有边**同时**转移，即 $ndp_v \leftarrow dp_u+w%$。类似于滚动数组，每次记录一下状态更改的是哪些位置，然后再用 $ndp$ 更新原来的 $dp$ 值即可。

时间复杂度 $\Omicron(M\log M)$，可以通过。
:::success[[Submission](https://atcoder.jp/contests/abc486/submissions/81208158) & Code]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
typedef pair<int,int> pii;
const int N=2e5+10;
vector<pii> vec[N];
int n,m,dp[N],ndp[N],tmp[N],t,cu[N],cv[N],cw[N];
vector<int> pts;
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin>>t;
	while(t--){
		cin>>n>>m;
		for(int i=1;i<=n;i++)dp[i]=0;
		for(int i=1;i<=m;i++)vec[i].clear(),vec[i].shrink_to_fit();
		for(int i=1;i<=m;i++){
			cin>>cu[i]>>cv[i]>>cw[i];tmp[i]=cw[i];
		}
		sort(tmp+1,tmp+m+1);
		int k=unique(tmp+1,tmp+m+1)-tmp-1;
		for(int i=1;i<=m;i++){
			cw[i]=lower_bound(tmp+1,tmp+k+1,cw[i])-tmp;
			vec[cw[i]].push_back({cu[i],cv[i]});
		}
		for(int i=1;i<=k;i++){
			for(auto j:vec[i]){
				int u=j.first,v=j.second;
				ndp[v]=max(ndp[v],dp[u]+tmp[i]);
				pts.push_back(v);
				ndp[u]=max(ndp[u],dp[v]+tmp[i]);
				pts.push_back(u);
			}
			for(int v:pts){
				dp[v]=max(dp[v],ndp[v]);
				ndp[v]=0;
			}
			pts.clear();
		}
		int ans=0;
		for(int i=1;i<=n;i++)ans=max(ans,dp[i]);
		cout<<ans<<"\n";
	}
	return 0;
}
```
:::

---

### 题解 2：题解：AT_abc486_e [ABC486E] Increasing Walk

- 作者：TobeeckW（UID 1823615）
- 发布时间：2026-12-01 19:18
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/vsxy4r02

按照边权进行 DP。

首先，为了保证路径上的边权严格递增，我们可以按边权从小到大依次处理，这样转移时只需关心当前走到哪个点，从而省去边权这一维。于是，将边权去重离散化，把相同权值的边分到同一层。

设 $dp_u$ 表示当前走到点 $u$ 时，边权严格递增路径的最大权值和（初始均为 $0$）。

我们从小到大逐层处理，对于当前边权为 $w$ 的每一条边 $(u, v)$，都可以尝试从 $u$ 转移到 $v$（权值为 $dp_u + w$），或者由 $v$ 转移到 $u$（权值为 $dp_v + w$）。

需要注意的是，相同权值的边不能连续转移，必须用临时数组暂存这一层要更新的值，等这一层全部计算完毕后再统一更新到 $dp$ 数组中（否则就相当于连续走相同权值的边，样例输出会变大很多……不要问我怎么知道的 QwQ）。

时间复杂度为 $O(M \log M + N)$。

### AC Code

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
constexpr int MAXN=200005;
int n,m;
vector<int> all_x;
int get_idx(int x){
    return lower_bound(all_x.begin(),all_x.end(),x)-all_x.begin()+1;
}
int dp[MAXN];
void init(){
    for(int i=1;i<=n;i++) dp[i]=0;
    all_x.clear();
    return;
}
int U[MAXN],V[MAXN],W[MAXN];
void solve(){
    cin>>n>>m;
    init();
    for(int i=1;i<=m;i++){
        int u,v,w;
        cin>>u>>v>>w;
        U[i]=u;
        V[i]=v;
        W[i]=w;
        all_x.push_back(w);
    }
    sort(all_x.begin(),all_x.end());
    all_x.erase(unique(all_x.begin(),all_x.end()),all_x.end());
    int sz=(int)all_x.size();
    vector<vector<pair<int,int>>> poi(sz+5);
    for(int i=1;i<=m;i++){
        int target=get_idx(W[i]);
        poi[target].push_back({U[i],V[i]});
    }
    int ans=0;
    vector<pair<int,int>> upd;
    for(int i=1;i<=sz;i++){
        upd.clear();
        int w=all_x[i-1];
        for(auto p : poi[i]){
            int u=p.first,v=p.second;
            upd.push_back({v,dp[u]+w});
            upd.push_back({u,dp[v]+w});
        }
        for(auto p : upd){
            int v=p.first,s=p.second;
            dp[v]=max(dp[v],s);
            ans=max(ans,dp[v]);
        }
    }
    cout<<ans<<'\n';
    return;
}
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0);
    int t;
    cin>>t;
    while(t--) solve();
    return 0;
}
```

---

### 题解 3：题解：AT_abc486_e [ABC486E] Increasing Walk

- 作者：_smh_（UID 1799036）
- 发布时间：2026-12-01 11:47
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ug4silpr

$\def qwq{审核题解，管理员辛苦了！}$ 题目传送门：[洛谷](https://www.luogu.com.cn/problem/AT_abc486_e) /[AT](https://atcoder.jp/contests/abc486/tasks/abc486_e)。

### 题目分析：

- 设 $dp_i$ 表示所有以第 $i$ 个点结束的边权单调递增的路径中的最大的一条路径边权和，单调的限制将边按边权从小到大排序即可解决。对于第 $i$ 条边，不难想到转移：$dp_{g_i.to}=\max(dp_{g_i.to},dp_{g_i.from}+g_i.val)$，由于是双向边，$g_i.from$ 的转移同理。
- 但是这样转移 $dp_{g_i.to}$ 后会影响 $g_i.from$，同理，边权相同的边都会收到影响。
- 因此考虑暂时存储每个点待转移的值（即等式右侧部分），在计算所有边权相同的点待转移值后再赋值，但是同一个点转移两次时 $\max$ 的运算又会出错（因为第二次转移时 $\max$ 左侧的 $dp_{g_i.to}$ 还未被转移）。
- 那么干脆只记录 $\max$ 右侧部分好了，现在整个转移就没问题了，不会出现路径出现两次相同边权情况。

### 代码实现：

我用的队列记录待转移值，注意一条双向边要更新两个端点各一次。

:::info[code]
```cpp
#include<bits/stdc++.h>
using namespace std;
struct Edge
{
    int to,from,val;
}g[200005];
long long dp[200005];
queue<long long>q;
bool cmp(const Edge A,const Edge B)
{
    return A.val<B.val;
}
int main()
{
    int T;
    scanf("%d",&T);
    while(T--)
    {
        int n,m,x,y,z;
        long long ans=0;
        scanf("%d%d",&n,&m);
        for(int i=1;i<=n;i++)
            dp[i]=0;
        for(int i=1;i<=m;i++)
        {
            scanf("%d%d%d",&x,&y,&z);
            g[i]={x,y,z};
        }
        sort(g+1,g+m+1,cmp);//从小到大排序
        for(int i=1;i<=m;)
        {
            int nowval=g[i].val,beg=i;
            while(g[i].val==nowval)//从beg一直到i-1就都是边权相同的值
                i++;
            for(int j=beg;j<i;j++)
            {
                q.push(dp[g[j].from]+g[j].val);//记录max右侧值
                q.push(dp[g[j].to]+g[j].val);//双向边,两边都记录
            }
            for(int j=beg;j<i;j++)//记录后同一转移
            {
                dp[g[j].to]=max(dp[g[j].to],q.front());
                q.pop();
                dp[g[j].from]=max(dp[g[j].from],q.front());
                q.pop();
            }
        }
        for(int i=1;i<=n;i++)
            ans=max(ans,dp[i]);
        printf("%lld\n",ans);
    }
    return 0;
}
```
:::

### 复杂度：

时间复杂度：$O(m\log m+n+m)$，最慢的居然是排序。\
空间复杂度：$O(n+m)$。\
[AC 记录](https://atcoder.jp/contests/ABC486/submissions/81194997)。

---

### 题解 4：ABC486 E - Increasing Walk 题解

- 作者：xianjing（UID 482756）
- 发布时间：2026-11-29 20:33
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/jujt3n0c

# ABC486 E - Increasing Walk 题解

一种猎奇的基于前缀和优化建图、神秘点权奇偶交替、超级源点来成功建图，然后直接跑单源最短路板子的纯建图做法。

至于代码里面那个 ~~vector<map<int,vector<pair<int, int> > > >G(n + 2);~~ 是每个点用一个 map 来存拆出来的一串点。拆出来的每一个点都需要开 vector 套 pair 来存边。但是 first 是目标点的原图编号，second 是目标点在 map 里面的下标。

## 题意简述

给定一张有 $N$ 个点、$M$ 条边的无向图。可以从任意点出发，也可以重复经过同一个点。要求经过的边权严格递增，求边权总和的最大值。输入包含多组数据。[AtCoder 原题](https://atcoder.jp/contests/abc486/tasks/abc486_e)

## 思路

首先很容易发现，走到一个点之后，下一条边能不能走，只看刚刚那条边的权值。所以考虑把每个点按它相邻的边权拆开。对于一个点 $x$，假设它相邻的不同边权为 $c_1 < c_2 < \cdots < c_k$。那么准备走权值为 $c_j$ 的边时，能接上的，正好是权值小于 $c_j$ 的那一段到达状态。

如果直接从每个到达状态往所有合法的出发状态连边，那么光一个点就可能连出 $\mathcal{O}(k^2)$ 条边。手搓一张边权各不相同的星形图，发现中心点就能给我们整出 $\mathcal{O}(M^2)$ 条边。

但是观察一下，从准备走 $c_j$ 变成准备走 $c_{j+1}$，能接上的状态只多了一个，也就是沿 $c_j$ 到达的状态。这不就是个前缀吗？考虑用前缀和优化建图的套路，把这些出发状态从小到大串起来。这道题求最大值，所以链上传的是**前缀最大值**。设沿 $c_j$ 到达的最大累计边权为 $A_j$，准备走 $c_j$ 时的最大累计边权为 $B_j$，则有

$$
B_{j+1} = \max\{B_j, A_j\}.
$$

翻译成连边，就是让第 $j$ 个出发状态和第 $j$ 个到达状态，各往第 $j+1$ 个出发状态连一条零权边。这样，从第 $i$ 个到达状态出发，先接进第 $i+1$ 个出发状态，再顺着链往后走，就能走到所有 $j > i$ 的出发状态。一个点的这部分边就从平方级降到了线性。

但是上手建图会发现，如果每个点对一种边权 $c$ 只开一个状态，那么走完一条边权为 $c$ 的边，就会落在另一个点的 $c$ 状态上，还能直接再走一条 $c$ 的边。题目要的是严格递增，这时候就得把到达和出发拆开。

所以对每种边权 $c$，用 $2c-1$ 表示出发，用 $2c$ 表示到达。一条权值为 $c$ 的无向边 $(u,v)$ 就拆成下面两条边，边权都还是 $c$。

$$
\begin{aligned}
(u,2c-1) &\to (v,2c), \\
(v,2c-1) &\to (u,2c).
\end{aligned}
$$

此时前缀链的两类转移可以用同一句话写完。从 $(x,W)$ 出发，往同一个点上键值严格大于 $W$ 的第一个出发状态连零权边。沿权值为 $a$ 的边到达以后，能接上权值为 $b$ 的边，正好要求 $2a < 2b-1$，也就是 $a < b$。

比如 $x$ 连着边权为 $3$、$5$、$8$ 的边。走完权值为 $3$ 的边，会落在键值 $6$ 上。往后可以走到键值 $9$ 和 $15$，也就是准备走 $5$ 和 $8$。至于准备走 $3$ 的键值 $5$，它已经排在我们前面了。

到这里，边怎么接已经搞定了。但是……我们还可以从任意点出发。

所以再开一个超级源点 $s$，从 $(s,-1)$ 往每个 $(x,0)$ 连一条零权边。由于原图边权都是正的，键值 $0$ 在所有真实出发状态之前。它顺着前缀链就能选任意一条边当第一条边。代码里为了复用 `addedge`，还建了 $(x,-1) \to (s,0)$。堆从 $(s,-1)$ 开始，原图点最早只会到键值 $0$，所以那些反向边走不到。

到这里图就建完了。把从超级源点出发的路上的零权辅助边去掉，剩下的原图边首尾相接，边权严格递增。反过来，原图中任意一条合法游走都能先从超级源点选起点，再沿前缀链选每条要走的边。辅助边的贡献都是 $0$，所以答案就是从超级源点出发能走到的最大边权和。直接套最长路板子就做完了。

## 复杂度

每条原图边至多拆出 $4$ 个状态，原图边和前缀链上的边加起来也是 $\mathcal{O}(M)$ 条。加上超级源点之后，点数和边数都是 $\mathcal{O}(N+M)$。每条边至多松弛一次，算上 `map` 和优先队列的开销，单组时间复杂度为 $\mathcal{O}((N+M)\log(N+M))$，空间复杂度为 $\mathcal{O}(N+M)$。

顺带一提，累计边权可能接近 $2 \times 10^{14}$，所以代码里开了 `long long`。

::::info[参考代码]

```cpp
#define int long long
struct node{
	int d, x, w;
	bool operator<(node o)const{
		if(w != o.w) return w > o.w;
		return d < o.d;
	}
};
void solve(){
	//不可水群!!!!
	//戒焦躁!!!!
	//专注!!!
	int n, m;
	cin >> n >> m;
	vector<map<int, int> >dist(n + 2);
	vector<map<int, int> >vis(n + 2);
	vector<map<int,vector<pair<int, int> > > >G(n + 2);
	auto addedge = [&](int u, int v, int w){
		dist[u][w * 2 - 1] = dist[v][w * 2] = -1e18;
		vis[u][w * 2 - 1] = vis[v][w * 2] = 0;
		G[u][w * 2 - 1].push_back({v, w * 2});
	};
	while(m --){
		int u, v, w;
		cin >> u >> v >> w;
		addedge(u, v, w);
		addedge(v, u, w);
	}
	for(int i = 1; i <= n; i ++){
		addedge(n + 1, i, 0);
		addedge(i, n + 1, 0);
	}
	priority_queue<node>pq;
	pq.push({0, n + 1, -1});
	dist[n + 1][-1] = 0;
	int ans = 0;
	while(pq.size()){
		auto [d, x, W] = pq.top();
		pq.pop();
		if(vis[x][W])
			continue;
		ans = max(ans, d);
		vis[x][W] = 1;
		for(auto &[v, w] : G[x][W]){
			if(dist[v][w] < dist[x][W] + w / 2){
				dist[v][w] = dist[x][W] + w / 2;
				pq.push({dist[v][w], v, w});
			}
		}
		auto it = G[x].upper_bound(W);
		if(it == G[x].end()) continue;
		int v = x;
		int w = it->first;
		if(dist[v][w] < dist[x][W]){
			dist[v][w] = dist[x][W];
			pq.push({dist[v][w], v, w});
		}
	}
	cout << ans << "\n";
	return;
}
```

::::

---

### 题解 5：ABC486E 题解

- 作者：NoneOfTheAbove（UID 1803809）
- 发布时间：2026-11-29 00:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/pyosfdkt

[lg](/problem/AT_abc486_e)

[at](https://atcoder.jp/contests/abc486/tasks/abc486_e)

# Solution

注意到是严格递增的，所以让边按边权从小到大排序，然后设 $dp_i$ 表示以排序后第 $i$ 条边为结尾的严格递增的路径的最大总边权，$mx_i$ 为目前连向 $i$ 的所有边的最大 dp 值，$u_i,v_i,w_i$ 表示第 $i$ 条边从 $u_i$ 连向 $v_i$，边权为 $w_i$。

显然 $dp_i=mx_{v_i}+w_i$，同时 $mx_{u_i} \gets \max(mx_{u_i},dp_i)$。

因为是严格递增的，所以要把所有的边权相同的都求出 dp 值，再更新 $mx$。

# Code

注意要建双向边。

:::success[code]
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
typedef char ch;
typedef string str;
typedef double db;
typedef __int128 i128;
const ll inf=9e18,maxn=2e5+10;
const i128 Inf=1e35;
ll t,n,m,ans;
struct edge
{
    ll u,v,w;
    bool operator<(edge ed) const
    {
        return w<ed.w;
    }
}e[maxn*2];
ll dp[maxn],mx[maxn];
void solve()
{
    cin>>n>>m,ans=0;
    for(int i=1;i<=m;i++) cin>>e[i].u>>e[i].v>>e[i].w,e[i+m]=e[i],swap(e[i].u,e[i].v);
    sort(e+1,e+2*m+1);
    for(int i=1;i<=n;i++) mx[i]=0;
    for(int i=1;i<=2*m;)
    {
        ll r=i;
        while(r<=2*m&&e[r].w==e[i].w) dp[r]=mx[e[r].u]+e[r].w,ans=max(ans,dp[r]),r++;
        for(int j=i;j<r;j++) mx[e[j].v]=max(mx[e[j].v],dp[j]);
        i=r;
    }
    cout<<ans<<"\n";
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cout.tie(0);
    cin>>t;
    while(t--) solve();
}
```
:::

---

