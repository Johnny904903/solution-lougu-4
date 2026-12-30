# AT_abc487_f [ABC487F] Uninchet

- 难度：提高+/省选−（difficulty=5）
- 标签：树形 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc487_f

## 题目描述

$ N $  頂点からなる木があり、各頂点は  $ 1,2,\ldots,N $  と番号づけられています。  
また、 $ i $  本目  $ (1\leq i\leq N-1) $  の辺は頂点  $ U_i $  と頂点  $ V_i $  を結んでいます。

最初、すべての辺は白く塗られており、高橋君は以下の操作を何回でも行うことができます。

1. $ 1 $  以上  $ N $  以下の整数  $ v $  を選び、コスト  $ C_v $  を支払う。
2. 頂点  $ v $  と他の頂点を結ぶ辺を  $ K $  本以下選び、それらを黒く塗る。

木の辺をすべて黒く塗るために支払う必要のあるコストの合計の最小値を求めてください。

## 输入格式

入力は以下の形式で標準入力から与えられる。

> $ N $   $ K $  $ U_1 $   $ V_1 $  $ U_2 $   $ V_2 $  $ \vdots $  $ U_{N-1} $   $ V_{N-1} $  $ C_1 $   $ C_2 $   $ \ldots $   $ C_N $

## 输出格式

木の辺をすべて黒く塗るために支払う必要のあるコストの合計の最小値を出力せよ。

## 样例

### 样例输入 #1

```text
5 2
1 2
1 3
1 4
2 5
1 10 2 3 5
```

### 样例输出 #1

```text
7
```

### 样例输入 #2

```text
3 1
1 2
2 3
1000000000 1000000000 1000000000
```

### 样例输出 #2

```text
2000000000
```

## 提示

### Sample Explanation 1

与えられる木は次のようになります。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc487_f/a754c76d02e9042b4df43407ca0aa54b3ca7bbe245c65989747a29e468723d96.png)

高橋君が次の順で操作を行うことを考えます。 $ 1 $  回の操作では  $ 2 $  本以下の辺を選ぶことができます。

- まず、 $ v=1 $  を選ぶ。コスト  $ C_1=1 $  を払い、頂点  $ 1 $  と頂点  $ 2 $  を結ぶ辺および頂点  $ 1 $  と頂点  $ 3 $  を結ぶ辺を黒く塗る。木は下図左のようになる。
- 次に、再度  $ v=1 $  を選ぶ。コスト  $ C_1=1 $  を払い、頂点  $ 1 $  と頂点  $ 4 $  を結ぶ辺を黒く塗る。木は下図中央のようになる。
- 最後に、 $ v=5 $  を選ぶ。コスト  $ C_5=5 $  を払い、頂点  $ 5 $  と頂点  $ 2 $  を結ぶ辺を黒く塗る。木は下図右のようになる。

