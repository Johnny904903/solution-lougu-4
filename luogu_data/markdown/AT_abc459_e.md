# AT_abc459_e [ABC459E] Select from Subtrees

- 难度：提高+/省选−（difficulty=4）
- 标签：树形 DP, 组合数学
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc459_e

## 题目描述

有一个 $N$ 个结点的有根树，节点编号为 $1 \sim N$，$1$ 是根，$i$ 的父亲是 $P_i$。

现在点 $i$ 上有 $C_i$ 颗糖。所有糖两两不同。现在，有 $N$ 只松鼠，第 $i$ 只松鼠必须取 $i$ 的子树中的 $D_i$ 颗糖并且吃下去。

求不同的方案的总数，$\bmod \ 998244353$。

如果在两个方案中，有一只松鼠吃的糖的集合不同，那么这两个方案就是不同的。

如果无方案，输出 $0$。

## 输入格式

第一行一个整数 $N$，意义见题面。

第二行 $N - 1$ 个整数 $P_2, P_3, \dots, P_N$，意义见题面。

第三行 $N$ 个整数 $C_i$，意义见题面。

第四行 $N$ 个整数 $D_i$，意义见题面。

## 输出格式

一行一个整数，表示你求出的方案数 $\bmod \  998244353$。

## 样例

### 样例输入 #1

```text
5
1 1 3 3
1 2 1 2 3
1 1 3 1 1
```

### 样例输出 #1

```text
144
```

### 样例输入 #2

```text
2
1
1 1
2 1
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
3
3 1
1000000000 1 1
1 1 1
```

### 样例输出 #3

```text
1755647
```

## 提示

## 样例 1 解释

我们把在节点 $1$ 的糖称作 $1$ 号糖，在节点 $2$ 的糖称作 $2, 3$ 号糖，以此类推。

松鼠们可以以以下方式吃糖：

- $1$ 号松鼠吃 $3$ 号糖。
- $2$ 号松鼠吃 $2$ 号糖。
- $3$ 号松鼠吃 $4, 7, 9$ 号糖。
- $4$ 号松鼠吃 $6$ 号糖。
- $5$ 号松鼠吃 $8$ 号糖。

注意到下面的方案与上面的方案不同：

- $1$ 号松鼠吃 $\bold{2}$ 号糖。
- $2$ 号松鼠吃 $\bold{3}$ 号糖。
- $3$ 号松鼠吃 $4, 7, 9$ 号糖。
- $4$ 号松鼠吃 $6$ 号糖。
- $5$ 号松鼠吃 $8$ 号糖。

总共有 $144$ 种方案，所以输出 $144 \bmod 998244353 = 144$。

## 样例 2 解释

两个节点各有一颗糖，所以两个松鼠无法按照题目的要求吃糖。

所以，输出 $0$。

## 样例 3 解释

注意输出答案时要 $\bmod \  998244353$

## 数据范围

- $1 \le N \le 2 \times 10^5$
- $1 \le P_i \le N$
- $1 \le C_i \le 10^9$
- $\sum D_i \le 10^6$

## 题解（共 23 篇，已抓取 23 篇）

### 题解 1：AT_abc459_e 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2026-05-24 20:07
- 点赞：23
- 原文链接：https://www.luogu.com.cn/article/7dg8htav

我说 E 比 D 简单有没有懂的。/ll

话说小松鼠怎么不吃松果改吃糖果了。

---

树形 DP。

我们定义 $dp_i$ 表示当前考虑了以 $i$ 为根的子树的所有小松鼠的取糖果情况的方案数。

转移呢，对于一个节点 $u$ 和它的所有儿子节点 $v$。令 $sumc_u$ 表示以 $u$ 为根的子树内的所有 $c$ 值之和，$sumd_u$ 同理。不难得到转移方程 $dp_u = \binom{sumc_u - sumd_u + d_u}{d_u} \prod_{v \in \text{son}(u)} dp_v $。

为什么呀？因为各个儿子的子树选取方案是互不干扰的，所以相乘即可；然后再算出整个 $u$ 子树剩下多少颗糖果供小松鼠 $u$ 选择，组合数即可。

看起来好像做完了，但是我们发现一个很严重的问题！$\binom{sumc_u - sumd_u + d_u}{d_u}$ 怎么计算啊？？预处理的方法没用了——$sumc$ 能达到 $2 \times 10^{14}$ 的级别呐！

那咋办！那咋办！！那咋办！！！

不妨拆开看看，由组合数的计算公式，我们有

$$ \binom{sumc_u - sumd_u + d_u}{d_u} = \frac{(sumc_u - sumd_u + d_u)!}{(sumc_u - sumd_u)! \times d_u !} $$

$d_u!$ 是能够预处理的（最大 $10^6$），可剩下的部分怎么办呢？

我们注意到题目给了一个条件，是 $\sum d \le 10^6$，而原式可以拆成

$$ \binom{sumc_u - sumd_u + d_u}{d_u} = \left (\prod_{x=sumc_u - sumd_u+1}^{sumc_u - sumd_u + d_u} x \right ) \times \frac{1}{d_u !}$$

前面这个大括号内的 $x$ 的个数是 $d_u$，而 $\sum d$ 才 $10^6$，完全支持对每个 $u$ 都算一遍。至于后面那个，预处理阶乘及其逆元即可。

于是这样，我们就在 $O(V \log V + n + \sum d)$ 的时间下解决了此题，其中 $V$ 是值域 $\max d$。

