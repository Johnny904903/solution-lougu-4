# AT_abc149_f [ABC149F] Surrounded Nodes

- 难度：提高+/省选−（difficulty=4）
- 标签：图论, 概率论, 期望
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc149_f

## 题目描述

给定一棵 $N$ 个节点的树 $T$，现在要给树上每个节点随机涂色，每个节点有 $\frac 1 2$ 的概率染成黑色，$\frac 1 2$ 的概率染成白色。对于一颗染过色的树，定义 $S$ 为包含树上所有被染成**黑色**的节点的，节点数**最小**的连通子图。定义 $S$ 的价值为 $S$ 中**白色**节点的个数。问 $S$ 的期望价值是多少。答案对 $10^9+7$ 取模。

## 输入格式

第一行一个整数 $N$，表示树的节点个数。  
接下来 $N-1$ 行，每行两个整数 $A_i,B_i$，表示 $A_i,B_i$ 之间存在一条边。  
保证给的图一定是一颗树。

## 输出格式

一个整数，表示 $S$ 的期望价值对 $10^9+7$ 取模的结果。

## 样例

### 样例输入 #1

```text
3
1 2
2 3
```

### 样例输出 #1

```text
125000001
```

### 样例输入 #2

```text
4
1 2
2 3
3 4
```

### 样例输出 #2

```text
375000003
```

### 样例输入 #3

```text
4
1 2
1 3
1 4
```

### 样例输出 #3

```text
250000002
```

### 样例输入 #4

```text
7
4 7
3 1
2 6
5 2
7 1
2 7
```

### 样例输出 #4

```text
570312505
```

## 提示

* $2\le N \le2\times 10^5$
* $1\le A_i,B_i\le N$

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：ABC149F 题解

- 作者：EuphoricStar（UID 275273）
- 发布时间：2023-06-06 20:24
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/5wcz7vs1

不错的题。

考虑题目等价于，每个点等概率选或不选，求导出子图大小减选出点数的期望。

考虑一个点在导出子图的充要条件，发现不好计算。正难则反，考虑不在导出子图的充要条件，其实就是，所有点都在 $u$ 的**一棵子树内**，或者 $u$ 子树内没有选点。那么我们得到点 $u$ 在导出子图的概率是：

$$1 - \frac{2^{n - sz_u}}{2^n} - \sum\limits_{v \in son_u} \frac{2^{sz_v} - 1}{2^n}$$

导出子图大小的期望就是每个点在导出子图中的概率之和，选出点数的期望显然是 $\frac{n}{2}$，减一下就是最终答案。

