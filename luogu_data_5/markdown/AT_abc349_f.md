# AT_abc349_f [ABC349F] Subsequence LCM

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 状态合并, 素数判断, 状压 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc349_f

## 题目描述

给定一个长度为 $N$ 的正整数序列 $A=(A_1,A_2,\dots,A_N)$ 和一个正整数 $M$。请你求出 $A$ 的所有非空子序列（不要求连续），使得该子序列中所有元素的最小公倍数等于 $M$ 的子序列个数，并对 $998244353$ 取模。注意，如果两个子序列在序列上选取的位置不同，即使它们的元素相同，也视为不同的子序列。另外，当子序列只包含一个元素时，该元素本身即为最小公倍数。

## 输入格式

输入从标准输入中给出，格式如下：

> $N$ $M$ $A_1$ $A_2$ $\ldots$ $A_N$

## 输出格式

输出一个整数，表示满足条件的子序列个数对 $998244353$ 取模后的结果。

## 样例

### 样例输入 #1

```text
4 6
2 3 4 6
```

### 样例输出 #1

```text
5
```

### 样例输入 #2

```text
5 349
1 1 1 1 349
```

### 样例输出 #2

```text
16
```

### 样例输入 #3

```text
16 720720
1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16
```

### 样例输出 #3

```text
2688
```

## 提示

## 限制条件

- $1 \leq N \leq 2 \times 10^5$
- $1 \leq M \leq 10^{16}$
- $1 \leq A_i \leq 10^{16}$
- 输入均为整数

## 样例解释 1

$A$ 的子序列中，最小公倍数为 $6$ 的有 $(2,3)$、$(2,3,6)$、$(2,6)$、$(3,6)$、$(6)$ 共 $5$ 个。

## 样例解释 2

请注意，即使子序列的元素相同，只要选取的位置不同，也视为不同的子序列。

由 ChatGPT 4.1 翻译

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：abc349F 解题报告

- 作者：Hoks（UID 551100）
- 发布时间：2024-04-14 13:51
- 点赞：19
- 原文链接：https://www.luogu.com.cn/article/bvhqmzk9

## 前言
昨晚打的，想到正解但是复杂度巨大。
## 思路分析
简要题意：
> - 给定 $n$ 个数的序列 $a$ 和 $m$，问选出的子序列的 LCM 为 $m$ 的方案数。
> - $n\le2\times10^5,m\le10^{16},\forall a_i\le10^{16}$。

首先看到 LCM，感觉不太好做，考虑先转化下形式。

设选出了 $k$ 个数，这 $k$ 的数的质因子分别为 $p_1,p_2,\dots,p_{tot}$。

而第 $i$ 个数对应第 $j$ 个质因子的次数设为 $a_{i,j}$ 的话，这 $k$ 个数的 LCM 即可表示为：

$$\prod\limits_{i=1}^{tot} p_i^{\max(a_{1\sim k,i})}$$

这个式子就很有意思了，是对所有 $a_{1\sim k,i}$ 取 $\max$。

那么根据 $\max$ 的性质，如果一个数 $x$ 的**某个质因子次数小于 $m$ 的这个质因子次数**，那么 $x$ 的**这个质因子就没有贡献**。

原因即为 LCM 需要取 $\max$，也就是 LCM 中这个质因子的次数并不是由数 $x$ 达到的，也就是 $x$ 的这个质因子并没有贡献。

那么有了这两个强力的限制条件，$x$ 的某个质因子**有贡献**就**当且仅当**其次数与 $m$ 的这个质因子次数**相同**。

考虑把不能选的 $x$ 先扔掉，也就是 $x\nmid m$ 的数。

设把 $m$ 质因数分解后得到的因数为 $p_1,p_2,\dots,p_{tot}$。

那么对于每个数 $x$，我们就能得到他的 $p_1,p_2,\dots,p_{tot}$ 是否有贡献。

因为是**是否**，所以考虑用 $0/1$ 表示出来。

那么选出的一个子序列可行，就是 $1,2,\dots,tot$ 都至少有一个 $1$。

到这一步就可以容斥做了，不过复杂度有点大，要上 `bitset`，但因为我不会所以在这里炸飞了。

其实还有一种做法已经非常显然了。

显然的是 $tot$ 不会太大，经过近似计算可以得到 $tot$ 最大为 $13$。

那么我们可以把这些 $0/1$ 压进一个 `int` 中。

接着状压 dp。

设计 $dp_i$ 表示状态为 $i$ 的方案数。

那么这个问题就被转化为了 $0/1$ 状压背包。

初始状态为 $dp_0=1$，考虑用 $i$ 枚举每个数字，$k$ 为第 $i$ 个数字的状态，转移方程即为 $dp_{i|j}\leftarrow dp_j$。

然后来分析时间复杂度，发现是 $O(n\times 2^{tot})$。

考虑极限情况，$n=2\times10^5,tot=13$ 时，直接炸飞了。

接着来考虑优化，显然的是我们并没有必要枚举数字，直接枚举数字的状态即可。

对于每个状态 $i$，设这个状态的数字有 $k$ 个，那么我们可以取这 $k$ 个数的 $1,2,\dots,k$ 个，简单组合计数可以得到方案数即为 $2^k-1$。

所以转移方程式化为 $dp_{i|j}\leftarrow 2^k\times dp_j$。

具体实现就根本无需筛质数了，只要把 $m$ 分解质因数就行了。

