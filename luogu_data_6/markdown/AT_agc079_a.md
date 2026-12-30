# AT_agc079_a [AGC079A] Tree Contraction Sequence

- 难度：省选/NOI−（difficulty=6）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc079_a

## 题目描述

有一棵包含 $N$ 个顶点的有根树。顶点编号为 $1,2,\ldots,N$，根为顶点 $1$。对于每个顶点 $v$（$2 \leq v \leq N$），其父节点为顶点 $P_v$，其中 $1 \leq P_v < v$。

每个顶点都保存着一个整数序列。初始时，顶点 $v$ 保存的序列为 $(v)$。

你需要执行以下操作 $N-1$ 次：

- 选择一个此前未被选过的顶点 $v$，满足 $2 \leq v \leq N$。设它在当前树中的父节点为 $u$。
- 将顶点 $v$ 的序列拼接到顶点 $u$ 的序列末尾。
- 将顶点 $v$ 收缩到其父节点 $u$ 中。具体来说，删除顶点 $v$，并将它的所有子节点改为顶点 $u$ 的子节点。

求有多少种操作顺序，使得所有操作完成后，唯一剩下的顶点 $1$ 所保存的序列恰好为 $(1,2,\ldots,N)$。答案对 $998244353$ 取模。如果两种操作顺序所选顶点构成的序列不同，则认为这两种操作顺序不同。

给定 $T$ 组测试数据，请分别求解。

## 输入格式

输入从标准输入读入，格式如下：

> $T$  
> $\mathrm{case}_1$  
> $\mathrm{case}_2$  
> $\vdots$  
> $\mathrm{case}_T$

每组测试数据的格式如下：

> $N$  
> $P_2$ $P_3$ $\ldots$ $P_N$

## 输出格式

对于每组测试数据，输出一行答案。

## 样例

### 样例输入 #1

```text
6
4
1 2 1
5
1 1 3 3
2
1
5
1 2 3 4
4
1 1 1
8
1 1 2 4 2 6 3
```

### 样例输出 #1

```text
2
6
1
24
1
24
```

## 提示

## 样例解释 1

以第一组测试数据为例，若按 $3,2,4$ 的顺序选择顶点，则序列变化如下：

- 选择顶点 $3$ 后，顶点 $2$ 的序列变为 $(2,3)$。
- 选择顶点 $2$ 后，顶点 $1$ 的序列变为 $(1,2,3)$。
- 选择顶点 $4$ 后，顶点 $1$ 的序列变为 $(1,2,3,4)$。

满足条件的顶点选择顺序共有 $2$ 种，分别为 $(2,3,4)$ 和 $(3,2,4)$。

## 数据范围

- $1 \leq T \leq 125000$。
- $2 \leq N \leq 250000$。
- $1 \leq P_v < v$（$2 \leq v \leq N$）。
- 单个输入中，所有测试数据的 $N$ 之和不超过 $250000$。
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：题解：AT_agc079_a [AGC079A] Tree Contraction Sequence

- 作者：TrueGod（UID 1080419）
- 发布时间：2026-11-11 08:16
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/r86swm7f

操作的过程太过复杂，考虑将题面简化。

发掘一下性质，如果想让一种删除方案合法，那么任何时刻对于每个结点 $u$ 其所对应的序列都必须是连续的，所以我们可以用一个区间 $[u,r_u]$ 来表示 $u$ 对应的序列。那么在删除结点 $v$ 时，我们要求其父亲 $u$ 满足 $r_u=v-1$，此时我们知道 $(u,r_u]$ 范围内的结点已经全部被删除，也就是说，在删除 $v$ 之前，我们必须先删除所有满足 $u\lt x\lt v$ 的点 $x$。更进一步，我们发现这个条件就等价于 $p_v\lt x\lt v$。

容易发现这个条件是充要的。现在对于每个 $u$，我们要求 $p_u\lt x\lt u$ 的 $x$ 要先被删除，这是经典问题。让所有 $x$ 向 $u$ 连边就变为拓扑序计数。但是一般 DAG 的拓扑序计数是 NPC 问题，考虑优化图的结构。

注意到对于 $x$ 可以只保留出边编号最小的边，且不会影响拓扑关系。简单证明一下，设 $x$ 的编号最小出边为 $\text{out}(x)$，对于所有 $x$ 在原图上的出边 $u$，都有 $p_u\le x\le \text{out}(x)\le u$，若 $u=\text{out}(x)$ 就已经连了这条边，否则一直令 $x\gets \text{out}(x)$ 一定能到达 $u$。而很显然，DAG 的反图不会改变拓扑序，且这张 DAG 的反图每个点的入度最多为 $1$，所以变成了一个森林。