![](https://cdn.luogu.com.cn/upload/vjudge_pic/AT_abc487_f/f646885412b33cbb1bd30e4e473acfc3729fe505ef2dce7f7002975816645896.png)

このとき、合計でコスト  $ 7 $  を支払うことですべての辺を黒く塗ることができます。  
このときが最小であるため、 $ 7 $  を出力します。

### Constraints

- $ 1 \leq K < N \leq 2\times 10^5 $
- $ 1\leq U_i < V_i\leq N $
- $ 1 \leq C_v \leq 10^9 $
- 入力はすべて整数
- 与えられるグラフは木

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_abc487_f [ABC487F] Uninchet

- 作者：Chegada_（UID 1837172）
- 发布时间：2026-12-06 17:33
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/i4e9xvj3

## Solution

树上操作题，好像只有我一个人认为 $E>F$。

考虑树形 dp，感觉这道题跟 [P2458 [SDOI2006] 保安站岗](https://www.luogu.com.cn/problem/P2458)比较类似，可以顺便当个双倍经验。

因为是一棵树，所以一条边能否被覆盖其实只跟两个点有关，就是这条边的两个端点。所以可以设 $dp_{x,0/1}$ 分别表示**管自己的父边**和**不管自己的父边**，并且 $x$ 子树中的边全都被覆盖所需要的最小费用。

然后考虑转移，注意到一个点是可以使用多次的，比如说它要覆盖 $t$ 个点，那么费用就是 $\lceil \frac{t}{k}\rceil$（注意是向上取整，这个好理解）。

那么其实我们可以在自下而上 dp 的过程中，我们可以先默认这个父亲的儿子都会管父边，那么当前的贡献就是 $\sum dp_{sx,1}$（$sx$ 是 $x$ 的儿子）。

然后考虑能不能使得贡献更少，其实就是让一部分的点不管父亲呗。那么让哪些节点不管父亲最赚呢？，其实就是 $dp_{sx,1}-dp_{sx,0}$ 尽量大的，其实就是是否选父边对 $dp_x$ 影响较大的（其实是对于这个节点来说父亲的贵重程度），这样你不选父边就能节省较多钱。

那肯定省钱省的越多越好嘛，所以将每个儿子的 $dp_{sx,0}-dp_{sx,1}$ 从小到大排序，然后逐个用 $dp_{x,0}$ 替换 $dp_{x,1}$ 即可。注意到已经按照**差值** $dp_{sx,0}-dp_{sx,1}$ 排序了，所以替换成 $dp_{x,0}$ 只需要加上这个**差值**即可。注意不光要加上差值，也要重新算 $\lceil \frac{t}{k}\rceil$ 中 $t$ 的值哦（每替换一个，$x$ 要管的边就会增加 $1$ 条）。

:::success[code]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5+10;
int n,k,i,j,x,y,t,w,cnt,f[N],q[N],c[N],dp[N][2],s;
vector<int>g[N];
void dfs(int x,int fx)
{
	int cnt=0,s=0,j,a[g[x].size()+10];
	for(auto sx:g[x])
	{
		if(sx==fx)continue;
		dfs(sx,x);
		s+=dp[sx][1];
        a[++cnt]=dp[sx][0]-dp[sx][1];
	}
	sort(a+1,a+cnt+1);
    dp[x][0]=s,dp[x][1]=s+c[x];
    for(j=1;j<=cnt;j++)
    {
        s+=a[j];
        dp[x][0]=min(dp[x][0],s+(j+k-1)/k*c[x]);
        dp[x][1]=min(dp[x][1],s+(j+k)/k*c[x]);
        //cout<<dp[x][0]<<" "<<dp[x][1]<<"\n"; 
    }
}
signed main(){
    cin>>n>>k;
    for(i=1;i<n;i++)
    {
        cin>>x>>y;
        g[x].push_back(y);
        g[y].push_back(x);
    }
    for(i=1;i<=n;i++)cin>>c[i];
    dfs(1,0);
    cout<<dp[1][0];
}
```

:::

---

### 题解 2：题解：AT_abc487_f [ABC487F] Uninchet

- 作者：srp_Ethan（UID 1115455）
- 发布时间：2026-12-07 19:58
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/5vn35gik

[$\mathcal{Link}$](https://atcoder.jp/contests/abc487/tasks/abc487_f)

这玩意不应该是绿吗？

## 思路

一眼树形 DP。

设 $f_{u,0/1}$ 表示以 $u$ 为根的子树中把所有边变成黑色的最小代价，$u$ 到父结点的边归父结点或 $u$ 管。最终答案即 $f_{1,0}$。

重点在于贪心选择子结点。我们按照 $f_{v,1}-f_{v,0}$ 从大到小排序，这样将子结点 $v$ 自己管变为 $u$ 管的获利最大。

最后再枚举 $u$ 管前多少条边，取 $\min$ 即可。

E 是简单数学题，F 是典完了的树形 DP，故 E 和 F 应该差不多。

## 代码

:::success[[AC](https://atcoder.jp/contests/abc487/submissions/81318693)]

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define _i128 __int128
#define oo 1000000000000000000
#define pii pair<int, int>
#define fi first
#define se second
#define for1(i, a, b) for (int i = (a); i <= (b); i++)
#define for2(i, a, b) for (int i = (a); i >= (b); i--)
#define pr(x) cout << #x << " = " << (x) << "\n"
const int N = 2e5 + 5;
int TT = 1, n, k;
int a[N], f[N][2];
vector<int> G[N];

bool cmp(int x, int y)
{
    return f[x][1] - f[x][0] > f[y][1] - f[y][0];
}

void dfs(int u, int fa)
{
    bool fl = 0;
    int S = 0;
    for (int v : G[u])
        if (v != fa)
            fl = 1, dfs(v, u), S += f[v][1];
    f[u][0] = S, f[u][1] = a[u] + S;
    if (!fl) return;
    sort(G[u].begin(), G[u].end(), cmp);
    int s0 = 0, s1 = 0;
    for1(i, 0, (int)G[u].size() - 1)
        if (G[u][i] != fa){
            int v = G[u][i];
            s0 += f[v][0], s1 += f[v][1];
            f[u][0] = min(f[u][0], a[u] * (i / k + 1) + s0 + S - s1);
            f[u][1] = min(f[u][1], a[u] * ((i + 1) / k + 1) + s0 + S - s1);
        }
}

void solve()
{
    cin >> n >> k;
    for1(i, 2, n){
        int u, v; cin >> u >> v;
        G[u].push_back(v);
        G[v].push_back(u);
    }
    for1(i, 1, n) cin >> a[i];
    dfs(1, 0);
    cout << f[1][0] << "\n";
}

signed main()
{
    ios::sync_with_stdio(0);
    cin.tie(0), cout.tie(0);
    //freopen(".in", "r", stdin);
    //freopen(".out", "w", stdout);
    //cin >> TT;
    while (TT--)
        solve();

    return 0;
}
```

:::

---

### 题解 3：题解：AT_abc487_f [ABC487F] Uninchet

- 作者：intel_inside（UID 1121011）
- 发布时间：2026-12-07 22:25
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/abfjwybd

#### 状态
看到这道题，我们应当立马想到树形 DP 那么具体如何实现呢，首先我们发现一个点可以先把和父节点相连的边涂色了之后父亲就不用在涂了，于是我们就定义出了状态 $dp_{u,j}$ 表示为将 $u$ 以及的子树所有的边涂好 $j$ 为一个二进制数表示是否与父亲联通的边是否染色。
#### 转移
  如果转移直接二进制枚举肯定会 TLE，我们可以做一个简单的贪心，对于 $u$ 这个节点，将这个节点所有的子节点按照 $dp_{v,0}-dp_{v,1}$ 从小到大排序，然后处理一个前缀和，把当前位置以前位置 $dp_{v,1}$ 的和与当前位置以后位置 $dp_{v,0}$ 的和的加起来的和预处理出来，然后就可以进行转移了。

$$
\begin{cases}
dp_{u,0}=\min\limits_{0\le i\le cnt}\left\{sum_u[i]+\left\lceil\dfrac{i}{k}\right\rceil c_u\right\},\\[6pt]
dp_{u,1}=\min\limits_{0\le i\le cnt}\left\{sum_u[i]+\left\lceil\dfrac{i+1}{k}\right\rceil c_u\right\}
\end{cases}
$$

### code

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int MAXN=2e5+5;
vector<pair<int,int>>g[MAXN],gx[MAXN];
vector<int>sum[MAXN];
int c[MAXN],dp[MAXN][2];
int n,k;
bool cmp(pair<int,int> x,pair<int,int> y){
	return x.first-x.second<y.first-y.second;
}
void dfs(int x,int fa){
	for(auto xx:g[x]){
		int v=xx.first;
		if(v==fa){
			continue;
		}
		dfs(v,x);
		gx[x].push_back({dp[v][0],dp[v][1]});
	}
	sort(gx[x].begin(),gx[x].end(),cmp);
	sum[x].resize(gx[x].size()+1);
	sum[x][0]=0;
	for(int i=0;i<gx[x].size();i++)sum[x][0]+=gx[x][i].second;
	for(int i=1;i<=gx[x].size();i++)sum[x][i]=sum[x][i-1]+gx[x][i-1].first-gx[x][i-1].second;
	for(int i=0;i<=gx[x].size();i++){
		dp[x][0]=min(dp[x][0],sum[x][i]+(i+k-1)/k*c[x]);
		dp[x][1]=min(dp[x][1],sum[x][i]+(i+k)/k*c[x]);
	}
}
signed main(){
	scanf("%lld %lld",&n,&k);
	memset(dp,0x3f,sizeof(dp));
	for(int i=1;i<n;i++){
		int x,y;
		scanf("%lld %lld",&x,&y);
		g[x].push_back({y,0});
		g[y].push_back({x,0});
	}
	for(int i=1;i<=n;i++){
		scanf("%lld",&c[i]);
	}
	dfs(1,-1);
	printf("%lld\n",dp[1][0]);
	return 0;
}
```

---

### 题解 4：题解：AT_abc487_f [ABC487F] Uninchet

- 作者：green_peach（UID 1982383）
- 发布时间：2026-12-07 15:24
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/3xyl587v

树形 dp 和贪心的经典结合题。
# 解题过程
## 读题
好像没啥好说的，就是注意一个点**可以用多次**。
## 思路
设 1 号点为根，记 $f_{i, 0/1}$ 表示 dp 到第 $i$ 个点，是否取了连到父亲节点的边。这个时候第二维有两种情况，分开考虑。
### 当第二维为 0 时
即不取连到父亲的边。设当前点为 $i$，考虑 $i$ 的子节点哪些取连到父亲的边哪些不取。考虑一个儿子节点 $j$ 对应的 dp 值第二维从 0 变成 1 时，会增加 $f_{j, 1} - f_{j, 0}$ 的代价。所以我们选子节点时，肯定选 $f_{j, 1} - f_{j, 0}$ 较小的。那么我们把所有 $f_{j, 1} - f_{j, 0}$ 放进一个 vector 里进行排序依次选。剩下的边看需要选多少次 $i$ 才能全染黑即可。
### 当第二维为 1 时
和上一种情况同理，只是会多一条边需要 $i$ 去染。\
\
最后答案没啥说的，就是 $f_{1, 0}$（毕竟 1 号点是根，没有父节点）。
# 代码
:::success[code]
```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;

int n, k;
vector<int> edges[200010];
int c[200010];
bool b[200010];
long long f[200010][2];

int calc(int x, int y) {
	if (x == 0)
		return 0;
	return (x - 1) / y + 1;
}

void dfs(int x) {
	b[x] = 1;
	vector<pair<long long, int>> v;
	int cnt = 0;
	long long sum = 0;
	for (auto y : edges[x])
		if (!b[y]) {
			cnt++;
			dfs(y);
			v.push_back({f[y][1] - f[y][0], y});
			sum += f[y][0];
		}
	sort(v.begin(), v.end());
	f[x][0] = sum + 1ll * calc(cnt, k) * c[x];
	f[x][1] = sum + 1ll * calc(cnt + 1, k) * c[x];
	for (int i = 0; i < cnt; i++) {
		sum += v[i].first;
		f[x][0] = min(f[x][0], sum + 1ll * calc(cnt - i - 1, k) * c[x]);
		f[x][1] = min(f[x][1], sum + 1ll * calc(cnt - i, k) * c[x]);
	}
}

int main() {
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	cin >> n >> k;
	for (int i = 1; i < n; i++) {
		int x, y;
		cin >> x >> y;
		edges[x].push_back(y);
		edges[y].push_back(x);
	}
	for (int i = 1; i <= n; i++)
		cin >> c[i];
	memset(f, 127, sizeof(f));
	dfs(1);
	cout << f[1][0] << "\n";
}
```
:::
[AC记录](https://atcoder.jp/contests/abc487/submissions/81322314)\
完结撒花！
# 后记
有哪里没讲清楚，在评论区评论吧！
## 彩蛋
以后打比赛，一定要先认真读题在写代码！不然小心赛时没做完掉分！
![](https://cdn.luogu.com.cn/upload/image_hosting/enghbdd9.webp)

---

### 题解 5：题解：AT_abc487_f [ABC487F] Uninchet

- 作者：zyk_mod998244353（UID 962682）
- 发布时间：2026-12-08 18:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/712z3tgh

简单题。

考虑 DP，发现一个点到父亲的边是否被选过比较重要，所以设 $dp_{u,0/1}$ 表示在 $u$ 为根的子树内，$u$ 到自己父亲的边是否染色，此时的最小代价。

首先，对于所有 $u$ 的儿子 $v$，我们**至少**需要付出 $\sum_v dp_{v,0}$ 的代价。而对于剩下的 $(u,v)$ 边，我们需要决策是由 $v$ 来染色还是由 $u$ 染色。假设有 $i$ 条边分配给 $v$ 染色，我们肯定是选择 $dp_{v,1}-dp_{v,0}$ 最小的那 $i$ 个 $v$ 操作。

考虑按照这个差值给儿子排序，然后枚举 $i$。设有 $x$ 个儿子，那么 $v$ 带来的贡献是一段前缀，而 $u$ 需要进行的是将剩下的 $x-i$ 条边（对应 $dp_{u,0}$）或者是 $x-i+1$ 条边（对应 $dp_{u,1}$）染色。转移是容易的。

时间复杂度：$O(n\log n)$，瓶颈在于给儿子排序。

Code:

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
const ll MAXN=2e5+25;
struct graph{
	ll nxt,to;
	graph(const ll &A=0,const ll &B=0):nxt(A),to(B){}
};
ll n,k,u,v,tot;
ll hd[MAXN],a[MAXN],dp[MAXN][2];
graph edge[MAXN<<1];
void add(const ll &u,const ll &v){
	edge[++tot]=graph(hd[u],v);
	hd[u]=tot;
	edge[++tot]=graph(hd[v],u);
	hd[v]=tot;
	return;
}
void dfs(const ll &u,const ll &fath){
	ll v,min1=0;
	vector<ll> vec,pre;
	for(ll i=hd[u];i;i=edge[i].nxt){
		v=edge[i].to;
		if(v!=fath){
			dfs(v,u);
			min1+=dp[v][0];
			vec.push_back(dp[v][1]-dp[v][0]);
		}
	}
	if(vec.empty()){
		dp[u][1]=a[u];
		return;
	}
	sort(vec.begin(),vec.end());
	pre.push_back(vec[0]);
	for(ll i=1;i<vec.size();i++) pre.push_back(pre.back()+vec[i]);
	dp[u][0]=min1+(vec.size()+k-1)/k*a[u];
	dp[u][1]=min1+(vec.size()/k+1)*a[u];
	for(ll i=0;i<pre.size();i++){
		dp[u][0]=min(min1+((ll)vec.size()-i-2+k)/k*a[u]+pre[i],dp[u][0]);
		dp[u][1]=min(min1+(((ll)vec.size()-i-1)/k+1)*a[u]+pre[i],dp[u][1]);
	}
	return;
}
int main(){
	cin>>n>>k;
	for(ll i=1;i<n;i++){
		cin>>u>>v;
		add(u,v);
	}
	for(ll i=1;i<=n;i++) cin>>a[i];
	dfs(1,0);
	cout<<dp[1][0];
	return 0;
}
```

---

### 题解 6：题解：AT_abc487_f [ABC487F] Uninchet

- 作者：ljk8886（UID 809979）
- 发布时间：2026-12-07 21:44
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/52kshj2r

考虑树形 dp。

我们需要将每条边进行染色，而一条边肯定是由父亲管或者由儿子管。那么我们可以设计出状态 $dp_{u, 0 / 1}$ 表示将 $u$ 的子树中所有的边染色，$u$ 管不管他的父亲边的状态最小的代价。

接下来考虑转移。对于一个点 $u$，如果他被分到了 $t$ 条边，那么它产生的代价为 $c_u \times \lceil \frac{t}{k} \rceil$。为了方便转移，先让所有儿子管父亲边，然后让一些儿子不管来进行转移。如果我们选择 $i$ 个儿子不管父亲边的话，那么我们肯定需要选择 $dp_{v, 0} - dp_{v, 1}$ 最小的 $i$ 个儿子来进行转移，也就是按照 $dp_{v, 0} - dp_{v, 1}$ 从小到大排序。转移方程是显然的。

时间复杂度 $\mathcal{O}(n \log n)$。

```cpp
#include <bits/stdc++.h>
#define ft first
#define sd second
#define endl '\n'
#define pb push_back
#define md make_pair
#define gc() getchar()
#define pc(ch) putchar(ch)
#define umap unordered_map
#define pque priority_queue
using namespace std;
typedef double db;
typedef long long ll;
typedef unsigned long long ull;
typedef __int128 bint;
typedef pair<int, int> pii;
typedef pair<pii, int> pi1;
typedef pair<pii, pii> pi2;
const ll INF = 0x3f3f3f3f;
const db Pi = acos(-1.0);
inline ll read()
{
	ll res = 0, f = 1; char ch = gc();
	while (ch < '0' || ch > '9') f = (ch == '-' ? -1 : f), ch = gc();
	while (ch >= '0' && ch <= '9') res = (res << 1) + (res << 3) + (ch ^ 48), ch = gc();
	return res * f;
}
inline void write(ll x)
{
	if (x < 0) x = -x, pc('-');
	if (x > 9) write(x / 10);
	pc(x % 10 + '0');
}
inline void writech(ll x, char ch) { write(x), pc(ch); }
const int N = 2e5 + 5;
ll dp[N][2]; // u, if u manage father
int n, k, c[N];
vector<int> e[N];
void dfs(int u, int fa)
{
	ll sum = 0; vector<ll> ve;
	for (int v : e[u]) 
	{
		if (v == fa) continue;
		dfs(v, u); 
		sum += dp[v][1]; ve.pb(dp[v][0] - dp[v][1]);
	}
	sort(ve.begin(), ve.end());
	ll pre = 0;
	dp[u][0] = sum, dp[u][1] = sum + c[u];
	for (int i = 1; i <= (int)ve.size(); i++)
	{
		pre += ve[i - 1];
		dp[u][0] = min(dp[u][0], sum + pre + 1ll * (i + k - 1) / k * c[u]);
		dp[u][1] = min(dp[u][1], sum + pre + 1ll * (i + k) / k * c[u]);
	}
}
int main()
{
	n = read(), k = read();
	for (int i = 1; i < n; i++)
	{
		int u = read(), v = read();
		e[u].pb(v); e[v].pb(u);
	}
	for (int i = 1; i <= n; i++) c[i] = read();
	dfs(1, 0);
	write(dp[1][0]);
	return 0;
}

```

---

### 题解 7：题解：AT_abc487_f [ABC487F] Uninchet

- 作者：2010zhuanghaojun（UID 1264576）
- 发布时间：2026-12-08 17:23
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/s7fr1gvn

## 题意

树上有 $n$ 个点，每个点有权值 $c_u$。每次花 $c_u$ 可以染黑与 $u$ 相连的至多 $k$ 条边。求染黑所有边的最小花费。

## 思路

重点：**一条边 $(u,v)$ 要么由 $u$ 染，要么由 $v$ 染。**

设：

- $dp[u][0]$：$u$ 的子树内边全黑，**父边不用 $u$ 染**的最小花费；
- $dp[u][1]$：$u$ 的子树内边全黑，**父边由 $u$ 染**的最小花费。

### 转移

先假设所有儿子 $v$ 都自己染父边，花费：

$$sum=\sum dp[v][1]$$

如果让 $u$ 来染 $(u,v)$，儿子改用 $dp[v][0]$，花费变化为：

$$dp[v][0]-dp[v][1]$$

我们想把变化最小的儿子挑出来让 $u$ 染。用大根堆存 $dp[v][1]-dp[v][0]$，每次弹出堆顶（节省最多），就相当于让 $u$ 多染一条儿子边。

设 $u$ 染了 $i$ 条儿子边：

- 状态 $0$：共需 $i$ 个名额，操作次数 $\lceil i/k\rceil$；
- 状态 $1$：还要染父边，共需 $i+1$ 个名额，操作次数 $\lceil (i+1)/k\rceil$。

枚举 $i$ 取最小值即可。

## 代码

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,k;
int c[200005];
int dp[200005][2];
vector<int>g[200005];

int up(int x,int y){ return (x-1)/y+1; } // 向上取整

void dfs(int u,int fa){
    int cnt=0,sum=0;
    priority_queue<int>q;
    for(int v:g[u]){
        if(v==fa)continue;
        cnt++;
        dfs(v,u);
        sum+=dp[v][1];
        q.push(dp[v][1]-dp[v][0]);
    }
    dp[u][0]=sum;          // i=0，u 不染儿子边
    dp[u][1]=c[u]+sum;     // i=0，u 染父边，需 1 次操作
    for(int i=1;i<=cnt;i++){
        sum-=q.top();q.pop();
        dp[u][0]=min(dp[u][0],up(i,k)*c[u]+sum);
        dp[u][1]=min(dp[u][1],up(i+1,k)*c[u]+sum);
    }
}

signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0);
    cin>>n>>k;
    for(int i=1;i<n;i++){
        int u,v;cin>>u>>v;
        g[u].push_back(v);
        g[v].push_back(u);
    }
    for(int i=1;i<=n;i++)cin>>c[i];
    dfs(1,0);
    cout<<dp[1][0];
    return 0;
}
```

---

### 题解 8：ABC487F ！？染染？！

- 作者：hlw7902（UID 970712）
- 发布时间：2026-12-06 11:02
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/v4707bg8

[更差的阅读体验](https://www.cnblogs.com/hlw7902/p/23906958)

挺板的树形 DP，为什么 *1723。

考虑一个点 $u$，那么他的所有儿子 $v$ 的子树都必须已经染色，但是 $v$ 向 $u$ 连的边可能染色，也可能还没有染。同样地，$u$ 向他的父亲连的边也可能染色，可能不染。

根据这个，我们定义 DP 状态。定义 $dp_{u,0/1}$ 表示考虑到以 $u$ 为根的子树，$u$ 向父亲连的边有没有染色的最小代价。

我们把儿子状态按照到父亲的边染没染进行分类，分为 $0$ 和 $1$。所以我们对 $u$ 进行操作的时候，还需要把 $0$ 边染色，设这样的边有 $x$ 条，则染这些边的代价就是 $a_u\lceil\frac{x}{k}\rceil$。

我们从小到大枚举 $x$。那么一开始所有儿子都是 $dp_{v,1}$，随着 $x$ 的枚举一些儿子变成了 $dp_{v,0}$，那么减小的代价就是 $dp_{v,1}-dp_{v,0}$。我们贪心地选择减小的代价最大的儿子先变成 $0$，所以把所有儿子的 $dp_{v,1}-dp_{v,0}$ 扔进一个堆里面，每加一个 $0$ 边拿出来一个值，然后转移即可。

时间复杂度 $\Omicron(N\log N)$，可以通过。

:::success[[Submission](https://atcoder.jp/contests/abc487/submissions/81329854) & Code]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
typedef long long ll;
typedef pair<int,int> pii;
const int N=2e5+10;
int n,k,a[N],dp[N][2];
vector<int> vec[N];
int tim(int has){
	return (has+k-1)/k;
}
void dfs(int u,int fa){
	priority_queue<int,vector<int>,greater<int> >pq;
	dp[u][0]=dp[u][1]=1e18;
	int son=0,tot=0;
	for(int v:vec[u]){
		if(v==fa)continue;
		dfs(v,u);
		son++,tot+=dp[v][1];
		pq.push(dp[v][0]-dp[v][1]);
	}
	for(int i=0;i<=son;i++){//有多少个0 
		dp[u][0]=min(dp[u][0],tot+tim(i)*a[u]);
		dp[u][1]=min(dp[u][1],tot+tim(i+1)*a[u]);
		if(i==son)break; 
		tot+=pq.top();pq.pop();
	}
}
signed main(){
	cin>>n>>k;
	for(int i=1,u,v;i<n;i++){
		cin>>u>>v;
		vec[u].push_back(v);
		vec[v].push_back(u);
	}
	for(int i=1;i<=n;i++)cin>>a[i];
	dfs(1,0);
	cout<<dp[1][0];
	return 0;
}
```
:::

