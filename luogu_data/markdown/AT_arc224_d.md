# AT_arc224_d [ARC224D] Angst for All Pairs

- 难度：提高+/省选−（difficulty=4）
- 标签：贪心
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc224_d

## 题目描述

有 $N$ 张卡片，编号从 $1$ 到 $N$。一开始每张卡片上都没有写任何数字。

你可以在每张卡片上写零个或多个正整数。

在一张卡片上写入一次正整数 $k$ 的代价为 $k$ 的十进制表示中的数字个数。

请判断是否存在一种方案能够满足以下条件。如果存在，输出所需的最小总代价；如果不存在，输出 $-1$。

- 对于所有满足 $1 \leq x < y \leq K$ 的正整数对 $(x, y)$，都存在一张卡片只包含 $x$ 和 $y$ 中的一个。

现有 $T$ 组测试数据，请你分别求解。

## 输入格式

输入从标准输入获得，格式如下，其中 $\mathrm{case}_i$ 表示第 $i$ 个测试用例：

> $T$  
> $\mathrm{case}_1$  
> $\mathrm{case}_2$  
> $\vdots$  
> $\mathrm{case}_T$

每个测试用例如下格式：

> $N$   $K$

## 输出格式

输出 $T$ 行，第 $i$ 行输出第 $i$ 个测试用例的答案。

## 样例

### 样例输入 #1

```text
4
3 5
100 25
5 1225
180 998244
```

### 样例输出 #1

```text
5
39
-1
17655598
```

## 提示

### 样例解释 1

该输入包含四组测试数据。

对于第一组测试数据，按如下方式写数字可满足条件且总代价为 $5$：

- 在卡片 $1$ 上写 $1, 5$。
- 在卡片 $2$ 上写 $2, 5$。
- 在卡片 $3$ 上写 $3$。

对于第二组测试数据，满足条件所需的最小总代价为 $39$。

对于第三组测试数据，无法满足条件，因此输出 $-1$。

对于第四组测试数据，满足条件所需的最小总代价为 $17655598$。

### 数据范围

- $1 \leq T \leq 10^5$
- $1 \leq N \leq 10^6$
- $2 \leq K \leq 10^6$
- 所有输入中的 $N$ 之和不超过 $10^6$。
- 所有输入中的 $K$ 之和不超过 $10^6$。
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_arc224_d [ARC224D] Angst for All Pairs

- 作者：TH911（UID 967959）
- 发布时间：2026-07-13 17:52
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/5kh37rda