建图过程可以使用单调栈实现，问题转化为树上拓扑序计数，可以在 $\mathcal{O}(n)$ 的时间内解决。具体地，设 $f_u$ 表示 $u$ 子树内的拓扑序数，则有

$$
f_u=\frac{(\text{siz}_u-1)!}{\prod_{v\in\text{son}(u)}\text{siz}_v!}\prod_{v\in \text{son}(u)} f_v
$$

```cpp
#include<bits/stdc++.h>
using namespace std;using ll=long long;const int N=250005,mod=998244353;
ll T,n,p[N],fa[N],f[N],sz[N],fac[N],inv[N];vector<int>G[N];
ll pw(ll n,ll m,ll p){ll res=1;while(m){if(m&1)res=res*n%p;n=n*n%p,m>>=1;}return res;}
void dfs(int u){sz[u]=f[u]=1;for(int v:G[u])dfs(v),sz[u]+=sz[v],f[u]=f[u]*f[v]%mod*inv[sz[v]]%mod;f[u]=f[u]*fac[sz[u]-1]%mod;}
main(){
    fac[0]=1;for(int i=1;i<=250000;i++)fac[i]=fac[i-1]*i%mod;
    inv[250000]=pw(fac[250000],mod-2,mod);for(int i=249999;i>=0;i--)inv[i]=inv[i+1]*(i+1)%mod;
    for(cin>>T;T--;) {
        vector<int>s;cin>>n;for(int i=1;i<=n;i++)G[i].clear();for(int i=2;i<=n;i++)cin>>p[i],fa[i]=1;
        for(int i=n;i>=2;i--){while(s.size()&&p[s.back()]>=i)s.pop_back();if(s.size())fa[i]=s.back();s.push_back(i);}
        for(int i=2;i<=n;i++)G[fa[i]].push_back(i);dfs(1);cout<<f[1]<<'\n';
    }
}
```

---

### 题解 2：题解：AT_agc079_a [AGC079A] Tree Contraction Sequence

- 作者：SegmentTree_（UID 716260）
- 发布时间：2026-11-11 07:57
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/hd0s6oam

设 $a_i$ 表示点 $i+1$ 是第几个被操作的，显然 $a$ 是一个 $1$ 到 $n-1$ 的排列。  

设 $fa_i$ 为点 $i+1$ 的父亲，一个 $a$ 合法当且仅当对所有 $i\in[1,n-1]$，都有 $a_i=\max_{j=fa_i}^{i}a_j$。  

:::info[证明]
用 $b_i$ 表示 $a_{i-1}$，$P_i$ 为 $i$ 的父亲。  
在任意时刻，一个点的序列都是递增的，不然它接到 $1$ 的序列后就寄了。  

对点 $i$，若存在点 $j\in(fa_{i-1},i]$，$j$ 比 $i$ 晚操作，操作 $i$ 后，$i$ 父亲的序列就会缺一个 $j$。你发现 $j$ 补不上去，就寄了，所以这个条件是必要的。  

操作 $u$ 时，设 $f$ 为 $u$ 当前的父亲，$v$ 为 $f$ 序列的结尾，$w$ 为 $f$ 的儿子，且是 $v$ 的祖先。显然有 $w\le v,b_w<b_u,b_v<b_u$。反证，假设 $v>u$。  

若 $w>u$，根据条件有 $b_w>b_u$，与 $b_w<b_u$ 矛盾。  
若 $w<u$，则 $w<u<v$，$w$ 到 $v$ 的路径上一定存在一个点 $y$ 使得 $u\in(P_y,y)$。你发现 $b_u>b_y$，与条件矛盾。  
也就是说，$v<u$，那么这个条件就是充分的。
:::

从左往右扫描 $i$，不断地令 $fa_i\gets\min_{j=fa_i}^{i}fa_j$。你发现这样做的好处是对 $a$ 的限制不变，且所有 $[fa_i,i]$ 区间要么不交要么有包含关系。  

对区间 $[fa_i,i]$，定义它的权值为 $n-a_i+1$，现在的限制是对每个区间，它的权值都要小于它所有子区间的权值。  

你发现这是一个树的拓扑序状物，根据经典结论，答案就是 $\frac{(n-1)!}{\prod_{i=1}^{n-1}siz_i}$。其中 $siz_i$ 表示 $[fa_i,i]$ 的子树大小，也就是 $i-fa_i+1$。  