---

### 题解 9：题解：AT_abc487_f [ABC487F] Uninchet

- 作者：Hamburger999（UID 1045301）
- 发布时间：2026-12-07 07:31
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rjuqvm6r

树形 DP。

~~我声称 F 是除了 ABC 最简单题。~~

令 $1$ 为根。设 $f_u$ 为染了 $u$ 子树内所有边和 $(u,fa_u)$ 边的最小代价，$g_u$ 为染了 $u$ 子树内但没有染 $(u,fa_u)$ 边的最小代价。

设 $S_u=\sum_{v \in son(u)} f_v$，$H_u$ 是一个长度为 $|son(u)|$ 的序列，存储 $u$ 所有儿子的 $g_v-f_v$ 升序排序的结果。

则：

+ $f_u=\min_{0 \le i \le |son(u)|}\left(S_u+\sum_{j=1}^{i} H_{u,j} + c_u\left\lceil \dfrac{i+1}{k} \right\rceil\right)$；
+ $g_u=\min_{0 \le i \le |son(u)|}\left(S_u+\sum_{j=1}^{i} H_{u,j} + c_u\left\lceil \dfrac{i}{k} \right\rceil\right)$。

答案为 $g_1$。

时间复杂度 $O(n \log n)$，瓶颈在于给 $H$ 排序。