[code](https://atcoder.jp/contests/abc149/submissions/42041104)

---

### 题解 2：题解 AT4839 【[ABC149F] Surrounded Nodes】

- 作者：mcqueen（UID 50010）
- 发布时间：2020-11-30 12:54
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/5oaifyw3

为方便讲解，记 $val(S)$ 为 $S$ 的**价值**。

直接求 $val(S)$ 的期望值貌似有点难。根据期望的线性性质，我们可以考虑$T$上每一个节点对 $val(S)$ 的期望值的贡献。

由于树上每个节点被染成黑色、白色是等概率的，因此 $T $的 $2^n $种染色方案也是等概率的，所以 $val(S)$ 的期望值相当于**在 $T$ 的总共 $2^n$ 种不同的染色方案中 $val(S)$ 的总和除以 $2^n$ 。**

形式化地，可以这样写：

记 $T$ 的 $2^n$ 种染色方案对应的 $S$ 分别为： $S_1,S_2,...,S_{2^n}$ 。则我们有：

$$
val(S)\text{的期望值}=\frac {\sum_{i=1}^{2^n}val(S_i)}{2^n}
$$

这样，我们只需可以考虑 $T$ 上的每个节点在 $T$ 的 $2^n$ 种染色方案中，有多少次是对 $val(S)$ 有贡献的。简单来说，我们需要考虑某个节点在什么时候会被黑色节点“包围”：

* 当一个节点周围的所有子树都没有黑色节点时，显然该节点没有被“包围”。

* 当一个节点周围的所有子树中，只有一个子树有黑色节点，那么这个节点也没有被“包围”。

* 当一个节点周围的所有子树中，有两个或两个以上的子树有黑色节点，那么这个节点肯定会被包围。

而一个节点是白色的总方案数是 $2^{n-1}$ ，所以我们用 $2^{n-1}$ 减去**只有一个子树有黑色节点**的方案数以及**所有子树的节点都是白色**的方案数即可。

形式化地表达：

记 $res(x)$ 为某个节点 $x$ 对答案的贡献， $size(x)$ 表示以 $x$ 为根的子树的大小。

那么对于某个节点 $u$ ，我们有：

$$
res(u)=2^{n-1}-\left[\sum_{v\text{是}u\text{相邻的节点}}(2^{size(v)}-1)\right]-1
$$

稍微解释一下：

* 如果与以 $v$ 为根节点的子树是与所有的和 $u$ 相邻的子树中**唯一**的有被染黑的节点的子树，那么这将会有 $2^{size(v)}-1$ 种染色情况。所以，**只有一个子树有黑色节点**的方案数为 $\sum_{v\text{是}u\text{相邻的节点}}(2^{size(v)}-1)$ 。

* 显然，**所有子树的节点都是白色**的方案数为 $1$ 。

然后我们在 dfs 的过程中求出每个节点的贡献并求和，最后再除上 $2^n$ 即可。

代码：

```cpp
#include<bits/stdc++.h>
#define N 200005
#define mod 1000000007
#define pb push_back
using namespace std;
template<typename T>
inline void in(T &x)
{
	x=0;
	bool fu=0;
	char c=getchar();
	while(c<'0'||c>'9'){if(c=='-')fu=1;c=getchar();}
	while(c>='0'&&c<='9')x=(x<<1)+(x<<3)+(c^48),c=getchar();
}
int n,sz[N];
vector<int> v[N];
int ksm(int x,int p)
{
	int ret=1;
	while(p)
	{
		if(p&1)ret=1ll*ret*x%mod;
		p>>=1;
		x=1ll*x*x%mod;
	}
	return ret;
}
inline void add(int &x,int y)
{
	x+=y;
	if(x>=mod)x-=mod;
	if(x<0)x+=mod;
}
int ans=0;
void dfs(int from,int f)
{
	
	int all=ksm(2,n-1),res=0;
	sz[from]=1;
	for(int i=0;i<v[from].size();++i)
	{
		int to=v[from][i];
		if(to==f)continue;
		dfs(to,from);
		sz[from]+=sz[to];
		add(res,ksm(2,sz[to])-1);
	}
	add(res,ksm(2,n-sz[from])-1+mod);
	add(res,1);
	add(all,mod-res);
	add(ans,all);
}
int main()
{
	in(n);
	for(int i=1;i<n;++i)
	{
		int x,y;
		in(x);in(y);
		v[x].pb(y);
		v[y].pb(x);
	}
	dfs(1,0);
	printf("%d\n",1ll*ans*ksm(ksm(2,n),mod-2)%mod);
	return 0;
}
```

---

### 题解 3：题解：AT_abc149_f [ABC149F] Surrounded Nodes

- 作者：Jia_fish（UID 1864820）
- 发布时间：2026-12-26 11:58
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/jo37uysd

## 思路

考虑枚举每一个节点，分别计算每个点的贡献。

一个节点要产生贡献，必须满足：

1. 它本身是白点；
2. 删去它之后，剩下的连通块中**至少有两个连通块包含黑点**。

这样它才会被包含在所有黑点的最小连通子图中。

直接统计不太好做，于是正难则反，统计**不合法情况**，即删去当前节点后，**至多只有一个连通块含黑点**（包括全白）。

设删去当前节点 $u$ 后有 $k$ 个连通块，大小分别为 $s_1,s_2,\dots,s_k$。对第 $i$ 个连通块，只让这个连通块内任意染色、其他连通块全白的方案数为 $2^{s_i}$。

由于全白在 $k$ 个方案中都被算了一次，实际只应算一次，所以要减去 $k-1$。因此“至多一个连通块含黑点”的方案数为：

$$
\sum_{i=1}^{k}2^{s_i}-(k-1).
$$

在 $u$ 为白的条件下，其余 $n-1$ 个点任意染色，总方案数为 $2^{n-1}$。因此节点 $u$ 的贡献概率为：

$$
p_u
=\frac12\left(1-\frac{\sum_{i=1}^{k}2^{s_i}-(k-1)}{2^{n-1}}\right)
=\frac12-\frac{\sum_{i=1}^{k}2^{s_i}-(k-1)}{2^n}.
$$

答案即：

$$
\sum_{u=1}^{n}p_u \pmod{10^9+7}.
$$


## 代码

```cpp
#include<iostream>
#include<vector>
#define int long long
using namespace std;

int mod=1e9+7;
vector<int> g[200005];
int sz[200005],fa[200005];

void dfs(int u,int fm){
	fa[u]=fm;
	sz[u]=1;
	for(auto v:g[u]){
		if(v!=fm)dfs(v,u),sz[u]+=sz[v];
	}
}

int pows(int a,int b){
	int s=1,p=a%mod;
	while(b){
		if(b&1)s=s*p%mod;
		p=p*p%mod;
		b>>=1;
	}
	return s;
}

signed main(){
	int n;
	cin>>n;
	for(int i=1;i<n;i++){
		int u,v;
		cin>>u>>v;
		g[u].push_back(v);
		g[v].push_back(u);
	}
	dfs(1,0);

	int i2=(mod+1)/2;
	int i2n=pows(i2,n);
	int ans=0;

	for(int u=1;u<=n;u++){
		int t=0,k=0;

		//儿子方向的分量
		for(auto v:g[u]){
			if(v!=fa[u]){
				t=(t+pows(2,sz[v]))%mod;
				k++;
			}
		}

		//非根节点还有父亲方向的分量
		if(u!=1){
			t=(t+pows(2,n-sz[u]))%mod;
			k++;
		}

		int val=(t-(k-1))%mod;
		if(val<0)val+=mod;

		int c=(i2-val*i2n%mod+mod)%mod;
		ans=(ans+c)%mod;
	}
	cout<<ans<<'\n';
	return 0;
}
```

---

### 题解 4：ABC149F

- 作者：StevenLiTheOIer（UID 756135）
- 发布时间：2023-03-08 20:15
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/hco2lu4d

## 思路：
由于 $n\le2\times10^5$，直接求期望肯定会超时。我们考虑把问题转化为求每一个点对答案的贡献。

先设当前子树的根为 $u$，与 $u$ 直接相连的点为 $v$，以 $v$ 为根的子树的大小为 $siz_v$，可得：

$ans_u = 2^{n-1}-\sum_v(2^{siz_v}-1)+1$

解释一下：当 $u$ 的至少 $2$ 棵子树中有黑点时，包含它们的连通子图必然经过 $u$ 点，对答案产生贡献，这种情况共有 $\sum_v(2^{siz_v}-1)$ 种（减去的 $1$ 是黑点在同一棵子树内的情况）。最后再去除所有点都是白点（空集）的 $1$ 种情况。

则最终的期望为：

$E = (\sum_{i=1}^nans_i)\div2^n$

依次累加每个点的贡献，最后乘以 $2^n$ 的逆元即可。
## Code：
```cpp
#include <bits/stdc++.h>
using namespace std;
const int mod = 1e9 + 7;
long long n, ans, pow2[200006], siz[200006];
vector <int> e[200006];
void dfs(int now, int fa)
{
	siz[now] = 1;
	long long now_ans = pow2[n - 1], cnt = 0;
	for (int i = 0; i < e[now].size(); i++)
	{
		int to = e[now][i];
		if (to != fa) dfs(to, now), siz[now] += siz[to], cnt = (cnt + pow2[siz[to]] - 1) % mod; //累加每棵子树的贡献
	}
	cnt = (cnt + pow2[n - siz[now]]) % mod; //剩下一棵子树大小为 n - siz[now]
	ans = (ans + now_ans - cnt + mod) % mod;
}
long long quick_pow(long long x, long long p)
{
	long long res = 1;
	while (p)
	{
		if (p & 1) res = (res * x) % mod;
		x = (x * x) % mod;
		p >>= 1;
	}
	return res;
}
int main()
{
	pow2[0] = 1;
	for (int i = 1; i <= 200000; i++)
		pow2[i] = (pow2[i - 1] * 2) % mod; //先递推出 2 的次方
	cin >> n;
	for (int i = 1; i <= n - 1; i++)
	{
		int u, v;
		cin >> u >> v;
		e[u].push_back(v);
		e[v].push_back(u);
	}
	dfs(1, 0);
	cout << ans * quick_pow(pow2[n], mod - 2) % mod << endl;
	return 0;
}

```

---

### 题解 5：题解：AT_abc149_f [ABC149F] Surrounded Nodes

- 作者：许卿安（UID 677609）
- 发布时间：2026-12-26 19:52
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/58nkgztb

- 给定一棵树，将树上节点随机黑白染色，求黑点导出子图中白点个数的期望。

即求满足条件的白点个数和除以 $2^n$ 的结果。

对于任意一个点，其会对答案产生贡献当且仅当其为白点，且我们以之为根时其存在两棵子树中有黑点。

正难则反，考虑什么时候不会产生贡献，即黑点聚集在一棵子树内的情况。该子树中每个点都可黑可白，但是不能全白，因此情况数为 $2^s-1$，其中 $s$ 表示子树大小。

因此一个点的贡献为 $2^{n-1}-1-\sum (2^{s_i}-1)$。把所有点的贡献加起来除以 $2^n$ 即可。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long

const int N=2e5+2,p=1e9+7;
int n;
vector<int> g[N];
int sz[N],fa[N],pw[N];

int qpow(int a,int b){
    int s=1;
    while(b){
        if(b&1) s=s*a%p;
        a=a*a%p,b>>=1;
    }
    return s;
}

void dfs(int u,int f){
    fa[u]=f;sz[u]=1;
    for(int v : g[u]){
        if(v==f) continue;
        dfs(v,u);sz[u]+=sz[v];
    }
}

signed main(){
    ios::sync_with_stdio(false);cin.tie(0);
    cin>>n;
    for(int i=1; i<n; i++){
        int u,v;cin>>u>>v;
        g[u].push_back(v);
        g[v].push_back(u);
    }
    dfs(1,0);
    pw[0]=1;for(int i=1; i<=n; i++) pw[i]=pw[i-1]*2%p;
    int ans=0;
    for(int u=1; u<=n; u++){
        int cur=(pw[n-1]-1+p)%p;
        for(int v : g[u]){
            if(v==fa[u]) continue;
            cur=(cur-(pw[sz[v]]-1)+p)%p;
        }
        if(fa[u]) cur=(cur-(pw[n-sz[u]]-1)+p)%p;
        ans=(ans+cur)%p;
    }
    cout<<ans*qpow(pw[n],p-2)%p<<"\n";
    return 0;
}
```

---

### 题解 6：题解：AT_abc149_f [ABC149F] Surrounded Nodes

- 作者：Ryanhao（UID 741633）
- 发布时间：2026-12-26 13:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/psi7zgzh

# 【ABC149F】Surrounded Nodes

$\gdef\siz{\operatorname{siz}}$
$\gdef\son{\operatorname{son}}$

直接做是困难的。对于每个 $u$，如果他在子图内，当且仅当其满足以下条件之一：

- $u$ 是黑点；
- 将白点 $u$ 删去后，整棵树剩余的连通块里面至少有 $2$ 个包含黑点，实现上再细分两种情况：
  1. 以 $u$ 的儿子为根的所有子树中至少 $2$ 个子树包含黑点；
  2. 以 $u$ 的儿子为根的所有子树中有一个子树包含黑点，另外在以 $u$ 为根的子树外有黑点。

计算两种细分情况。考虑枚举 $u$ 的儿子 $v$，先前已经枚举的儿子的子树大小之和为 $t$。情况一计算 $v$ 的子树内有黑点的概率，再计算 $t$ 里面有黑点的概率。最后避免算重计算其他子树没有黑点的概率；情况二计算 $v$ 的子树内有黑点的概率和 $u$ 的子树外面有黑点的概率，为了避免算重还要计算其他子树没有黑点的概率。整个过程没有考虑到 $u$ 的颜色，最后还要除以 $2$。

那么一个点 $u$ 的贡献就是

$$
\frac12 \times\sum_{v\in \son_u}
\left[\left(1-\frac{1}{2^{\siz_v}}\right)
\left(1-\frac{1}{2^t}\right)
\left(\frac{1}{2^{\siz_u-\siz_v-t-1}}\right)
+\left(1-\frac{1}{2^{\siz_v}}\right)
\left(1-\frac{1}{2^{n-\siz_u}}\right)
\left(\frac{1}{2^{\siz_u-\siz_v-1}}\right)\right],
$$

对于每个 $u$ 这么算一遍，加起来即可。时间是 $O(n\log_2n)$ 的。

:::success[听说这年头代码要放折叠框里]

这是一个 [AC 记录](https://atcoder.jp/contests/abc149/submissions/81664701)。

```cpp
#include <iostream>
#include <vector>
using namespace std;

const int maxn = 2e5+5, mod = 1e9+7, I2 = 5e8+4;

long long pow(long long a, long long b) {
	long long re = 1;
	while (b) {
		if (b & 1) re = re * a % mod;
		a = a * a % mod; b >>= 1;
	}
	return re;
}

vector<int> G[maxn];
int siz[maxn], n; long long ans = 0;

void ddd(int u, int vat) {
	siz[u] = 1;
	for (int v : G[u]) {
		if (v == vat) continue;
		ddd(v, u);
		siz[u] += siz[v];
	}
	long long pre = 0;
	for (int v : G[u]) {
		if (v == vat) continue;
		long long GXR1 = ((1 - pow(I2, siz[v])) % mod + mod) % mod; // 这个子树里有黑点
		long long GXR2 = ((1 - pow(I2, pre)) % mod + mod) % mod; // 前面的子树里有黑点
		long long GXR3 = pow(I2, siz[u] - siz[v] - pre - 1); // 后面的子树没有黑点
		long long GXR4 = pow(I2, siz[u] - siz[v] - 1); // 除自己以外其他子树都没有黑点
		long long GXR5 = ((1 - pow(I2, n - siz[u])) % mod + mod) % mod; // u 子树外有黑点
		(ans += (GXR1 * GXR2 % mod * GXR3 % mod) + (GXR1 * GXR4 % mod * GXR5 % mod) % mod) %= mod;
		pre += siz[v];
	}
}

int main() {
	cin >> n;
	for (int i = 1, u, v; i < n; i++) {
		cin >> u >> v;
		G[u].push_back(v);
		G[v].push_back(u);
	}
	ddd(1, 0);
	(ans *= I2) %= mod; // 记得除以 2
	cout << ans << endl;
	return 0;
}
```
:::

## 闲话

注意到以奇数 $p$ 为模数下，$2$ 的逆元是 $\lceil p/2\rceil$，比如模 $998244353$ 下 $2$ 的逆元是 $499122177$，而注意到 $499122177\times 2 = 998244354=998244353+1$。

---

### 题解 7：题解 [ABC149F] Surrounded Nodes

- 作者：Rnfmabj（UID 93707）
- 发布时间：2022-11-18 11:58
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/9c72fce1

## ABC149F

*2208

### 题意

给定一个 $n$ 个节点的树，每个点的颜色 $\frac{1}{2}$ 概率黑色，$\frac{1}{2}$ 概率白色，问这棵树上节点数最少的，包括所有黑色节点的连通块的白色节点的数量的期望。答案对 $10^9+7$ 取模。

$n \leq 2×10^5$，AT中文版一开始的翻译莫名其妙让 $n$ 缩水一倍导致我 RE 了一发。

### 题解

一开始以为是妙妙 DP，推了很久转移。后面发现是正难则反，对于每个点算贡献。

考虑一个点在什么情况下 **不会** 被记入答案。一种情况是其本身是黑点，不会直接贡献答案，一种情况则是其不被任何一个连通块包含。

对于不被任何一个连通块包含的情况，只有两种可能：一种是全部的黑点都在它的其中一个子树中（这里暂时把它看做根），一种是没有黑点。

设 $siz$ 表示一个点的子树大小，当前点为 $u$，则（除自己之外）没有黑点的概率是 $2^{-(n-1)}$，全部的黑点都在子树 $v$ 中的概率为 $2^{-(n-siz_v-1)}-2^{-(n-1)}$，全部加起来，然后乘上自身要作为白点的 $\frac{1}{2}$ 即为点 $u$ 的贡献。

最后累加所有点的贡献即为答案。

### 代码

```cpp
const ll maxn=2e5+5,mod=1e9+7;
vector<ll>e[maxn];
ll ksm(ll x,ll k){ll res=1;for(;k;k>>=1,x=x*x%mod)if(k&1)res=res*x%mod;return res;}
ll n;
ll ans;
ll inv[maxn],siz[maxn];
ll neg(ll x){
	return mod-x;
}
void dfs(ll x,ll fa){
	ll res=1;
	siz[x]=1;
	res=(res+neg(inv[n-1]))%mod;
	for(auto v:e[x]){
		if(v==fa)continue;
		dfs(v,x);
		siz[x]+=siz[v];
		res=(res+neg((inv[n-siz[v]-1]+neg(inv[n-1]))%mod))%mod;
	}
	res=(res+neg((inv[siz[x]-1]+neg(inv[n-1]))%mod))%mod;
	res=res*inv[1]%mod;
	ans=(ans+res)%mod;
	return ;
}
void solve(){
	n=R;
	inv[0]=1,inv[1]=ksm(2,mod-2);
	for(ll i=2;i<=n;i++)inv[i]=inv[i-1]*inv[1]%mod;
	for(ll i=1;i<n;i++){
		ll x=R,y=R;
		e[x].push_back(y);
		e[y].push_back(x);
	}
	dfs(1,0);
	we(ans);
	return ;
}
```

---

### 题解 8：AT4839 [ABC149F] Surrounded Nodes

- 作者：Rushroom（UID 407564）
- 发布时间：2022-03-12 18:28
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/83ththsw

[传送门](https://www.luogu.com.cn/problem/AT4839)

## 思路

设集合 $S$ 期望大小为 $E_S$，在集合 $S$ 中白色节点的期望数量为 $E_{W}$，在集合 $S$ 中黑色节点的期望数量为 $E_{B}$。

容易看出：$E_{W}=E_{S}-E_{B}$。\
因为节点颜色是等概率的，所以 $E_{B}=\frac{n}{2}$。\
那么，我们只需要求出 $E_{S}$ 就可以了。

设 $S$ 内的边数期望为 $E_{edge}$，所以 $E_{S}=E_{edge}+1$。\
**注意：在 $S=\varnothing$ 时，应该把边数看成 $-1$。**

又因为每条边之间互不影响，所以我们按照每条边来考虑。

考虑什么情况下，一条边 $\in S$。\
发现，**如果这条边连着的两个连通分量都包含黑色节点，那么这条边肯定会被选中**。\
设这条边连着的两个连通分量大小分别为 $x,y$，则被选中的概率为 
$$\frac{(2^x-1)(2^y-1)}{2^n}$$

将每一条边的贡献相加即可。

至于实现，可以先 DFS 一遍，算出每个子树的大小（设为 $siz$），然后就可以确定两个连通块分别的大小了，分别为 $siz$ 和 $n-siz$。

最后注意算 $E_{W}$ 时的细节。

## Code

```cpp
/*
 * @Description: How is the foundation so poor ah, I think FGgirl should go back to popularize group to learn again
 * @Author: FGgirl
 * @Date: 2022-03-12 17:43:51
 */

#include <bits/stdc++.h>
using namespace std;
#define ll long long
#define forr(i,a,n) for(int i=a;i<=n;i++)
#define rep(i,n) forr(i,0,n-1)
#define repp(i,n) forr(i,1,n)
#define pb push_back
#define mp make_pair
#define init(a,i) memset(a,i,sizeof(a))
#define fi first
#define se second
#define mod 1000000007
#define MOD 998244353
#define MAXN 0x3f3f3f3f
int T_, case_;
int n, a, b;
vector<vector<int>>v;
ll siz[200005], ans = 0;
ll qpow(ll x, ll y) {
    ll p = 1;
    while (y) {
        if (y & 1)p = p * x % mod;
        x = x * x % mod;
        y >>= 1;
    }
    return p;
}
void dfs(int k, int from) {
    siz[k] = 1;
    rep(i, v[k].size()) {
        int x = v[k][i];
        if (x == from)continue;
        dfs(x, k);
        siz[k] += siz[x];
    }
    if (!k)return;
    ll tmp = 1;
    tmp = tmp * ((qpow(2ll, siz[k]) + mod - 1) % mod) % mod;
    tmp = tmp * ((qpow(2ll, (ll)n - siz[k]) + mod - 1) % mod) % mod;
    ans = (ans + tmp) % mod;
}
void solve() {
    cin >> n;
    v.resize(n);
    rep(i, n - 1) {
        cin >> a >> b;
        a--, b--;
        v[a].pb(b);
        v[b].pb(a);
    }
    dfs(0, -1);
    ans = (ans + mod - 1) % mod;
    ans = ans * qpow(qpow(2ll, (ll)n), mod - 2) % mod;
    ans = ((ans + 1) % mod + mod - qpow(2, mod - 2) * n % mod) % mod;
    cout << ans;
}
int main() {
    T_ = 1;

    for (case_ = 1;case_ <= T_;case_++)solve();
    return 0;
}
```

---

### 题解 9：题解：AT_abc149_f [ABC149F] Surrounded Nodes

- 作者：nsp（UID 1007758）
- 发布时间：2026-12-25 16:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/0oe0qh3m

为什么这种题还可以交题解？

---

~~不要往 dp 的方向想~~。

和的期望就是期望的和。

考虑每个点拉出来作为根，钦定其为白色点，容斥计算其为白点且有 $\ge2$ 棵直接儿子的子树里面存在黑点的方案数 $P$，除以总共的方案数 $2^n$ 就是这个点产生贡献的期望。

把所有的 $\frac{P}{2^n}$ 加起来即可。

::::info[点我查看代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define ull unsigned long long
#define N 200010
#define INF 0x3f3f3f3f
#define lowbit(x) (x&-x)
#define pii pair<int,int>
#define cpx complex<double>
#define poly vector<ll>
const ll mod = 1000000007;
ll qpow(ll base,ll e){
    ll res = 1;
    while(e){
        if(e & 1)res = res * base % mod;
        base = base * base % mod;
        e >>= 1;
    }return res;
}
namespace graph{int head[N],nxt[N<<1],to[N<<1],cnt_edge;
    void connect(int x,int y){
        ++cnt_edge;
        nxt[cnt_edge] = head[x];to[cnt_edge] = y,head[x] = cnt_edge;
    }
}using namespace graph;
int n;ll pw[N],ans,s;
int sze[N];
void dfs(int x,int dad){sze[x] = 1;
    for(int edg = head[x];edg;edg = nxt[edg])if(to[edg] != dad)dfs(to[edg],x),sze[x] += sze[to[edg]];
    ll tot = pw[n-1]-1;
    for(int edg = head[x];edg;edg = nxt[edg]){if(to[edg] == dad)continue;int v = to[edg];
        tot = (tot - pw[sze[v]] + 1 + mod) % mod;
    }
    tot = (tot - pw[n-sze[x]] + 1 + mod) % mod;
    ans = (ans + tot * s) % mod;
}

// 主函数
int main(){
    ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
    cin >> n;
    pw[0] = 1;
    for(int i = 1;i <= n;++i)pw[i] = (pw[i-1]<<1) % mod;
    s = qpow(pw[n],mod-2);
    for(int i = 1;i < n;++i){
        int u,v;cin >> u >> v;connect(v,u),connect(u,v);
    }
    dfs(1,0); 
    cout << ans;
    return 0;
}
```
::::

---

### 题解 10：题解：AT_abc149_f [ABC149F] Surrounded Nodes

- 作者：FlyHappily（UID 1364658）
- 发布时间：2026-12-24 19:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gwh2jqf9

# [AT_abc149_f [ABC149F] Surrounded Nodes](/problem/AT_abc149_f)

## 思路

一个节点会产生贡献有两种情况：

- 情况一：有至少两个子节点的子树内有黑色节点；
- 情况二：在不满足情况一的时候子树外有黑色节点。

当然这两种情况的前提都是这个节点是白色。

考虑计算方式：

- 情况一可以枚举子节点，计算这个子节点的子树中有至少一个黑色节点的概率、枚举过的子节点的子树中有至少一个黑色节点的概率、未枚举的子节点的子树中没有黑色节点的概率，最后相乘即可。
- 情况二同样是枚举子节点，计算这个子节点的子树中有至少一个黑色节点的概率、子树内的其他节点中没有黑色节点的概率、子树外至少有一个黑色节点的概率，同样是相乘即可。

## 代码

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
auto run = [](auto f, auto...args) { return f(f, args...); };
const int mod = 1e9 + 7, inv2 = 5e8 + 4;

int qpow(int a, int b) {
    int res = 1;
    b %= mod - 1;
    while (b) {
        if (b & 1) (res *= a) %= mod;
        (a *= a) %= mod, b >>= 1;
    }
    return res;
}

signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0), cout.tie(0);

    int n;
    cin >> n;
    vector<vector<int>> e(n);
    for (int i = 0, u, v; i < n - 1; i++)
        cin >> u >> v, u--, v--, e[u].push_back(v), e[v].push_back(u);
    
    int ans = 0;
    run([&](auto dfs, int u, int fa) -> void {
        static vector<int> sz(n);

        sz[u] = 1;
        for (int v : e[u]) if (v != fa)
            dfs(dfs, v, u), sz[u] += sz[v];

        int pre = 0;
        for (int v : e[u]) if (v != fa) {
            (ans += (mod + 1 - qpow(inv2, sz[v])) * (
                qpow(inv2, sz[u] - sz[v]) * (mod + 1 - qpow(inv2, n - sz[u])) % mod + 
                (mod + 1 - qpow(inv2, pre)) * qpow(inv2, sz[u] - pre - sz[v]) % mod
            ) % mod) %= mod;
            pre += sz[v];
        }
    }, 0, -1);
    cout << ans << "\n";
    
    return 0;
}
```

[AC 记录](https://atcoder.jp/contests/abc149/submissions/81645996)

---