最后记得 $0/1$ 背包要倒序枚举和特判下 $m=1$ 的情况。
## 代码
```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5+10,M=20,mod=998244353,INF=0x3f3f3f3f3f3f3f3f;
int n,k,tot,len,a[N],b[N],zs[M],cs[M],dp[N],op[N];
namespace Fast_IO
{
    static char buf[1000000],*paa=buf,*pd=buf,out[10000000];int length=0;
    #define getchar() paa==pd&&(pd=(paa=buf)+fread(buf,1,1000000,stdin),paa==pd)?EOF:*paa++
    inline int read()
    {
        int x(0),t(1);char fc(getchar());
        while(!isdigit(fc)){if(fc=='-') t=-1;fc=getchar();}
        while(isdigit(fc)) x=(x<<1)+(x<<3)+(fc^48),fc=getchar();
        return x*t;
    }
    inline void flush(){fwrite(out,1,length,stdout);length=0;}
    inline void put(char c){if(length==9999999) flush();out[length++]=c;}
    inline void put(string s){for(char c:s) put(c);}
    inline void print(int x)
    {
        if(x<0) put('-'),x=-x;
        if(x>9) print(x/10);
        put(x%10+'0');
    }
    inline bool chk(char c) { return !(c>='a'||c<='z'); }
    inline bool ck(char c) { return c!='\n'&&c!='\r'&&c!=-1&&c!=' '; }
    inline void rd(char s[],int&n)
    {
        s[++n]=getchar();
        while(chk(s[n])) s[n]=getchar();
        while(ck(s[n])) s[++n]=getchar();
        n--;
    }
}
using namespace Fast_IO;
inline void get(int x)
{
    for(int i=2;i*i<=x;i++)
    {
        if(x%i) continue;
        zs[++len]=i;cs[len]++;x/=i;
        while(x%i==0) x/=i,cs[len]++;
    }if(x!=1) zs[++len]=x,cs[len]++;
}
inline int ksm(int x,int y,int mod)
{
    int res=1;
    while(y){if(y&1) res=res*x%mod;x=x*x%mod;y>>=1;}
    return res;
}
signed main()
{
    n=read(),k=read();get(k);
    if(k==1)
    {
        int ans=0,res=1;
        for(int i=1;i<=n;i++) ans+=(read()==1);
        for(int i=1;i<=ans;i++) res=res*2%mod;
        print(res-1);goto genshin;
    }
    for(int i=1,x;i<=n;i++)
    {
        x=read();if(k%x) continue;tot++;
        for(int j=1;j<=len;j++)
        {
            int gs=0;while(x%zs[j]==0) x/=zs[j],gs++;
            if(gs==cs[j]) a[tot]+=(1<<j-1);
        }b[a[tot]]++;
    }dp[0]=1;for(int i=op[0]=1;i<=n;i++) op[i]=op[i-1]*2%mod;
    for(int i=0;i<=(1<<len)-1;i++)
    {
        if(!b[i]) continue;int fac=(op[b[i]]-1+mod)%mod;
        for(int j=(1<<len)-1;j>=0;j--) dp[i|j]=(dp[j]*fac%mod+dp[i|j])%mod;
    }print(dp[(1<<len)-1]);
    genshin:;flush();return 0;
}
```

---

### 题解 2：AT_abc349_f

- 作者：zhongpeilin（UID 751855）
- 发布时间：2024-04-16 10:01
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/eqz8jnvu

## 题目大意：
有一个序列，让你找出子序列 $\text{LCM} = m$ 的个数。  
## 解题思路：
首先我们将 $M$ 分解质因数，设 $M = p_{1}^{k_{1}} \times p_{2}^{k_{2}} \dots \times p_{tot}^{k_{tot}}$，同时用这些质因子把 $a$ 数组的每个数表示一下，当 $a_{i}$ 有某个质数的次数比 $M$ 的高，那么子序列必须没有它。同时一个子序列中对于 $M$ 的每个因子都至少有一个数的幂次和 $M$ 一样。  
用计算器算一算，发现前 `14` 个质数乘起来就大于 $M$ 了，所以 $tot$ 最大 `13`。  
但是一样真的太难做了，所以考虑容斥，枚举 $S$ 表示质数集合 $S$ 没有 $S$ 里质数达到 $M$ 的幂次的子序列个数。  
那么当 $S$ 的二进制的 `1` 的个数为偶时，答案加，否则减。  
考虑枚举 $S$ 时算一下 $S$ 里质数达到 $M$ 的幂次的 $a$ 的个数，再拿幂次不超过 $M$ 的数一减，剩下的个数的 `2` 的这么多次幂就是贡献，我们设 $f_{S}$ 存集合 $S$ 里质数达到 $M$ 的幂次的 $a$ 位置，然后转移就是 $f_{S} = f_{S_{lowbit}}|f_{S - S_{lowbit}}$，$f$ 是个 bitset。  
这样时间复杂度就为 $O(\frac{n \times 2^{tot}}{w})$，算起来大概为 `5e7`。  
## CODE：
```cpp
#include <bits/stdc++.h>
#include <bitset>
using namespace std;
#define int long long
const int mod = 998244353;
int n, m, a[200005], pw[200005];
int prime[105], tot;
int val[200005], Cnt[1000005];
bitset<200001> f[8193];
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	cin >> n >> m;
	pw[0] = 1;
	for(int i = 1; i <= n; i++) pw[i] = pw[i - 1] * 2 % mod; 
	for(int i = 1; i <= n; i++) cin >> a[i];
	for(int i = 2; i * i <= m; i++){
		if(m % i == 0){
			prime[++tot] = 1;
			while(m % i == 0){
				m /= i;
				prime[tot] *= i; //这里直接算的 P_{j}^k_{j} 
			}
		}
	}
	if(m) prime[++tot] = m; 
	 
	assert(tot<=13); 
	int cnt = 0;
	for(int i = 1; i<= n; i++){
		for(int j = 1; j <= tot; j++){
			int V = __gcd(prime[j], a[i]);
			a[i] /= V;
			if(V == prime[j]) val[i] |= (1 << (j - 1)); //标记这里达到了M的上线 
		}
		if(a[i] == 1){ //上面除V就是判断有没有幂次比M高的 
			for(int j = 1; j <= tot; j++){ //加到f 
				if((val[i] & (1 << (j - 1)))){ 
					f[(1 << (j - 1))][i] = 1;
				}
			}
			cnt++; //没超上线的个数 
		}
	}
	int ans = 0;
	for(int i = 0; i < (1 << tot); i++){
		int quan = (i & (-i)); //lowbit 
		f[i] = f[i - quan] | f[quan]; 
		int j = i, Pw = 1;
		while(j){ //容斥的1/-1 
			if(j % 2) Pw *= (-1);
			j /= 2;
		}
		ans = (ans + pw[cnt - f[i].count()] * Pw + mod) % mod; //贡献 
	}
	cout<< ans << endl;
	return 0;
} //应该没人给我点赞吧\kel
```
## 总结：
这种题不一定要反演，不过大多数都要分解质因子。