https://atcoder.jp/contests/abc487/submissions/81293071

---

### 题解 10：题解：AT_abc487_f [ABC487F] Uninchet

- 作者：_yzm6677_（UID 804115）
- 发布时间：2026-12-07 19:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4rj5pln3

不是，这个题远小于 E 吧，我感觉。

这个东西你很明显要树形 dp，那么一个显然的状态就是 $dp_{u,0/1}$ 表示 $u$ 的子树，且 $u$ 不去/去管它到父亲的边的最小代价。

然后转移的时候你显然的先假定所有儿子都去管它的父边，然后你考虑如果 $u$ 要去接管它到一个儿子 $v$ 的边，那么 $v$ 的代价就从 $dp_{v,1}$ 变成 $dp_{v,0}$，差的这部分就是反悔的收益。

那么把儿子的反悔收益排个序然后每次找接下来 $K$ 个，看反悔一次用 $K$ 的代价是否能得到更高的收益，能就一直反悔就行了，时间复杂度 $O(n\log n)$。瓶颈在排序。

```cpp
#include <bits/stdc++.h>
#define int long long
#define N 200010
using namespace std;
int n, k, c[N], dp[N][2];
vector <int> G[N];
void add(int u, int v) {G[u].push_back(v); G[v].push_back(u);}
void dfs1(int u, int p) {
    int sm = 0;
    vector <int> dlt;
    for(int v : G[u]) {
        if(v == p) continue;
        dfs1(v, u);
        sm += dp[v][1];
        dlt.push_back(dp[v][0] - dp[v][1]);
    }
    sort(dlt.begin(), dlt.end());
    int cur = sm;
    dp[u][0] = cur;
    dp[u][1] = cur + c[u];
    for(int i = 0; i < (int)dlt.size(); i++) {
        cur += dlt[i];
        int m = i + 1;
        dp[u][0] = min(dp[u][0], cur + (m + k - 1) / k * c[u]);
        dp[u][1] = min(dp[u][1], cur + (m + k) / k * c[u]);
    }
}
signed main() {
    cin.tie(0) -> sync_with_stdio(0);
    cin >> n >> k;
    for(int i = 1; i < n; i++) {
        int u, v; cin >> u >> v;
        add(u, v);
    }
    for(int i = 1; i <= n; i++) cin >> c[i];
    dfs1(1, 0);
    cout << dp[1][0];
    return 0;
}
```

