# AT_abc470_f [ABC470F] Googol Swaps

- 难度：提高+/省选−（difficulty=5）
- 标签：并查集, 组合数学
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc470_f

## 题目描述

给定一个由小写英文字母组成的长度为 $N$ 的字符串 $S$。
请计算将下述操作**恰好**执行 $10^{100}$ 次后，$S$ 能变成的不同字符串的个数，并对 $998244353$ 取模。

- 可以选择一个 $i$，满足 $1 \leq i \leq M$，并交换 $S$ 的第 $A_i$ 个字符和第 $B_i$ 个字符的位置。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$ $M$  
> $S$  
> $A_1$ $B_1$  
> $\vdots$  
> $A_M$ $B_M$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
5 3
miria
1 3
2 5
4 5
```

### 样例输出 #1

```text
6
```

### 样例输入 #2

```text
6 6
yiwayi
1 2
1 3
2 3
4 5
4 6
5 6
```

### 样例输出 #2

```text
18
```

### 样例输入 #3

```text
29 25
hexakosioihexekontahexaphobia
1 2
1 4
1 6
1 8
1 15
1 16
2 3
3 4
4 20
5 6
5 8
8 22
8 23
9 15
9 17
11 21
12 20
13 19
14 29
15 28
16 17
18 19
18 21
19 20
20 21
```

### 样例输出 #3

```text
346192062
```

## 提示

### 样例解释 1

经过操作后，最终可能的 $S$ 有以下六种：

- `marii`
- `mirai`
- `miria`
- `ramii`
- `rimai`
- `rimia`

### 约束条件

- $N$ 和 $M$ 为整数。
- $2 \leq N \leq 2 \times 10^5$
- $1 \leq M \leq 2 \times 10^5$
- $S$ 是一个长度为 $N$ 的小写英文字母字符串。
- $A_i$ 与 $B_i$ 为整数。
- $1 \leq A_i < B_i \leq N$
- $(A_1, B_1), \dots, (A_M, B_M)$ 两两不同。

由 ChatGPT 5 翻译

## 题解（共 16 篇，已抓取 16 篇）

### 题解 1：题解：AT_abc470_f [ABC470F] Googol Swaps

- 作者：pipilong2024（UID 1258210）
- 发布时间：2026-08-10 14:26
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/aqdnw28u

过 F 不过 C 选手。

我说 A<B<F<<<<<D<C<G<E 有没有懂的。

一种比较好想的建模方式：把 $N$ 个位置看作 $N$ 个点，$M$ 个交换方式看作 $M$ 条无向边。那么这样能得到若干个连通块。

大胆猜测同一个连通块经过无限次交换后能得到原序列的所有排列。证明非常简单，若对于一个新排列，$s_i$ 在位置 $j$，由于是连通块，必能通过若干次交换得到，故 $s_i$ 移动到位置 $j$ 可行。同理，其它字符的移动也必然可行。证毕。

那么就非常简单了，用并查集跑出每一个连通块，对每一个连通块內部单独算组合数。若一个连通块内有 $A$ 个 `a`,$B$ 个 `b`,$\cdots$,$Z$ 个 `z`，那么共有 $\frac{(A+B+\cdots+Z)!}{A!B!\cdots Z!}$，也就是先对所有元素求一个全排列，再除去相同元素内部的全排列方案数。

由于交换次数是 $10^{100}$ 次，而非传统意义的无限次，还需考虑一下奇偶排列。当每个连通块内都不存在相同元素，即任意一次交换都会产生新的排列（改变奇偶性），需对结果除以二，经过偶数次交换后，必然只能得到奇排列/偶排列其一。

### Code
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int maxn = 2e5 + 10, mod = 998244353;
int n, m, fa[maxn], sz[maxn];
int cnt[maxn][26];//cnt用于记录每个并查集所包含各个字母的数量 
string s;
int fac[maxn], ifac[maxn];
int find(int x) {
	return fa[x] == x ? x : fa[x] = find(fa[x]);
}
int qpow(int a, int b) {
	int r = 1;
	while (b) {
		if (b & 1)r = r * a % mod;
		a = a * a % mod;
		b >>= 1;
	}
	return r;
}
signed main() {
	ios::sync_with_stdio(false);
	cin.tie(0), cout.tie(0);
	cin >> n >> m >> s, s = "-" + s;
	fac[0] = 1;
	for (int i = 1; i <= n; i++) fac[i] = fac[i - 1] * i % mod;
	ifac[n] = qpow(fac[n], mod - 2);
	for (int i = n - 1; i >= 0; i--) ifac[i] = ifac[i + 1] * (i + 1) % mod;//预处理阶乘及其逆元 
	for (int i = 1; i <= n; i++) {
		fa[i] = i, sz[i] = 1;
		cnt[i][s[i] - 'a'] = 1;
	}//并查集初始化 
	for (int i = 1, a, b; i <= m; i++) {
		cin >> a >> b;
		int x = find(a), y = find(b);
		if (x == y) continue;
		if (sz[x] < sz[y]) swap(x, y);
		fa[y] = x, sz[x] += sz[y];
		for (int i = 0; i < 26; i++) cnt[x][i] += cnt[y][i];
	}
	int ans = 1, flag = 0;
	for (int i = 1; i <= n; i++) {
		if (find(i) != i) continue;
		int tot = fac[sz[i]];
		for (int c = 0; c < 26; c++) {
			tot = tot * ifac[cnt[i][c]] % mod;//除去相同字符内部排列数 
			if (cnt[i][c] >= 2) flag = 1;
		}
		ans = ans * tot % mod;
	}
	if (!flag) ans = ans * qpow(2, mod - 2) % mod;
	cout << ans;
	return 0;
}
```

---

### 题解 2：题解：AT_abc470_f [ABC470F] Googol Swaps

- 作者：K77_（UID 1412735）
- 发布时间：2026-08-10 16:23
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/mqs4z3nz

## [AtCoder abc470 F - Googol Swaps](https://atcoder.jp/contests/abc470/tasks/abc470_f)

### 分析

先考虑没有严格操作 $10^{100}$ 次限制的方案数。

$m$ 个可以交换的位置 $A_i$ 和 $B_i$（$i \in [1, m]$），其实相当于在一个 $n$ 个点的图上的 $m$ 条边，在每个连通块内的元素是可以随意交换位置的。

记第 $i$ 个连通块内点的数量为 $sum_i$，字符 $c$ 的数量为 $cnt_{i, c}$。

第 $i$ 个连通块的所有排列数（不考虑字符重复）为 $A_{sum_i}^{sum_i}$（即 $sum_i!$）。因为相同字符交换位置后仍看作同一方案，所以第 $i$ 个连通块的真实方案数为：

$$
\frac{A_{sum_i}^{sum_i}}{\displaystyle \prod_{c = \text{a}}^{\text{z}} A_{cnt_{i, c}}^{cnt_{i, c}}}
$$

因此，若无操作次数限制，总方案数为对所有连通块求乘积：

$$
ans = \prod_{i=1}^{cur} \frac{A_{sum_i}^{sum_i}}{\displaystyle \prod_{c} A_{cnt_{i, c}}^{cnt_{i, c}}}
$$

操作次数必须为偶数（$10^{100}$ 次），所以最终字符串对应的总置换必须为偶置换。

- 如果存在某个连通块内有重复字符：那么在这个块里交换两个相同字符的位置，不会改变字符串，但这个交换是一个奇置换。利用它，我们可以在不改变字符串的前提下，翻转总置换的奇偶性。因此，无论想要的排列对应置换的奇偶性如何，我们都能凑成偶数次操作。此时奇偶性限制对答案没有影响，答案就是 $ans$。

