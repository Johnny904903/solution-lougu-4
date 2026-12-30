# AT_arc151_b [ARC151B] A < AP

- 难度：提高+/省选−（difficulty=5）
- 标签：数学, 组合数学
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc151_b

## 题目描述

给定一个 $ (1,\ 2,\ \ldots,\ N) $ 的排列 $ P = (P_1,\ P_2,\ \ldots,\ P_N) $。

请输出满足以下两个条件的长度为 $ N $ 的整数列 $ A = (A_1,\ A_2,\ \ldots,\ A_N) $ 的个数，对 $ 998244353 $ 取模。

- 对于所有 $ i = 1, 2, \ldots, N $，都有 $ 1 \leq A_i \leq M $。
- 整数列 $ A $ 的字典序严格小于整数列 $ (A_{P_1},\ A_{P_2},\ \ldots,\ A_{P_N}) $。

什么是字典序严格小于？对于整数列 $ X = (X_1,\ X_2,\ \ldots,\ X_N) $ 和 $ Y = (Y_1,\ Y_2,\ \ldots,\ Y_N) $，如果存在整数 $ 1 \leq i \leq N $，使得以下两个条件都成立，则称 $ X $ 的字典序严格小于 $ Y $：

- 对于所有 $ 1 \leq j \leq i-1 $，都有 $ X_j = Y_j $。
- $ X_i < Y_i $。

## 输入格式

输入以如下格式从标准输入读入。

> $ N $ $ M $ $ P_1 $ $ P_2 $ $ \ldots $ $ P_N $

## 输出格式

输出满足题目中两个条件的整数列 $ A $ 的个数，对 $ 998244353 $ 取模。

## 样例

### 样例输入 #1

```text
4 2
4 1 3 2
```

### 样例输出 #1

```text
6
```

### 样例输入 #2

```text
1 1
1
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
20 100000
11 15 3 20 17 6 1 9 5 19 10 16 7 8 12 2 18 14 4 13
```

### 样例输出 #3

```text
55365742
```

## 提示

### 数据范围

- $ 1 \leq N \leq 2 \times 10^5 $
- $ 1 \leq M \leq 10^9 $
- $ 1 \leq P_i \leq N $
- $ i \neq j \implies P_i \neq P_j $
- 输入均为整数

### 样例解释 1

满足题目中两个条件的整数列 $ A $ 有 $ (1,\ 1,\ 1,\ 2),\ (1,\ 1,\ 2,\ 2),\ (1,\ 2,\ 1,\ 2),\ (1,\ 2,\ 2,\ 2),\ (2,\ 1,\ 1,\ 2),\ (2,\ 1,\ 2,\ 2) $ 共 $ 6 $ 个。例如，当 $ A = (1,\ 1,\ 1,\ 2) $ 时，$ (A_{P_1},\ A_{P_2},\ A_{P_3},\ A_{P_4}) = (2,\ 1,\ 1,\ 1) $，它的字典序大于 $ A $。

由 ChatGPT 4.1 翻译

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：【题解】[ARC151B] A < AP

- 作者：lnwhl（UID 451328）
- 发布时间：2022-10-22 15:35
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/ej3knw6q