---

### 题解 11：AT_abc487_f

- 作者：Big_Cake_awa（UID 1529225）
- 发布时间：2026-12-06 10:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ubwcnzfc

十分绅士的编号啊。话说这个题这怎么可能是蓝？

非常典题。设计 $f_{u,0/1}$ 表示 $u$ 解决了 $u$ 子树内的边后，没有/有对 $u$ 和父亲的连边染色的最小花费。

于是有一个 $O(\sum_u2^{deg(u)})$ 的做法，就是二进制枚举每个儿子和父亲的状态来转移。假设对于儿子 $v$，它的状态为 $s_v$，那么：

$$
f_{u,j}=\sum_{v\in son(u)}f_{v,s_v}+\left\lceil\frac{j+\sum_{v\in son(u)}(1-s_v)}{k}\right\rceil\times c_u
$$

考虑固定 $\sum_{v\in son(u)}(1-s_v)$ 时，如何最小化 $\sum_{v\in son(u)}f_{v,s_v}$。我们可以假设开始时所有边都被染色了，于是选择一条 $(v,u)$ 的边来染色就会增加 $f_{v,0}-f_{v,1}$ 的贡献。那么贪心的将 $f_{v,0}-f_{v,1}$ 从小到大排序选择即可，接着枚举 $\sum_{v\in son(u)}(1-s_v)$ 就行了。