场上比较唐，写了个树状数组查询后缀最小值，实际上用并查集就行了。  
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N = 5e5+5;
#define ll long long
#define ull unsigned ll
#define lid (id << 1)
#define rid (id << 1 | 1)
typedef pair<int, int> pii;
mt19937_64 rnd(chrono::steady_clock::now().time_since_epoch().count());
namespace Pinball{
	const int P = 998244353;
	int n, fac[N], inv[N];
	int qpow(int a, int b){
		int r = 1;
		while (b){
			if (b & 1) r = (ll)r * a % P;
			a = (ll)a * a % P;
			b >>= 1;
		}
		return r;
	}
	int a[N], tr[N];
	void add(int p, int k){
		for (;p;p -= p & -p) tr[p] = min(tr[p], k);
	}
	int query(int p){
		int r = 1e9;
		for (;p <= n;p += p & -p) r = min(r, tr[p]);
		return r;
	}
	int ans;
	void Purgatory(){
		cin >> n;
		--n;
		for (int i = 1;i <= n;i++) tr[i] = 1e9;
		for (int i = 1;i <= n;i++){
			cin >> a[i];
			add(i, a[i]);
			while (1){
				int t = query(a[i]);
				if (t == a[i]) break;
				a[i] = t;
			}
			add(i, a[i]);
		}
		ans = 1;
		for (int i = 1;i <= n;i++) ans = (ll)ans * i % P;
		for (int i = 1;i <= n;i++) ans = (ll)ans * qpow(i - a[i] + 1, P - 2) % P;
		cout << ans << '\n';
	}
}
signed main(){
	cin.tie(0)->sync_with_stdio(false);
	int T = 1;
	cin >> T;
	while (T--) Pinball::Purgatory();
	return 0;
}
```

---

### 题解 3：题解：AT_agc079_a [AGC079A] Tree Contraction Sequence

- 作者：wyyinput（UID 1077933）
- 发布时间：2026-11-10 21:59
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/5n0nxu45

对于所有满足 $2\le u\le n$ 的 $u$，令 $v$ 为**不在** $u$ 子树中的所有编号大于 $u$ 的点中编号最小的点。若 $v$ 存在，则必然地，$u$ 必须早于 $v$ 操作。因为树的连边方式保证父节点的编号一定小于儿子节点的编号，而 $v$ 不在 $u$ 的子树且 $v>u$，所以 $v$ 不为 $u$ 的祖先，$u$ 也不为 $v$ 的祖先。如果先操作 $v$，则 $fa_v$ 的序列将变得不连续，一定不合法。

那么怎么找所有这样的偏序关系 $u<v$ 呢？考虑将节点编号作为下标建立线段树，对每个区间维护 $dfn$ 的最小值和最大值。对于 $u$，就可以二分找到第一个 $\max_{dfn}>dfn_u+siz_u-1$ 点或第一个 $\min_{dfn}<dfn_u$ 的点。由于我不会高级算法，这部分我是 $O(N\log^2N)$ 的。就是每二分一次调用一次 $Query$。

我们已经找到了所有这样的偏序关系 $u<v$，把 $v$ 作为 $u$ 的父亲建立新的树（森林）。记 $siz_u$ 表示在新树（森林）中 $u$ 的子树大小（包含 $u$），则答案为：

$$$
ans=\frac{(n-1)!}{\prod\limits_{i=2}^{n}siz_i}
$$$

$(n-1)!$ 相当于所有方案，包括不合法的。对于每一个 $i$，$i$ 必须晚于所有 $i$ 的子树内的点，相当于在这些点中固定了 $i$ 的位置，因此总方案数要除以 $siz_i$。

[Code](https://atcoder.jp/contests/agc079/submissions/80714493)。

---

### 题解 4：AT_agc079_a [AGC079A] Tree Contraction Sequence题解

- 作者：sword7level（UID 907430）
- 发布时间：2026-12-14 09:16
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3wygfl3r

### 题意：
题目说给定一棵 $n$ 个节点的树，树上每个节点有一个序列，初始时节点 $u$ 的序列为 $\{u\}$，你可以操作 $n-1$ 次，每次操作选择一个点 $v$，将它的序列接在它的父亲 $u$ 后面，将它的子节点变成它父节点的子节点并删去 $v$，求最终序列为 $1,2,\cdots,n$ 的操作方案数。
### 题目分析：
首先我们想当前要凑成满足题目条件的序列，能删除 $v$ 的充要条件。我们不难发现，我们设 $v$ 的父亲为 $u$，它的序列为 $[u,r]$，那么能删 $v$ 的充要条件即为 $v=r+1$。我们要使 $v$ 等于 $r+1$，那么所有 $x$ 满足 $u<x<v$ 的都需要先删除。那么我们就构成了一个删除顺序的约束。

有顺序我们可以想到拓扑排序，我们建图将先选的连向后选的，那么答案就转化为求拓扑排序数量，但对于普通的图计算数量是不可做的。我们发现对于每个点只连向它的出边编号最小的点就是对的。这样整个图就成了一个森林。我们可以计数，首先总的数量即为 $(n-1)!$，由于一个点的子树内的点要先于它，它一定是最后一个那么他们的相对顺序是确定的，所以我们需要除以 $siz_i$，那么答案即为：
$$\frac{(n-1)!}{\prod _{i=2}^n{siz_i}}$$
我们可以将树建出来求，也可以直接隐性建树用单调栈解决。
### 代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
const int mod=998244353,N=3e5+10;
inline ll read(){
	ll w=0,f=1;
	char ch=getchar();
	while(ch<'0' || '9'<ch){
		if(ch=='-') f=-1;
		ch=getchar();
	}
	while('0'<=ch && ch<='9'){
		w=(w<<3)+(w<<1)+(ch^48);
		ch=getchar();
	}
	return w*f;
}
inline void write(ll x){
	if(x<0){
		putchar('-');
		x=-x;
	}
	if(x>=10) write(x/10);
	putchar(x%10+'0');
}
int t,n,p[N],siz[N];
ll frac[N];
inline ll qpow(ll a,ll b){
	ll res=1,base=a%mod;
	while(b){
		if(b&1) (res*=base)%=mod;
		(base*=base)%=mod;
		b>>=1; 
	}
	return res;
}
stack<int> stk;
signed main(){
	cin.tie(0);cout.tie(0);
	t=read();
	frac[0]=1;
	for(int i=1;i<=N-10;i++) frac[i]=frac[i-1]*i%mod; 
	while(t--){
		n=read();
		ll ans=frac[n-1];
		while(!stk.empty()) stk.pop();
		for(int i=2;i<=n;i++){
			p[i]=read();
			siz[i]=1;
			while(!stk.empty() && stk.top()>p[i]) siz[i]+=siz[stk.top()],stk.pop();
			//cerr<<"siz"<<i<<':'<<siz[i]<<'\n';
			(ans*=qpow(siz[i],mod-2))%=mod;
			stk.push(i); 
		} 
		write(ans);putchar('\n');
	}
	return 0;
}


```