- 如果所有连通块内的字符都是互不相同的：则每个字符串只对应唯一的置换，并且该置换的奇偶性固定。而每个大小 $\ge 2$ 的连通块内，所有排列中奇偶置换各占一半。要使最终字符串对应的总置换必须为偶置换，恰好只有一半的组合满足要求。因此答案为 $ans / 2$。

### 实现细节

使用并查集维护连通块信息。统计每个连通块的大小和各个字母的出现次数。利用预处理的阶乘 $fac$ 和阶乘逆元 $ifac$ 可以 $O(1)$ 计算 $A_n^m$ 及其逆。最后遍历所有连通块计算答案，并根据是否有重复字符决定是否乘上 $\frac{1}{2}$。

时间复杂度 $O(n + m \alpha(n))$，空间 $O(n)$。

### 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
typedef pair<ll,ll> pll;
const ll maxn=2e5+5;
const ll mod=998244353; 
struct DSU {
	ll n;vector<ll> f,cnt;
    void init() {for (ll i=1;i<=n;i++) f[i]=i,cnt[i]=1;}
	DSU (ll _n) {n=_n;f.resize(n+1),cnt.resize(n+1,0);init();}
    ll ask(ll x) {return f[x]==x?x:f[x]=ask(f[x]);}
    void add(ll x,ll y) {ll fx=ask(x),fy=ask(y);f[fx]=fy;cnt[fy]+=cnt[fx];}
    bool check(ll x,ll y) {return ask(x)==ask(y);}
};
ll powmod(ll x,ll y) {
	if (y==0) return 1;
	ll t=powmod(x,y/2);
	if (y&1) return x*t%mod*t%mod;
	else return t*t%mod;
}
ll n,m;
ll id[maxn],cnt[maxn][30],sum[maxn];
ll fac[maxn],ifac[maxn];
ll A(ll n,ll m) {return fac[n]*ifac[n-m]%mod;}
ll invA(ll n,ll m) {return ifac[n]*fac[n-m]%mod;}
ll inv(ll x) {return powmod(x,mod-2);}
void mod_mul(ll &x,ll y) {x=(x*y)%mod;}
void solve() {
	cin>>n>>m;
	string s;cin>>s;
	s=" "+s;
    DSU dsu(n);
	for (ll i=1;i<=m;i++) {
		ll a,b;cin>>a>>b;
		if (!dsu.check(a,b)) dsu.add(a,b);
	}
	ll cur=0;
	for (ll i=1;i<=n;i++) {
		ll bs=dsu.ask(i);
		if (id[bs]==0) id[bs]=++cur;
		cnt[id[bs]][s[i]-'a']++;
		sum[id[bs]]++;
	}
	ll ans=1,f=0;
	for (ll i=1;i<=cur;i++) {
		mod_mul(ans,A(sum[i],sum[i]));
		for (ll c=0;c<26;c++) {
			mod_mul(ans,invA(cnt[i][c],cnt[i][c]));
			f|=(cnt[i][c]>=2);
		}
	}
	cout<<ans*(f?1:inv(2))%mod<<endl;
}
int main() {
	fac[0]=1;
	for (ll i=1;i<maxn;i++) fac[i]=fac[i-1]*i%mod;
	ifac[maxn-1]=inv(fac[maxn-1]);
	for (ll i=maxn-2;i>=0;i--) ifac[i]=ifac[i+1]*(i+1)%mod;
	ll t=1;
//	cin>>t;
	while (t--) solve();
}
```

---

### 题解 3：ABC470F并查集+组合数学

- 作者：cspjtos（UID 1772394）
- 发布时间：2026-08-09 14:13
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/wrkvm9x3

写题解背景请看[这篇](https://www.luogu.com.cn/article/bms5p6xz)。

~~我恨 C 题！~~

## 传送门 ##

[洛谷](https://www.luogu.com.cn/problem/AT_abc470_f)，[AtCoder](https://atcoder.jp/contests/abc470/tasks/abc470_f)。

## 正文 ##
::::info[分析]
题目无非就是给你一堆位置，你可以去交换这些位置上的字符。

我们可以把每个可能的交换想成一条无向边，建图，很容易发现，如果两个点不在一个联通块内，它们毫无关系，完全不会影响。

所以，我们只要统计各个联通块中的排列数，最后乘法原理就可以了。
::::
::::info[计算]
假设没有 $10^{100}$ 次的限制，每个连通块内有多少种方案呢？

假设这个连通块有 $d$ 个字符，`a` 的个数为 $c_0$，`b` 的个数为 $c_1$，以此类推……`z` 的个数为 $c_{25}$。那排列这些字母有多少方案呢？

现将所有字符全排列，但因为相同字符可以互换位置，所以还要除以每个相同字符的全排列。

单个连通块内可组成 $\frac{d!}{\prod_{i=0}^{25} c_i!}$ 种方案。
::::
::::info[观察]
这个精确 $10^{100}$ 显然不是让你去高精度，最多只是告诉你无限次，但是必须是**偶数次**。

那要求偶数次怎么处理呢？

现在假设原来的排列是 $a$，新的排列是 $b$。

从 $a$ 变为 $b$ 如果需要偶数次，那么就直接是符合要求的，但是如果是奇数次呢？

分两种情况讨论。
::::
::::info[某个连通块内有相同字符]
假设连通块内，点 $x$ 和 $y$ 有一条边，相同的字符本来在点 $p$ 和 $q$ 的位置。

- 将 $p$ 点字符移动到 $x$，因为是连通块，所以必有一条路径，花费步数 $t1$。
- 将 $q$ 点字符移动到 $y$，因为是连通块，所以必有一条路径，花费步数 $t2$。
- 交换两个字符，花费步数 $1$。
- 然后原路返回，花费步数 $t1+t2$。

最终虽然原排列点 $p$ 和 $q$ 交换了位置，但是由于字符相同，并没有影响，但是步数和 $t1+t2+1+t1+t2$ 是奇数，改变了奇偶性，使原来奇数次变为偶数次。
::::
::::info[没有连通块内有相同字符]
那没救了。
::::
::::info[统计]
因为每种交换需要步数都是 $1$，所以可以组成的每种排列所需步数是奇偶性对半开的，只要检测是否某个连通块内有相同字符，如果有，那就是全部，否则只有一半。
::::
::::success[AC Code]
```cpp
#include<iostream>
#include<vector>
#include<algorithm>
#include<cstring>
#define LL long long
#define F(i,k,n) for(int i=(k);i<=(n);++i)
#define RF(i,k,n) for(int i=(k);i>=(n);--i)
using namespace std;
const int MOD=998244353;
int fa[200005];
int ch[26];
int find(int x){
	return x==fa[x]?x:(fa[x]=find(fa[x]));
}
void join(int x,int y){
	int xx=find(x);
	int yy=find(y);
	if(xx==yy)
		return;
	fa[xx]=yy;
	return; 
}
struct node{
	int x;
	int anc;
}sct[200005];
LL fac[200005];
LL inv[200005];
int fpow(LL x,int k){
	LL ans=1;
	while(k>0){
		if(k&1){
			(ans*=x)%=MOD;
		}
		k>>=1;
		(x*=x)%=MOD;
	}
	return ans;
}
void init(int n){
	fac[0]=1;
	F(i,1,n){
		fac[i]=fac[i-1]*i%MOD;
	}
	inv[n]=fpow(fac[n],MOD-2);
	RF(i,n-1,0){
		inv[i]=inv[i+1]*(i+1)%MOD;
	}
	return;
}
/*int c(int x,int y){
	return fac[x]*inv[x-y]%MOD;
}*/
bool cmp(node x,node y){
	return x.anc<y.anc;
}
signed main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	int n,k;
	cin>>n>>k;
	init(n);
	string s;
	cin>>s;
	s=' '+s;
	F(i,1,n){
		fa[i]=i;
	}
	F(i,1,k){
		int u,v;
		cin>>u>>v;
		join(u,v);
	}
	F(i,1,n){
		sct[i].anc=find(i);
		sct[i].x=i;
	}
	sort(sct+1,sct+n+1,cmp);
	LL ans=1;
	vector<int>v;
	bool bl=0;
	F(i,1,n){
		if(i!=1&&sct[i].anc!=sct[i-1].anc){
			memset(ch,0,sizeof(ch));
			for(int it:v){
				++ch[s[it]-'a'];
			}
			LL sum=fac[v.size()];
			F(j,0,25){
				if(ch[j]>1){
					bl=1;
				}
				(sum*=inv[ch[j]])%=MOD;
			}
			(ans*=sum)%=MOD;
			v.clear();
		}
		v.push_back(sct[i].x);
	}
	memset(ch,0,sizeof(ch));
	for(int it:v){
		++ch[s[it]-'a'];
	}
	LL sum=fac[v.size()];
	F(i,0,25){
		if(ch[i]>1){
			bl=1;
		}
		(sum*=inv[ch[i]])%=MOD;
	}
	(ans*=sum)%=MOD;
	if(bl)
		cout<<ans;
	else
		cout<<ans*inv[2]%MOD;
	return 0;
}
```
[提交记录](https://atcoder.jp/contests/abc470/submissions/78279199)。
::::

---

### 题解 4：AT_abc470_f

- 作者：jojo222（UID 1046434）
- 发布时间：2026-08-08 22:41
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/8z73h8gi

为什么题目中把**恰好** $10^{100}$ 次标粗了呢？  
考虑 `ab`，只能交换 $1$ 和 $2$，此时交换偶数次一定不变。

对，我的意思是说，你不能把 $10^{100}$ 当成任意。

把交换方案当成边，算出组成的联通块，此时联通块内部可以较为自由地排列。

如果任何一个联通块中有相同的字符，就可以无视奇偶性的要求。

除了这种特殊情况，我们可以猜测，
:::success[单个联通块交换奇/偶数次的方案数 $w$ 是总的一半]
给字母编号为 $1,2,\cdots,26$，当交换两个数时，什么的奇偶性一定会变化呢？  
逆序对。假设交换了 $x,y(x<y)$，那么 $x$ 左边的和 $y$ 右边的贡献不变，而 $(x,y)$ 这一对会产生 $1$ 的变化。
- 若原来 $a_x<a_y$，那么交换后 $x$ 会多贡献 $(a_x,a_y)$ 这个区间，$y$ 也一样，加起来一定是偶数。
- $a_x>a_y$ 同理，只不过是减少。
:::
:::success[答案也是原来的一半]
交换次数一定是偶数，所以“单个联通块交换奇数次”只能选偶数次，在 $m$ 个联通块中选 $i$ 个“交换奇数次”的方案数是 $\prod w\times C_m^i$，然后 $\prod w$ 可以消掉。  
设 $k$ 为非负整数，显然 $\sum_{i=2k}C_m^i=\sum_{i=2k+1}C_m^i$。
:::
```cpp
int n, m, x, y, ans = 1, f[200005];
bool fl;
string s;
vector<int> b;
unordered_map<char, int> mp;
signed main()
{
	read(n, m, s), setfac(f, n, m99);
	dsu a(n);
	rep(i, 1, m) read(x, y), a.unite(x, y);
	rep(i, 1, n)
		if(a.find(i) == i)
		{
			mp.clear(), b.pb(1);
			for(int x : a.mp[i]) mp[s[x-1]]++;
			int s = a.siz[i];
			for(auto [v, c] : mp)
			{
				if(c > 1) fl = 1;
				b.back() = b.back() * C(f, s, c, m99) % m99, s -= c;
			}
		}
	for(int x : b) ans = ans * x % m99;
	write(fl ? ans : qdiv(ans, 2, m99));
	return 0;
}
```

---

### 题解 5：abc470f 题解

- 作者：fzphq（UID 1760852）
- 发布时间：2026-08-09 11:23
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/fac8kxs1

诈骗题。

套路地，我们建 $a_i$ 到 $b_i$ 的双向边，则一个联通块内部的位置可以相互转化。

最终答案就是每个联通块的排列数相乘……吗？注意到 $10^{100}$ 是一个偶数，所以我们不一定能取到进行奇数次操作的答案。

考虑什么时候能取到奇数的答案。发现实际上就是浪费一步，某一步交换两个相同的字符。虽然题目保证 $a_i \neq b_i$，但由于一个联通块内部的位置是可以相互转化的，则只要某个联通块内部包含相同的字符，**就一定存在一种操作方式，使某一步交换到两个相同的字符**，则可以取到完整的答案。这一结论是显然的，因为我们可以把操作数自由分配给每一个联通块，即可以更改整体操作数的奇偶性。

注意到进行偶数次操作和奇数次操作的答案应是完全对称的，所以取偶数的答案直接除 2 即可。

多重集排列公式：$\frac{n!}{\prod cnt_i!}$。

附赛时代码，赛后删掉了一些比较唐的注释。

```c++
#include <bits/stdc++.h>
using namespace std;
using ll = long long;
const int MAXN = 5e5 + 10;
const ll mod = 998244353;
int n, m;
string s;
int a[MAXN], b[MAXN];
vector<int> e[MAXN];
ll siz[MAXN], cnt[MAXN], fre[MAXN][26], tot;
bool vis[MAXN];
ll fact[MAXN], inv[MAXN];
bool is[MAXN];
ll qpow(ll x, ll y){
    ll res = 1;
    while(y){
        if(y & 1) res = (res * x) % mod;
        x = (x * x) % mod, y >>= 1;
    }
    return res;
}
void bfs(int st){
    queue<int> q; q.push(st);
    ++tot;
    ll mx = 0;
    while(q.size()){
        int u = q.front(); q.pop();
        if(vis[u]) continue;
        vis[u] = true, siz[tot]++;
        fre[tot][s[u] - 'a']++;
        mx = max(mx, fre[tot][s[u] - 'a']);
        for(auto &v : e[u])
            q.push(v);
    }
    is[tot] = (mx > 1);
}
int main(){
    ios::sync_with_stdio(0);
    cin.tie(0);
    cin >> n >> m >> s, s = " " + s;
    fact[0] = 1;
    for(int i = 1; i <= n; i++) fact[i] = fact[i - 1] * i % mod;
    inv[n] = qpow(fact[n], mod - 2);
    for(int i = n; i >= 1; i--) inv[i - 1] = inv[i] * i % mod;
    for(int i = 1; i <= m; i++){
        cin >> a[i] >> b[i];
        e[a[i]].push_back(b[i]), e[b[i]].push_back(a[i]);
    }
    for(int i = 1; i <= n; i++)
        if(!vis[i]) bfs(i);
    ll ans = 1;
    bool hav = false;
    for(int i = 1; i <= tot; i++){
        ll res = fact[siz[i]];
            for(int ch = 0; ch < 26; ch++)
                if(fre[i][ch]) res = (res * inv[fre[i][ch]]) % mod;
        hav |= is[i];
        ans = (ans * res) % mod;
    }
    if(!hav) ans = (ans * inv[2]) % mod;
    cout << ans;
    return 0;
}
```

---

### 题解 6：题解：AT_abc470_f [ABC470F] Googol Swaps

- 作者：chenyongxi3（UID 1047464）
- 发布时间：2026-08-11 10:17
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/piuzldjw

[更好的阅读体验？](https://blog.jqcyx.qzz.io/p/at_abc470_f-%E9%A2%98%E8%A7%A3/)

我说 E > C > F > D 有没有懂的。

---

根据题目限制建图。

:::info[引理 1]{open}

在一个连通分量中，通过**有限**次交换即可达到所有可能的情况。

:::

:::success[证明]

考虑任意一对点 $(x,y)$。一定存在至少一条无环的路径（也就是链）。设路径上的点分别是 $x,g_1,g_2,g_3,\ldots,g_h,y$。则我们考虑以下策略：

先依次交换 $(x,g_1),(x,g_2),(x,g_3),\ldots,(x,g_h),(x,y)$，此时这条链变为 $g_1,g_2,g_3,\ldots,g_h,y,x$；

再依次交换 $(y,g_h),(y,g_{h-1}),\ldots,(y,g_1)$。此时这条链变为 $y,g_1,g_2,g_3,\ldots,g_h,x$。

于是我们就可以在有限步内任意交换一对，自然可以达到所有情况。

:::

:::info[引理 2]{open}

设 $c_{i,ch}$  表示 $ch$ 在连通分量 $i$ 里出现了 $c_{i,ch}$ 次，则这个连通分量总的可能方案数即

$$\frac{(\sum_{p} c_{i,p})!}{\prod_p (c_{i,p}!)}$$

其中分子即连通分量大小。

:::

:::success[证明]

小学数学。

设该连通分量的大小为 $sz$，则有 $sz!$ 种排列，但是每一个字符在它自己内部的排列不影响总排列个数，因此以此除以每一个字符个数的阶乘即可。

:::

:::info[引理 3]{open}

如果任意连通分量中有重复字符，则答案即

$$\sum_i (\frac{(\sum_{p} c_{i,p})!}{\prod_p (c_{i,p}!)})$$

否则，答案需要除以二。

:::

:::success[证明]

$10^{100}$ 是偶数。

设我们有一个连通分量有重复字符，则我们先把它们换到一起，然后左手倒右手，最后再从这个状态出发去目标状态。因为不管我们给这两个字符交换多少次都不会有实质性的变换，因此我们就可以控制总次数的奇偶，所有排列便均可达。

否则，最终排列的奇偶性必须与原来相同。

在每个连通分量中，其大小为 $sz$，由于字符互不相同，则总排列有 $sz!$ 种，其中奇排列和偶排列各占一半，这可以通过一次交换使得两个排列一一对应证明。于是答案即原来的一半。

:::

把引理拼起来，就得到了算法的完整步骤：

利用并查集维护连通分量中的元素，然后对每个连通分量计算答案，最后统计。

贴个代码。马蜂略丑，轻喷。

:::success[code]

```cpp
#include<bits/stdc++.h>
#define fs first
#define sc second
#define pb push_back
using namespace std;
typedef long long ll;
typedef pair<int,int> pii;
constexpr int mod=998244353;
struct DSU{
	int fa[200005];
	DSU(int n){
		for(int i=1;i<=n;i++)fa[i]=i;
	}
	int Find(int x){
		if(fa[x]==x)return x;
		return fa[x]=Find(fa[x]);
	}
	void Union(int x,int y){
		int a=Find(x);
		int b=Find(y);
		if(a==b)return;
		fa[a]=b;
	}
};
ll qmi(ll x,ll p){
	ll res=1;
	while(p){
		if(p&1)res=res*x%mod;
		x=x*x%mod;
		p>>=1;
	}
	return res;
}
ll fact[200005],invfact[200005];
void init(int n){
	fact[1]=1;
	for(int i=2;i<=n;i++)fact[i]=fact[i-1]*i%mod;
	invfact[n]=qmi(fact[n],mod-2);
	for(int i=n-1;i>=1;i--)invfact[i]=invfact[i+1]*(i+1)%mod;
}
vector<int>group[200005];
int cnt[26];
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int n,m;
	string s;
	cin>>n>>m>>s;
	s=' '+s;
	DSU d(n+1);
	for(int i=1;i<=m;i++){
		int u,v;
		cin>>u>>v;
		d.Union(u,v);
	}
	init(n+1);
	for(int i=1;i<=n;i++)group[d.Find(i)].push_back(i);
	bool flg=false;
	ll ans=1;
	for(int i=1;i<=n;i++){
		if(group[i].size()==0)continue;
		memset(cnt,0,sizeof(cnt));
		for(int id:group[i]){
			int t=s[id]-'a';
			cnt[t]++;
			if(cnt[t]>1)flg=true;
		}
		ll res=fact[group[i].size()];
		for(int j=0;j<26;j++)if(cnt[j]>1)res=res*invfact[cnt[j]]%mod;
		ans=ans*res%mod;
	}
	if(flg){
		cout<<ans;
	}else{
		cout<<ans*499122177ll%mod;
	}
}
/*
*/
```

:::

---

### 题解 7：题解：AT_abc470_f [ABC470F] Googol Swaps

- 作者：anke2017（UID 1076971）
- 发布时间：2026-08-11 07:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1b3a0ps8

由于是 $10^{100}$ 次操作，我们可以钦定操作数量无限多。我们可以直接先求出所有的连通块，然后容易发现我们可以对里面的元素任意排序。

于是，对于每个连通块，记 $c_i$ 表示字母 $i$ 的出现次数，答案就是
$$(\sum c_i)!\prod \dfrac{1}{c_i!}$$
的乘积……吗？

我们发现，它还有一个问题，就是我们要操作**恰好** $10^{100}$ 次！如果我们单个连通块内有两个字母相同，就不用担心这个了，但是如果没有呢？

于是我们发现，如果我们最后交换的次数少一次，我们就必须选择两个字母交换，由于它们一定不同，相当于这两个字母的排列从 $2$ 种变成了一种，所以答案要 $\times \frac{1}{2}$。于是我们就做完了。

:::success[Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
constexpr int mod=998244353;
constexpr int maxn=1010101;
int f[maxn];
#define find _find
__inline int find(int x){
    if(f[x]==x)return x;
    return f[x]=find(f[x]);
}
vector<int> e[maxn];
long long fac[maxn];
int cnt[30];
__inline long long qpow(long long base,int p=mod-2){
    long long ans=1;
    while(p){
        if(p&1)ans=ans*base%mod;
        base=base*base%mod;
        p>>=1;
    }
    return ans;
}
signed main(){
    ios::sync_with_stdio(false);cin.tie(0);
    int n,m;cin>>n>>m;
    fac[0]=1;
    for(int i=1;i<=n;i++)fac[i]=fac[i-1]*i%mod;
    for(int i=1;i<=n;i++)f[i]=i;
    string s;cin>>s;
    for(int i=1;i<=m;i++){
        int a,b;cin>>a>>b;
        f[find(a)]=find(b);
    }
    for(int i=1;i<=n;i++)e[find(i)].push_back(s[i-1]);
    long long ans=1;
    bool flg=0;
    for(int i=1;i<=n;i++){
        sort(e[i].begin(),e[i].end());
        memset(cnt,0,sizeof(cnt));
        for(auto x:e[i])cnt[x-'a']++;
        ans=ans*fac[e[i].size()]%mod;
        for(int i=0;i<26;i++){
            ans=ans*qpow(fac[cnt[i]])%mod;
            if(cnt[i]>1)flg=1;
        }
    }
    if(!flg)ans=ans*qpow(2)%mod;
    cout<<ans<<'\n';
    return 0;
}
```