时间复杂度 $O(n\log n)$，瓶颈在于排序。

:::success[AC code]
```cpp
const int N = 2e5 + 8;
int n, k;
int c[N];
vector<int> G[N];
ll f[N][2];
void dfs(int u, int fa) {
	vector<ll> vec, pre;
	ll sum = 0;
	f[u][0] = f[u][1] = 1e18;
	for(int v: G[u]) {
		if(v == fa) continue;
		dfs(v, u);
		sum += f[v][1];
		vec.pb(f[v][0] - f[v][1]);
	}
	sort(vec.begin(), vec.end());
	vec.insert(vec.begin(), 0);
	int len = vec.size();
	pre.resize(len + 1);
	pre[0] = 0;
	rep(i, 1, len - 1) pre[i] = pre[i - 1] + vec[i];
	rep(i, 0, len - 1) {
		f[u][0] = min(f[u][0], sum + pre[i] + 1ll * (i + k - 1) / k * c[u]);
		f[u][1] = min(f[u][1], sum + pre[i] + 1ll * (i + k) / k * c[u]);
	}
	if(len == 0) f[u][0] = 0, f[u][1] = c[u];
}
int main()
{		
	read(n); read(k);
	rep(i, 2, n) {
		int u, v;
		read(u), read(v);
		G[u].pb(v);
		G[v].pb(u);
	}
	rep(i, 1, n) read(c[i]);
	dfs(1, 0);
	print(f[1][0]);
	return 0;
}

```
:::