---

### 题解 3：AT_abc349_f Solution

- 作者：g1ove（UID 638537）
- 发布时间：2024-04-13 22:27
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/j2r1dxi6

## 题意
给定一个长度为 $n$ 的序列，现在从原序列中取一个子序列，使得子序列中元素的最小公倍数为 $m$。求有多少个子序列满足条件。

$1\le n\le 2\times 10^5$

$1\le A_i,m\le 10^{16}$
## 思路
一个很明显的性质就是，如果先将 $m$ 分解质因数成 $\prod p_k^{c_k}$ 的形式，子序列 $U$ 中的数也分解质因数，那么明显，对于一个子序列成为答案的充要条件是：

+ 对于 $\forall p_k$，有 $\max\limits_{v\in U} c_v=c_k$。
+ $m$ 的质因数集合**等于**子序列所有数质因数子集的并集。

通俗的说，就是对于 $m$ 的每个质因数，能在子序列找到一个数，使它们的最高次幂相同。

进行一些适当的预处理，排除掉不可能贡献的数。
这个时候，问题转化为：

+ 有若干个序列，从中选取若干个序列，使得对于 $\forall i，\max a_i=b_i$。

举个例子：

令 $m=24$ ，此时 $m=2^3\times 3$。

那么，$6=2\times 3$，$12=2^2\times 3$，$8=2^3$。

那么原问题化为：给定 $a=\{3,1\}$，$3$ 个序列 $\{1,1\},\{2,1\},\{3,0\}$ ，很明显只有 $3$ 种方案满足要求。

那么我们知道，只有 $a_i=b_i$，才会产生合法的贡献。我们计如果第 $i$ 个数第 $j$ 位满足这个条件，那么 $d_{i,j}=1$，否则为 $0$。

现在，问题转化成一个通俗模型：
+ 给定 $n$ 个长度为 $k$ 的 $01$ 串，求它们或起来全为 $1$ 的方案数。

很明显有个 $O(n2^k)$ 做法，然后被出题人卡掉了。

蒟蒻不会高级算法，只会朴素容斥。

思路：正难则反，钦定其中某些位数为 $0$，求方案。
这个很好做，把这些位数全为 $0$ 的数个数求出来为 $cnt$，然后贡献就是 $2^{cnt}$。

然后计算过程发现就是求交集而已，直接上一个 `bitset` 暴力优化即可。然后就过了。$\max k=13$，时间复杂度 $O(\frac{nk2^k}{w})$。

可以使用搜索做到 $O(\frac{n2^k}{w})$。

code
```cpp
#include<bits/stdc++.h>
#define N 200005
#define ll long long
using namespace std;
const int mod=998244353;
int n;
ll m,p[N];
int t[N],tot;
int len;
bitset<N> g[16],f;
ll pw[N],ans;
int main()
{
	scanf("%d%lld",&n,&m);
	for(ll i=2;i<=sqrt(m);i++)
	{
		if(m%i) continue;
		p[++tot]=i;
		while(!(m%i)) m/=i,t[tot]++;
	}
	if(m^1) p[++tot]=m,t[tot]=1;
	f[0]=1;
	for(int i=1;i<=n;i++)
	{
		int mask=0,tag=0;
		ll x;
		scanf("%lld",&x);
		for(int j=1;j<=tot;j++)
		{
			int v=0;
			while(!(x%p[j])) x/=p[j],v++;
			if(v>t[j]) 
			{
				tag=1;
				break;
			}
			if(v^t[j]) mask|=(1<<j-1);
		}
		if(x^1||tag) continue;
		++len;
		for(int j=0;j<tot;j++)
			if(mask&(1<<j)) g[j].set(len);
	}
	pw[0]=1;
	for(int i=1;i<=len;i++) pw[i]=(pw[i-1]*2)%mod;
	ans=pw[len];
	for(int i=1;i<(1<<tot);i++)
	{
		int cnt=0;
		f.set();
		for(int j=0;j<tot;j++)
			if(i&(1<<j)) f&=g[j],cnt++;
		if(!(cnt&1)) ans=(ans+pw[f.count()])%mod;
		else ans=(ans+mod-pw[f.count()])%mod;
	}
	if(!tot) ans=(ans-1+mod)%mod;
	printf("%lld",ans);
	return 0;
}
```