> [神秘链接](https://www.cnblogs.com/TH911/p/21406831)

记 $\operatorname{cost}(i)$ 为 $i$ 的位数。

考虑「$\forall 1\leq x<y\le k$，存在一张卡片，$x,y$ 只出现了一个」这个条件不太好做，正难则反，不成立的条件是 $x,y$ 都出现或都不出现。

设 $S_x\subseteq\set{1,2,\cdots,n}$ 为写有 $x$ 的卡片集。

则 $(x,y)$ 不合法的条件是 $S_x=S_y$，合法的条件即 $S_x\neq S_y$。

把 $(x,y)$ 推广，即 $S_1\neq S_2\neq\cdots\neq S_k$。写有大于 $k$ 的数字显然不优。

容易发现，最多有 $2^n$ 种 $S_i$，因此当 $k>2^n$ 时无解，否则有解。

总答案为：

$$
\sum_{i=1}^k\vert S_i\vert\operatorname{cost}(i)
$$

显然的贪心是让 $\operatorname{cost}(i)$ 大的 $\vert S_i\vert$ 尽可能小，因为 $\operatorname{cost}(i)$ 是一定的。而 $\operatorname{cost}(i)$ 单调不降，因此我们希望 $i$ 越大的 $\vert S_i\vert$ 越小。

$S_i$ 的具体取值并不重要，我们只关心 $\vert S_i\vert$ 的取值，考虑 $\vert S_i\vert=x$ 的个数为 $\dbinom nx$。

因此 $i$ 从 $n$ 至 $1$，依次分配 $\dbinom n0$ 个 $0$，$\dbinom n1$ 个 $1$，$\dbinom n2$ 个 $2$，直到 $i=1$ 分配结束。

```cpp
//#include<bits/stdc++.h>
#include<algorithm>
#include<iostream>
#include<cstring>
#include<iomanip>
#include<cstdio>
#include<string>
#include<vector>
#include<cmath>
#include<ctime>
#include<deque>
#include<queue>
#include<stack>
#include<list>
using namespace std;
typedef long long ll;
constexpr const int N=1e6,K=1e6,V=7;
int n,k,cnt[V+1];
int cost(int n){
	int ans=0;
	do{
		ans++;
		n/=10;
	}while(n);
	return ans;
}
int main(){
	/*freopen("test.in","r",stdin);
	freopen("test.out","w",stdout);*/
	
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	
	int T;
	cin>>T;
	while(T--){
		cin>>n>>k;
		if(n<=20&&k>(1<<n)){
			cout<<"-1\n";
			continue;
		}
		ll ans=0,C=1,p=0,j=k;
		for(int i=k;1<=i;i--){
			ans+=cost(i)*p;
			if(i==j){
				C=C*(n-p)/(p+1);
				p++;
				j=i-C;
			}
		}
		cout<<ans<<'\n';
	}
	
	cout.flush();
	 
	/*fclose(stdin);
	fclose(stdout);*/
	return 0;
}
/*
1
3 5

5
*/
```

---

### 题解 2：题解：AT_arc224_d [ARC224D] Angst for All Pairs

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-07-13 10:35
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/tn3clmpr

用一个 $\texttt{01}$ 串表示一个数字在 $n$ 张卡牌上是否出现，出现用 $\texttt1$ 表示，不出现用 $\texttt0$ 表示。

你注意到一个对不合法当且仅当这两个数的 $\texttt{01}$ 串完全一致。

然后一个数字的贡献是其 $\texttt{01}$ 串的 $\text{popcount}$ 乘上这个数字的长度。

那么显然的长数字要优先分配小 $\text{popcount}$，然后 $\text{popcount}$ 恰等于 $x$ 的串的数量恰好有 $\binom{n}{x}$ 个。

直接枚举 $x$ 和当前 $\text{popcount}$ 为 $x$ 的串的剩余数量，然后倒着枚举数字转字符串求串长即可。

复杂度是 $O(n\log n)$ 的。

如果 $x>n$ 还要填数就是无解。

```cpp
inline void solve(){
    int n,k;
    cin>>n>>k;
    int b=0,qwq=1;
    int ans=0,pwp=1;
    for(int i=k;i;i--){
        if(b>n){
            cout<<"-1\n";
            return;
        }
        pwp--;
        ans+=b*itoa(i).size();
        if(pwp==0){
            qwq*=n-b;
            b++;
            qwq/=b;
            pwp=qwq;
        }
    }
    cout<<ans<<'\n';
}
// 我差不多是在这个时候听懂他的话。
// 换言之，若是要简洁明瞭地统整一连串事件的话，就是……

// 人气低迷的克连剧团团长，为了在离开国家前的最后一场公演大捞一票，特地以与剧圑毫无关联的事件吸引目光，靠源源不绝的观众回收资金。
```

---

### 题解 3：题解：AT_arc224_d [ARC224D] Angst for All Pairs

- 作者：Lele_Programmer（UID 961972）
- 发布时间：2026-07-13 13:52
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/birllqzv

# AT_arc224_d 题解

## 思路

不妨给 $1$ 到 $k$ 的每一个数字赋予一个 $n$ 位的二进制数，第 $i$ 位为 $1$ 则表示这个数字在第 $i$ 张卡片被写过。

所以数对 $(x,y)$ 的要求就是 $x$ 对应的二进制串和 $y$ 对应的二进制串不完全相同，也就是说如果某一张卡片可以区分出 $x$ 和 $y$，那么 $x$ 和 $y$ 至少有一位不同。

位 $1$ 的数量越多，花费越多，所以 $1$ 越少的要给到更大的数字。

有 $0$ 个 $1$ 的 $n$ 位二进制数有 $\binom{n}{0}=1$ 个，这个直接分配给数字 $k$。

有 $1$ 个 $1$ 的 $n$ 位二进制数有 $\binom{n}{1}=n$ 个，这些直接分配给 $k-1,k-2,k-3,\cdots$。

接下来继续分配 $2$ 个 $1$ 的二进制数，直到 $k$ 个数分配完。

如果 $2^n$ 个数都不够分配，即 $2^n < k$，则无解。

## 代码

```cpp
#define _rep(i,a,b) for (int i=(a);i<=(b);++i)

using namespace IO;

int T,n,k;

constexpr inline int calc(int x) {
    int cnt=0;
    while (x) cnt++,x/=10;
    return cnt;
}

i32 main() {
    read(T);
    while (T--) {
        read(n,k);
        int cur=1;
        int ans=0;
        _rep(i,0,n) {
            int rem=cur;
            while (k && rem) {
                ans+=calc(k)*i;
                rem--,k--;
            }
            if (!k) break;
            cur=cur*(n-i)/(i+1);
        }
        if (k) puts("-1");
        else writeln(ans);
    }
    return 0;
}
```

---

### 题解 4：题解：AT_arc224_d [ARC224D] Angst for All Pairs

- 作者：DrDuck（UID 1517090）
- 发布时间：2026-07-13 11:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xysajeio

我们不妨转化一下题意：

构造 $k$ 个 $n$ 位二进制数，其中第 $i$ 个数的第 $j$ 位的实际含义为第 $j$ 张卡片上是否写下了 $i$。

那么题目中的限制相当于对于任意一对二进制数而言，存在一个数位不同。

**即构造出的二进制数互不相同即可。**

考虑到写下的数越大代价越大，我们可以这样贪心考虑：让第 $k$ 个二进制数的 $\operatorname{popcount}$ 为 $0$，让第 $k - 1$ 个至第 $k - \binom{n}{1}$ 个二进制数的 $\operatorname{popcount}$ 为 $1$，让第 $k - \binom{n}{1} - 1$ 个至第 $k - \binom{n}{1} - \binom{n}{2}$ 个二进制数的 $\operatorname{popcount}$ 为 $2$，以此类推。

无解当且仅当 $2^n < k$。

:::success[CODE]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int maxn = 1e+6 + 6, N = 1e+6, mod = 1e12 + 39;
int T, n, m;
__int128 fac[maxn], inv[maxn];
inline int qpow(__int128 x, int y) {
    __int128 res = 1;
    while (y) {
        if (y & 1) res = res * x % mod;
        x = x * x % mod;
        y >>= 1;
    }
    return res;
}
inline int C(int n, int m) {
    return fac[n] * inv[n - m] % mod * inv[m] % mod;
}
inline int calc(int x) {
    int res = 0;
    while (x) {
        res++;
        x /= 10;
    }
    return res;
}
inline void GOGOGO() {
    cin >> n >> m;
    if ((1ll << min(n, 32ll)) < m) {
        cout << -1 << '\n';
        return;
    }
    int cur = 0, ans = 0, res = 0;
    for (int i = m; i; i--) {
        ans += cur * calc(i);
        res++;
        if (res == C(n, cur)) {
            cur++;
            res = 0;
        }
    }
    cout << ans << '\n';
}
signed main() {
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    fac[0] = 1;
    for (int i = 1; i <= N; i++) fac[i] = fac[i - 1] * i % mod;
    inv[N] = qpow(fac[N], mod - 2);
    for (int i = N; i; i--) inv[i - 1] = inv[i] * i % mod;
    cin >> T;
    while (T--) GOGOGO();
    return 0;
}

```

:::

---

### 题解 5：题解：AT_arc224_d [ARC224D] Angst for All Pairs

- 作者：cheng2010（UID 1045879）
- 发布时间：2026-07-13 20:35
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2fwa5ttk

转化给每个数用一个长度为 $n$ 的二进制串标号，某一位 $B$ 是 $1$ 代表它出现在第 $B$ 张牌中，所以有解条件就是 $2^n \ge k$。

然后考虑长的数的二进制串的 $1$ 的数量一定要少。

于是直接枚举每种长度，看当前有 $p$ 个一的串数量够不够，够就全部填有 $p$ 个一的串，否则就直接 $p \leftarrow p+1$。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int INF=1e18;
inline int C(int n,int k,int lim)
{
	if(k<0||k>n)return 0;
	if(k==0)return 1;
	int res=1;
	for(int i=1;i<=k;i++)
	{
		res=res*(n-i+1)/i;
		if(res>=lim)return lim;
	}
	return res;
}
int dig[20];
inline void solve()
{
	int n,k;
	cin>>n>>k;
	if(n<=60)
	{
		if((1ll<<n)<k)
		{
			cout<<"-1\n";
			return;
		}
	}
	for(int i=1,pw=1;i<=10;i++)
	{
		dig[i]=0;
		int l=pw,r;
		pw*=10;
		r=min(k,pw-1);
		if(r>=l)dig[i]=r-l+1;
	}
	vector<int>cnt;
	int sum=0;
	for(int i=0;;i++)
	{
		int x=C(n,i,k);
		cnt.push_back(x);
		sum+=x;
		if(sum>=k)
			break;
	}
	int ans=0;
	int now=0;
	for(int i=10;i>=1;i--)
	{
		while(dig[i])
		{
			if(cnt[now]==0)
				now++;
			int x=min(dig[i],cnt[now]);
			ans+=x*i*now;
			dig[i]-=x;
			cnt[now]-=x;
		}
	}
	cout<<ans<<'\n';
}
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int T;cin>>T;
	while(T--)solve();
}
```

---

### 题解 6：题解：AT_arc224_d [ARC224D] Angst for All Pairs

- 作者：Big_Dinosaur（UID 835600）
- 发布时间：2026-07-13 12:17
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qkihp2gn

令 $a_i$ 为出现数字 $i$ 的卡牌集合，则本题条件可以转化为为 $\forall 1\leq x<y \leq n,a_x \neq a_y$。因为此时至少有一个数 $i$ 满足 $i\in a_x,i\notin a_y$ 或 $i\in a_y,i\notin a_x$，此时卡牌 $i$ 符合要求。否则，对于任意 $i$，要么 $x,y$ 都出现在这个卡牌里，要么都没有出现，不符合要求。

设 $S(x)$ 为 $x$ 的位数，则问题转化为给每一个 $i$ 分配一个集合 $a_i$，要求 $a_i$ 两两不同且任意 $j\in a_i$ 满足 $1\leq j\leq N$，最小化 $\sum_{i=1}^K S(i)|a_i|$，其中 $|a_i|$ 为集合大小。

考虑无解情况，由于满足条件的集合有 $2^n$ 个，所以 $K > 2^N$ 无解。

若有解，容易想到一个贪心策略：从大到小考虑每一个 $i$，给 $i$ 分配一个未被使用且元素个数最少的集合作为 $a_i$。证明的话，就是如果没有将未被使用且元素个数最少集合给 $i$ 而是给一个更小的集合 $j$，则有 $S(i)\geq S(j),|a_i| \geq |a_j|$，交换 $a_i,a_j$ 不劣；若这个集合到最后也没有被使用，则将 $a_i$ 改成它不劣。

接下来就是选集合了。事实上，本题中从小到大枚举 $i$，爆搜找出所有大小为 $i$ 的集合，若已经定好所有 $a_i$ 或者当前状态下无法找到任意一个合法集合就退出就可以了。这样每一次搜索至少可以确定一个集合。这样时间复杂度 $\leq O(\sum|a_i|)$。此外，有 $a_i \leq \lceil \log k\rceil$。因为 $2^{\lceil \log K\rceil}\geq K$。所以时间复杂度为 $O(K\log K)$，而且远远跑不满，可以通过。

:::info[AC code]
```cpp
#include<bits/stdc++.h>
#define int long long
#define ri int
#define fi first
#define se second
#define pii pair<int,int>
#define mp make_pair
#define pb push_back
using namespace std;
namespace IO{
    char ibuf[(1<<20)+1],*iS,*iT;
    #if ONLINE_JUDGE
        #define gh() (iS==iT?iT=(iS=ibuf)+fread(ibuf,1,(1<<20)+1,stdin),(iS==iT?EOF:*iS++):*iS++)
    #else
        #define gh() getchar()
    #endif
    inline int r(){
        int o=1,p=0;
        char q=gh();
        while(q<'0'||q>'9'){if(q=='-')o=-1;q=gh();}
        while(q>='0'&&q<='9'){p=(p<<1)+(p<<3)+(q^48);q=gh();}
        return o*p;
    }
    inline char gc(){char q=gh();while(q<=' ')q=gh();return q;}
    inline string gs(){string s="";char g=gh();while(g<=' ')g=gh();while(g>' '){s+=g;g=gh();}return s;}
    inline void Wi(int E){
        if(E==0)return;if(E<0){E=-E;putchar('-');}
        Wi(E/10);putchar((E%10)^48);
    }
    inline void wln(int J){if(J==0)putchar('0');else Wi(J);putchar('\n');}
    inline void w(int J){if(J==0)putchar('0');else Wi(J);}
    inline void ww(int J){if(J==0)putchar('0');else Wi(J);putchar(' ');}
}
using namespace IO;
const int N=1e6+3,inf=1e18,p=998244353;
namespace D1n0{
    int n,k,ans,siz[N];
    inline void dfs(int x,int y,int v){
        if(!k)return;
        if(!y){ans+=v*siz[k--];return;}
        if(x+y>n)return;
        for(ri i=x+1;i<=n;++i)dfs(i,y-1,v);
    }
    inline void solve(){
        n=r();k=r();
        ans=0;
        if(n<=50&&(1ll<<n)<k){
            wln(-1);return;
        }
        for(ri i=0;i<=n&&k;++i)dfs(0,i,i);
        wln(ans);
    }
    inline void _(){
        for(ri i=1;i<=1000000;++i)siz[i]=siz[i/10]+1;
        int T=r();
        while(T--)solve();
    }
}
signed main(){
    D1n0::_();
}
```
:::

---

### 题解 7：题解：AT_arc224_d [ARC224D] Angst for All Pairs

- 作者：zyh_exist（UID 1240188）
- 发布时间：2026-07-13 08:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/q92xrpad

实际上题意是一个大家小学都玩过的东西：你要把所有数字写在若干张卡片上，让另一个人想一个数，把卡片给另外一个人看，通过另外一个人给出的数字是否在每张卡片上的回答确定他想的数。

题目问的实际上是你最少要费多少墨水。

考虑大家小学都研究过的经典结论：这个东西等价于给 $1 \sim K$ 每个数分配一个 $N$ 位二进制数，一个数造成的贡献是它的位数乘上它被分配的二进制的 $\text{popcount}$，显然贪心位数多的分配的二进制的 $\text{popcount}$ 少就做完了。

组合数可以直接递推算，时间复杂度不会算，大概是 $O(\log K)$ 的。

```cpp
#include <bits/stdc++.h>
using namespace std;
int po[10];

int main() {
	cin.tie(0) -> ios::sync_with_stdio(false);
	int t;
	cin >> t;
	po[0] = 1;
	for (int i = 1; i < 7; i++) po[i] = po[i - 1] * 10;
	while (t--) {
		int n, k, ans = 0, pos = 6;
		cin >> n >> k;
		if (n < 20 && (k > 1 << n)) {cout << -1 << '\n'; continue;}
		while (k < po[pos]) pos--;
		long long now = 1, tmp;
		for (int i = 0, j = k; i <= n && j > 0; now *= n - i, now /= i + 1, i++) {
			tmp = now;
			while (j && j - po[pos] < tmp) {
				ans += i * (j - po[pos] + 1) * (pos + 1);
				tmp -= j - po[pos] + 1, j = po[pos] - 1, pos--;
			}
			if (j - po[pos] >= tmp) {
				ans += i * tmp * (pos + 1);
				j -= tmp;
			}
		}
		cout << ans << '\n';
	}
	return 0;
}
```

---

### 题解 8：题解：AT_arc224_d [ARC224D] Angst for All Pairs

- 作者：paulpao（UID 717437）
- 发布时间：2026-07-14 11:27
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/kba7yilc

赛时最后 $5$ 分钟想出来没写完，掉大分，来补发题解。

我们从每个数的角度入手，发现存在一张卡片上恰好出现 $(i,j)$ 中的一个数等价于写了 $i$ 的卡片构成的集合与写了 $j$ 的卡片构成的集合不同，也就是存在一张卡片只写了 $i$ 没写 $j$，或者只写了 $j$ 没写 $i$，我们把写了 $i$ 的卡片构成的集合称作 $S_i$，那么就是要给每个 $i\in [1,k]$ 分配一个 $S_i$，使得 $\forall i,j$ 有 $S_i\ne S_j$。那么无解判定已经呼之欲出了，由于一共只有 $n$ 张卡片，所以集合最多 $n$ 元，有 $2^n$ 种合法集合（注意：可以是空集）。当 $k>2^n$ 时无解。

分配很好做，从大到小枚举，尽可能分配元素数较小的集合即可，也就是说，最大的元素分配到元素数为 $0$ 的集合，接着的 $\binom{n}{1}$ 个数分配到元素个数为 $1$ 的集合中……

每个数的贡献就是 $|S_i|\times len(i)$，其中 $len(i)$ 表示 $i$ 的十进制长度，时间复杂度 $O(n)$。

---

### 题解 9：Angst for All Pairs

- 作者：jr_zch（UID 772999）
- 发布时间：2026-07-13 20:20
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/cjjg52s4

## [$\text{Angst for All Pairs}$](https://atcoder.jp/contests/arc224/tasks/arc224_d)

稍加观察，可以发现一张卡片本质上是将写在上面的数和没写在上面的数划分成了两部分，最终要让每个数都被单独划分出来。

**再转换一下视角，从数来看，则是要求每个数所覆盖的卡片集合都不一样。**

那就很简单了，相当于是给每个数 $i$ 分配一个长度为 $n$ 的 $01$ 串 $s_i$，代价为 $\log_2 i \times \text{popcount}(s_i)$。

考虑贪心，让越大的数分配的 $01$ 串的 $\text{popcount}$ 越小即可。

### [$\text{Code}$](https://atcoder.jp/contests/arc224/submissions/77445567)

---

### 题解 10：题解：AT_arc224_d [ARC224D] Angst for All Pairs

- 作者：Ethan812820（UID 1112010）
- 发布时间：2026-07-13 13:33
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6mshfiqs

原问题等价于有 $k$ 个 $n$ 位二进制数，第 $i$ 个数的第 $j$ 位为 $1$ 当且仅当第 $j$ 张卡片上写有 $i$。此时问题转化为对于任意两个数，存在某一位使得这两个数的这一位上其中一个为 $0$ 另一个为 $1$，也就是这两个数的异或和不为 $0$，也就是这两个数不同。所以我们要构造 $k$ 个两两不同的 $n$ 位二进制数，第 $i$ 个数的花费为 $i$ 的十进制位数乘上该二进制数中 $1$ 的数量。如果 $k > 2^n$，则无解。否则对 $i$ 从大到小贪心分配 $1$ 的数量尽可能少的二进制数即可，注意含有 $x$ 个 $1$ 的 $n$ 位二进制数一共有 $C_{n}^{x}$ 个，含有 $x$ 个 $1$ 的数用完了就用含有 $(x+1)$ 个 $1$ 的。  
[代码](https://atcoder.jp/contests/arc224/submissions/77438558)

---

### 题解 11：题解：AT_arc224_d [ARC224D] Angst for All Pairs

- 作者：Re_FYCCCCTA（UID 923403）
- 发布时间：2026-07-13 13:04
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/yyfrsxv2

### [AT_arc224_d Angst for All Pairs](https://atcoder.jp/contests/arc224/tasks/arc224_d)

---

可以试试考虑一下这个条件的反面：对于一组 $(x,y)$，每个卡片上要么同时有要么同时没有 $x,y$。这等价于写有 $x$ 的卡片集合和写有 $y$ 的集合相同。把集合看成一个二进制数，于是，原题就转化为了：

> 给每个数字 $i\in [1,K]$ 分配一个数 $a_i(0\le a_i<2^N)$（表示 $i$ 被写在哪些卡牌上），使得数字互不相同，问是否存在这样的分配方案，如果存在，输出 $\sum_{i=1}^K d(i)\operatorname{ppc}(a_i)$ 的最小值。
>
> 其中 $d(i)$ 为 $i$ 的十进制表示的位数，$\operatorname{ppc}(i)$ 为 $i$ 的二进制表示中 $1$ 的个数。

无解显然为 $2^N<K$。否则贪心地给位数大的数字分配 $\operatorname{ppc}$ 小的数。我们有结论：满足 $x\in[1,2^N)$ 且 $\operatorname{ppc}(x)=k$ 的数的个数为 $\binom{N}{k}$。这就是好做的了。

---

### [代码](https://atcoder.jp/contests/arc224/submissions/77442344)

---

### 题解 12：题解：AT_arc224_d [ARC224D] Angst for All Pairs

- 作者：xiaosi4081（UID 343531）
- 发布时间：2026-07-13 10:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jej2rsvf

题目大意：有 $n$ 张卡片，可以往卡片上填数字，填入数字 $x$ 的代价为 $x$ 的十进制表达位数。要求填完数字后，对于任意的 $1\leq x < y \leq k$ 都存在至少一张卡片有 $x$ 出现但没有 $y$ 出现，或有 $y$ 出现但没有 $x$ 出现。求最小代价。

若 $(x, y)$ 组合不合法，则此时对于每张卡片，$x, y$ 要么同时出现，要么同时不出现。于是我们便能想到下面的构造：

设 $S_x$ 为一个长度为 $n$ 的 $01$ 串，表示 $x$ 在 $n$ 张卡片上的出现情况。$S_{x, i}$ 为 $1$ 则说明 $x$ 在第 $i$ 张卡片上出现。

对于任意的 $1 \leq x < y \leq k$ 均要求 $S_x \ne S_y$，说明 $S_1, S_2, \cdots, S_k$ 两两不同。而一个数 $x$ 的出现次数为 $\mathrm{popcount}(S_x)$。

贪心地想，要让十进制表达位数大的 $x$ 匹配到较小的出现次数。从大到小枚举 $1 \sim k$，优先分配位数小的 $n$ 位二进制数即可。

具体实现上，不需要写出具体的二进制数，注意到有 $i$ 位为 $1$ 的 $n$ 位二进制数有 $\binom n i$ 个，直接统计现在已经分配了多少个有 $i$ 位为 $1$ 的 $n$ 位二进制数即可。

```c++
#include<bits/stdc++.h>
#define int long long
using namespace std;
int T, n, k;
int calc(int x){
	int cnt = 0;
	while(x) x /= 10, ++cnt;
	return cnt;
}
signed main(){
	cin >> T;
	while(T--){
		cin >> n >> k;
		int now = 1, ans = 0, tmp = 1;
		for(int i = 1; i <= n; i++){
			tmp *= 2;
			if(tmp > k) break;
		}
		if(tmp < k){
			cout << "-1\n";
			continue;
		}
		for(int i = 0; i <= n; i++){
			int num = min(k, now);
			for(int j = 1; j <= num; j++){
				ans += i*calc(k);
				k--;
			}
			if(k == 0) break;
			now = now*(n-i)/(i+1);
		}
		cout << ans << '\n';
	}
	return 0;
}

```

---