---

### 题解 12：题解：AT_abc487_f [ABC487F] Uninchet

- 作者：hanyu0722（UID 937522）
- 发布时间：2026-12-08 22:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8uaddde7

考虑树形 dp。

我们把目光放到一条边上去看。这条边连接一个父节点和一个子节点，因为它一定会被涂黑，如果子节点不涂，父节点就必须涂。

由此，我们自然地令 $dp_{x,0}$ 表示在 $x$ 的子树中，每条边都涂满黑色，且 $x$ 与它父节点的连边没有涂色的最小成本。$dp_{x,1}$ 表示 $x$ 与它父节点的连边涂黑的最小成本。最终答案就是 $dp_{root,0}$。

接下来考虑如何转移。首先，即使当前节点什么都不选，也至少有 $dp_{x,0}=\sum dp_{son,1}$。

然后，我们需要选择 $tK$ 条边涂色，其中 $t$ 为整数。虽然题目中说的是至多 $K$ 条，但我们也要尽量选满，毕竟不选就浪费了。我们先看只选 $K$ 条边时该如何处理。

接下来全都讨论非父边。带上父边也可以，就相当于少选了一条边分给上面。  
如果我们选了一条边，那么在子节点就不能选这条边了，也就是成本为 $dp_{son,0}$。否则，成本就是 $dp_{son,1}$。也就是说，如果我们选择了这条边，捞到的利润是 $dp_{son,1}-dp_{son,0}$。那么我们贪心地选出 $K$ 个捞到利润最大的点，连上边，同时带来 $C_x$ 的成本。