[提交记录](https://atcoder.jp/contests/abc349/submissions/52360926)

跑的飞快，最慢的点 `314ms` 。

---

### 题解 4：AT_abc349_f [ABC349F] Subsequence LCM

- 作者：XuanXuanMeow（UID 645342）
- 发布时间：2026-02-11 03:25
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/62zc4nqb

这里介绍一种非常魔怔的做法，莫比乌斯反演 + `bitset`。

首先，莫比乌斯反演是什么呢？不会的可以 [点这里](https://oi-wiki.org/math/number-theory/mobius/) 。

令 $f(x)$ 为 $\operatorname{lcm} = x$ 的选取方案数，$g(x)$ 为 $\operatorname{lcm} \mid x$ 的选取方案数。

则有：
$$
g(x)=\sum_{d \mid x} f(d)
$$
根据莫比乌斯反演公式，可得：
$$
f(x)=\sum_{d \mid x} \mu(\frac{x}{d}) \times g(d)
$$
而 $g(x)$ 其实就是统计序列中有多少 $x$ 的因数，将这个个数记为 $p$，$g(x)=2^p-1$，这里的减一是为了排除空集。

于是，就可以洋洋洒洒写下如下代码：
```cpp
//code by xuanxuanmeow
#include <bits/stdc++.h>
using namespace std;
const int N = 2e5 + 5;
const int mod = 998244353;
int n;
long long a[N],m,cnt;
inline long long g(long long x){
	long long t = 1;
	for (int i = 1;i <= n;++i) if (x % a[i] == 0) t = (t << 1) % mod;
	return (t - 1 + mod) % mod;
}
inline long long mobius(long long x){
	long long f = 1;
	for (long long i = 2;i * i <= x;++i){
		cnt = 0;
		while (x % i == 0) x /= i,++cnt;
		if (cnt > 1) return 0;
		if (cnt) f = -f;
	}
	if (x != 1) f = -f;
	return f;
}
inline long long f(long long x){
	long long res = 0;
	for (long long i = 1;i * i <= x;++i){
		if (x % i == 0) 
			if (i != x / i) res = (res + ((((mobius(i) * g(x / i) + mod) % mod) + ((mobius(x / i) * g(i) + mod) % mod) + mod) % mod)) % mod;
			else res = (res + ((mobius(i) * g(x / i) + mod) % mod)) % mod;
	}
	return res;
}
int main(){
	cin >> n >> m;
	for (int i = 1;i <= n;++i) cin >> a[i];
	cout << f(m);
}
```
之后你就会发现过不去，只能过 $25$ 个点。

那咋办？~~换做法。~~

让我们进行神秘优化吧。

首先，从莫比乌斯函数入手。

- $\mu(x)$ 会在 $x$ 的质因数分解中包含多个相同质数相乘时返回 $0$。
- 否则莫比乌斯函数与质数因数个数有关。

可以考虑先质因数分解 $m$，获取所有质数因数后，`dfs` 枚举**每种**质数选或不选。

为什么这里可以将 `dfs` 枚举质数选不选作为优化手段呢？因为可以发现不同种类的质数个数最多只会有 $13$ 个，而此时的复杂度是 $O(2^k)$，这时复杂度是明显优于一遍遍重新求莫比乌斯函数以及枚举因数。

之后正常做就好了，再补上一点特判，代码如下：

```cpp
//code by xuanxuanmeow
#include <bits/stdc++.h>
using namespace std;
const int N = 2e5 + 5;
const int mod = 998244353;
int n;
long long a[N],tms,m,cnt,seq[N],c[N],tot,res;
inline long long g(long long x){
	long long t = 1;
	for (int i = 1;i <= n;++i) if (x % a[i] == 0) t = (t << 1) % mod;
	return (t - 1 + mod) % mod;
}
inline void dfs(int x,long long num,long long f){
	res = (res + ((f * g(m / num) + mod) % mod)) % mod;
	for (int i = x;i <= tot;++i) dfs(i + 1,num * seq[i],-f);
}
int main(){
	cin >> n >> m;
  if (n == 1){
		cin >> a[1];
		if (a[1] == m) cout << 1;
		else cout << 0;
		return 0;
	}
	if (m == 1){
		long long ans = 1;
		for (int i = 1;i <= n;++i){
			cin >> a[i];
			if (a[i] == 1) ans = (ans << 1) % mod;
		}
		cout << ans - 1;
		return 0;
	}
	tms = m;
	for (long long i = 2;i * i <= tms;++i){
		cnt = 0;
		while (tms % i == 0) tms /= i,++cnt;
		if (cnt) seq[++tot] = i;
	}
	if (tms != 1) seq[++tot] = tms;
	for (int i = 1;i <= n;++i) cin >> a[i];
	dfs(1,1,1);
	cout << res;
}
```
但是你会发现还是过不去，只能过 $32$ 个点，这时候就需要更加神秘的优化了。

思考一下这时候的瓶颈在哪里？发现 $g(x)$ 函数求解是一个 $O(n)$ 的过程，如何优化它呢？

考虑对每个 $a_i$ 分解质因数，但是请注意，这里并不是暴力分解，而是对着 $m$ 分解出来的质因数分解，因为如果 $a_i$ 包含不在 $m$ 内的质因数，一定不会被选中，也就可以忽略不计。

分解质因数后如何快速求个数呢？使用 `bitset` 就可以了，代码如下：
```cpp
//code by xuanxuanmeow
#include <bits/stdc++.h>
using namespace std;
const int N = 2e5 + 5;
const int mod = 998244353;
long long n,a[N],tms,m,cnt,seq[N],tag,tot,res,tor,tmper,pr,ps;
bitset <N> c[16][56],banned;
#define nc() (p1==p2 && (p2=(p1=buf)+fread(buf,1,100000,stdin),p1==p2)?EOF:*p1++)
char *p1,*p2,buf[100000],ch;
inline void read(long long &x){
	ch = nc(),x = 0;
	while (ch < '0' || ch > '9') ch = nc();
	while (ch >= '0' && ch <= '9') x = (x << 3) + (x << 1) + (ch ^ 48),ch = nc();
}
inline long long fastpow(long long a,long long b){
	long long num = 1,t = a;
	while (b){
		if (b & 1) num = num * t % mod; 
		t = t * t % mod,b >>= 1;
	}
	return num;
}
inline long long g(long long x){
	banned.reset();
	for (int i = 1;i <= tot;++i){
		cnt = 0;
		while (x % seq[i] == 0) x /= seq[i],++cnt;
		banned |= c[i - 1][cnt + 1];
	}
	return (fastpow(2,tor - banned.count()) - 1 + mod) % mod;
}
inline void dfs(int x,long long num,long long f){
	res = (res + ((f * g(m / num) + mod) % mod)) % mod;
	for (int i = x;i <= tot;++i) dfs(i + 1,num * seq[i],-f);
}
int main(){
	read(n),read(m);
	tms = m,tmper = 1;
	for (long long i = 2;i * i <= tms;++i){
		cnt = 0;
		while (tms % i == 0) tms /= i,++cnt;
		if (cnt) seq[++tot] = i,tmper *= seq[tot];
	}
	if (tms != 1) seq[++tot] = tms,tmper *= seq[tot];
	for (int i = 1;i <= n;++i){
		read(a[++tor]);
		if (m % a[tor] != 0){
			--tor;
			continue;
		}
		tag = 0,pr = a[tor];
		while ((ps = __gcd(tmper,pr)) != 1) pr /= ps;
		if (pr != 1){
			--tor;
			continue;
		}
		for (int j = 1;j <= tot;++j){
			cnt = 0;
			while (a[tor] % seq[j] == 0) a[tor] /= seq[j],c[j - 1][++cnt][tor] = true;
		}
	}
	if (!tor){
	  cout << 0;
	  return 0;
	}
	dfs(1,1,1);
	cout << res;
}
```
至此，可以得到满分。

但这跑的还是太慢了，如何优化？

观察到现在的瓶颈其实是在对 $m$ 的质因数分解上。

使用 `Pollard-Rho` 在 $O(m^{\frac{1}{4}})$ 的时间复杂度分解质因数。

代码如下：
```cpp
//code by xuanxuanmeow
#include <bits/stdc++.h>
using namespace std;
#define f(x) (((((x) % n) * ((x) % n) % n) + c) % n)
#define abs(x) ((x) > 0?(x):-(x))
mt19937 rnd(random_device{}());
const int N = 2e5 + 5;
const int mod = 998244353;
long long n,a[N],m,cnt,seq[N],tag,tot,res,tor,tmper,pr,ps;
bitset <N> c[16][56],banned;
#define nc() (p1==p2 && (p2=(p1=buf)+fread(buf,1,100000,stdin),p1==p2)?EOF:*p1++)
#define lcm(x,y) (x / __gcd(x,y) * y)
char *p1,*p2,buf[100000],ch;
inline void read(long long &x){
	ch = nc(),x = 0;
	while (ch < '0' || ch > '9') ch = nc();
	while (ch >= '0' && ch <= '9') x = (x << 3) + (x << 1) + (ch ^ 48),ch = nc();
}
inline long long fastpow(long long a,long long b){
	long long num = 1,t = a;
	while (b){
		if (b & 1) num = num * t % mod; 
		t = t * t % mod,b >>= 1;
	}
	return num;
}
inline long long g(long long x){
	banned.reset();
	for (int i = 1;i <= tot;++i){
		cnt = 0;
		while (x % seq[i] == 0) x /= seq[i],++cnt;
		banned |= c[i - 1][cnt + 1];
	}
	return (fastpow(2,tor - banned.count()) - 1 + mod) % mod;
}
inline void dfs(int x,long long num,long long f){
	res = (res + ((f * g(m / num) + mod) % mod)) % mod;
	for (int i = x;i <= tot;++i) dfs(i + 1,num * seq[i],-f);
}
inline __int128 random(__int128 l,__int128 r){
	return rnd() % (r - l + 1) + l;
}
inline __int128 fastpows(__int128 a,__int128 b,__int128 moder){
	__int128 num = 1,t = a;
	while (b){
		if (b & 1) num = num * t % moder; 
		t = t * t % moder,b >>= 1;
	}
	return num;
}
inline bool checker(long long n){
	if (n < 3 || !(n & 1)) return n == 2;
	if (n % 3 == 0) return n == 3;
	__int128 u = n - 1,t = 0;
	while (!(u & 1)) u >>= 1,++t;
	for (int i = 1;i <= 10;++i){
		__int128 a = random(2,n - 2),v = fastpows(a,u,n);
		if (v == 1) continue;
		int s;
		for (s = 0;s < t;++s){
			if (v == n - 1) break;
			v = 1ll * v * v % n;
		}
		if (s == t) return false;
	}
	return true;
}
inline long long prs(__int128 n){
	if (n == 4) return 2;
	__int128 x = random(0,n - 1),y = x,c = random(3,n - 1),d = 1,cnt,tmp;
	x = f(x),y = f(f(y));
	for (int lim = 1;x != y;lim = min(128,lim << 1)){
		cnt = 1;
		for (int i = 1;i <= lim;++i){
			tmp = cnt * abs(x - y) % n;
			if (!tmp) break;
			cnt = tmp;
			x = f(x),y = f(f(y));
		}
		d = __gcd(cnt,n);
		if (d != 1) return d;
	}
	return n;
}
inline void primes(long long m){
	if (m == 1) return;
	if (checker(m)){
		seq[++tot] = m,tmper *= m;
		return;
	}
	long long x = prs(m),y = m / x;
	while ((ps = __gcd(x,y)) != 1) y /= ps;
	primes(x),primes(y);
}
int main(){
	read(n),read(m);
	tmper = 1,primes(m);
	for (int i = 1;i <= n;++i){
		read(a[++tor]);
		if (m % a[tor] != 0){
			--tor;
			continue;
		}
		tag = 0,pr = a[tor];
		while ((ps = __gcd(tmper,pr)) != 1) pr /= ps;
		if (pr != 1){
			--tor;
			continue;
		}
		for (int j = 1;j <= tot;++j){
			cnt = 0;
			while (a[tor] % seq[j] == 0) a[tor] /= seq[j],c[j - 1][++cnt][tor] = true;
		}
	}
	if (!tor){
		cout << 0;
		return 0;
	}
	dfs(1,1,1);
	cout << res;
}
```

---

### 题解 5：【题解】[ABC349F] Subsequence LCM

- 作者：Starrykiller（UID 235125）
- 发布时间：2024-06-26 14:51
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/zqquwdit

将 $m$ 唯一分解，将满足 $a_i\mid m$ 的 $a_i$ 压成二进制数 $s_i$：设 $m=\prod_{i=1}^k p_i^{k_i}$，如果 $p_i^{k_i}\mid a_i$，则 $s_i$ 的第 $i$ 位为 $1$，否则为 $0$。

然后问题转化为：

> 给定 $N$ 个二进制数 $s_1,\cdots,s_N$，求选出任意多个素数，使得其按位或等于 $2^k-1$ 的方案数。

这是一个经典的 FWT 问题，做一遍 FWT or 之后，令 $\hat s_i\gets 2^{\hat s_i}$，然后再 IFWT 即可。这样时间复杂度是 $\Theta(k2^k+\sqrt m+nk)$ 的，其中 $k\le 13$。

至于为什么能这么做：FWT or 是高维前缀和，比如 $\hat s_i$ 表示 $\sum_{j=1}^n[j\operatorname{or} i=i]$；$2^{\hat s_i}$ 是任选一个子集 or 起来都是 $i$ 的子集的意思。然后再差分回去。

事实上，利用 Pollard-Rho，我们可以做到 $\Theta(\omega(m)\cdot 2^{\omega(m)}+m^{0.25}+n\omega(m))$。

Fun fact：$\Theta(n\cdot 2^k)$ 的实现可以通过本题。

---

### 题解 6：题解：AT_abc349_f [ABC349F] Subsequence LCM

- 作者：Kittytree（UID 555617）
- 发布时间：2024-04-21 22:21
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/0ewz4oex

### Part 1 题意
>给定一个长度为 $n$ 的序列，求出 $\operatorname{lcm}$ 为 $m$ 的子序列个数，数据范围 $n\le 2\times10^5$，$m\le 10^{16}$，$a_i\le10^{16}$。
### Part 2 主要思路
做法：**一点点数论内容 + 状压 dp**。

首先，我们可以从另一个角度来考虑 $\operatorname{lcm}$：

>对于两个正整数数 $a,b$，设 $a=\sum_{i=1}^{k} p_{i}^{c_{p_i}}$，$b=\sum_{i=1}^{l} q_{i}^{d_{q_i}}$，设集合 $S\in p \cup q$，那么 $\operatorname{lcm}(a,b)=\sum_{i\in S}S_i^{\max(c_{S_i},d_{S_i})}$，如此做我们可以通过维护 $S,c,d$ 三个集合来处理这个问题。

我们不难发现，$c,d$ 集合的大小取决于不同质因数的个数，而可以组成 $10^{16}$ 以下的数的不同质因数不超过 $13$ 个。因为我们可以使用状压。

**第一步**：

排除**一定不可能**产生任何贡献的数，也就是排除所有无法整除 $m$ 的数。

**第二步**：

将 $m$ 质因数分解，求出 $m$ 的质因数集合。

**第三步**：

求出数组 $A$ 中每个元素的初始贡献。 

我们回到原来那个式子。如果两个数的 $ \operatorname{lcm}$ **可能** 为 $m$，那么其中一个数至少有一个质因子个数与 $m$ 是相同的。所以对于每个元素，我们枚举每个 $m$ 中出现的质因数（因为排除之后的数可以整除 $m$，所以这些数中的质因数一定在 $m$ 中也出现过），然后判断当前元素对于当前枚举的质因数个数与 $m$ 是否相同，如果相同，则加上对应的贡献。

由于我们使用了状压 dp，所以对于第 $i$ 个质因数，令这个数在 $m$ 中出现次数为 $cnt_i$，如果它对于 $A_j$ 产生了贡献，那么我们令初始贡献数组 $f_j$ 加上 $2^{cnt_i-1}$，即令 $f_j$ 的二进制表示中从右到左第 $cnt_i$ 位为 $1$。

**第四步**：

进行状压 dp。

定义 $bxf$ 为 dp 数组 $bxf_i$ 表示第 $i$ 位产生的贡献，那么首先有 $bxf_0=1$ 用于初始化。

我们令 $bxf_i$ 的二进制表示从右到左第 $k$ 位为 $1$，当且仅当加入 $A_i$ 时的贡献中第 $k$ 个质因数个数与 $m$ 中第 $k$ 个质因数个数相同。

因此当加入一个数 $A_i$，我们可以枚举每个状态，设当前状态为 $j$ ，对于二进制下每一位表示的质因数，对于 $A_i$ 和 $j$ 最小公倍数的状态，如果 $A_i$ 和 $j$ 二进制下的每一位中有至少有一个为 $1$，那么 $\operatorname{lcm}(A_i,j)$ 的第 $i$ 位也为 $1$。

我们可以发现，这种转移形式可以转化为按位或运算。

那么有如下转移方案：$bxf_{f_i \mid j}=bxf_{f_i \mid j}+bxf_j$ ，即若 $j$ 向 $A_i$ 做了贡献，那么我们令 $A_i$ 与状态 $j$ 的最大公约数所表示的状态加上 $j$ 的贡献。

**特别注意**：
- 两个数的按位或会大于等于这两个数中的任意一个，所以我们为防止自我更新，应从大到小枚举状态。
- 如果 $m$ 为 $1$，记得减掉 $bxf_0$ 额外加的 $1$。

假设 $m$ 分解质因数之后不同质因子个数为 $k$，则有 $k \le 13$，时间复杂度 $O(2^kn)$ ，可以通过本题。
### Part 3 代码
```cpp
#include<bits/stdc++.h>
#define mod 998244353
#define int long long
using namespace std;

int b[200005],f[200005],bxf[1<<15],xf,n,m;
struct zys{
	int num;
	int cnt;
};
vector<zys> x;

signed main(){
	ios::sync_with_stdio(false);
	cin>>n>>m;
	for(int i=1;i<=n;i++){
		int x;cin>>x;
		if(m%x==0)b[++xf]=x;
	}
	int m2=m;
	for(int i=2;i*i<=m2;i++){
	    if(m2%i==0)x.push_back({i,0}); 
		while(m2%i==0){
			x[x.size()-1].cnt++;
			m2/=i;
		}
	}
	if(m2>1){
		x.push_back({m2,1});
	}
	//cout<<1;
	//for(auto i:x)cout<<i.num<<" "<<i.cnt<<endl; 
	int cnt1,j2,cnt2;
	for(int i=1;i<=xf;i++){
		cnt2=0;
		for(auto j:x){
			cnt2++;
			cnt1=0,j2=b[i],m2=m;
			while(j2%j.num==0){
				j2/=j.num;cnt1++;
			}
			if(cnt1==j.cnt)f[i]+=(1<<(cnt2-1));
		}
	}
	bxf[0]=1;
	for(int i=1;i<=xf;i++){
		for(int j=(1<<x.size())-1;j>=0;j--){
		    bxf[f[i]|j]+=bxf[j];
		    if(bxf[f[i]|j]>=mod)bxf[f[i]|j]-=mod;
		}
	}
	if(m==1)cout<<bxf[(1<<x.size())-1]-1;
	else cout<<bxf[(1<<x.size())-1];
}

```

---

### 题解 7：题解：AT_abc349_f [ABC349F] Subsequence LCM

- 作者：tobie（UID 192044）
- 发布时间：2024-04-18 19:53
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/gups2dsv

这种题肯定要质因数分解，之后题目条件转化为 $p_i$ 的最大幂次恰好为 $k_i$ 的问题。

注意到 $10^{16}$ 内的数字最多含有 $14$ 个质因子，考虑状压dp。显然每个能取的数会让若干个质因子取到最大值，所以可以转化为选出若干个集合使得它们的交集为全集的问题。

注意到本质不同的集合只有 $2^{14}$ 种，所以我们可以开一个数组去统计。

考虑 $dp_{i,S}$ 表示 $S$ 中的质因子取到最大幂次的方案数，每次新加入一个数决策其是否加入到答案中。时间复杂度为 $O(\sqrt m+4^{14})$。

```cpp
#include<iostream>
#include<cstdio>
using namespace std;
#define int long long
const int N=200009,mod=998244353;
int ksm(int x,int y){int res=1;for(;y;x=x*x%mod,y>>=1) if(y&1) res=res*x%mod;return res;}
int n,a[N],val[N],m,ans;
int zyz[N][2],cnt=0;
int dp[2][1<<15],tj[1<<15]={1};
signed main()
{
	dp[0][0]=1;
	scanf("%lld%lld",&n,&m);
	if(m==1)
	{
		int cnt=0;
		for(int i=1;i<=n;i++) scanf("%lld",&a[i]),cnt+=(a[i]==1);
		printf("%lld\n",ksm(2,cnt)-1);
		return 0;
	}
	int m0=m;
	for(int i=2;i*i<=m0;i++)
	if(m0%i==0)
	{
		zyz[++cnt][0]=i;
		zyz[cnt][1]=0;
		while(m0%i==0) zyz[cnt][1]++,m0/=i;
	}
	if(m0>1) zyz[++cnt][0]=m0,zyz[cnt][1]=1;
	for(int i=1;i<=n;i++)
	{
		scanf("%lld",&a[i]);
		int t=a[i],op=0;
		for(int j=1;j<=cnt;j++)
		{
			int qwq=0;
			while(t%zyz[j][0]==0) qwq++,t/=zyz[j][0];
			if(qwq>zyz[j][1]) {op=-1;break;}
			if(qwq==zyz[j][1]) op++;
		}
		if(t>1||op==-1) continue;//含有多余的质因子，不能选
		else if(op>0)
		{
			t=a[i];
			for(int j=1;j<=cnt;j++)
			{
				int qwq=0;
				while(t%zyz[j][0]==0) qwq++,t/=zyz[j][0];
				if(qwq==zyz[j][1]) val[i]|=(1<<(j-1));
			}
			tj[val[i]]++;
		}
		else dp[0][0]=dp[0][0]*2%mod;//无关紧要的数，选不选无所谓
	}
	for(int i=1;i<(1<<cnt);i++) tj[i]=(ksm(2,tj[i])-1);//至少选一个，等于随便选减去不选的情况数
	for(int i=1;i<(1<<cnt);i++)
	{
		for(int j=0;j<(1<<cnt);j++)
		dp[1][i|j]=(dp[1][i|j]+dp[0][j]*tj[i]%mod)%mod;
		for(int j=0;j<(1<<cnt);j++) dp[0][j]=(dp[0][j]+dp[1][j])%mod,dp[1][j]=0;
	}
	printf("%lld\n",dp[0][(1<<cnt)-1]);
}
```

---

### 题解 8：题解：AT_abc349_f [ABC349F] Subsequence LCM

- 作者：_32_qwq（UID 556362）
- 发布时间：2024-04-22 14:52
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qrwhtf4h

考虑**唯一分解定理**：把 $m$ 分成 $T$ 个互不相同的素数的乘积。

实测 $T\le13$。

然后我们把 $a_i$ 全部分解，注意这里若 $a_i\nmid m$ 的话是不会造成贡献的，直接删除即可。

因此容易想到状压。

于是问题相当于找到所有的状态满足：

$\max p_{i,j}=M_j$

其中 $p_{i,j}$ 表示的是 $a_i$ 的第 $j$ 个质因子的数量，$M_j$ 表示的是 $m$ 的第 $j$ 个质因子的数量。

注意到 $p_{i,j}\le M_j$，于是我们只需要知道哪些 $p_{i,j}=M_j$ 即可。

所以我们记录的状态就是每个位置的 $p$ 是否达到了 $M$。

还有一个注意的地方，如果直接这样 dp 的话，时间复杂度是 $O(n2^T)$，是过不去的。

但是不同的状态只有 $2^T$ 个，因此我们统计出每个状态的数的数量，对每个状态 dp，这样时间复杂度就变成了 $O(2^{2T})$。

---

### 题解 9：题解：AT_abc349_f [ABC349F] Subsequence LCM

- 作者：baka24（UID 635570）
- 发布时间：2024-10-15 14:32
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/oz1v9nr9

转化限制，对于质数 $k$，设 $𝑃_𝑘 (𝑥)$ 表示 $𝑥$ 分解质因数后质数 $𝑘$ 上的指数。

那么我们需要保证对于所有质数 $𝑘$ 有 $𝑃_𝑘 (𝑚)=\max P_𝑘 (𝑎_𝑖 )$。

仔细想一下，我们不需要所有质数 $𝑘$ 都满足限制，只需要 $𝑚$ 的质因子全部满足限制并且选出的数没有其它质因子即可。
我们定义数 $𝑥$ 对质数 $𝑘$ 产生贡献当且仅当 $𝑃_𝑘 (𝑥)=𝑃_𝑘 (𝑚)$。
由于每个数对于某一质数的贡献是以 $\max$ 计算的，所以如果一个数 $𝑥$ 不满足 $P_𝑘 (𝑥)=𝑃_𝑘 (𝑚)$，那么它就绝对不会在 $𝑘$ 上产生贡献。

综上，设 $s_x$ 表示被 $x$ 产生了贡献的质数的集合，$𝑆$ 表示 $𝑚$ 的质因子集合，$𝑇$ 表示子序列的集合。

选取的子序列需要满足 $\bigcup _{𝑘∈𝑇}𝑠_𝑘 =𝑆$。

有了上面的结论之后，我们还需要考虑如何计数。

观察 $𝑚$ 的数据范围，考虑 $10^{16}$ 以内的数字最多有多少个质因子。
有 $2×3×5×7×9×11×13×17×19×23×29×31×37×41×43>10^{16}$。
因为此数是质因子数量为 $15$ 的最小数字，所以我们可以确定 $𝑚$ 的质因子个数不会超过 $14$。

那么我们考虑状压 DP。
记 $𝑓_{i,𝑃}$ 表示从前 $𝑖$ 个数中，满足质因子集合 $𝑃$ 的子序列个数，$𝑠_x$ 定义同上。
$$
𝑓_{𝑖,𝑃\cup𝑠_{a_𝑖}}=𝑓_{𝑖,𝑃}+𝑓_{𝑖,𝑃∪𝑠_{𝑎_𝑖}}
$$
回顾满足条件的子序列的条件：选取的子序列需要满足 $\bigcup _{𝑘∈𝑇}𝑠_𝑘 =𝑆$。

也就是说，我们可以认为 $s_𝑖$ 相同的数本质相同，我们可以将 $𝑠_𝑖$ 相同的数合并。
而从 $𝑥$ 中任意选至少一个数的方案数是 $2^{𝑥}-1$，可以快速幂或者预处理。

因为我们合并了 $𝑠_𝑖$ 相同的数，所以数的个数被缩减至了至多 $2^{14}$ 个数。此时 DP 的复杂度为 $O(2^{2𝑡})$ 可以通过此题。

---

### 题解 10：题解：AT_abc349_f [ABC349F] Subsequence LCM

- 作者：#SUSPENDED#（UID 787357）
- 发布时间：2024-08-01 22:46
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ggof3p2b

### [ABC349F] Subsequence LCM 题解

由于本题的数据非常的大，我们可以先进行质因数分解。质因数分解后，求 $\operatorname{lcm}$ 就非常简单了，只要将每个质数在各个数中取 $\max$ 即可。例如 $6,8,9$ 三个数的 $\operatorname{lcm}$，我们可以先将 $6,8,9$ 进行质因数分解：

$$
6=2^1 3^1,8=2^3 3^0,9=2^0 3^2
$$

然后对于每个质数，取这三个数字质因数分解中该质数对应指数的最大值即可，即 $\operatorname{lcm}=2^3 3^2 = 72$。

要让 $\operatorname{lcm}$ 恰好为 $M$（假设其质因数分解为 $p_1^{k_1} p_2^{k_2}\cdots$），其实我们只需要保证选取的数字中，对于每个质数 $p_i$ 都存在一个选取的数字满足其质因数分解中，$p_i$ 的指数恰好为 $k_i$ 所以我们可以在质因数分解完 $M$ 后，对于每个 $A_i$，都判断一下其质因数中，有哪些 $j$ 满足 $p_j$ 的指数恰好为 $k_j$。由于 $M$ 的质因数分解最多会包含 $13$ 个质数，因此可以用一个长度为 $13$ 的二进制来表示满足条件的 $j$ 集合。

最后只要用状压 DP 求出集合中 $j$ 全为 $1$ 的方案数即可。

AC 代码：
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const int mod = 998244353;
ll dp[1<<13];
int cnt[1<<13];
ll pow2[200001];
int main(){
	int n;
	cin>>n;
	pow2[0]=1;
	for(int i=1;i<=n;i++) pow2[i]=pow2[i-1]*2%mod; // 预处理2^n%mod
	ll m;
	cin>>m;
	vector<ll> factors;
	// 质因数分解
	ll tmp=m;
	for(ll i=2;i*i<=tmp;i++){
		if(tmp%i==0){
			ll cur=1;
			while(tmp%i==0){
				tmp/=i;
				cur*=i;
			}
			factors.push_back(cur); // 这里我们实际存储的是 pi^ki 的值
		}
	}
	if(tmp!=1){
		factors.push_back(tmp);
	}
	ll p=factors.size(); // 质数个数
	for(int i=1;i<=n;i++){
		cin>>tmp;
		if(m%tmp!=0)continue; // 如果m不能被A_i整除，那A_i无论如何也不能被选
		int mask=0;
		for(int j=0;j<p;j++){
			if(tmp%factors[j]==0){ // 如果A_i中包含 pj^kj，则将第j位标记成1
				mask|=(1<<j);
			}
		}
		cnt[mask]++; // 计数
	}
	dp[0]=1;
	for(int i=0;i<(1<<p);i++){ // 向当前的所有dp状态中加入集合i
		int c=(pow2[cnt[i]]+mod-1)%mod; // 总方案数为2^集合是i的数字个数-1（全部不选的情况）
		for(int j=(1<<p)-1;j>=0;j--){
			(dp[i|j]+=dp[j]*c)%=mod; // 对于每个之前的j集合，我们都可以加上目前这个集合转移到dp[i|j]
		}
	}
	if(m==1)dp[0]--; // 特殊情况，如果m=1，此时我们dp[0]初始的1需要减去，因为不能什么都不选
	cout<<dp[(1<<p)-1];
}	

```

---