---

### 题解 5：题解：AT_agc079_a [AGC079A] Tree Contraction Sequence

- 作者：Imerance1018（UID 1016560）
- 发布时间：2026-11-15 19:27
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ulv357mb

首先给每个非根节点 $i$ 定义 $t_i$ 表示 $i$ 是其被压缩到父亲的时间，则 $t[2,n]$ 是一个 $[1,n-1]$ 的排列。容易得到对于所有 $j \in [p_i+1,i-1]$，都有 $t_j<t_i$，且这显然是充要的。因此问题转化为了 DAG 上拓扑序计数。

考虑去掉多余的边，发现从左往右扫描 $i$ 连边，则只有区间内出度为 $0$ 的点向 $i$ 连边有用，因此最后的图是根向森林，拓扑序计数是简单的。使用 set 维护所有出度为 $0$ 的点即可，复杂度 $O(n \log n)$。

::::success[Code]
```cpp
#include<bits/stdc++.h>
#define rep(i,a,b) for(int i=(a);i<=(int)(b);i++)
#define pb emplace_back
using namespace std;
const int N=3e5+10,mod=998244353;
int fac[N],inv[N];
void init(int lim=3e5)
{
    fac[0]=fac[1]=inv[1]=1;
    rep(i,2,lim)
        fac[i]=1ll*fac[i-1]*i%mod,inv[i]=(mod-1ll*inv[mod%i]*(mod/i)%mod);
}
int n,fa[N],sz[N];
vector<int> G[N];
set<int> pos;
void dfs(int x)
{
    sz[x]=1;
    for(auto y:G[x]) dfs(y),sz[x]+=sz[y];
}
void solve()
{
    cin>>n;
    rep(i,2,n) cin>>fa[i];
    rep(i,2,n) G[i].clear(),sz[i]=0;
    pos.clear();
    rep(i,2,n)
    {
        auto it=pos.upper_bound(fa[i]);
        while(it!=pos.end()&&(*it)<i) G[i].pb(*it),it=pos.erase(it);
        pos.insert(i);
    }
    rep(i,1,n) sz[i]=1;
    for(auto rt:pos) dfs(rt);
    int res=fac[n-1];
    rep(i,2,n) res=1ll*res*inv[sz[i]]%mod;
    cout<<res<<"\n";
}
int main()
{
    ios::sync_with_stdio(false),cin.tie(0),cout.tie(0);
    init();
    int T; cin>>T;
    while(T--) solve();
    return 0;
}
``````
::::

---

### 题解 6：题解：AT_agc079_a [AGC079A] Tree Contraction Sequence

- 作者：Danslapiscine（UID 552262）
- 发布时间：2026-11-14 22:46
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/e7g6fhlh

分析一下操作过程，关注两个相邻的操作点 $i-1,i$。限制就可以表述为“在子树 $lca(i-1,i)$ 内，所有 $<i$ 的点都必须在 $i$ 之前操作”。

这个限制不好看，尝试模拟一下维护限制的过程，从 $i-1$ 向后枚举。枚举到第一个在子树外的点 $p$，此时已经维护了 $[p+1,i-1] < i$，还有在 $p+1$ 时维护的限制，由于子树 $lca(i-1,i)$ 包含于子树 $lca(p,p+1)$，所以其他限制自动满足，就不用继续枚举了。

这时限制变成了 $n$ 个 $[l,r]<r+1$，区间有可能相交，但显然可以合并成包含关系，后面就好做了。

具体实现就是用单调栈维护点 $p$，后面 dp 时设 $f_i$ 表示考虑 $i$ 的限制区间内的合法方案数。然后就可以乱生成出一个 $O(n \log n)$ 的做法，成功被线性做法打包了\

```cpp
#include <bits/stdc++.h>
using namespace std;
const int mod = 998244353;
int fac[2500002], inv[2500002], invfac[2500002];
int C(int x,int y){
	return 1ll * fac[x] * invfac[x-y] % mod * invfac[y] % mod;
}
int fa[22][2500002];
int dep[2500002];
int lca(int x,int y){
	if(dep[x] < dep[y]) swap(x, y);
	for(int i=20;i>=0;i--){
		if(dep[fa[i][x]] >= dep[y]) x = fa[i][x];
	}
	if(x == y) return x;
	for(int i=20;i>=0;i--) {
		if(fa[i][x] != fa[i][y]) x = fa[i][x], y = fa[i][y];
	}
	return fa[0][x];
}