::::success[code && [submission](https://atcoder.jp/contests/abc459/submissions/76103601)]
```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define pLL pair<LL,LL>
#define pDD pair<LD,LD>
#define fr first
#define se second
#define pb push_back
#define isr insert
#define _i128 __int128
using namespace std;
const int N = 1e6+5;
const LL MOD = 998244353;
LL n,Fa[N],c[N],d[N],maxd;
LL jc[N],inv[N];
LL sc[N],sd[N],dp[N];
vector<int> g[N];
LL read(){
    LL su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
LL QP(LL x,LL y=MOD-2){
    LL as=1;
    while(y){
        if(y&1)as=as*x%MOD;
        x=x*x%MOD,y>>=1;
    }return as;
}
LL sum_mul(LL x,LL y){
    _i128 as=1;
    for(LL i=x;i<=y;i++)
        as=as*(_i128)(i)%MOD;
    return (LL)(as);
}
void DFS_sum(int u){
    sc[u]=c[u],sd[u]=d[u];
    for(int v:g[u])
        DFS_sum(v),sc[u]+=sc[v],sd[u]+=sd[v];
    return;
}
void DFS_dp(int u){
    LL init=sum_mul(sc[u]-sd[u]+1,sc[u]-sd[u]+d[u]);
    init=init*inv[d[u]]%MOD;
    dp[u]=init;
    for(int v:g[u])DFS_dp(v),dp[u]=dp[u]*dp[v]%MOD;
    return;
}
int main(){
    n=read();
    for(int i=2;i<=n;i++)
        Fa[i]=read(),g[Fa[i]].pb(i);
    for(int i=1;i<=n;i++)c[i]=read();
    for(int i=1;i<=n;i++)
        d[i]=read(),maxd=max(maxd,d[i]);
    jc[0]=1,inv[0]=1;
    for(LL i=1;i<=maxd;i++)
        jc[i]=jc[i-1]*i%MOD;
    inv[maxd]=QP(jc[maxd]);
    for(LL i=maxd-1;i>=1;i--)
        inv[i]=inv[i+1]*(i+1)%MOD;
    DFS_sum(1),DFS_dp(1);
    cout<<dp[1]<<"\n";
    return 0;
}
```
::::

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 2：题解：AT_abc459_e [ABC459E] Select from Subtrees

- 作者：Pure_ManaWing（UID 1073476）
- 发布时间：2026-05-25 21:37
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/r8p44zws

为啥一车人过 E。我是没救了？

判断是否有解是简单的，考虑从这个思路扩展。

- 我们发现如果一个节点是叶子节点，那么它剩下的糖应当是 $C_i-D_i$ 个。我们在这里把它设为 $sur_i=C_i-D_i$。为了方便表述，我们设下文中 $f(i)$ 为它所有儿子节点的剩余糖果数之和。
- 如果一个节点下面有儿子，那么 $sur_i$ 应当是 $C_i-D_i+f(i)$。

我们发现只要一个 $sur_i\le 0$ 就会导致整棵树无解，这是需要特判的。

考虑在这个思路上扩展，若 $dp_i$ 是节点 $i$ 在它的子树上的取法数，那么从下往上：

- 对于一个叶子结点，$dp_i=\binom{C_i}{D_i}$。
- 对于一个有儿子的节点，$dp_i=\binom{C_i+f(i)}{D_i}\times \prod_{v\in \operatorname{Child}(i)}dp_v$。

接下来我们需要用逆元算组合数，因为这里是要取模的。

::::success[代码]
```
//#pragma GCC optimize("O3")
//#pragma GCC optimize("O2")
#include<bits/stdc++.h>
#define int long long
#define pb push_back
#define is insert
#define fr(i,a,b) for(int i=(a);i<=(b);i++)
#define rf(i,a,b) for(int i=(a);i>=(b);i++)
#define prq priority_queue
#define gYES cout << "YES\n"
#define gNO cout << "NO\n"
#define gYes cout << "Yes\n"
#define gNo cout << "No\n"
const int MOD=998244353;
const int Mod=1e9+7;
const int N=2e5;
using namespace std;
int max(int ax,int ay){ return (ax>ay)?ax:ay; }
int min(int ax,int ay){ return (ax<ay)?ax:ay; }
int abss(int ax){ return max(ax,-ax); }
void fastIO(){ 
	ios::sync_with_stdio(0); 
	cin.tie(0),cout.tie(0); }
int t,n,c[N+5],p[N+5],d[N+5],dp[N+5];
vector<int>v[N+5];
int qpow(int x,int y){
	int sum=1,a=x;
	while(y){
		if(y&1) sum=sum*a%MOD;
		a=a*a%MOD; y>>=1;
	}return sum;
}int C(int x,int y){
	if (y>x) return 0;
    int res=1,fac=1;
    for (int i=0;i<y;i++) res=res*((x-i)%MOD)%MOD;
    for (int i=1;i<=y;i++) fac=fac*i%MOD;
    return res*qpow(fac,MOD-2)%MOD;
}void dfs(int u){
	dp[u]=1;
    p[u]=c[u];
    for(int ww:v[u]){
        dfs(ww);
        p[u]+=p[ww];
        dp[u]=dp[u]*dp[ww]%MOD;
    }
    dp[u]=dp[u]*C(p[u],d[u])%MOD;
    p[u]-=d[u];
}
void solve(){
	cin >> n;
	fr(i,2,n){
		int tt; cin >> tt;
		v[tt].pb(i);
	}
	fr(i,1,n) cin >> c[i];
	fr(i,1,n) cin >> d[i];
	dfs(1); cout << dp[1];
	return;
}
signed main(){
	fastIO();
	//cout << C(5,4) << endl;
	solve();
	return 0;
}
```
::::

---

### 题解 3：题解：AT_abc459_e [ABC459E] Select from Subtrees

- 作者：zhangjizhi_zako（UID 723989）
- 发布时间：2026-05-25 07:35
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/g3hhyn4f

CDE 中 E 最无脑。

我们发现选不同的球后面都一样，所以可以用乘法原理将所有节点的方案数乘起来。

对于一个以 $i$ 为根节点的子树，设其所有的 $C_j$ 加起来为 $sum$，所有的 $D_j$ 加起来为 $left$。

我们发现，对于一个节点，其已经选过的糖的数量为 $left-D_i$，则剩下 $sum-left+D_i$ 颗糖，而要在其中选 $D_i$ 颗糖，则其方案数 $f_i$ 为 $\binom{sum-left+D_i}{D_i}$，则答案为 $\prod_{i=1}^nf_i$。

还有要注意的是，不能通过预处理逆元的方法求组合数，要用 $O(\sum_{i=1}^nD_i)$ 的递推方法。

[Code](https://atcoder.jp/contests/abc459/submissions/76078645)

---

### 题解 4：题解：AT_abc459_e [ABC459E] Select from Subtrees

- 作者：Hungry_STS（UID 1208635）
- 发布时间：2026-05-25 14:33
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/24wqtj7x

## [ABC459E] Select from Subtrees
### 题意简介
给你一颗有根树（根为 $1$），每个点有 $C_i$ 颗糖，每个点要在子树里选出 $D_i$ 个糖，求方案数（对 $998244353$ 取模）。
### 思路分析
我们从下往上考虑怎么做，假设我们现在要分析点 $u$，它的所有儿子 $v$ 都已经考虑完了。

![](https://cdn.luogu.com.cn/upload/image_hosting/4eyv6ogs.png)

我们考虑节点 $u$ 的贡献，假设它的子孙一共选 ${Sd}_u$ 个糖果，子树内一共有 ${Sc}_u$ 个糖果，那么当前节点 $u$ 的贡献就是
$$
\binom{{Sc}_{u}-{Sd}_{u}}{D_u}
$$

最后用乘法原理把答案统计出来就行了。

:::warning
我们发现组合数计算有些问题，$C_i \le 10^9$，难以处理，我们把组合数式子一变化，变成下面的式子：
$$
\binom{n}{m} = \frac{n!}{m! \times (n-m)!} = \frac{\prod_{i=n-m+1}^n i}{m!}
$$
预处理阶乘到最大的 $D$ 就行。  
同时也要注意 $D$ 最大是 $10^6$。
:::
### AC Code
:::success
注意，代码里变量的含义与思路不完全一致。
```cpp
#include<bits/stdc++.h>
#define int long long
//#define MSOD
//#define READ_IN_FILE
#define endl '\n'
#define FAST ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
using namespace std;
const int N=1e6+10,P=998244353,MOD=1e9+7,inf=0x3f3f3f3f;
double mylog(int x,int y)
{
	return log(x)/log(y);
}
long long qpow(long long a,long long b,long long mod=LLONG_MAX)
{
	long long num=1;
	while(b)
	{
		if(b&1)num=num*a%mod;
		a=a*a%mod;
		b>>=1;
	}
	return num;
}
int n,c[N],d[N],fac[N],inv[N],ans=1,sc[N],sd[N];
vector<int>e[N];
void init(int n)
{
	fac[0]=1;
	for(int i=1;i<=n;i++) fac[i]=fac[i-1]*i%P;
	inv[n]=qpow(fac[n],P-2,P);
	for(int i=n-1;i>=0;i--) inv[i]=inv[i+1]*(i+1)%P;
}
int C(int n,int k)
{
	if(k<0||k>n) return 0;
	if(k==0) return 1;
	int res=1;
	for(int i=0;i<k;i++) res=res*((n-i)%P)%P;
	res=res*inv[k]%P;
	return res;
}
void dfs(int u)
{
	sc[u]=c[u];
	sd[u]=d[u];
	for(int v:e[u])
	{
		dfs(v);
		sc[u]+=sc[v];
		sd[u]+=sd[v];
	}
}
void solve()
{
	cin>>n;
	for(int i=2;i<=n;i++)
	{
		int p;
		cin>>p;
		e[p].push_back(i);
	}
	int md=0;
	for(int i=1;i<=n;i++) cin>>c[i];
	for(int i=1;i<=n;i++)
	{
		cin>>d[i];
		md=max(md,d[i]);
	}
	init(md);
	dfs(1);
	for(int i=1;i<=n;i++)
	{
		if(sd[i]>sc[i])
		{
			cout<<0<<'\n';
			return;
		}
	}
	for(int i=1;i<=n;i++)
	{
		int can=sc[i]-sd[i]+d[i];
		ans=ans*C(can,d[i])%P;
	}
	cout<<ans<<'\n';
}
signed main()
{
	FAST
#ifdef READ_IN_FILE
	freopen(".in","r",stdin);
	freopen(".out","w",stdout);
#endif
	int _T_=1;
#ifdef MSOD
	cin>>_T_;
#endif
	while(_T_--)solve();
	return 0;
}
```
:::

---

### 题解 5：题解：[ABC459E] Select from Subtrees

- 作者：dongzirui0817（UID 905593）
- 发布时间：2026-05-24 11:17
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/kdivmref

显然，我们可以列出下面的方程：

**状态**：

- $e_i$ 为 $i$ 的儿子节点的点集；
- $s_i$ 为以 $i$ 为根的子树的 $c_i$ 之和；
- $t_i$ 为以 $i$ 为根的子树的 $d_i$ 之和；
- $f_i$ 为以 $i$ 为根的子树的方案数。

**转移**：

- $s_i \gets c_i + \sum_{j\in e_i}s_j$
- $t_i \gets \sum_{j\in e_i}t_j$
- $f_i \gets \binom{s_i-t_i}{d_i} \cdot \prod_{j\in e_i}f_j$
- $t_i \gets t_i + d_i$

**答案**：$f_1$。

但现在 $c_i \le 10^9$，直接算组合数肯定是不行了。注意到 $\sum d \le 10^6$，所以我们只要在 $O(y)$ 的时间复杂度下算出 $\binom x y$ 就可以了。

注意到 $\binom x y= \frac {x!}{y!(x-y)!} = \frac{\prod_{i=x-y+1}^x i}{y!}$，所以就可以在 $O(y)$ 的时间复杂度算出来了。

:::success[Code]
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

const int p = 998244353;

ll Pow(ll a, ll b) {
	ll res = 1;
	for ( ; b ; b >>= 1) {
		if (b & 1) res = res * a % p;
		a = a * a % p;
	}
	return res;
}

ll fac[1000010] = {1};
inline ll C(ll x, ll y) {
	if (y > x) return 0;
	ll ans = Pow(fac[y], p - 2);
	for (ll i = x - y + 1 ; i <= x ; i++) ans = ans * (i % p) % p;
	return ans;
}

int n;
vector <int> edge[200010];
ll s[200010], t[200010], f[200010], c[200010], d[200010];

inline void dfs(int x) {
	f[x] = 1, s[x] = c[x], t[x] = 0;
	for (auto y : edge[x])
		dfs(y), s[x] += s[y], t[x] += t[y], f[x] = f[x] * f[y] % p;
	f[x] = f[x] * C(s[x] - t[x], d[x]) % p;
	t[x] += d[x];
}

int main() {
	cin >> n;
	for (int i = 1 ; i <= 1e6 ; i++) fac[i] = fac[i - 1] * i % p;
	for (int i = 2, p ; i <= n ; i++)
		cin >> p, edge[p].push_back(i);
	for (int i = 1 ; i <= n ; i++) cin >> c[i];
	for (int i = 1 ; i <= n ; i++) cin >> d[i];
	dfs(1);
	cout << f[1] << endl;
	return 0;
}
```
:::

---

### 题解 6：ABC459 E 题解

- 作者：Sakument_tree（UID 786914）
- 发布时间：2026-05-24 19:31
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/0fmif9f2

### 题意简述

有一棵 $N$ 个结点的、以 $1$ 为根的树，结点 $i$ 上有 $C_i$ 颗糖果，每颗糖果互不相同。对于每个结点 $i$，需要在以 $i$ 为根的子树上取走 $D_i$ 颗糖果，求取走糖果的方案总数，对 $M=998244353$ 取模。

两种方案不同当且仅当存在至少一个结点在两种方案中选择的糖果集合不同。

$N\le 2\times 10^5$，$1\le C_i \le 10^9$，$\sum D\le 10^6$。

### 解法分析

树形 DP。

首先我们定义 $P_i$ 表示以 $i$ 为根的子树选完糖果后留给父结点的糖果数，即：

$$
P_u=C_u-D_u+\sum_{v \in \rm{Child}(u)}P_v
$$

如果存在一个 $P_i$ 为负数，则说明这棵子树内部的糖果不够分配，此时答案一定为 $0$。

对于一个结点 $u$，以 $u$ 为根的子树的分配方案为自身选取方案数乘以所有子树的方案数，即：

$$
dp_u=\binom{C_i+\sum_{v \in \rm{Child}(u)}P_v}{D_i}\times \prod_{v \in \rm{Child}(u)}dp_v
$$

特别地，如果它是叶结点，则：

$$
dp_u=\binom{C_i}{D_i}
$$

注意到 $\Large{\binom{n}{m}=\frac{\prod_{i=0}^{m-1}(n-i)}{m!}}$，可以 $O(m+\log M)$ 计算，又因为 $\sum D\le 10^6$，我们使用这个公式来计算 $dp$ 的前半部分，注意要乘上 $m!$ 的逆元。

时间复杂度 $O(N\log M+\sum D)$。

### 代码实现

:::success[AC Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
using ll=long long;
const ll MOD=998244353;
const int MXN=2e5+5;
int n,tmp;
ll dp[MXN],c[MXN],p[MXN],d[MXN];
vector<int>chi[MXN];
ll inv(ll x){
    x%=MOD;
    ll res=1,n=MOD-2;
    while(n){
        if(n&1)res=res*x%MOD;
        x=x*x%MOD;
        n>>=1;
    }
    return res;
}
ll C(ll n,ll m){
    ll res=1,fac=1;
    for(int i=0;i<m;i++)res=res*((n-i)%MOD)%MOD;
    for(int i=1;i<=m;i++)fac=fac*i%MOD;
    return res*inv(fac)%MOD;
}
void dfs(int u){
    dp[u]=1;
    p[u]=c[u];
    for(int v:chi[u]){
        dfs(v);
        p[u]+=p[v];
        dp[u]=dp[u]*dp[v]%MOD;
    }
    dp[u]=dp[u]*C(p[u],d[u])%MOD;
    p[u]-=d[u];
}
int main(){
    cin>>n;
    for(int i=2;i<=n;i++){
        cin>>tmp;
        chi[tmp].push_back(i);
    }
    for(int i=1;i<=n;i++)
        cin>>c[i];
    for(int i=1;i<=n;i++)
        cin>>d[i];
    dfs(1);
    cout<<dp[1];
}
```
:::

---

### 题解 7：题解：AT_abc459_e [ABC459E] Select from Subtrees

- 作者：BGM114514（UID 705058）
- 发布时间：2026-05-25 17:52
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/fx1ndcie

场上一个取模没写导致死调 20min 未果。

ABCD 遗憾离场。

## 思路

首先凭借小奥基础，我们可以发现子树任意选择方案相乘，当前节点再任意选择，这样方案竟然不会出现重复！

做到这里不得不感叹出题人的良心，但是写树形 dp 时又转念一想，$C_i\le 10^9$ 怎么算组合数呢？

这时看到良心出题人给到的限制 $\sum D_i\le 10^6$，想一想怎么用。

这时我们的小奥基础又发力了，注意到

$$\binom{m}{n} = \frac{m!}{(m-n)!n!} = \frac{m\times (m-1)\times (m-2)\times \cdots\times (m-n+1)}{n!}$$

上面那项直接暴力乘即可。

## Code

注意此题值域很大，需要勤取模。

```cpp
#include<bits/stdc++.h>
#define int long long
#define i128 __int128
using namespace std;
const int maxn=2e5+5,mod=998244353,maxv=1e6+5;
vector<int> vec[maxn];
int n,c[maxn],d[maxn],f[maxn];
int fct[maxv],inv[maxv];
int qpow(int a,int b){
	if(b==0)return 1;
	int k=qpow(a,b>>1);
	k=k*k%mod;
	if(b&1)k=k*a%mod;
	return k;
}
int mxd;
int C(int m,int n){
	if(m<n)return 0;
	int res=1;
	for(int i=0;i<n;i++)res=(m-i)%mod*res%mod;
	return res*inv[n]%mod;
}
void dfs(int u){
	if(vec[u].size()==0){
		f[u]=C(c[u],d[u]);return;
	}
	f[u]=1;
	int tmp=d[u];
	for(int v:vec[u]){
		dfs(v);
		f[u]*=f[v];f[u]%=mod;
		c[u]+=c[v],d[u]+=d[v];
	}
	f[u]*=C(c[u]-d[u]+tmp,tmp);f[u]%=mod;
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin>>n;
	for(int i=2;i<=n;i++){
		int p;cin>>p;vec[p].push_back(i);
	}
	fct[0]=1;
	for(int i=1;i<=n;i++)cin>>c[i];
	for(int i=1;i<=n;i++)cin>>d[i],mxd=max(mxd,d[i]);
	for(int i=1;i<=mxd;i++)fct[i]=fct[i-1]*i%mod;
	inv[mxd]=qpow(fct[mxd],mod-2);
	for(int i=mxd-1;i>=0;i--)inv[i]=inv[i+1]*(i+1)%mod;
	dfs(1);
	cout<<f[1]<<endl;
	return 0;
}

```

---

### 题解 8：题解：AT_abc459_e [ABC459E] Select from Subtrees

- 作者：asd890123（UID 1074084）
- 发布时间：2026-05-25 17:22
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1x1oaerd

先给一个重要提示：松鼠选择糖果的顺序并不影响最终结果，因此，我们按照树的后序遍历的节点序来依次考虑松鼠所选择的糖果。（这句是也是 AT 官方题解的第一句的翻译）

具体一些地，我们先从叶子结点开始，拿够叶子结点的，再把剩下的加到它的父亲节点上，然后给答案乘上 $C^{d_u}_{c_u}$。


但是这里又遇到了一个问题：按照常规计算组合数的方法，需要预处理最大到 $10^9$ 的阶乘，时间和空间都无法承受。

因此我们采用一张常常被忽略的组合数计算法：暴力计算，因为直接暴力计算 $C^n_m$ 的时间复杂度也仅仅 $O(n \log n)$（其实如果预处理逆元可以做到 $O(n)$，但是这里不需要），而 $\sum d \le 10^6$，所以暴力计算即可。

总时间复杂度 $O(n + \sum d\log d)$。

代码：

```cpp
#include"bits/stdc++.h"
typedef long long ll;
const int N = 2e5 + 5;
const int mod = 998244353;
int n,p[N];
ll c[N],d[N],ans = 1;
std::vector<int> g[N];
int qpow(int a,int b){
    int res = 1;
    for (;b;b >>= 1){
        if (b & 1) res = (ll)res * a % mod;
        a = (ll)a * a % mod;
    }
    return res;
}
int C(int n,ll m){
    if (n > m) return 0;
    int res = 1;
    for (int i = 1;i <= n;i++) res = (ll)res * ((m - i + 1) % mod) % mod;
    for (int i = 1;i <= n;i++) res = (ll)res * qpow(i,mod - 2) % mod;
    return res;
}
void dfs(int u){
    for (int v : g[u]){
        dfs(v);
        c[u] += c[v];
    }
    ans = (ll)ans * C(d[u],c[u]) % mod;
    c[u] -= d[u];
}
int main(){
    std::cin.tie(0)->sync_with_stdio(0);
    std::cin >> n;
    for (int i = 2;i <= n;i++) std::cin >> p[i],g[p[i]].push_back(i);
    for (int i = 1;i <= n;i++) std::cin >> c[i];
    for (int i = 1;i <= n;i++) std::cin >> d[i];
    dfs(1);
    std::cout << ans << '\n';
    return 0;
}
```

---

### 题解 9：题解：AT_abc459_e [ABC459E] Select from Subtrees

- 作者：zxh_qwq（UID 919709）
- 发布时间：2026-05-25 15:39
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/c94smu6a

### AT_abc459_e 题解

#### 思路

以下令 $S_{1,i}$ 为 $i$ 的子树内 $C_i$ 之和，$S_{2,i}$ 为 $D_i$ 之和。

考虑对于第 $i$ 只松鼠（假设其子树内的松鼠已经拿完了），那么无论子树内松鼠怎么选，这只松鼠都有 $S_{1,i}-(S_{2,i}-D_i)=S_{1,i}-S_{2,i}+D_i$ 个糖果可以选。从中选 $D_i$ 个的方案数为 $\dbinom{S_{1,i}-S_{2,i}+D_i}{D_i}$。

所以答案为 $\prod\limits_{i=1}^{n}\dbinom{S_{1,i}-S_{2,i}+D_i}{D_i}$，$S_{1,i},S_{2,i}$ DFS 求得即可。

注意到 $S_{1,i}-S_{2,i}+D_i$ 非常大。考虑优化组合数计算，由于 $\sum\limits_{i=1}^{n} D_i$ 不超过 $10^6$，所以考虑从这方面下手。

拆开阶乘，利用 

$$\dbinom{n}{m}=\dfrac{n!}{m!(n-m)!}=\dfrac{n(n-1)(n-2)\cdots(n-m+1)}{m!}$$

将原式化为 $$\dfrac{(S_{1,i}-S_{2,i}+D_i)(S_{1,i}-S_{2,i}+D_i-1)\cdots(S_{1,i}-S_{2,i}+1)}{D_i!}$$

从而在 $O(\sum D_i)$ 内求解本题。

#### 代码

```cpp
#include<bits/stdc++.h>
#define ll long long
#define pb push_back
using namespace std;
const long long mod=998244353;
ll sum1[214514];
int sum2[214514];
int c[214514],d[214514];
vector<int> e[214514];
void dfs(int u){
    sum1[u]=c[u];
    sum2[u]=d[u];
    for(auto v:e[u]){
        dfs(v);
        sum1[u]+=sum1[v];
        sum2[u]+=sum2[v];
    }
    if(sum1[u]<sum2[u]){
    	cout<<0;
    	exit(0);
	}
}
inline int qpow(int a,int b){
    int ans=1;
    a%=mod;
    while(b){
        if(b&1)ans=ans*(ll)a%mod;
        a=(ll)a*a%mod;
        b>>=1;
    }
    return ans;
}
int fac[2014514],invfac[2014514];
inline void init(int n){
    fac[0]=1;
    for(int i=1;i<=n;i++)fac[i]=fac[i-1]*(ll)i%mod;
    invfac[n]=qpow(fac[n],mod-2);
    for(signed i=n-1;~i;i--)invfac[i]=invfac[i+1]*(ll)(i+1)%mod;
}
inline int C(ll n,int m){
    int mul=1;
    for(ll i=n;i>=n-m+1;i--)mul=(ll)mul*(i%mod)%mod;
    return mul*(ll)invfac[m]%mod;
}
#define gc getchar_unlocked
#define pc putchar_unlocked
inline int read(){
	int x=0;
	char ch=gc();
	while(ch<'0'||ch>'9')ch=gc();
	while(ch>='0'&&ch<='9'){
		x=(x<<3)+(x<<1)+(ch^'0');
		ch=gc();
	}
    return x;
}
void write(int x){
	if(x>=10)write(x/10);
	pc(x%10+'0');
}
main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	int n=read();
	for(int i=2;i<=n;i++)e[read()].emplace_back(i);
	for(int i=1;i<=n;i++)c[i]=read();
	for(int i=1;i<=n;i++)d[i]=read();
	int maxi=0;
	for(int i=1;i<=n;i++)maxi=max(maxi,d[i]);
	dfs(1);
	init(maxi+2);
	int ans=1;
	for(int i=1;i<=n;i++){
		ans=ans*(ll)C(sum1[i]-sum2[i]+d[i],d[i])%mod;
	}
	write(ans);
	return 0;
}
```

---

### 题解 10：题解：AT_abc459_e [ABC459E] Select from Subtrees

- 作者：wayneoi（UID 1008686）
- 发布时间：2026-05-25 13:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/nscnf0r9

题意概述：所有糖果不重复，不同松鼠选到相同糖果但分配不同算不同方案，求合法方案数，无解输出零。

考虑树上贪心加组合计数的经典题。

一个节点的可用糖果为自身的加所有子节点处理完后剩余的糖果，若子树总可用糖果小于限制，直接无解。组合数的计算是模板就不说了。选完后，剩余的糖果向上传递给父节点，所有节点的组合数相乘即为总方案数。

要预处理阶乘，使用树形动规并计算组合数。

代码如下：

```cpp
#include <bits/stdc++.h>
#define int long long
#define x first
#define y second
using namespace std;
typedef pair<int, int> PII; 
const int N = 2e5 + 5, M = 1e6 + 5, MOD = 998244353;
int n, p, ans = 1, maxn, c[N], d[N], fac[M], inv[M];
vector<int> g[N];
inline int ksm(int a, int b){
    int res = 1;
    while(b){
        if(b & 1) res = res * a % MOD;
        a = a * a % MOD;
        b >>= 1;
    }
    return res;
}
inline void init(int n){
    fac[0] = 1;
    for(int i = 1; i <= n; i++) fac[i] = fac[i - 1] * i % MOD;
    inv[n] = ksm(fac[n], MOD - 2);
    for(int i = n - 1; i >= 0; i--) inv[i] = inv[i + 1] * (i + 1) % MOD;
}
inline int suan(int a, int b){
    if(a < 0 || b < 0 || a < b) return 0;
    int res = 1;
    for(int i = 0; i < b; i++){
        int val = (a - i) % MOD;
        if(val < 0) val += MOD;
        res = res * val % MOD;
    }
    res = res * inv[b] % MOD;
    return res;
}
inline int dfs(int u){
    int cnt = c[u];
    for(int it : g[u]) cnt += dfs(it);
    if(cnt < d[u]){
        cout << 0;
        exit(0);
    }
    ans = ans * suan(cnt, d[u]) % MOD;
    return cnt - d[u];
}
inline void solve(){
    cin >> n;
    for(int i = 2; i <= n; i++){
        cin >> p;
        g[p].push_back(i);
    }
    for(int i = 1; i <= n; i++) cin >> c[i];
    for(int i = 1; i <= n; i++){
        cin >> d[i];
        maxn = max(maxn, d[i]);
    }
    init(maxn);
    dfs(1);
    cout << ans % MOD;
}
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0); cout.tie(0);
    solve();
    return 0;
}
```

---

### 题解 11：题解：AT_abc459_e [ABC459E] Select from Subtrees

- 作者：AnotherDream（UID 1208546）
- 发布时间：2026-05-25 12:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/yrdk2v8y

先考虑一下 $C\leq 10^6$ 怎么做。

对于每个子树 $i$，假定它的所有子树全部选完，算出它的剩余糖果为 $X_i$，答案要乘上 $\prod_{i=1}^{N}\binom{X_i}{D_i}\bmod {998244353}$。

现在的问题是 $X_i$ 可能很大，但是 $\sum^{N}_{i=1} D_i\leq 10^6$，我们重新回到组合数的定义：

$$
\binom{n}{m}=\frac{n!}{m!\left(n-m\right)!}
$$

我们发现 $m!$ 可以预处理，而 $\frac{n!}{\left(n-m\right)!}=\prod^{n}_{i=n-m} i$，求这个的复杂度是 $O\left(\sum D\right)$ 的。

:::success[代码]
``` cpp
#include <bits/stdc++.h>
using namespace std;
#define fir first
#define sec second
#define debug cerr<<"The code runs successfully.\n";
#define endl '\n'
#define TRACE 1
#define tcout TRACE && cout
#define fst ios::sync_with_stdio(false); cin.tie(0); cout.tie(0);
#define int long long
const int P = 998244353; 
const int Base = 33331;
#ifdef int
const int INF = 0x3f3f3f3f3f3f3f3f;
#else
const int INF = 0x3f3f3f3f;
#endif
const int N = 1e6 + 10, M = 1e6 + 10;
int n;
vector<int> g[N];
int sumd[N],sumc[N];
int d[N],c[N];
int fac[N],inv[N];
int ans=1;
inline int fpm(int a,int n) {
	int res=1;
	while(n) {
		if(n&1) res=res*a%P;
		a=a*a%P,n>>=1;
	}
	return res;
}
inline void dfs(int u) {
	sumd[u]=d[u],sumc[u]=c[u];
	int res=c[u];
	for(int v:g[u]) {
		dfs(v);
		sumd[u]+=sumd[v],sumc[u]+=sumc[v],res+=sumc[v]-sumd[v];//计算整个子树内的供求
	}
	if(d[u]>res||sumc[u]<sumd[u]) {
		//供小于求无解
		cout<<0<<endl;
		exit(0);
	}
	//注意：i>P 是可能的
	for(int i=res;i>=res-d[u]+1;i--) ans*=i%P,ans%=P;//关键的组合数部分
	ans*=inv[d[u]],ans%=P;
}
signed main() {
	fst;
	//预处理阶乘和阶乘的逆元
	fac[0]=1,inv[0]=1;
	for(int i=1;i<=1000000;i++) fac[i]=fac[i-1]*i%P;
	inv[1000000]=fpm(fac[1000000],P-2);
	for(int i=999999;i>=1;i--) inv[i]=inv[i+1]*(i+1)%P;
	cin>>n;
	for(int i=2;i<=n;i++) {
		int f;
		cin>>f;
		g[f].push_back(i);
	}
	for(int i=1;i<=n;i++) cin>>c[i];
	for(int i=1;i<=n;i++) cin>>d[i];
	dfs(1);
	cout<<ans<<endl;
	return 0;
}

```
:::

---

### 题解 12：我怎么这么 Candy

- 作者：ExoplanetaryMigrate（UID 1424067）
- 发布时间：2026-05-25 23:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/t38yqoar

考虑从叶子开始填，设当前在 $x$ 结点，可用 $r_x$ 颗糖果（叶子 $r_x=c_x$），要用 $d_x$ 颗糖果，则答案要乘上 $\binom{r_x}{d_x}$，并且给父亲增加 $r_x-d_x$ 的可用糖果数量。注意如果不够用答案为 $0$。直接 dfs 即可。组合数可以直接暴力算。

注意 $2 \times 10^5 \times 10^9 \times 2 \times 10^5$ 会爆 `long long`，需要注意取模。

[Submission](https://atcoder.jp/contests/abc459/submissions/76070047)

---

### 题解 13：[ABC459E] Select from Subtrees

- 作者：EasonCyx（UID 684354）
- 发布时间：2026-05-23 21:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1t7o21z4

# 题解

[题目传送门](https://www.luogu.com.cn/problem/AT_abc459_e)

## 思路

对于每一个节点 $u$，先计算 $sumc_u$ 和 $sumd_u$，分别表示子树内 $c$ 与 $d$ 的和。  
则对于每一个节点 $u$，有 $C_{sumc_u-sumd_u+d_u}^{d_u}$ 种方法选取（如果组合数不存在则为 $0$）。  
根据乘法原理，答案是 $\Pi_{u=1}^n C_{sumc_u-sumd_u+d_u}^{d_u}$。  
可以发现 $sumc_u$ 和 $sumd_u$ 很大，所以不能用阶乘和逆元求组合数，~~导致我使用了 lucas 获得 1 发罚时~~。  
但是注意到 $\sum_{u=1}^n d_u \le 10^6$，所以可以暴力计算组合数。  
时间复杂度 $\operatorname{O}(n+\sum_{i=1}^n d_i\log mod)$。  
预处理阶乘后可以做到 $\operatorname{O}(n+\sum_{i=1}^n d_i+\log mod)$。  
以下代码中的 $sz_u=sumc_u-sumd_u$。  
警示：在计算组合数时枚举的 $i=n-m+1,n-m+2,\dots,n$ 要取模，不然会爆 ll。

## AC Code

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
inline int read()
{
	int x = 0,p = 1;
	char c = getchar();
	while(c > '9' || c < '0')	p = c == '-' ? -1 : 1,c = getchar();
	while(c >= '0' && c <= '9')	x = (x << 1) + (x << 3) + (c ^ 48),c = getchar();
	return p * x;
}
template<typename _Tp> inline void _write(_Tp x) { if(x > 9) _write(x / 10); putchar(x % 10 | 48); }
template<typename _Tp> inline void write(_Tp x) { if(x < 0) putchar('-'),x = -x; _write(x); }
template<typename _Tp> inline void writeln(_Tp x) { write(x); puts(""); }
const int N = 2e5 + 10;
const int M = 1e6 + 10;
const int mod = 998244353;
int n,p[N],c[N],d[N],sz[N];
struct edge { int to,nxt; } es[N << 1];
int nE = 0,hd[N];
inline void add(int u,int v) { es[++nE] = {v,hd[u]}; hd[u] = nE; }
int fac[M],ifac[M];
inline int power(int a,int b,int p = mod)
{
	int ans = 1; a %= p;
	while(b)
	{
		if(b & 1)	ans = ans * a % p;
		b >>= 1; a = a * a % p;
	}
	return ans;
}
inline void init(int n = 1e6)
{
	fac[0] = 1; for(int i = 1;i <= n;i++)	fac[i] = fac[i - 1] * i % mod;
	ifac[n] = power(fac[n],mod - 2); for(int i = n - 1;i >= 0;i--)	ifac[i] = ifac[i + 1] * (i + 1) % mod;
}
inline int C(int n,int m)
{
	if(n < 0 || m < 0 || n < m)	return 0;
	int ans = 1;
	for(int i = n - m + 1;i <= n;i++)	(ans *= i % mod) %= mod;
	(ans *= ifac[m]) %= mod;
	return ans;
}
int ans = 1;
inline void dfs(int u,int fa)
{
	sz[u] = c[u];
	for(int i = hd[u],v;i;i = es[i].nxt)
	{
		v = es[i].to;
		if(v == fa)	continue;
		dfs(v,u);
		sz[u] += sz[v];
	}
	(ans *= C(sz[u],d[u])) %= mod;
	sz[u] -= d[u];
}
signed main()
{
//	freopen(".in","r",stdin);
//	freopen(".out","w",stdout);
	init();
	n = read();
	for(int i = 2;i <= n;i++)	p[i] = read(),add(i,p[i]),add(p[i],i);
	for(int i = 1;i <= n;i++)	c[i] = read();
	for(int i = 1;i <= n;i++)	d[i] = read();
	dfs(1,0);
	writeln(ans);
	return 0;
}
```

[Atcoder 提交记录](https://atcoder.jp/contests/abc459/submissions/76064702)

---

### 题解 14：题解：AT_abc459_e [ABC459E] Select from Subtrees

- 作者：MitchellZhong（UID 744534）
- 发布时间：2026-05-25 13:08
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rz5n6a32

# Solution

这道题是个计数题，考虑树形 dp。

设 $f_u$ 为 $u$ 松鼠可以挑选的糖果数。

则 $f_u=c_u+\sum_{v\in children(u)} (a_v-d_v)$。

则 $u$ 点的方案数 $g_u$ 为：

$$
\begin{pmatrix}
 f_u \\
 a_u \\
\end{pmatrix}
$$

所以答案就是 $\prod_{i=1}^{n} g_u$。

### Code

```cpp
#include <bits/stdc++.h>
// #pragma GCC optimize(3,"Ofast","inline")
#define endl '\n'
#define int long long
using namespace std;
const int mod=998244353;
int n;
int fac[1000005];
int inv[1000005];
int qpow(int x,int y){
    int res=1;
    while(y){
        if(y&1)res=res*x%mod;
        x=x*x%mod;
        y>>=1;
    }
    return res;
}
vector<int> g[200005];
int c[200005],d[200005];
int f[200005];
void dfs(int u,int fa){
    f[u]=c[u];
    for(auto v : g[u]){
        if(v==fa){
            continue;
        }
        dfs(v,u);
        f[u]=(f[u]+f[v]-d[v]+mod)%mod;
    }
}
int C(int x,int y){
    if(x<y){
        return 0;
    }
    int res=1;
    for(int i=0;i<y;i++){
        int t=(x%mod-i+mod)%mod;
        res=res*t%mod;
    }
    return res*inv[y]%mod;
}
signed main(){
    cin>>n;
    fac[0]=1;
    for(int i=1;i<=1000000;i++){
        fac[i]=fac[i-1]*i%mod;
    }
    inv[1000000]=qpow(fac[1000000],mod-2);
    for(int i=1000000-1;i>=1;i--){
        inv[i]=inv[i+1]*(i+1)%mod;
    }
    for(int i=2;i<=n;i++){
        int p;
        cin>>p;
        g[p].push_back(i);
        g[i].push_back(p);
    }
    for(int i=1;i<=n;i++){
        cin>>c[i];
    }
    for(int i=1;i<=n;i++){
        cin>>d[i];
    }
    dfs(1,0);
    int ans=1;
    for(int i=1;i<=n;i++){
        // cout<<f[i]<<" "<<d[i]<<" "<<C(f[i],d[i])<<endl;
        ans=ans*C(f[i],d[i])%mod;
    }
    cout<<ans<<endl;
    return 0;
}
```

---

### 题解 15：题解：AT_abc459_e [ABC459E] Select from Subtrees

- 作者：ygwlan（UID 747917）
- 发布时间：2026-05-25 20:08
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/e7i9wjsy

#### 前情提要
简单于上场 E。  
~~因为上场没做出来这场做出来了。~~   
啥时候我组合计数那么强了。  
### 题意
给出一棵树，树上第 $i$ 个节点的父亲是 $P_i$，有 $C_i$ 个互不相同的东西，你还需要在第 $i$ 个节点的**子树**种选取 $D_i$ 个球，每个节点不能拿相同的，问有多少种拿的方法。  

## 思路
明显的树形 dp。  
为了清晰，下列的数组均使用小写字母。  
设当前节点的方案数为 $dp_i$。  
对于第 $i$ 个节点，如果它是叶子节点，那此时 $dp_i=C^{c_i}_{d_i}$。  
那么如果不是叶子结点，也就是说它有儿子，那根据乘法原理，你每个儿子的方案数你得先乘上吧。  
也就是说 $dp_i=k\cdot \prod_{p_j=i} dp_j$。  
这个 $k$ 怎么求呢？   
我们发现我们自己节点的方案数还没求呢。  
那么自己节点的方案数就是剩下来可以用的球的个数 $lst_i$ 中选 $c_i$ 个。  
也就是说 $dp_i=C^{lst_i}_{c_i}\cdot \prod_{p_j=i} dp_j$。  
$lst_i$ 就可以拿总球数减去除自己外自己的子树的用完的球数。  
做完了。

---
骗你的其实还没做完。  
其实你做着做着你就会发现第 3 个样例过不去。  
为啥呢？  
注意到 $1\le c_i\le 10^9$。  
你公式求肯定炸啊。   
但是注意到 $\sum_{i=1}^n d_i \le 10^6$。  
我直接枚举求不就完了吗！   
好的这会真做完了。

## 代码
```cpp
#include <bits/stdc++.h>
#define SACRIFICING using
#define THE namespace
#define ROOK std
SACRIFICING THE ROOK;
typedef long long ll;
const ll mod=998244353;
int n;
ll p[200009];
ll c[200009];
ll d[200009];
vector<int>a[200009];
ll dp[200009];
ll sum[200009];
ll usd[200009];//除了自己以外自己的子树用了多少球
ll fac[1000009];
ll inv[1000009];
ll qpow(ll x,ll y){
	ll res=1;
	while(y){
		if(y&1){
			res=1ll*res*(x%mod)%mod;
			res%=mod; 
		}
		x=1ll*x*x%mod;
		x%=mod;
		y/=2;
	}
	return res;
}
int V=1e6;
ll C(ll n,ll m){
    if(n<0||m<0||n<m){
		return 0;
	} 
    ll tmp=1;
    for(int i=0;i<m;i++){
        tmp=tmp*((n-i+mod)%mod)%mod;//赛时被卡了
    }
    return 1ll*tmp*inv[m]%mod;
}

void dfs(int x){
	sum[x]+=c[x];
	dp[x]=1;
	for(int i:a[x]){
		dfs(i);
		usd[x]+=d[i]+usd[i];
		dp[x]*=dp[i];
		sum[x]+=sum[i];
		dp[x]%=mod;
	}
	ll dif=sum[x]-usd[x];
    //cout<<x<<' '<<sum[x]<<' '<<usd[x]<<' '<<d[x]<<'\n';
	if(d[x]!=0)dp[x]*=C(dif,d[x]);
	dp[x]%=mod; 
}
int main(){
	cin>>n;
	fac[0]=1;
	for(int i=1;i<=V;i++){
		fac[i]=fac[i-1]*i%mod;
		fac[i]%=mod;
	}
	inv[V]=qpow(fac[V],mod-2);
    for(int i=V-1;i>=0;i--){
        inv[i]=inv[i+1]*(i+1)%mod;
    }
	for(int i=2;i<=n;i++){
		cin>>p[i];
		a[p[i]].push_back(i);
	}
	for(int i=1;i<=n;i++){
		cin>>c[i];
	}
	for(int i=1;i<=n;i++){
		cin>>d[i];
	}
	dfs(1);
	cout<<dp[1];
	return 0;
}

```

#### 后记
:::info[可看可不看]
首先五月三十日我生日，本来想打 ABC，结果被合奏时间挤下去了，郁闷一阵。   
诶好像有一个叫 CF 的东西啊。  
堪比差一点金牌然后突然发现自己是 A 队。  
不过这次是赢了，蓝 perf，青 rating。  
![](https://cdn.luogu.com.cn/upload/image_hosting/5j8go277.png)
做这题的时候以为枚举求是 $O(n\cdot \sum_{i=1}^n d_i)$ 的。
:::
求赞，求关，因为五月三十日是我生日我要打人生第二场 CF，所以求祝好。

---

### 题解 16：题解：AT_abc459_e [ABC459E] Select from Subtrees

- 作者：Master33232（UID 912282）
- 发布时间：2026-05-25 19:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/o6lh8caw

对于某个结点上的松鼠，它可以选择的糖果数量是子树中所有糖果数量减去子孙结点中所有松鼠需求量之和。如果这个数量不够当前松鼠的需求，那显然是无解的。

如果可行，设 $dp[u]$ 为当前子树内的答案，最终答案为 $dp[1]$。再设 $cnt[u]$ 为当前子树内对于松鼠 $u$（儿子是 $v$）可选的糖果数，$cnt[u]=C[u]+\sum{(cnt[v]-D[v])}$。那么我们有转移方程：

$$
dp[u]=\binom{cnt[u]}{D[u]}\times \prod{dp[v]}
$$

代码中为了方便省去了 $cnt$ 数组，直接在原有的 $C$ 数组上操作：$C[u]$ 加上所有 $C[v]$，在更新完 $dp[u]$ 后减去 $D[u]$。转移方程也变成了 $
dp[u]=\binom{C[u]}{D[u]}\times \prod{dp[v]}
$。

在具体实现细节上，因为有 $D[i]$ 之和最多为 $10^6$ 的限制，所以组合数可以直接暴力枚举 + 快速幂逆元计算。有一个小细节是代码中循环时的乘数 i 也要取模不然可能爆 long long。

代码：

```cpp
#include<bits/stdc++.h>
#define int long long
#define N 200010
#define P 998244353
using namespace std;
int n,p[N],c[N],d[N];
vector<int>e[N];
int dp[N];
int qpow(int x,int p){
	int res=1;
	while(p){
		if(p&1)res=res*x%P;
		x=x*x%P;
		p>>=1;
	}
	return res;
}
int C(int x,int y){
	if(x<y)return 0;
	if(y==0)return 1;
	int res=1;
	for(int i=x;i>=x-y+1;i--)res=res*(i%P)%P;
	int res1=1;
	for(int i=y;i>=1;i--)res1=res1*(i%P)%P;
	return res*qpow(res1,P-2)%P;
}
bool hav=1;
void dfs(int u,int fa){
	dp[u]=1;
	for(int v:e[u]){
		if(v==fa)continue;
		dfs(v,u);
		dp[u]=dp[u]*dp[v]%P;
		c[u]+=c[v];
	}
	dp[u]=dp[u]*C(c[u],d[u])%P;
	c[u]-=d[u];
	if(c[u]<0)hav=0;
}
signed main(){
	scanf("%lld",&n);
	for(int i=2;i<=n;i++){
		scanf("%lld",&p[i]);
		e[p[i]].push_back(i);
		e[i].push_back(p[i]);
	}
	for(int i=1;i<=n;i++)scanf("%lld",&c[i]);
	for(int i=1;i<=n;i++)scanf("%lld",&d[i]);
	dfs(1,0);
	if(hav)printf("%lld",dp[1]%P);
	else puts("0");
	return 0;
}
```

---

### 题解 17：题解：AT_abc459_e [ABC459E] Select from Subtrees

- 作者：Guoguo2013（UID 1070982）
- 发布时间：2026-05-25 16:29
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ljf638n0

感觉这题很一眼，比 C 简单。

### 题意简介：
给你一颗树，树上每个点都有一定数量的糖，糖两两之间不一样，然后每个点上有一只松鼠，要从以自己所在节点为根的子树中拿一些糖（只能拿这么多，多了少了都不行），问有多少种拿法。

### 思路：
从叶子节点往上拿，每次从剩下的里面选松鼠要拿的那么多个（如果不够那就输出 $0$，然后直接退出就行），组合数全乘起来即可。这部分就是纯数学，感性理解一下，发现这样子做的话能包含所有情况还不会重，那就是对的。

主要组合数怎么求，首先组合数的公式是：
$$ C_n^m = \frac{n!}{m!(n-m)!} $$

然后发现 $\sum_{i=1}^{N} D_i \leq 10^6$，所以把公式变成：
$$ C_n^m = \frac{\prod_{i=n-m+1}^{n} i}{m!} $$

求分子和求分母都是 $O(D)$ 的，也不用预处理逆元，现求也就给时间复杂度加个 $\log$，这样就结束了。

### 代码：
```cpp
#include<bits/stdc++.h>
#define int long long
#define PII pair< int, int >

using namespace std;

const int N = 1e6 + 5, mod = 998244353;
int n, a[N], b[N], jc[N], inv[N], h[N], e[N], ne[N], idx, daan = 1;

template< typename T >inline void read(T &x){bool f=1;x=0;char ch=getchar();while(ch<'0'||ch>'9'){if(ch=='-') f=!f;ch=getchar();}while(ch>='0'&&ch<='9'){x=(x<<1)+(x<<3)+(ch^48);ch=getchar();}x=(f?x:-x);return;}
template< typename T, typename ... L > void read(T &a , L && ... b) { read(a); read(b ...); }
int ksm(int a, int b, int p){int ans = 1;while(b){if(b & 1)ans =(ans*a)%p;b >>= 1;a = (a*a) % p;}return ans;}
int C(int n, int m){
	int dan = 1;
	for (int i = n; i >= n - m + 1; i--) dan = i % mod * dan % mod;
	for (int i = 1; i <= m; i++) dan = dan * ksm(i, mod - 2, mod) % mod;
	return dan;
}
void add(int u, int v){
	e[++idx] = v;
	ne[idx] = h[u];
	h[u] = idx;
}
void dfs(int u){
	int aaa = 0;
	for (int i = h[u]; ~i; i = ne[i]){
		int v = e[i];
		dfs(v);
		aaa += b[v];
		a[u] += a[v];
	}
	if (a[u] - aaa < b[u]){
		printf("0");
		exit(0);
	}
	daan = daan * C(a[u] - aaa, b[u]) % mod;
	b[u] += aaa;
}
signed main(){
//	freopen("a.in", "r", stdin);
//	freopen("a.out","w",stdout);
	read(n);
	memset(h, -1, sizeof h);
	for (int i = 2; i <= n; i++){
		int x;
		read(x);
		add(x, i);
	}
	for (int i = 1; i <= n; i++) read(a[i]);
	for (int i = 1; i <= n; i++) read(b[i]);
	dfs(1);
	printf("%lld", daan);
	return 0;
}
```

---

### 题解 18：题解：AT_abc459_e [ABC459E] Select from Subtrees

- 作者：__Lavender__（UID 1208773）
- 发布时间：2026-05-25 15:14
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/snwpmbv6

对于每个节点，设 $dp_u$ 为它的子树内的方案数，$cost_u$ 为其本身的选择数，$\text{son}_u$ 为 $u$ 的直接子节点，$\text{subtree}_u$ 为子树内所有节点 。

显然可以注意到 $u$ 每棵子树的选择是独立的，有
$$
dp_u=\bigg(\prod_{v\in \text{son}_u}dp_v\bigg)\times cost_u
$$

考虑计算 $cost_u$，子树内总能选的糖果数 $A_u=\sum_{v\in \text{subtree}_u}d_v$，已经被子树内节点选过的糖果数为 $B_u=\bigg(\sum_{v\in \text{subtree}_u}c_v\bigg)-c_u$，所以 $cost_u$ 就是 $C_{A_u}^{B_u}$。

递归求 $A_u,B_u$ 即可。但要注意组合数要暴力求，否则预处理存不下。时间复杂度 $n+\sum_{i=1}^{n} d_i$。
```cpp
#include<iostream>
#include<vector>
#define int long long
using namespace std;
const int N=2e5+5,mod=998244353;
int n,f[N],a[N],d[N];
int sa[N],sd[N],dp[N];
vector<int>e[N];
int qpow(int a,int b){
    int ret=1;
    while(b){
        if(b&1) ret=ret*a%mod;
        a=a*a%mod;
        b>>=1;
    }
    return ret;
}
int inv(int x){
    if(x==0)    return 1;
    return qpow(x,mod-2);
}
int c(int n,int m){
    if(n<m) return 0;
    if(m==0)    return 1;
    int ret=1;
    for(int i=n;i>=n-m+1;i--)   ret=ret*(i%mod)%mod;
    for(int i=2;i<=m;i++)   ret=ret*inv(i%mod)%mod;
    return ret;
}
void dfs(int u){
    sa[u]=a[u];sd[u]=d[u];dp[u]=1; 
    int sum=0;
    for(int v:e[u]){
        dfs(v);
        sa[u]+=sa[v];
        sd[u]+=sd[v];
        sum+=sd[v];
        dp[u]=dp[u]*dp[v]%mod;
    }
    dp[u]=dp[u]*c(sa[u]-sum,d[u])%mod;
}
signed main(){
    cin>>n;
    for(int i=2;i<=n;i++){
        cin>>f[i];
        e[f[i]].push_back(i);
    }
    for(int i=1;i<=n;i++)   cin>>a[i];
    for(int i=1;i<=n;i++)   cin>>d[i];
    dfs(1);
    cout<<dp[1];
    return 0;
}
```

---

### 题解 19：题解：AT_abc459_e [ABC459E] Select from Subtrees

- 作者：woden（UID 1124941）
- 发布时间：2026-05-25 14:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3guy4eca

我们对于以 $u$ 为根的子树统计答案。设 $f_u$ 为子树内剩下的糖果个数，易知 $f_u=c_u+\sum_{v\in son(u)}f_v$。不难发现我们要选出 $d_u$ 个糖果的方案数就是 $\binom{f_u}{d_u}$，答案就是 $\prod_{i=1}^{n}\binom{f_u}{d_u}$。

发现 $f_u$ 可能很大，我们不能预处理阶乘来计算组合数，又发现 $d_u$ 很小，所有我们直接暴力求出组合数，求组合数的复杂度为 $\sum d_i$。

::::success[code]
```cpp
const int N=2e5+99,M=1e6,mod=998244353;
int n;
vector<int>e[N];
int c[N],d[N];
ll ans=1;
ll f[N];
ll inv(int x){
	return qpow(x,mod-2,mod);
}
ll C(int n,int m){
	if(n<m){
		return 0;
	}
	ll res=1;
	for(int i=1;i<=m;i++){
		res=res*inv(i)%mod;
		res=res*(n-i+1)%mod;
	}
	return res;
}
void dfs(int u,int fa){
	f[u]=c[u];
	for(auto v:e[u]){
		if(v==fa){
			continue;
		}
		dfs(v,u);
		f[u]=(f[u]+f[v])%mod;
	}
	ans=ans*C(f[u],d[u])%mod;
	f[u]=(f[u]-d[u])%mod;
}
int main(){
	cin>>n;
	for(int i=2;i<=n;i++){
		int u;
		cin>>u;
		e[u].push_back(i);
		e[i].push_back(u);
	}
	for(int i=1;i<=n;i++){
		cin>>c[i];
	}
	for(int i=1;i<=n;i++){
		cin>>d[i];
	}
	dfs(1,0);
	cout<<ans<<endl;
```
::::

---

### 题解 20：题解：AT_abc459_e [ABC459E] Select from Subtrees

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-05-25 13:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ig2bnbbg

## 题意简述
给定一棵 $n$ 个点的树，以 $1$ 为根。第 $i$ 个点有 $c_i$ 颗糖，每颗糖互不相同。第 $i$ 个点的松鼠要从以 $i$ 为根的子树中吃 $d_i$ 颗糖（一颗糖只能被吃一次）。问有多少不同的吃糖方案。

## 思路
令 $\operatorname{subtree}(u)$ 表示以 $u$ 为根的子树，$\operatorname{son}(u)$ 表示 $u$ 的儿子。考虑结点 $u$ 上的松鼠对答案的贡献。

假设处理这只松鼠之前已经处理完 $\operatorname{subtree}(u)$ 内的所有松鼠。令 $r_u$ 表示 $\operatorname{subtree}(u)$ 剩余的糖，则：

$$r_u = \sum_{v \in \operatorname{subtree}(u)} c_v - \sum_{\operatorname{v \in subtree}(u) \setminus \{u\}} d_v$$

结点 $u$ 上的松鼠会从这些糖中吃掉 $d_u$ 颗，方案数为 $\binom{r_u}{d_u}$。由于每只松鼠互相独立，根据乘法原理，最终的方案数为：

$$\prod_{i=1}^n \binom{r_i}{d_i}$$

而 $r_u = c_u + \sum_{v \in \operatorname{son}(u)} (r_v - d_v)$，所有 $r_i$ 可以在 $O(n)$ 内计算。

$\binom{r_i}{d_i} = \dfrac{\prod_{i=r_i-d_i+1}^{r_i} i}{\prod_{i=1}^{d_i} i}$ 可以在 $O(d_i)$ 内计算。总时间复杂度为 $O(n + \sum d_i)$。

## 代码
```cpp
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
constexpr ll MOD = 998244353;
inline ll fastpow(ll a, ll b) {
  ll res = 1;
  while (b) {
    if (b & 1)
      res = res * a % MOD;
    a = a * a % MOD;
    b >>= 1;
  }
  return res;
}
int n;
ll c[200007];
ll d[200007];
ll fac[1000007]; // 预处理阶乘
ll ifac[1000007];
void init() {
  fac[0] = 1;
  for (int i = 1; i <= 1000005; i++)
    fac[i] = fac[i - 1] * i % MOD;
  ifac[1000005] = fastpow(fac[1000005], MOD - 2);
  for (int i = 1000004; i >= 0; i--)
    ifac[i] = ifac[i + 1] * (i + 1) % MOD;
}
inline ll C(ll n, ll m) {
  if (m < 0 || m > n)
    return 0;
  ll ans = 1;
  for (ll i = n; i > n - m; i--)
    ans = ans * (i % MOD) % MOD; // 注意取模
  return ans * ifac[m] % MOD;
}
vector<int> g[200007];
ll rem[200007];
ll ans = 1;
void dfs(int u) {
  rem[u] = c[u];
  for (auto v : g[u]) {
    dfs(v);
    rem[u] += rem[v];
  }
  ans = ans * C(rem[u], d[u]) % MOD;
  rem[u] -= d[u];
}
signed main() {
  cin.tie(nullptr);
  cout.tie(nullptr);
  ios::sync_with_stdio(false);
  init();
  cin >> n;
  for (int i = 2, f; i <= n; i++) {
    cin >> f;
    g[f].emplace_back(i);
  }
  for (int i = 1; i <= n; i++)
    cin >> c[i];
  for (int i = 1; i <= n; i++)
    cin >> d[i];
  dfs(1);
  cout << ans << '\n';
}
```

---

### 题解 21：题解：AT_abc459_e [ABC459E] Select from Subtrees

- 作者：hame（UID 1417941）
- 发布时间：2026-05-25 13:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9o53mjy1

# 思路

考虑令 $D_i=\sum_{x \in Son_i} d_x,R_i=\sum_{x \in Son_i} c_x$。

如果存在 $D_i>R_i$，那么没有任何一种方案可以满足题目约束，输出 $0$。

否则，令 $k_i=R_i-D_i$，$i$ 节点所在子树内将会剩下 $R_i-(D_i-d_i)=k_i+d_i$ 颗糖果，对于该节点的方案数显然为 $C_{k_i+d_i}^{d_i}$。

答案即为求 $\prod_{i=1}^n C_{k_i+d_i}^{d_i}$ 的值。

维护 $D_i$ 和 $R_i$，用树上前缀和或树剖+线段树即可。

然后你就发现：组合数计算中，$c_i$ 是可以为 $10^9$ 的，常规阶乘预处理不可行。

所以，我们需要利用 $\sum d_i \le 10^6$ 的性质，直接 $O(d_i)$ 暴力计算分子部分，分母部分直接预处理即可。

# 代码

这里提供的是树剖+线段树做法。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int MAXN=6e6+34;
const int mo=998244353;
int Pow(int a,int b)
{
	int ans=1;
	while(b)
	{
		if(b&1) ans=ans*a%mo;
		a=a*a%mo,b>>=1;
	}
	return ans;
}
int fact[MAXN],inv[MAXN],n,tot,sum=1;
void Clear()
{
	fact[0]=inv[0]=1;
	for(int i=1;i<=1e6;i++) fact[i]=fact[i-1]*i%mo,inv[i]=Pow(fact[i],mo-2);
}
int C(int x,int y)//暴力计算组合数
{
	if(y<0||y>x) return 0;
	if(y==0) return 1;
	int res=inv[y];
	for(int i=0;i<y;i++) res=(x-i)%mo*res%mo;//注意到 (x-i)*res 最大可以超过long long，所以需要先对 (x-i) 取模再乘上 res
	return res;
}
struct asd{
	int dfn,max_dfn,dep,siz,max_siz,son; //由于是子树内操作，所以不需要top
	vector<int> to;
}g[MAXN];
void dfs1(int u,int fa)
{
	g[u].dep=g[fa].dep+1,g[u].siz=g[u].max_siz=1;
	for(int i=0;i<g[u].to.size();i++)
		if(g[u].to[i]!=fa)
		{
			dfs1(g[u].to[i],u),g[u].siz+=g[g[u].to[i]].siz;
			if(g[u].max_siz<g[g[u].to[i]].siz) g[u].son=g[u].to[i],g[u].max_siz=g[g[u].to[i]].siz;
		}
}
void dfs2(int u,int fa)
{
	g[u].dfn=g[u].max_dfn=++tot;
	if(g[u].son!=0) dfs2(g[u].son,u),g[u].max_dfn=max(g[u].max_dfn,g[g[u].son].max_dfn);
	for(int i=0;i<g[u].to.size();i++)
		if(g[u].to[i]!=fa&&g[u].to[i]!=g[u].son)
			dfs2(g[u].to[i],u),g[u].max_dfn=max(g[u].max_dfn,g[g[u].to[i]].max_dfn);
}
int tree[MAXN][2],a[MAXN][2],b[MAXN];
void plant(int x,int l,int r)
{
	if(l==r) tree[x][0]+=a[r][0],tree[x][1]+=a[r][1];
	else
	{
		int mid=(l+r)/2;
		plant(x*2,l,mid);
		plant(x*2+1,mid+1,r);
		tree[x][0]=tree[x*2][0]+tree[x*2+1][0];
		tree[x][1]=tree[x*2][1]+tree[x*2+1][1];
	}
}
int lookfor(int x,int l,int r,int L,int R,int op)
{
	if(L<=l&&r<=R) return tree[x][op];
	else
	{
		int mid=(l+r)/2,ans=0;
		if(L<=mid) ans+=lookfor(x*2,l,mid,L,R,op);
		if(R>mid) ans+=lookfor(x*2+1,mid+1,r,L,R,op);
		return ans;
	}
}
signed main()
{
	ios::sync_with_stdio(false);
	cin.tie(nullptr),cout.tie(nullptr);
	cin>>n,Clear();
	for(int i=2,p;i<=n;i++) cin>>p,g[i].to.push_back(p),g[p].to.push_back(i);
	dfs1(1,0),dfs2(1,0);
	for(int i=1,x;i<=n;i++) cin>>x,a[g[i].dfn][0]=x;
	for(int i=1;i<=n;i++) cin>>b[i],a[g[i].dfn][1]=b[i];
	plant(1,1,n);
	for(int i=1;i<=n;i++)
	{
		int c=lookfor(1,1,n,g[i].dfn,g[i].max_dfn,1),d=lookfor(1,1,n,g[i].dfn,g[i].max_dfn,0);
		if(c>d) cout<<0,exit(0); //判是否合法
		sum=sum*C(b[i]+d-c,b[i])%mo;
	}
	cout<<sum;
	return 0;
}
```

---

### 题解 22：题解：AT_abc459_e [ABC459E] Select from Subtrees

- 作者：_CuteRalsei_（UID 1293987）
- 发布时间：2026-05-25 13:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6d4swk2t

个人感觉非常简单，其实难度差不多就只有黄（如果除开组合数本身）。

记录 
$$\displaystyle sumc_u=\sum_{v\in subtree(u)}c_v\\sumd_u=\sum_{v\in subtree(u)}d_u$$

设 $dp_u$ 表示 $u$ 子树内的要求全部满足的方案数。

则 

$$dp_u=\binom{sumc_u-(sumd_u-d_u)}{d_u}\sum _{v\in son(u)}dp_v$$

这是显然的，因为子树内（除了 $u$ 之外）共选了 $sumd_u-d_u$ 个，所以 $u$ 能在 $sumc_u-(sumd_u-d_u)$ 个中选 $d_u$ 个。

注意组合数需要暴力计算。

复杂度 $O(n\log P+\sum d)$。不过线性求阶乘逆元就是 $O(n+\sum d)$。$P=998244353$。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int maxn=1e6+10;
int fa[maxn],sum[maxn],c[maxn],d[maxn],sd[maxn],M;
const int mod=998244353;
int fac[maxn];
void init(){
    fac[0]=1;
    for(int i=1;i<maxn;i++){
        fac[i]=fac[i-1]*i%mod;
    }
}
int qpow(int a,int b){
    if(b==0)return 1;
    if(b==1)return a;
    int h=qpow(a,b>>1);
    return h*h%mod*(b&1?a:1)%mod;
}
int inv(int x){return qpow(x,mod-2);}
int binom(int a,int b){
    if(a-b<0||a<0||b<0)return 0;
    int ans=1;
    for(int i=a;i>a-b;i--){
        ans*=(i%mod);
        ans%=mod;
    }
    return ans*inv(fac[b])%mod;
}
vector<int> T[maxn];
void dfs1(int u){
    sum[u]+=c[u];
    sd[u]+=d[u];
    for(auto v:T[u]){
        if(v==u)continue;
        dfs1(v);
        sum[u]+=sum[v];
        sd[u]+=sd[v];
    }
}
//dp[u] : subtree(u) 满足之后
int dfs2(int u){
    if(T[u].size()==0){
        return binom(c[u],d[u]);
    }
    int ans=1;
    for(auto v:T[u]){
        if(v==u)continue;
        ans*=dfs2(v);
        ans%=mod;
    }
    ans*=binom(sum[u]-(sd[u]-d[u]),d[u]);
    ans%=mod;
    return ans;
}
signed main() 
{
    int n;
    cin>>n;
    init();
    for(int i=2;i<=n;i++){
        cin>>fa[i];
        T[fa[i]].push_back(i);
    }
    for(int i=1;i<=n;i++)cin>>c[i];
    for(int i=1;i<=n;i++){
        cin>>d[i];
    }
    dfs1(1);
    cout<<dfs2(1);
    return 0;
}

```

---

### 题解 23：题解：AT_abc459_e [ABC459E] Select from Subtrees

- 作者：VitrelosTia（UID 672333）
- 发布时间：2026-05-25 13:04
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jr70j8b3

为什么有绿。

考虑树形 dp，显然如果你考虑完了你的所有后代，那你还要从剩下的糖果里面选出你需要的，直接组合数即可。

$$f_u=\binom{c_u-\sum\limits_{v\in sub(u)}d_v}{d_u} \prod_{v\in sub(u)} f_v$$

还没完，数据范围不支持正常的方法求组合数，但注意到 $\sum d$ 比较小，所以每次暴力计算组合数即可。注意取模问题。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
#define test cerr << "test\n"
#define print(x) cout << #x" = " << x << '\n'
#define file(x) freopen(x".in", "r", stdin), freopen(x".out", "w", stdout);

const int N = 2e5 + 5, mod = 998244353;
int qpow(int x, int y) { int a = 1; for (; y; y >>= 1, (x *= x) %= mod) if (y & 1) (a *= x) %= mod; return a; }
int n, m, c[N], d[N], pw[N], f[N], sc[N], sd[N]; vector <int> g[N];
int C(int n, int m) { int a = 1; for (int i = n; i >= n - m + 1; i--) (a *= i % mod) %= mod; for (int i = m; i >= 1; i--) (a *= qpow(i, mod - 2)) %= mod; return a; }
void dfs(int u) {
    int val = 1; sc[u] = c[u], sd[u] = d[u];
    for (int v : g[u]) dfs(v), sc[u] += sc[v], sd[u] += sd[v], (val *= f[v]) %= mod;
    f[u] = val * C(sc[u] - (sd[u] - d[u]), d[u]) % mod;
}

signed main() {
    ios::sync_with_stdio(false); cin.tie(nullptr);
    cin >> n;
    for (int i = 2, x; i <= n; i++) cin >> x, g[x].push_back(i);
    for (int i = 1; i <= n; i++) cin >> c[i];
    for (int i = 1; i <= n; i++) cin >> d[i];
    dfs(1); cout << f[1];
    return 0;
}
```

---