---

### 题解 8：题解：AT_abc470_f [ABC470F] Googol Swaps

- 作者：SOLIVAULT（UID 1264316）
- 发布时间：2026-08-10 14:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/95ukqvb6

**观前提醒：题解中的每个在原题面中出现过的变量含义均与原题相同。**

[Atcoder 题目传送门](https://atcoder.jp/contests/abc470/tasks/abc470_f)

## 思路

对于每个 $A_i$ 与 $B_i$ 我们连一条无向边，不难发现每个连通块的答案相互独立，可以先算每个连通块内的答案数量然后用乘法原理乘起来。

题目说必须交换 $10^{100}$ 次，非常大，可以认为交换次数无限，也就是排列数。但是！题目没有保证没有相同的字符，所以就是排列数的一种特殊类型：可重集的排列。

可重集的排列其实非常简单啦。设联通块内每个字母出现的次数为 $t_i$，连通块大小为 $siz$，排列数为 $\frac{siz!}{t_1!\times t_2!\times \cdots t_{26}!}$，快速幂求一下逆元即可。

## 坑点

写到这里你会发现样例 $2$ 过不了，然后你手摸一遍发现没问题啊，就是 $36$ 啊，为啥样例输出是 $18$，然后你就会被卡半个小时。

~~（估计只有我这么唐）~~。

问题出在这句话上：必须交换 $10^{100}$ 次，非常大，可以认为交换次数无限。

$10^{100}$ 是偶数！也就是说，如果存在某个排列需要奇数次才能交换成功，这些排列一定不会出现在答案里。答案需要除以 $2$。

然后样例 $1$ 和 $3$ 过不了了，不难发现，如果存在一个 $i$，使得 $S_{A_i}=S_{B_i}$，需要交换奇数次的排列也可以达成了。特判一下即可。

---

::::success[AC Code]
```cpp
#include<bits/stdc++.h>
#define wef(i,l,r) for(int i=l;i<=r;i++)
#define few(i,r,l) for(int i=r;i>=l;i--)
#define re read()
#define pii pair<int,int>
#define endl putchar('\n')
using ll=long long;
using namespace std;
inline int read(){int x=0,f=1;char ch=getchar();while(ch<'0'||ch>'9'){if(ch=='-') f=-1;ch=getchar();}while(ch>='0'&&ch<='9') x=x*10+ch-'0',ch=getchar();return x*f;}
inline bool write(auto x,char fg=0){bool neg=0;if(x<0){neg=1;putchar('-');}static int sta[40];int top=0;do{sta[top++]=x%10;x/=10;}while(x);if(neg) while(top) putchar('0'-sta[--top]);	else while(top) putchar('0'+sta[--top]);if(fg) putchar(fg);return 0;}
const int N=3e5+5,mod=998244353;
#define int long long
string a;
vector<int> g[N];
int t[N][26],v[N],cnt;
void dfs(int x){
	t[cnt][a[x]-'a']++;
	for(int y:g[x]){
		if(v[y]) continue;
		v[y]=1;
		dfs(y);
	}
}
int fac[N];
inline int qpow(int a,int b){
	int res=1;
	while(b){
		if(b&1) res=res*a%mod;
		b>>=1,a=a*a%mod;
	}
	return res;
}
signed main(){
	int n=re,m=re;
	cin>>a;
	a=" "+a;
	wef(i,1,m){
		int x=re,y=re;
		g[x].push_back(y);
		g[y].push_back(x);
	}
	bool free=0,lar=0;
	wef(i,1,n){
		if(!v[i]){
			v[i]=1;
			cnt++;
			dfs(i);
			int sum=0;
			bool dup=0;
			wef(j,0,25){
				sum+=t[cnt][j];
				if(t[cnt][j]>=2) dup=1;
			}
			if(sum>=2){
				lar=1;
				if(dup) free=1;
			}
		}
	}
	fac[0]=1;
	wef(i,1,n) fac[i]=fac[i-1]*i%mod;
	int res=1;
	if(!free&&lar) res=qpow(2,mod-2);
	wef(i,1,cnt){
		int sum=0, mul=1;
		wef(j,0,25){
			mul=fac[t[i][j]]*mul%mod;
			sum+=t[i][j];
		}
		res=res*fac[sum]%mod*qpow(mul,mod-2)%mod;
	}
	write(res);
	return 0;
}
```
::::

---

### 题解 9：题解：AT_abc470_f [ABC470F] Googol Swaps

- 作者：Trent900（UID 1145280）
- 发布时间：2026-08-10 14:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/0pi8fzvc

前置知识（这些我都没学过，写得多请见谅）：

我们考虑一个排列 $p$，她的逆序对数量为 $inv$。

接下来对 $p$ 进行邻项交换，交换次数为 $cnt_1$。

交换任意相邻两项，$inv \mod 2$ 的值必然改变，与此同时，$cnt_1 \mod 2$ 的值也会改变。

所以我们知道 $inv \equiv cnt_1 \pmod 2$。

那么考虑交换任意两项 $(p_u, p_v)$，我们设从 $[1,2,...,n]$ 开始，交换任意两项的次数为 $cnt$，我们考虑 $inv$，$cnt$ 的变化。

显然 $p[u...v]$ 的逆序对数量奇偶并没有发生变化（贡献法），$p[1...u - 1]$ 和 $p[v + 1...n]$ 的数量没有变。

加上 $(p_u,p_v)$ 这一对逆序状况的改变，那么 $inv \mod 2$ 一定会变，因此 $cnt_1 \mod 2$ 也变了。同时，$cnt \leftarrow cnt + 1$，所以 $cnt \equiv cnt_1 \equiv inv \pmod 2$。

经过上述推导，我们有：

- $inv \equiv cnt \pmod 2$。

- 因此，如果想要从 $[1,2...,n]$ 达到另一种排列，需要进行的任意项交换次数的奇偶性固定。所以，我们可以把一个排列 $p$ 的 $inv \mod 2$ 称作它的奇偶性。一个排列 $p$ 的奇偶性，就是 $cnt$ 的奇偶性。并且在 $[1,2,...,n]$ 的所有排列中（$n \ge 2$），奇排列和偶排列的数量是各占一半的，因为可以通过交换任意两项达到一一对应。

接下来考虑解决问题：

我们不妨建图，连接每一条 $(a_i, b_i)$ 的双向边。

弱化问题，恰好 $10^{100}$ 次操作 $\to$ 任意次操作。这种情况下，每一个连通分量里的字母可以任意排列。因此设这个连通分量大小为 $s$，字符 $i$ 出现的次数为 $cnt_i$，则这个连通分量里的情况数就是 $\frac{s!}{\prod_{i} cnt_i!}$，我们把这些字符串集叫 $T$。

考虑恰好 $10^{100}$ 次操作的情况。由于操作数实在太多了，而当我们达成某个字符串之后，可以不断通过进行偶数次同一条边的操作使字符串保持不变。因此这个东西对我们的约束，其实就是总操作次数为偶数。

我们对每个连通分量分别考虑它的置换 $p$，这个 $p$ 其实就是我们上述的，由 $[1,2,...,n]$ 不断交换得来的排列：进行一条边的交换，其实就是 $p$ 上任意两项进行交换。

那么如果一个连通分量内有两个相同的字母 $a_{p_u}$，$a_{p_v}$，那么直接交换 $p_u,p_v$，字符串不变，但是排列的奇偶性，也就是总操作数的奇偶性可以发生变化。因此，我们可以用这两个字母调整操作次数的奇偶性，那么所有 $T$ 中的字符串都可以达到。

如果没有连通分量满足有两个一样的字母，那么一定有一半的情况是无法达到的，答案为 $\frac{|T|}{2}$。要想到这点有点难，但是样例有提示。

---

### 题解 10：题解：AT_abc470_f [ABC470F] Googol Swaps

- 作者：Luojt95（UID 1421381）
- 发布时间：2026-08-10 09:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/6hhxzbjt

### 思路
首先 $10^{100}$ 是一个偶数。

我们不难知道，通过偶数次交换可以产生的字符串一定可以通过 $10^{100}$ 次交换产生，因为之后一直交换 $A_1$ 和 $B_1$ 直到 $10^{100}$ 次就可以了。

那么问题来了，奇数次交换得到的字符串可不可以用 $10^{100}$ 次交换产生呢？答案是不一定行。

我们思考一种奇偶性转化，使得一个同样的字符串，原本需要奇数次交换产生，让它也可以通过偶数次交换产生。即，**交换一对相同的字符**。

考虑用连通块实现，如果 $i$ 和 $j$ 在同一连通块，则代表 $S_i$ 和 $S_j$ 可以直接或间接的进行交换，则如果有一对 $(i,j)$ 满足 $S_i=S_j$ 且 $i$ 和 $j$ 在同一连通块内，奇数次交换得到的字符串可以用 $10^{100}$ 次交换产生。
### 代码实现
连通块可以用 DFS 实现。

不难想到，奇数次交换得到的字符串必定与偶数次交换可以产生的字符串数量相等。如果有一对 $(i,j)$ 满足 $S_i=S_j$ 且 $i$ 和 $j$ 在同一连通块内，则输出所有通过交换可能得到的字符串数量，否则再除以 $2$。

每个连通块 $K$ 通过交换可能得到的字符串数量为 $\frac{\text{size}_K!}{\prod_{c=0}^{25}({\text{cnt}_c})!}$，其中 $\text{cnt}_c$ 为每个字符的出现次数，$\text{size}_K$ 为连通块大小。所有可能即为所有连通块可能的乘积。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2e5+10,MOD=998244353;
int n,m,vis[N],fl=0;
long long ans=1,po[N],inv[N];
string s;
vector<int> e[N];
vector<int> com;
void dfs(int x){
	if(vis[x]) return ;
	vis[x]=1;
	com.push_back(x);
	for(int i:e[x]) dfs(i);
}
long long ksm(long long x,long long y){
	long long res=1;
	while(y){
		if(y%2) res=res*x%MOD;
		x=x*x%MOD;
		y>>=1;
	}
	return res;
}
int main(){
	ios::sync_with_stdio(0);cin.tie(0);
	cin>>n>>m>>s;
	s=' '+s;
	po[0]=1;
	for(int i=1;i<=n;i++) po[i]=po[i-1]*i%MOD;
	inv[n]=ksm(po[n],MOD-2);
	for(int i=n-1;i>=0;i--) inv[i]=inv[i+1]*(i+1)%MOD;
	for(int i=1;i<=m;i++){
		int x,y;
		cin>>x>>y;
		e[x].push_back(y);
		e[y].push_back(x);
	}
	for(int i=1;i<=n;i++){
		if(vis[i]) continue;
		com.clear();
		dfs(i);
		int cnt[30];
		for(int j=0;j<26;j++) cnt[j]=0;
 		for(int j:com) cnt[s[j]-'a']++;
		for(int j=0;j<26;j++){
			if(cnt[j]>1){
				fl=1;
				break;
			}
		}
		long long ways=po[com.size()];
        for(int c=0;c<26;c++) ways=ways*inv[cnt[c]]%MOD;
        ans=ans*ways%MOD;
	}
	if(!fl) ans=ans*ksm(2,MOD-2)%MOD;
	cout<<ans;
	return 0;
}
```

---

### 题解 11：题解：AT_abc470_f [ABC470F] Googol Swaps

- 作者：xz001（UID 674967）
- 发布时间：2026-08-10 17:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/reums7xu

将 $A_i$ 和 $B_i$ 连边，形成连通块，注意到每个连通块内部可以随意排列，因此答案应该是每个连通块的可重集排列的乘积。

然后你发现你错了，因为需要正好操作偶数次，所以我们考虑，你每次交换一定会导致排列奇偶性变一下，有重复数字的集合可以保证所有排列都能在偶数内交换出来，因为你可以随意定义两个相同数字的大小关系，但如果是排列就不行，所以排列只有一半的情况能排出来，除了大小为 $1$ 的，所以判断是否所有集合都是排列，是则最后答案除二，否则直接输出即可。

```cpp
#include <bits/stdc++.h>

#define int long long

using namespace std;

const int N = 1e6 + 1, mod = 998244353;

int ksm (int a, int n) {
	int res = 1;
	while (n) {
		if (n & 1) res = res * a % mod;
		a = a * a % mod;
		n >>= 1;
	} 
	return res;
}

int n, m, jc[N], inv[N], p[N];

string s;

int cnt[N][26];

int find (int x) {
	return x == p[x] ? x : p[x] = find(p[x]);
}

signed main() {
	ios :: sync_with_stdio(0), cin.tie(0), cout.tie(0);
	
	jc[0] = 1;
	for (int i = 1; i < N; ++ i ) jc[i] = jc[i - 1] * i % mod;
	inv[N - 1] = ksm(jc[N - 1], mod - 2);
	for (int i = N - 2; i >= 0; -- i ) inv[i] = inv[i + 1] * (i + 1) % mod;
	
	cin >> n >> m >> s;
	s = ' ' + s;
	for (int i = 1; i <= n; ++ i ) p[i] = i, cnt[i][s[i] - 'a'] = 1;
	for (int i = 1; i <= m; ++ i ) {
		int a, b;
		cin >> a >> b;
		a = find(a), b = find(b);
		if (a == b) continue;
		for (int j = 0; j < 26; ++ j ) cnt[a][j] += cnt[b][j];
		p[b] = a;
	}
	int res = 1;
	bool is = true; 
    for (int i = 1; i <= n; ++ i ) {
    	if (find(i) == i) {
    		int sum = 0;
    		for (int j = 0; j < 26; ++ j ) sum += cnt[i][j];
    		if (sum == 1) continue;
    		sum = jc[sum];
    		bool ok = true;
    		for (int j = 0; j < 26; ++ j ) (sum *= inv[cnt[i][j]]) %= mod, ok &= cnt[i][j] <= 1;
    		is &= ok;
    		(res *= sum) %= mod;
		}
	}
	if (is) res = res * ksm(2, mod - 2) % mod;
	cout << res << '\n';
	
	return 0;
} 
```

---

### 题解 12：题解：AT_abc470_f [ABC470F] Googol Swaps

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-08-10 16:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/61lxveru

为什么 F 通过人数远大于 E？

## 题意简述

给定一个字符串 $s$ 以及 $m$ 对数 $(a_i,b_i)$。每次可以选择一个 $i$，交换 $s_{a_i}$ 和 $s_{b_i}$。求经过 $10^{100}$ 次操作能变成的字符串总数。$|s|,m \le 2 \times 10^5$。

## 思路

不妨把交换关系变成图 $G$，在 $a_i$ 和 $b_i$ 之间连一条无向边。我们证明引理：对于 $G$ 的一个连通分量 $S$，一定可以经过不超过 $O(|S|^2)$ 次操作使得该联通分量的字符任意重排。

::::info[证明]{open}

考虑归纳法，增量构造。$|S| = 1$ 显然成立。

设我们已经完成了对于 $S \setminus \{u\}$ 的 $O((|S|-1)^2)$ 次的构造，要在 $S$ 内添加结点 $u$。构建出 $S$ 的一棵生成树。设我们要将 $u$ 的字符换到 $v$ 的位置，则我们依次交换路径 $u \rightarrow v$ 上的所有边上两点的字符。

由于路径上填好的字符均移了一位，故 $S$ 重排的每一种情况都对应着 $S \setminus \{u\}$ 的一种情况，引理成立。

次数是 $O((|S|-1)^2) + O(|S|-1) = O(|S|^2)$ 的。

::::

假设我们没有 $10^{100}$ 次的限制，则根据引理，联通分量内可以任排，联通分量 $S$ 的方案数多重集排列数为 $\frac{|S|!}{\prod_{i \in \Sigma} c_i!}$，其中 $c_i = \sum_{j \in S} [s_j = i]$。由于我们可以通过两次交换同一对 $(a_i,b_i)$，我们只需要考虑交换次数为偶数的方案。

不妨设在位置 $i$ 的字符换到了位置 $p_i$，交换位置 $a,b$ 后，若区间 $(a,b)$ 内的数 $i$ 原来能和 $a$ 组成逆序对，则调换后逆序对不存在了，对于不组成逆序对和 $b$ 同理。设原来和 $(a,b)$ 组成了 $k$ 个逆序对，则现在变成了 $2 - k$ 个逆序对，奇偶性不变。而 $a,b$ 之间组成逆序对的情况也取反，也就是说，交换两个位置后，$p$ 的逆序对个数奇偶性必然产生变化。由于 $10^{100}$ 是偶数，我们只需要考虑逆序对为偶数个的 $p$。

对于所有逆序对为奇数的排列 $p'$：

- 若存在联通分量 $S$ 和 $i,j \in S$ 满足 $s_i = s_j$，不妨交换 $p'_i,p'_j$，逆序对奇偶性取反，满足条件，可以造成贡献。
- 否则，每个字符串和 $p'$ 构成双射（一一对应）。我们取特定的同一个联通分量的两点 $i,j$，交换 $p'_i,p'_j$ 可以得到一个逆序对数量偶数的排列且这两个排列一一对应。故最终答案要除以 $2$。

对于连通块使用并查集维护即可，视实现可以做到时间复杂度 $O(n (\alpha(n) + |\Sigma|))$ 或 $O(n(\log n + |\Sigma|))$，空间复杂度 $O(n |\Sigma|)$，可以通过。

## 代码

```cpp
#include <atcoder/all>
#include <bits/stdc++.h>
using namespace std;
using namespace atcoder;
using ll = modint998244353; // atcoder 自带的模整数类，轮椅
int n, m;
string s;
struct dsu {
  int f[200007];
  void init() {
    for (int i = 0; i < n; i++)
      f[i] = i;
  }
  int find(int u) { return u == f[u] ? u : f[u] = find(f[u]); }
  void merge(int u, int v) { f[find(u)] = find(v); }
} c;
int cnt[200007][26]; // 联通块内字符数量
ll fac[200007]; // 阶乘
ll ifac[200007]; // 阶乘逆元
void pre_work() {
  fac[0] = 1;
  for (int i = 1; i <= n; i++)
    fac[i] = fac[i - 1] * i;
  ifac[n] = fac[n].inv();
  for (int i = n - 1; i >= 0; i--)
    ifac[i] = ifac[i + 1] * (i + 1);
}
ll C(int x, int y) { return fac[x] * ifac[y] * ifac[x - y]; } // 组合数
ll ans = 1;
bool flag = false; // 是否存在一个联通块内两个相同字符
signed main() {
  cin.tie(nullptr);
  cout.tie(nullptr);
  ios::sync_with_stdio(false);
  cin >> n >> m >> s;
  pre_work();
  c.init();
  for (int i = 1, a, b; i <= m; i++) {
    cin >> a >> b;
    a--;
    b--;
    c.merge(a, b);
  }
  for (int i = 0; i < n; i++)
    cnt[c.find(i)][s[i] - 'a']++;
  for (int i = 0, tot; i < n; i++)
    if (c.find(i) == i) {
      tot = 0;
      for (int j = 0; j < 26; j++) {
        tot += cnt[i][j];
        if (cnt[i][j] >= 2)
          flag = true;
      }
      for (int j = 0; j < 26; j++) {
        ans *= C(tot, cnt[i][j]);
        tot -= cnt[i][j];
      }
    }
  if (!flag)
    ans /= 2;
  cout << ans.val() << '\n';
}
```

---

### 题解 13：AT_abc470_f [ABC470F] Googol Swaps 题解

- 作者：KobeBeanBryantCox（UID 865625）
- 发布时间：2026-08-10 14:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/89k1z6wv

# AT_abc470_f [ABC470F] Googol Swaps 题解

[题目传送门](https://www.luogu.com.cn/problem/AT_abc470_f)。

## 题意

略。

## 思路

手玩一下，把题目所给的连边，那交换就是把边上的两个节点交换。

然后不同连通块可以分开计算，答案乘起来即可。

然后，如果存在一个连通块是有两个点相同的，那么一定可以转变奇偶性：你考虑交换这两个点，先从一个点过去，再回来，一定是一奇一偶，加起来肯定是奇数，而效果又不变，因此改变了奇偶性。

所以答案就是每个连通块各自的答案 $\dfrac{s!}{\prod\limits_c cnt_c!}$ 之积。

如果不存在这种连通块，那你肯定随便换，一半是奇数一半是偶数，算各自的阶乘乘起来最后除以二即可。

## AC 代码

赛时代码写得比较急，很丑。

```cpp
#include<bits/stdc++.h>
#define Code using
#define by namespace
#define wjb std
Code by wjb;
#define int long long
const int N=2e5+10,mod=998244353;
void exgcd(int a,int b,int &x,int &y)
{
	if(b==0)x=1,y=0;
	else exgcd(b,a%b,y,x),y-=a/b*x;
}
int inv(int a,int p=mod){int x,y;exgcd(a,p,x,y);return (x%p+p)%p;}
int f[N];
void init(int n){for(int i=1;i<=n;i++)f[i]=i;}
int find(int x){return f[x]==x?x:f[x]=find(f[x]);}
void merge(int x,int y){f[find(x)]=find(y);}
vector<char>v[N];
int jc[N];
int cnt[N][30];
signed main()
{
	int n,m;cin>>n>>m;
	jc[0]=1;for(int i=1;i<=n;i++)jc[i]=jc[i-1]*i%mod;
	string s;cin>>s,s="#"+s;
	init(n);
	for(int i=1,u,v;i<=m;i++)cin>>u>>v,merge(u,v);
	for(int i=1;i<=n;i++)v[find(i)].push_back(s[i]);
	bool fl=0;
	for(int i=1;i<=n;i++)
	{
		for(auto p:v[i])cnt[i][p-'a']++;
		bool f=0;
		for(int j=0;j<26&&!f;j++)if(cnt[i][j]>1)f=1;
		if(f)fl=1;
	}
	int ans=1;
	for(int i=1;i<=n;i++)ans=ans*jc[v[i].size()]%mod;
	if(!fl)cout<<ans*inv(2)%mod,exit(0);
	for(int i=1;i<=n;i++)
		for(int j=0;j<26;j++)if(cnt[i][j])ans=ans*inv(jc[cnt[i][j]])%mod;
	cout<<ans;
	return 0;
}
```

---

### 题解 14：题解：AT_abc470_f [ABC470F] Googol Swaps

- 作者：C202301（UID 975726）
- 发布时间：2026-08-10 08:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/q3kmybmm

感觉很神秘啊。

考虑先忽略操作次数为偶数这个条件。发现将 $(a_i,b_i)$ 连边，那么同一个连通块内可以任意重排，根据多重集组合数计算即可，所有连通块方案数乘起来就可以。

然后考虑加入偶数这个条件。容易观察的一点是，假设一个连通块内存在两个相同的字母（不一定要相邻）那么所有可能的方案必有一种偶数次的方案操作得到。这是因为，我们可以先通过操作把两个相同字母的交换到相邻，然后交换充分多次后再交换回去。

也就是考虑说每一个连通块内的字母都是互不相同的。根据样例猜测是普通条件的 $\dfrac{1}{2}$ 就可以通过了。

::::info[证明?]
参考了官解。

考虑说假设点 $i$ 最终到了 $p_i$，这构成一个排列 $p$。容易发现说操作偶数次可以达到的排列的逆序对个数是偶数，否则是奇数。

而对于所有字母互不相同的情形，每一种排列都对应着一种情况，而奇排列和偶排列在全排列里的个数显然是相等的。因此得证。
::::

---

### 题解 15：题解：AT_abc470_f [ABC470F] Googol Swaps

- 作者：Su777（UID 785752）
- 发布时间：2026-08-10 07:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tu82rysq

我们可以在所有操作完成后，一直进行某一次翻转操作**偶数次**，直到恰好用完 $10^{100}$ 次操作。由于 $10^{100}$ 足够大且为偶数，一开始的操作总数必须是**偶数**且一定能够完成。

因此问题变成了，经过偶数次交换操作，可以得到多少种不同的字符串。

先不考虑操作次数必须为偶数的限制。把字符看作节点，把交换操作看作边，就会构成若干个连通块，这些连通块里面的字符可以自由交换。考察每一个连通块，块内就是一个**多重集排列**问题，这个问题非常经典，设 $c_i$ 表示第 $i$ 种字符的出现次数，则排列方案数为：
$$
\cfrac{(\sum c_i)!}{\prod (c_i!)}
$$
组合意义上，就是先排列所有元素，然后对于同种元素进行去重。

然后考虑操作次数必须为偶数的限制。

- 假如有一个连通块内有一种字符出现了不止 $1$ 次，那么通过若干次操作交换这两个字符的位置一定可以改变操作数的奇偶性（操作步数的奇偶性与当前排列的奇偶性一致，通过若干次操作交换这两个字符的位置后，下标排列中只有这两个下标位置发生了变化，排列的奇偶性发生改变，操作次数必然发生改变，从奇数次变为偶数次），但不改变字符串本身。那么任何排列都符合要求，将所有连通块的答案累乘后即为答案。
- 假如所有连通块中所有字符都只出现 $1$ 次，此时下标位置的每一种合法排列都唯一对应一种字符串外观。由于操作次数为奇数的排列和操作次数是偶数的排列一一对应，因此它们的数量相同，将所有连通块的答案累乘后**除以二**即为答案。

标程：<https://atcoder.jp/contests/abc470/submissions/78236313>。

---

### 题解 16：AT_abc470_f [ABC470F] Googol Swaps

- 作者：yiming1123（UID 1271837）
- 发布时间：2026-08-09 10:21
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/n1h62ia0

::::info[题意简述]
给定整数 $N$ 和长度为 $N$ 的字符串 $S$。求在进行 $10^{100}$ 次操作后能获得的不同 $S$ 数量，对 $998244353$ 取模。

其中操作定义为选择整数 $i$ 并把 $S_{A_i}$ 和 $S_{B_i}$ 交换。
::::
### 思路
可以发现，能够互相交换的位置之间会形成一个连通块。因为操作数巨大，我们可以猜测它们之间在大部分情况下是一定互相可达的。那这种情况的答案就很简单，为 $\frac{(siz)!}{\prod_{i=1}^{26}(cnt_i!)}$。如果就这样写的话，你会过不了样例二。继续思考，举一个例子 $abc$ 组成一个环，按上面的式子，答案为 $6$，但实际上是 $3$。再举一个例子 $abcde$，其中 $ab$ 可以互换，剩下的组成环。按上面的式子，答案为 $12$，实际为 $6$。可以再举一个比较反直觉的例子就是 $ab$ 可以互换的方案是 $1$。然后得出重要结论：**当所有连通块的字符全不同，总排列数要除以 $2$**。

然后这个也蛮有道理的：原题目要求**恰好**进行 $10^{100}$ 次操作，是个偶数次操作，因此就需要一个连通块去“吸收”奇偶性，让所有排列组合均可实现。
::::success[Code]
```cpp
#include <iostream>
#include <algorithm>
#include <cmath>
#include <cstring>
#include <vector>
using namespace std;
#define lint long long
#define line inline

namespace OIfast{
	#define endl putchar('\n')
	
	line lint read(){
		lint x=0;int f=1;char c=getchar();
		while(c<'0' or c>'9'){if(c=='-')f=-1;c=getchar();}
		while(c>='0' and c<='9'){x=(x<<3)+(x<<1)+(c^48);c=getchar();}
		return x*f;
	}
	
	line void wte(lint x){
		static int sta[40],top=0;
		if(x<0) putchar('-'),x=-x;
		do{sta[++top]=x%10;x/=10;}while(x);
		while(top) putchar(sta[top--]+48);
		return putchar(' '),void();
	}
	
	line void readstr(char *s){
		char c=getchar();
		while(c==' ' or c=='\n' or c=='\r') c=getchar();
		while(c!=' ' and c!='\n' and c!='\r' and c!=EOF){*s++=c; c=getchar();}
		return *s='\0',void();
	}
}using namespace OIfast;

const int N=2e5+5,mod=998244353,inv2=998244354>>1;

struct DSU{
	int fa[N],siz[N];
	
	line void init(int n){
		for(int i=0;i<n;++i) fa[i]=i,siz[i]=1;
		return ;
	}
	
	line int find(int x){
		return (fa[x]==x)?(x):(fa[x]=find(fa[x]));
	}
	
	line void unite(int a,int b){
		a=find(a),b=find(b);
		if(a!=b){
			if(siz[a]<siz[b]) swap(a,b);
			fa[b]=a,siz[a]+=siz[b];
		}
		return ;
	}
}dsu;

int n,m;
char s[N];
vector<int> g[N];
lint fac[N],inv[N];

line lint qck_pow(lint a,lint b){
	lint res=1;
	for(;b;b>>=1,a=a*a%mod) if(b&1){
		res=res*a%mod;
	}
	return res;
}

int main(){
	n=read(),m=read();
	readstr(s);
	dsu.init(n);
	for(int i=1;i<=m;++i){
		int a=read(),b=read();
		--a,--b;
		dsu.unite(a,b);
	}
	
	fac[0]=inv[0]=1;
	for(int i=1;i<=n;++i) fac[i]=fac[i-1]*i%mod;
	inv[n]=qck_pow(fac[n],mod-2);
	for(int i=n;i>=2;--i) inv[i-1]=inv[i]*i%mod;
	
	for(int i=0;i<n;++i){
		g[dsu.find(i)].push_back(i);
	}
	
	lint ans=1;
	bool flg=false;
	for(int i=0;i<n;++i) if(!g[i].empty()){
		int sz=g[i].size();
		int cnt[26]={0};
		for(int idx:g[i]) ++cnt[s[idx]-'a'];
		lint ways=fac[sz];
		for(int c=0;c<26;++c) if(cnt[c]>=2){
			flg=true;
			ways=ways*inv[cnt[c]]%mod;
		}
		ans=ans*ways%mod;
	}
	if(!flg) ans=ans*inv2%mod;
	wte(ans),endl;
	return 0;
}
```
::::

---