int TAT;
int n, p[250002], r[2500002];
int minr[22][2500002], logg[2500002];
int getmin(int l,int r){
	int id = logg[r-l+1];
	return min(minr[id][r], minr[id][l+(1<<id)-1]);
}
int st[2500002], sttop;
int f[2500002], c[25000002];

int main(){
	logg[1] = 0;
	for(int i=2;i<=250000;i++) logg[i] = logg[i/2] + 1;
	
	fac[0] = 1, inv[1] = 1, invfac[0] = 1;
	for(int i=1;i<=250000;i++) fac[i] = 1ll * fac[i-1] * i % mod;
	for(int i=2;i<=250000;i++) inv[i] = 1ll * inv[mod%i] * (mod-mod/i) % mod;
	for(int i=1;i<=250000;i++) invfac[i] = 1ll * invfac[i-1] * inv[i] % mod;
	
	scanf("%d",&TAT);
	
	while(TAT--){
		scanf("%d",&n);
		for(int i=2;i<=n;i++) scanf("%d",&p[i]);
		dep[1] = 1;
		for(int i=2;i<=n;i++){
			dep[i] = dep[p[i]]+1;
			fa[0][i] = p[i];
		}
		for(int i=1;i<=20;i++){
			for(int j=1;j<=n;j++){
				fa[i][j] = fa[i-1][fa[i-1][j]];
			}
		}
		f[1] = 1, c[1] = 0;
		sttop = 0;
		for(int i=2;i<=n;i++){
			if(p[i] != i-1) r[i] = i-2;
			else r[i] = i-1;
			int LCA = lca(i-1, i); 
			while(sttop >= 2 && dep[lca(i-1, st[sttop-1])] >= dep[LCA]) {
				if(st[sttop-1] == LCA) {
					r[i] = st[sttop-1]; 
					break;
				}
				else {
					r[i] = st[sttop-1] - 1;
					st[sttop-1] = st[sttop], sttop--;
				}
			}
			while(r[i]+1 != i && getmin(r[i]+1,i-1) != r[i]) r[i] = getmin(r[i]+1, i-1);
			minr[0][i] = r[i];
			for(int j=1;j<=20;j++) minr[j][i] = min(minr[j-1][i], minr[j-1][i-(1<<(j-1))]);
			st[++sttop] = i;
		}
		n++;
		r[n] = 1;
		for(int i=2;i<=n;i++){
			f[i] = 1, c[i] = 1;
			int p = i-1;
			while(p > r[i]){
				f[i] = 1ll * C(c[i]+c[p]-1, c[p]) * f[p] % mod * f[i] % mod;
				c[i] = c[i] + c[p];
				p = r[p];
			}
		}
		printf("%d\n",f[n]);
	}
	
	return 0;
}
```

---

### 题解 7：题解：AT_agc079_a [AGC079A] Tree Contraction Sequence

- 作者：stripe_python（UID 928879）
- 发布时间：2026-11-12 17:07
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ffh2j0la

> 给定一棵 $n$ 个节点的有根树，保证 $\text{fa}_i \in [1,i)$。初始每个节点上有序列 $a_u=[u]$，进行 $n-1$ 次操作：
>
> - 选定 $v$ 并令 $u=\text{fa}_v$，令 $a_u \gets a_u+a_v$。$+$ 表示序列拼接。
> - 删去 $v$ 并将 $v$ 的儿子接到 $u$ 上。
>
> 对操作序列计数，满足最终 $a_1=[1,2,\cdots,n]$。
>
> 多测，$\sum n \le 2.5 \times 10^5$，2 秒，1024 MB。

首先可以发现，任意时刻 $a_u$ 必须是以 $u$ 为左端点的连续区间。不妨记 $a_u=[u,r_u]$。

折叠 $v \to u$ 时，必须满足 $v=r_u+1$，随后 $r_u \gets r_v$。从而操作 $v$ 前，标号 $p_v+1 \sim v-1$ 必须全部删去，其中 $p_v$ 是 $v$ 的原父亲。

设删去 $u$ 的时刻为 $t_u$，合法的充要条件为
$$
t_x<t_v,\quad \forall v \ge 2 \land  x \in (p_v,v)
$$
只要对 $2\sim n$ 的排列 $t_2 \sim t_n$ 计数。对 $x \in (p_v,v)$ 连边 $x \to v$ 转化为 DAG 拓扑序计数。

设 $x$ 的最小出边为 $y$，另有 $x\to v$，则
$$
p_v<x<y<v
$$
从而 $y \to v$ 存在。原图 $x \to v$ 可由 $x \to y \to v$ 传递，故只保留 $x \to v$ 等价。

出度 $\le 1$ 的 DAG 就是森林，而叶向树拓扑序计数有经典结论
$$
\boxed{\dfrac{(n-1)!}{\prod \limits_{v=2}^n \text{siz}_v}}
$$
最后考虑如何构造森林。扫描 $v=2\to n$，用单调栈维护未确定出边的 $x$。扫到 $v$ 时将 $p_v<x$ 的 $x$ 全部弹出，并连边 $x \to v$ 即可。

容易做到 $O(n)$ 复杂度。

```cpp
const int N = 2.5e5 + 5;
int n, p[N], siz[N];
vector<int> e[N];