对于 $tK$ 的处理也同理。同时，$t$ 的大小一定不会超过子节点个数，所以时间复杂度是正确的。

时间复杂度大致为 $\mathcal{O}(n\log n)$。常数略大。

我的赛时代码写的较为复杂，用了好多特判处理边界，但也可作为参考。

::::info[代码]

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long 
#define N 200005 
int n,k;
int a[N];
__int128 dp[N][2];
vector <int> g[N]; 
void dfs(int x,int f){
	__int128 sum=0;
	vector <int> p,s;
	for (int i=0;i<g[x].size();i++){
		int t=g[x][i];
		if (t==f) continue;
		dfs(t,x);
		sum+=dp[t][1];
		p.push_back(dp[t][0]-dp[t][1]);
	}
	if (p.size()==0){
		dp[x][0]=0,dp[x][1]=a[x];
		return ;
	}
	sort(p.begin(),p.end());
	for (int i=0;i<p.size();i++) s.push_back((i?s[i-1]:0)+p[i]);
	dp[x][0]=sum,dp[x][1]=1e18;
	int cnt=0;
	do{	
		cnt++;
		int c=min((int)s.size(),cnt*k)-1,d=min((int)s.size(),cnt*k-1)-1;
		dp[x][0]=min(dp[x][0],sum+(c>=0?s[c]:0)+cnt*a[x]);
		dp[x][1]=min(dp[x][1],sum+(d>=0?s[d]:0)+cnt*a[x]);
	}
	while (s.size()>=cnt*k);
}
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);
	
	cin>>n>>k;
	for (int i=1;i<n;i++){
		int x,y;
		cin>>x>>y;
		g[x].push_back(y),g[y].push_back(x);
	}
	for (int i=1;i<=n;i++) cin>>a[i];
	dfs(1,0);
	cout<<(int)dp[1][0]; 
	return 0; 
}
```

::::

---