[博客园](https://www.cnblogs.com/lnwhl/p/16800943.html)

## Description
给定一个 $1\sim N$ 的排列 $P$，找到符合以下条件的 $A$ 数组的数量 $\bmod 998244353$。
- 对于 $1\sim N$ 的每一个 $i$，$1\le A_i\le M$。
- $A$ 数组字典序小于 $(A_{P_1},A_{P_2},\cdots,A_{P_n})$ 数组。

## Solution
考虑到一共有 $M^N$ 个 $A$ 序列，直接计算合法方案数比较复杂，我们需要进行一下转化。

不难发现**有一个 $A<AP$ 的方案就一定对应一个 $A>AP$ 的方案**（对称性），所以问题可以转化为求 $A=AP$ 的方案数 $X$，答案即为 $\dfrac{M^N-X}{2}$。

那么如何计算 $A=AP$ 的方案数 $X$ 呢？

考虑到如果 $A=AP$，那么 $A_i$ 和 $A_{P_i}$ 一定相等，所以可以在 $i$ 和 $P_i$ 之间连一条边，问题就转化成了求图中连通块的个数。若连通块的个数为 $C$，那么 $X=M^C$，问题的答案就变为了 $\dfrac{M^N-M^C}{2}$。

**Tips**:
- $\bmod$ 意义下不能直接除 $2$，需要乘 $2$ 的逆元。

## Code
```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5+5;
const int mod=998244353;
int n,m,p[N],vis[N],inv2=499122177;//2的逆元 
vector<int>g[N];
int Qpow(int x,int power)//快速幂 
{
	int res=1;
	for(;power;power>>=1,x=x*x%mod)
		if(power&1)res=res*x%mod;
	return res;
}
void dfs(int u)//求连通块数量 
{
	if(vis[u])return;vis[u]=1;
	for(int i=0;i<g[u].size();++i)
		dfs(g[u][i]);
}
signed main()
{
	cin>>n>>m;
	for(int i=1;i<=n;++i)
	{
		cin>>p[i];
		g[i].push_back(p[i]);//建边 
	}
	int c=0;
	for(int i=1;i<=n;++i)
		if(!vis[i])dfs(i),c++;
	cout<<(Qpow(m,n)-Qpow(m,c)+mod)*inv2%mod;
	return 0;
}
```

---

### 题解 2：ARC151B

- 作者：xiaoPanda（UID 207412）
- 发布时间：2022-10-24 10:23
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/148c56ct

## Problem

给出一个排列 $P$ ，求有多少个数组 $A$ 满足：

+ $\forall i\in[1,n],1\le A_i\le m$
+ $A$ 数组的字典序小于 $(A_{P_1},A_{P_2},...,A_{P_n})$ 的字典序

## Solution

先考虑 $A_1<A_{P_1}$ 的情况，再考虑 $A_1=A_{P_i},A_2<A_{P_2}$ 的情况，以此类推。

就可以准确的求出答案，设 $f(i)$ 表示 $\forall j\in[1,i) A_j=A_{P_j}\land A_i<A_{P_i}$ 的个数，答案即为 $\sum f(i)$。

考虑如何求出 $f(i)$ ，容易发现对于 $A_j=A_{P_j}$ 只要确定了 $j$ 或 $P_j$ 的位置填什么数，另一个位置的数也确定了，是一个依赖关系。

把 $j$ 和 $P_j$ 转化到图上是一个经典维护思路，将 $j$ 和 $P_j$ 连边，当前有多少连通块就代表有几个可以自由填数的位置，根据乘法原理，方案数为 $m^p$，其中 $p$ 为当前连通块个数减一（因为没算 $A_i<A_{P_i}$ 的情况），快速幂即可。

对于 $A_i<A_{P_i}$ ，考虑 $A_{P_i}=k$ 时 $A_i$ 有 $k-1$ 种选择，所以答案为 $1+2+...+m-1=\frac {m\times(m-1)} 2$。

综上 $f(i)=\frac {m\times(m-1)} 2+m^p$ ，连通块个数用并查集维护即可，时间复杂度为 $O(n\log n)$。

## Code

```cpp
int fa[N],p[N];
int find(int x)
{
    if(x==fa[x])return x;
    return fa[x]=find(fa[x]);
}
signed main()
{
    int n,m,sum,ans=0;
    read(n),read(m);sum=n;
    FOR(i,1,n)read(p[i]);
    FOR(i,1,n)fa[i]=i;
    FOR(i,1,n)
    {
        int tx=find(i);
        int ty=find(p[i]);
        if(tx==ty)continue;
        /*注意此处代表 i=P[i] 或之前的条件要求 A[i]=A[P[i]] 肯定无解*/
        fa[tx]=ty,sum--;
        ans+=Pow(m,sum-1)*((m*(m-1)/2)%mod)%mod;
        ans%=mod;
    }
    write(ans);
    return 0;
}
```

---

### 题解 3：AT_arc151_b [ARC151B] A < AP 题解

- 作者：菲斯斯夫斯基（UID 347664）
- 发布时间：2024-09-05 21:57
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ixo9vk4v

很好的一题，做的时候没有一点思路，看了题解。看来做过的题目还是太少了，记录一下经验。

注意到 $1\le N\le2\times 10^5$ 和 $1\le M \le 10^9$，如此庞大的数据，dp 是肯定不行的。

当字典序 $A<B$ 时，当且仅当存在 $i$，使得 $\forall x \in [1,i)$，$A_x=B_x$ 且 $A_i<B_i$。那么我们对于 $\forall i \in [1,n]$ 的答案求和即可。

先考虑当 $i=1$ 时如何计算答案。首先 $i=P_i$ 时答案为 $0$；$i\neq P_i$ 时，除了这两位其它都能随便选，方案数为 $m^{n-2}$。当第 $i$ 位为 $x$ 时，第 $P_i$ 位能选 $[1,x)$ 的所有数，所以方案数为 $\frac{m(m-1)}{2}$。根据乘法原理，总方案数为 $m^{n-2}\times \frac{m(m-1)}{2}=\frac{m^{n-1}\times (m-1)}{2}$。

现在把 $i$ 推广，因为 $\forall x \in [1,i)$，$A_x=A_{P_x}$，所以可以用**并查集**将 $x$ 和 $P_x$ 连通，对于在同一个连通块中的点，它们的值时相同的。那么方案数即为 $\frac{m^{cnt-1}\times (m-1)}{2}$，其中 $cnt$ 为连通块个数。

代码并不难打，注意分母的 $2$ 要用逆元即可。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5+10,mod=998244353;
int n,m,cnt,ans;
int a[N],f[N];
int find(int k)
{
	return f[k]==k?k:f[k]=find(f[k]);
}
int qpow(int x,int y)
{
	int ans=1;
	while(y)
	{
		if(y%2)ans*=x,ans%=mod;
		x*=x,x%=mod,y/=2;
	}
	return ans;
}
signed main()
{
	const int k=qpow(2,mod-2);
	cin>>n>>m;
	cnt=n;
	for(int i=1;i<=n;i++)
		cin>>a[i],f[i]=i;
	for(int i=1;i<=n;i++)
	{
		int x=find(i),y=find(a[i]);
		if(x==y)continue;
		ans+=qpow(m,cnt-1)*(m-1)%mod*k%mod;
		ans%=mod;
		f[x]=y,cnt--;
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 4：arc151b题解

- 作者：luo_shen（UID 131610）
- 发布时间：2022-10-22 22:34
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/um5kgoji

### 题意描述
给定一个长度为 $n$ 的排列 $p$，问有多少种长度为 $n$，序列中值的取值范围在 $1\sim m$ 的序列使得 $a$ 比排列后的数组 $a'$ 字典序小，结果对 $998244353$ 取模。  
[字典序的定义](https://baike.baidu.com/item/%E5%AD%97%E5%85%B8%E5%BA%8F/7786229?fr=aladdin)
### 题目分析
对于 $i$，如果 $i,p_i$ 已经在一个连通块中,那么说明这已经形成了一个闭合环，若存在两个之间的大小比较，会产生矛盾条件。因此，只能这两个数相同，没有任何贡献。若 $i,p_i$ 不在一个连通块中，那么除去 $i$ 和 $p_i$ 所在连通块，其它连通块的取值都有 $m$ 种取值方案，可以用快速幂处理。因为 $a$ 字典小于 $a'$，所以 $a_i<a_{p_i}$，因此 $(a_i,a_{p_i})$ 共有 $\frac{m\times (m-1)}{2}$ 种不同的取值方案。对于 $i,p_i$ 所处连通块可以用并查集维护。
### Code
```cpp
const int mod=998244353,N=2e5+10;
int n,m,p[N],fa[N],ans;
int getfa(int x){//并查集（路径压缩）
    if(fa[x]!=x){
        fa[x]=getfa(fa[x]);
    }
    return fa[x];
}
int qpow(int a,int b){//快速幂
    int res=1;
    while(b){
        if(b&1){
            res=res*a%mod;
        }
        a=a*a%mod;
        b>>=1;
    }
    return res;
}
signed main(){
    read(n),read(m);
    for(int i=1;i<=n;i++){
        read(p[i]);
        fa[i]=i;
    }
    int tot=n;//初始连通块有n个
    for(int i=1;i<=n;i++){
        int u=getfa(i),v=getfa(p[i]);
        if(u==v)continue;//对答案无贡献，也不减少连通块个数
        ans=(ans+qpow(m,tot-2)*(m*(m-1)/2%mod)%mod)%mod;//统计答案
        tot--;
        fa[u]=v;//合并连通块
    }
    write_endl(ans);
    return 0;
}
```
### 题外话
这场我二十分钟敲出b，想了一个半小时还没想出c，真不错。

---

### 题解 5：题解：AT_arc151_b [ARC151B] A < AP

- 作者：Kqixyurol（UID 1147171）
- 发布时间：2024-09-03 15:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qsr1s1b5

## 思路：
序列 $B=A_{P_1},A_{P_2},...,A_{P_n}$，既然要有 $A<B$，那不妨枚举 $A$ 中第一个比 $B$ 小的位置 $i$（前面的位置都相同）。如果 $i=P_i$，则有 $A_i=B_i$，所以这个地方不用看，直接跳过。对于 $i$ 之前的 $j$，如果有 $j\neq P_j$，那么必须满足 $A_j=A_{P_j}$，因此可以将 $j$ 和 $P_j$ 两个位置用并查集合并起来，变成一个“联通块”，每一个联通块内的取值必须相同。

回到 $i$，如果 $i$ 和 $P_i$ 已经在同一个联通块中，那也必须跳过 $i$。否则只要保证 $i$ 和 $P_i$ 所在的联通块满足一定的大小关系即可。

## 考虑答案计算：
当 $A_i<A_{P_i}$ 时，$A_i$ 有 $A_{P_i}-1$ 种取值相当于为 $\frac{m\times (m-1)}{2}$，而考虑可以取到剩下其他的联通块，因此还要乘上 $m^{n-cnt-1}$，$cnt$ 是当前合并了多少个联通块的值。

## AC code：
```
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=200010,mod=998244353;
int n,m;
int p[N],val[N],f[N];
int ans,cnt;
int find(int x){
	if(f[x]==x) return x;
	return f[x]=find(f[x]);
}
int Merge_set(int x,int y){
	x=find(x),y=find(y);
	if(x==y) return 1;
	f[x]=y;
	return 0;
}
int quick_pow(int a,int b){
	int ans=1;
	while(b){
		if(b&1) ans=ans*a%mod;
		a=a*a%mod;
		b>>=1;
	}
	return ans;
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(nullptr),cout.tie(nullptr);
	cin>>n>>m;
	for(int i=1;i<=n;i++) cin>>p[i],f[i]=i;
	for(int i=1;i<=n;i++){
		if(Merge_set(i,p[i])) continue;
		cnt++;
		val[i]=(quick_pow(m,n-cnt-1)*((m*(m-1)/2)%mod))%mod;
		ans=(ans+val[i])%mod;
	}
	cout<<ans<<"\n";
	return 0;
}
```

---

### 题解 6：【ARC151B】A < AP 题解

- 作者：pldzy（UID 469672）
- 发布时间：2023-01-27 10:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/pskoebxz

[【ARC151B】A < AP](https://atcoder.jp/contests/arc151/tasks/arc151_b)

思维 + 并查集维护。

## Solution

~~题解说这是一道结论题~~。

我自己的做法是，从 $1$ 到 $n$ 遍历每个位置 $i$，每次有：$a_j=a_{p_j}\ (j\in [1,i)),\ a_i<a_{p_i}$，而对于 $j\in(i,n]$，$a_j$ 没限制。

这个根据题目要求“字典序最小”的性质可以推得。

我们使用并查集去维护这些数之间的等量关系，统计答案时，除了 $p_i$ 和 $i$ 以外，其他的互不相干的每堆数都有 $M$ 种取值，对于 $a_i$ 和 $a_{p_i}$ 的取值，易知是 $C_M^2$。

这样统计为什么不会重复呢？因为当且仅当在第 $i$ 次统计时，满足 $a_j=a_{p_j}\ (j\in [1,i)),\ a_i<a_{p_i}$，故不重不漏。

（这个做法应该可以通过手玩小样例十分显然地得到……？）

## Code

```cpp
#include<bits/stdc++.h>
using namespace std;
 
#define int long long
#define ll long long
#define rep(i, a, b) for(int i = a; i <= b; ++i)
#define per(i, a, b) for(int i = a; i >= b; --i)
const int maxn = 2e5 + 5, mod = 998244353;
int n, m, a[maxn];
int f[maxn], ans, tot;
inline int rd(){
	int x = 1, s = 0; char ch = getchar();
	while(ch < '0' or ch > '9'){if(ch == '-') x = -1; ch = getchar();}
	while(ch >= '0' and ch <= '9') s = s * 10 + ch - '0', ch = getchar();
	return x * s;
}
inline void wr(int x){
	if(x < 0) putchar('-'), x *= -1;
	if(x > 9) wr(x / 10); 
	putchar(x % 10 + '0');	
}

inline int pw(int x, int p){
	int res = 1ll;
	while(p){
		if(p & 1) res = res * x % mod;
		p /= 2, x = x * x % mod;
	} return res;
}
inline int fnd(int x){
	return x == f[x] ? x : f[x] = fnd(f[x]);
}

signed main(){ 
	n = tot = rd(), m = rd(); tot -= 1;
	const int C = m * (m - 1) % mod * pw(2, mod - 2) % mod;
	rep(i, 1, n) f[i] = i, a[i] = rd();
	rep(i, 1, n){
		if(fnd(i) == fnd(a[i])) continue;
		ans = (ans + pw(m, tot - 1) * C % mod) % mod;
//		cout << i << " " << ans << endl;
		tot -= 1, f[fnd(i)] = fnd(a[i]);
	} printf("%lld\n", ans);
	return 0;
} 
```


------------

---

### 题解 7：AT_arc151_b 题解

- 作者：Azure_F（UID 735713）
- 发布时间：2025-02-06 12:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/m44viqwf

由对称性可以得到，小于的方案数和大于的方案数是相同的，因此我们只需要求出等于的方案数 $x$，再用 $M ^ N - x$ 除以 $2$ 即可得到答案。

于是我们考虑如何求出等于的方案数，发现此时 $A _ i = A _ {P _ i}$，因此我们连一条 $i \to P _ i$ 的边，然后求这个图的连通块即可。设连通块个数为 $c$，则 $x = M ^ c$。

求幂部分用快速幂，时间复杂度 $O(n \log n)$。注意 $499122177 \equiv 2 ^ {-1} \pmod{998244353}$。

```cpp
#include<iostream>
#include<vector>

typedef long long ll;
typedef unsigned long long ull;

constexpr int N = 2e5 + 5;
constexpr int MOD = 998244353;
constexpr int INV2 = 499122177;

int n, m; bool vis[N];
std::vector<int> G[N];

void solve_dfs(int u) {
	if(vis[u]) return ;
	vis[u] = true;
	for(const auto& v : G[u]) {
		solve_dfs(v);
	}
}

inline ll qpow(int x, int y) {
	if(!x || !y) return !y;
	ll res = 1, ret = qpow(x, y >> 1) % MOD;
	res = (ret * ret) % MOD;
	if(y & 1) res = (res * x) % MOD;
	return res;
}

int main(){
	std::ios::sync_with_stdio(false);
	std::cin.tie(0), std::cout.tie(0);
	
	std::cin >> n >> m;
	for(int i = 1; i <= n; ++i) {
		int p; std::cin >> p;
		G[i].push_back(p);
	}
	
	int c = 0;
	for(int i = 1; i <= n; ++i) {
		if(!vis[i]) ++c, solve_dfs(i);
	}
	
	std::cout << (qpow(m, n) - qpow(m, c) + MOD) * INV2 % MOD;
	
	return 0;
}
```

---

### 题解 8：题解：AT_arc151_b [ARC151B] A < AP

- 作者：one_last_kiss（UID 675125）
- 发布时间：2024-09-20 14:33
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/0ppe78m1

## 思路
我们令序列 $B=A_{p_{1}},A_{p_{2}},\cdots,A_{p_{n}}$，题目要求 $A<B$，那可以枚举 $A$ 中第一个比 $B$ 小的位置。那么问题就可以转化成一个求连通块的问题。用并查集维护连通块。

当前有 $p$ 个连通块就代表有 $p$ 个可以填数的位置，
用快速幂就可以求出方案数。由于 $A < B$，所以 $(A_i,A_{p_i})$ 就有 $\frac{m(m-1)}{2}$ 种方案。

## code
```cpp
#include<bits/stdc++.h>
#define int long long
#pragma GCC optmize(3)
using namespace std;
const int mod=998244353;
int n,m,ans;
int cnt;
int p[200005],fa[200005];
int find(int x)
{
	if(fa[x]==x) return x;
	return fa[x]=find(fa[x]);
}
int pow(int a,int b,int p)
{
	int cnt=1;
	while(b)
	{
		if(b&1) cnt=cnt*a%p;
		a=a*a%p;
		b>>=1;
	}
	return cnt%p;
}
signed main()
{
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>m;
	for(int i=1;i<=n;i++)
	{
		cin>>p[i];
		fa[i]=i;
	}
	cnt=n;
	for(int i=1;i<=n;i++)
	{
		int x=find(i),y=find(p[i]);
		if(x!=y)
		{
			ans=(ans+(pow(m,cnt-2,mod)*(m*(m-1)/2%mod))%mod)%mod;
			cnt--;
			fa[x]=y;
		}
	}
	cout<<ans<<"\n";
	return 0;
}
```

---

### 题解 9：AT_arc151_b 题解

- 作者：Crazyouth（UID 766339）
- 发布时间：2024-01-19 21:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fbvar1bo

## 分析

由小奥，每存在一个字典序小于 $(A_{p_1},A_{p_2},\cdots,A_{p_n})$ 的 $A$，就有一个大于它的 $A$，因此设等于它的 $A$ 的个数为 $t$，答案就是 $\frac{m^n-t}{2}$（因为总序列数就是 $m^n$）。

下一步考虑 $t$ 是多少，如果 $(A_{p_1},A_{p_2},\cdots,A_{p_n})$ 的字典序等于 $A$，则对于每个 $1\le i\le n$，有 $A_i=A_{p_i}$。令每个 $i$ 向 $p_i$ 连边，记连通块个数为 $ltk$，不难想到 $t=m^{ltk}$。

综上，答案是 $(m^n-m^{ltk})\times499122177\bmod 998244353$，其中 $499122177$ 是 $2$ 在模 $998244353$ 意义下的逆元。

## AC Code
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int mod=998244353;
const int N=200010;
int vis[N],p[N];
vector<int> G[N];
void dfs(int u)
{
	if(vis[u]) return;
	vis[u]=1;
	for(auto v:G[u])
	{
		dfs(v);
	}
}
int qpow(int b,int p)
{
	int ret=1;
	while(p)
	{
		if(p&1) ret=ret*b%mod;
		b=b*b%mod;
		p>>=1;
	}
	return ret;
}
signed main()
{
	int n,m,ltk=0;
	cin>>n>>m;
	for(int i=1;i<=n;i++) cin>>p[i],G[i].push_back(p[i]);
	for(int i=1;i<=n;i++)
	{
		if(!vis[i])
		{
			ltk++;
			dfs(i);
		}
	}
	cout<<(qpow(m,n)-qpow(m,ltk)+mod)*499122177%mod;
	return 0;
}

---