void _main() {
    cin >> n;
    for (int i = 1; i <= n; i++) e[i].clear();
    for (int i = 2; i <= n; i++) cin >> p[i];
    stack<int> st; st.emplace(1);
    mint res = 1;
    for (int v = 2; v <= n; v++) {
        siz[v] = 1;
        while (!st.empty() && st.top() > p[v]) 
            siz[v] += siz[st.top()], st.pop();
        st.emplace(v);
        res /= siz[v];
    }
    for (int i = 1; i < n; i++) res *= i;
    cout << res << '\n';
}
```

---

### 题解 8：题解：AT_agc079_a [AGC079A] Tree Contraction Sequence

- 作者：_shiny_（UID 1727214）
- 发布时间：2026-11-11 10:29
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/n6ubv4pm

建辅助树，表示操作顺序的约束：把每个点向“合并时间一定早于它的点”连边。答案即为树的拓扑序个数 $n! \prod \frac{1}{\text{siz}_u}$，其中 $\text{siz}_u$ 表示 $u$ 的子树大小。关键问题在于如何建树。

首先把条件具体化：所有点 $u$ 在被合并时它的父节点数字恰好最后一个数是 $u-1$。这要求 $u$ 的合并时间晚于 $\text{LCA}(u, u-1) \rightsquigarrow u-1$ 上的所有点。

从小到大枚举 $u$ 和 $u-1$。向上述点连边（如果路径上的点已经有父亲，或者 $u-1$ 是 $u$ 的父节点，就不连边）。这样一定是对的，因为不连边的情况当且仅当已经把点挂到了更强的约束上。

这么说可能有些抽象。看图，黑的是原边，绿的是辅助树。

![](https://cdn.luogu.com.cn/upload/image_hosting/qamsd02k.webp)

::::info[code]

```cpp line-numbers
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=250005,p=998244353;
int n,fa[N][20],dep[N],siz[N],fac[N];
vector<int>g1[N],g2[N];
bitset<N> chld;
void dfs1(int u){
	for(int i=1;i<20;i++)
		fa[u][i]=fa[fa[u][i-1]][i-1];
	for(int v:g1[u]){
		dep[v]=dep[u]+1;
		fa[v][0]=u;
		dfs1(v);
	}
}
void dfs2(int u){
	siz[u]=1;
	for(int v:g2[u]){
		dfs2(v);
		siz[u]+=siz[v];
	}
}
int LCA(int u,int v){
	if(dep[v]>dep[u])
		swap(u,v);
	for(int i=19;i>=0;i--)
		if(dep[fa[u][i]]>=dep[v]){
			u=fa[u][i];
		} 
	if(u==v) return u;
	for(int i=19;i>=0;i--)
		if(fa[u][i]!=fa[v][i])
			u=fa[u][i],v=fa[v][i];
	if(u==v) return u;
	return fa[u][0];
}
int qpow(int a,int b){
	int ans=1;
	while(b){
		if(b&1) ans=ans*a%p;
		a=a*a%p;
		b>>=1;
	}
	return ans;
}
int inv(int a){
	return qpow(a,p-2);
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int T;cin>>T;
	fac[1]=1;
	for(int i=2;i<N;i++)
		fac[i]=fac[i-1]*i%p;
	while(T--){
	
	cin>>n;
	for(int i=2;i<=n;i++){
		cin>>fa[i][0];
		g1[fa[i][0]].push_back(i);
	}
	fa[1][0]=1,dep[1]=1;dfs1(1);
	for(int i=2;i<=n;i++){
		if(fa[i][0]==i-1) continue;
		int w=LCA(i,i-1);
		for(int j=i-1;j!=w;j=fa[j][0]){
			if(!chld[j]){
				g2[i].push_back(j);
				chld[j]=1;	
			}
		}
	}
	for(int i=2;i<=n;i++)
		if(!chld[i]) g2[1].push_back(i);
	dfs2(1);
	int ans=fac[n];
	for(int i=1;i<=n;i++)
		ans=ans*inv(siz[i])%p;
	cout<<ans<<'\n';
	for(int i=1;i<=n;i++){
		g1[i].clear(),g2[i].clear();
		siz[i]=0;
	}
	chld=0;
	
	}
	return 0;
}
```

::::

每次找 $\text{LCA}(u, u-1) \rightsquigarrow u-1$ 上的所有点是 $\mathcal{O}(n^2)$ 的。用并查集维护从节点 $u-1$ 开始往原树上方找，最近的、且尚未在辅助树中被连边的祖先节点。时间复杂度变为 $\mathcal{O}(n \alpha(n))$。

```cpp
for(int i=2;i<=n;i++){
		if(fa[i][0]==i-1) continue;
		int w=LCA(i,i-1);
		for(int rt=Find(i-1);dep[rt]>dep[w];rt=Find(rt)){
			g2[i].push_back(rt);
			dsu[Find(rt)]=Find(fa[rt][0]); 
		}
	}
```

---

### 题解 9：题解：AT_agc079_a [AGC079A] Tree Contraction Sequence

- 作者：Ekin123（UID 2319391）
- 发布时间：2026-11-11 16:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3a6zr87v

好题啊！

### 题面翻译

给出一颗满足父结点编号小于自己编号的有根树，每个结点带有一个序列。初始时结点 $u$ 带有的序列为 $(u)$。现计算满足以下条件的 $2,3,\ldots,n$ 的排列的数量：

- 对排列中的每一项（该项记为 $u$）依次操作：
  - 将编号 $u$ 的结点带有的序列直接拼接到其当前的父结点所带有序列的末尾；
  - 将编号 $u$ 的结点的所有子树接到其当前父结点下作为其父结点的子树；
  - 删除结点 $u$。
- 操作完成后，结点 $1$ 带有的序列恰为 $(1,2,\ldots,n)$。

---

### 思路

:::info[关键观察]{open}
1. 在任意时刻，结点 $u$ 带有的序列均形如 $(u,u+1,\ldots,R_u)$。
2. 令标号 $u$ 所属的结点所带序列为 $(v,v+1,\ldots,R_v)$，则 $u=v$ 当且仅当 $u$ 未被合并至其他结点。
3. $v$ 未被合并时，标号 $P_v$ 恒在 $v$ 目前父结点带有的序列中。
:::

:::success[证明]
1. 序列显然应为连续的一段区间，若某一时刻违反，由于序列只会拼接，不会分裂，最终结点 $1$ 处得到的序列将不是区间，与题意矛盾。又由于只会做尾插，所以在结点 $u$ 未被合并期间，$u$ 一定恒在其所属序列第一项。
2. 由 (1.) 的证明可得。
3. 原树上由 $P_v$ 到根的整条链为 $P_v,P_{P_v},\ldots,1$，结点只能合并到父结点，因此 $P_v$ 标号恒在这条链的深度最大的未被合并的结点带有的序列中。同时 $v$ 只要未被合并，其父结点也一定是这条链的深度最大的未被合并的结点，此时得证。
:::

显然地，为了保证在合并序列时两个结点 $u,v$（$u$ 是 $v$ **当前**父结点，不一定是 $P_v$）带有的序列仍可以拼接起一个区间，两个序列 $(u,u+1,\ldots,R_u)$ 和 $(v,v+1,\ldots,R_v)$ 应满足 $R_u = v-1$。

由命题 (3.) 知 $P_v$ 一定在 $u$ 带有的序列中，所以 $P_v$ 与 $v-1$ 在同一块中，所以开区间 $(P_v,v)$ 内的所有点均已被合并，换句话说，早于结点 $v$ 被合并。因此，设结点 $u$ 第 $t_u$ 个被合并，则：$v$ 可被合并当且仅当 $\forall P_v<w<v,t_w<t_v$。

至此问题被转化为给定偏序集的拓扑序计数，然而这还不够简单，因为据此直接建出图来计数是 #P-Complete 问题，考虑优化结构。

![](https://cdn.luogu.com.cn/upload/image_hosting/s070u2dk.webp)

发现对于这样的结构，边 $(1,3)$ 可以被省略，$(1,2),(2,3)$ 两条边即可刻画该结构且不影响结果。

对于任意 $x$，考虑所有 $w$ 满足 $P_w<x<w$，这对应一条边 $(x,w)$，表明应先将 $x$ 合并掉才能合并 $w$。现在，抽出两个满足上述条件的 $w_1,w_2$，则有 $P_{w_2}<x,x<w_1$。不妨设 $w_1<w_2$，则 $P_{w_2}<x<w_1<w_2$，则 $P_{w_2}<w_1<w_2$，又多出一条边 $(w_1,w_2)$。

现在就有结构 $(x,w_1),(x,w_2),(w_1,w_2)$，依据我们的推导，可以忽略 $(x,w_2)$ 一边。对所有符合条件的 $w$ 打擂台就可以直接归纳得每个点 $x$ 只需拿出最小的满足条件的一个 $w$ 并连边，建出这个图来计数即可。

记最小的满足条件的这个 $w=n(x)$，若没有这样的 $w$，在实现上可记 $n(x)=0$。

此时我们发现 $n(x)$ 相对 $x$ 至多只有一个，同时又大于 $x$，意味着所有边 $(x,n(x))$ 构成的图无环，遂构成森林。那此时我们已经转化问题为最基本，即森林拓扑序的计数。有简单结论：设森林中每个结点的子树大小为 $sz_u$，设森林总点数为 $n$，则总数为 $\dfrac{n!}{\prod_usz_u}$。此处由于结点 $1$ 不被合并，所以答案即为
$$
\dfrac{(n-1)!}{\prod_{u=2}^{n}sz_u}
$$
。

最后，我们只要解决森林建边的问题，这可以用单调栈简单地实现。

时间复杂度 $\mathcal O(n)$，前提是使用[线性求逆元](https://www.luogu.com.cn/problem/P3811)。

附 [AC 记录](https://atcoder.jp/contests/agc079/submissions/80759986)。

---

