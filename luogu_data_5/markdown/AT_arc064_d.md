# AT_arc064_d [ARC064F] Rotated Palindromes

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc064_d

## 题目描述

高桥君和青木君决定合作构造一个数列。

首先，高桥君需要准备一个满足以下所有条件的数列 $a$：

- $a$ 的长度为 $N$。
- $a$ 的每个元素都是 $1$ 到 $K$ 之间的整数。
- $a$ 是回文数列。也就是说，将 $a$ 逆序后得到的数列与原数列相同。

接下来，青木君可以任意多次重复以下操作：

- 将 $a$ 的第一个元素移动到末尾。

经过上述过程后，最终会得到一个数列 $a$。

请问，最终可能得到多少种不同的数列 $a$？请输出答案对 $10^9+7$ 取模后的结果。

## 输入格式

输入从标准输入读取，格式如下：

> $N$ $K$

## 输出格式

输出最终可能得到的不同数列 $a$ 的种数，对 $10^9+7$ 取模。

## 样例

### 样例输入 #1

```text
4 2
```

### 样例输出 #1

```text
6
```

### 样例输入 #2

```text
1 10
```

### 样例输出 #2

```text
10
```

### 样例输入 #3

```text
6 3
```

### 样例输出 #3

```text
75
```

### 样例输入 #4

```text
1000000000 1000000000
```

### 样例输出 #4

```text
875699961
```

## 提示

### 数据范围

- $1 \leq N \leq 10^9$
- $1 \leq K \leq 10^9$

### 样例解释 1

共有如下 $6$ 种情况：
- $(1, 1, 1, 1)$
- $(1, 1, 2, 2)$
- $(1, 2, 2, 1)$
- $(2, 2, 1, 1)$
- $(2, 1, 1, 2)$
- $(2, 2, 2, 2)$

由 ChatGPT 4.1 翻译

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：ARC064D Rotated Palindromes

- 作者：Scintilla（UID 126582）
- 发布时间：2021-06-28 08:42
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/wmdszxei

**Description**

任意选择一个长度为 $n$、其中元素为 $[1, k]$ 中整数的回文串，然后把它的一个前缀挪到最右侧，问一共能得到几种不同的串。答案对 $10^9 + 7$ 取模。

$n, k \le 10^9$。

**Solution**

我们来考虑如何去重。

显然只有循环同构的回文串才能转化。回文串的循环节肯定也是回文串，而最小循环节长度为偶数的回文串的循环同构只有把它最小循环节的前一半挪到后面所得的串，例如 $\texttt{abbaabba}$ 和 $\texttt{baabbaab}$；最下循环节长度为奇数的回文串没有循环同构，例如 $\texttt{abaaba}$ 就找不到循环同构。

所以对于一个回文串，若它的最小循环节长度为 $s$。若 $s$ 为偶数，则它挪 $\frac{s}{2}$ 个字符之后就又形成了一个回文串，这时再挪的话就会和这个回文串重复计数，所以它的贡献为 $\frac{s}{2}$。若 $s$ 为奇数，同理它的贡献为 $s$。

可以筛出 $n$ 的约数，枚举最小循环节的长度，计算它有多少种情况（除去有更小的循环节的情况）再累加贡献即可。我的实现比较劣，时间复杂度大概是 $\mathcal{O}(\sqrt{n} + d_n^2 \log n)$。

```cpp
#include <bits/stdc++.h>

using namespace std;

#define il inline
#define re register
#define rep(i, s, e) for (re int i = s; i <= e; ++i)
#define drep(i, s, e) for (re int i = s; i >= e; --i)
#define file(a) freopen(#a".in", "r", stdin), freopen(#a".out", "w", stdout)

const int mod = 1e9 + 7;

const int N = 1000010;

il int read() {
    int x = 0; bool f = true; char c = getchar();
    while (!isdigit(c)) {if (c == '-') f = false; c = getchar();}
    while (isdigit(c)) x = (x << 1) + (x << 3) + (c ^ 48), c = getchar();
    return f ? x : -x;
}

il int inc(int a, int b) { return (a += b) >= mod ? a - mod : a; }
il int dec(int a, int b) { return (a -= b) < 0 ? a + mod : a; }
il int mul(int a, int b) { return 1ll * a * b % mod; }
il int qpow(int a, int b) { int res = 1; for (; b; b >>= 1, a = mul(a, a)) if (b & 1) res = mul(res, a); return res; }

int n, k, tot, d[N], cnt[N], ans;

int main() {
    n = read(), k = read();
    for (int i = 1; i * i <= n; ++i) {
        if (n % i) continue;
        d[++tot] = i;
        if (i * i != n) d[++tot] = n / i;
    }
    sort(d + 1, d + tot + 1);
    rep(i, 1, tot) {
        cnt[i] = qpow(k, (d[i] + 1) >> 1);
        rep(j, 1, i - 1) if (!(d[i] % d[j])) cnt[i] = dec(cnt[i], cnt[j]);
        ans = inc(ans, mul(cnt[i], (d[i] & 1) ? d[i] : d[i] >> 1));
    }
    printf("%d\n", ans);
    return 0;
}
```

---

### 题解 2：题解 [ARC064F] Rotated Palindromes

- 作者：Graphcity（UID 148913）
- 发布时间：2023-08-15 20:03
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/28rdgxix

光看题面并不能很容易地计数合法字符串个数，考虑发掘性质：

1. 对于任意回文串，它的最小循环节一定是回文串。  
  **证明**：根据 border 理论，比较最长的 border 即可得出结论。

2. 我们设最小循环节为它本身的回文串为「本原回文串」。观察发现，对于任意本原回文串，如果长度为奇数，那么它的任意循环位移均不是回文串；如果长度为偶数，恰有一个循环位移同样为回文串。

设 $f_i$ 为长度为 $i$ 的本原回文串个数。显然本题只用考虑 $i$ 为 $n$ 约数的情况，个数在 $\sqrt[3]{n}$ 级别。

对于一个 $i$，考虑容斥。长度为 $i$ 的回文串共有 $k^{\lceil\frac{i}{2}\rceil}$ 种，同时还要减去存在更小的循环节的情况。也就是说，

$$
f_i=k^{\lceil\frac{i}{2}\rceil}-\sum_{j\mid i} f_j
$$

暴力枚举的时间复杂度是 $O(n^{\frac{2}{3}})$。

接下来就是统计答案。如果 $i$ 为奇数，则每一个本原回文串可以产生 $i$ 个不同的合法串。如果 $i$ 为偶数，可以产生 $\dfrac{i}{2}$ 个不同的合法串。将 $f_i$ 与这些系数相乘之后求和即可。

```cpp
#include<bits/stdc++.h>
#define For(i,a,b) for(int i=(a);i<=(b);++i)
#define Rof(i,a,b) for(int i=(a);i>=(b);--i)
using namespace std;
const int Maxn=2e5,Mod=1e9+7;

inline int Pow(int x,int y)
{
    int res=1;
    while(y)
    {
        if(y&1) res=1ll*res*x%Mod;
        x=1ll*x*x%Mod,y>>=1;
    }
    return res;
}

int n,m,ans,h[Maxn+5],f[Maxn+5],s;

int main()
{
    cin>>n>>m; h[1]=1,h[2]=n,s=2;
    int now=n; for(int i=2;i*i<=n;++i) if(n%i==0)
    {
        h[++s]=i,h[++s]=n/i;
        while(now%i==0) now/=i;
    } if(now>1) h[++s]=now;
    sort(h+1,h+s+1),s=unique(h+1,h+s+1)-h-1;
    For(i,1,s)
    {
        f[i]=Pow(m,(h[i]+1)/2);
        For(j,1,i-1) if(h[i]%h[j]==0) f[i]=(f[i]-f[j]+Mod)%Mod;
    }
    For(i,1,s) ans=(ans+1ll*f[i]*(h[i]/(1+(h[i]%2==0))))%Mod;
    cout<<ans<<endl;
    return 0;
}
```

---

### 题解 3：「ARC 064D」Rotated Palindromes

- 作者：zhylj（UID 34238）
- 发布时间：2021-03-30 11:33
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/iv9dt6oj

## 分析

考虑求出所有最小整周期为 $x$（即最短的循环节长度为 $x$）的循环同构意义下本质不同的回文串的方案数 $f(x)$，那么答案就为：

$$
\sum_{x\mid n} xf(x)
$$

先考虑最小整周期为 $n$，即形如 $AA^r$（$A^r$ 表示 $A$ 的翻转）或 $AcA^r$（$c$ 表示一个字符），循环同构意义下本质不同回文串的方案数。

手模了几组这样的串后，可以发现与 $AA^r$ 循环同构的回文串有且仅有一个：$A^rA$，例如 $\mathtt {1221}$ 和 $\mathtt {2112}$.

我们同样可以发现，对于形如 $AcA^r$ 的回文串，不存在任何回文串与其循环同构。

再发现，我们对一个存在循环节的串循环位移，相当于对其每个循环节进行循环位移，所以上述的规则可以直接适用于任何存在循环节的情况：形如 $AA^rA\cdots AA^r$ 的串存在唯一与其不相同且循环同构的串为 $A^rA\cdots A^rA$，于是设 $f_0(x)$ 表示最小整周期为 $x$ 的回文串个数，则我们有：

$$
f(x) = \left\{\begin{aligned}
\frac {f_0(x)}2 & \quad,2\mid x \\
f_0(x) & \quad,2\nmid x
\end{aligned}\right.
$$

然后考虑最小整周期恰为 $x$ 的方案数不好求，于是考虑设 $F(x)$ 表示最小整周期 $d$ 是 $x$ 的约数的方案数，而我们显然有 $F(x) = k^{\lceil x/2\rceil}$.

莫比乌斯反演可得：

$$
F(x) = \sum_{d\mid x} f_0(d) \iff f_0(x) = \sum_{d\mid x} \mu\left(\frac xd\right)F(x)
$$

暴力计算就可以做到 $\mathcal O(\sqrt nd(n))$ 的复杂度，其中 $d$ 为约数个数函数，但应该可以通过一些其他技巧优化计算做到更优。

## 代码

[提交记录](https://atcoder.jp/contests/arc064/submissions/21397115).

---

### 题解 4：题解：AT_arc064_d [ARC064F] Rotated Palindromes

- 作者：qinhuanmma（UID 747421）
- 发布时间：2025-03-19 16:06
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/4q0zfce3

一个比较直观的想法是用回文串个数乘上 $n$ 得到答案，但显然这样会算重。

考虑如何去重。由于和循环移位有关，考虑标志物思想，即每个计入答案的串只在一个回文串处计算贡献。

那么我们对每个回文串考虑贡献。设回文串 $A$ 一直循环移位，直到再次回文，变成了回文串 $B$，移位了 $t(\ge 1)$ 次。那么在 $A$ 处只需计入 $t$ 的贡献。

考虑 $t$ 和 $A$ 的关系。设 $A$ 的最小循环节长度为 $s$，那么显然 $t\le s$。考虑 $A$ 作为回文串的性质：$A$ 循环移位 $t$ 位得到的串与 $A$ 循环移位 $s-t$ 为得到的串相同。

那很奇怪了，由于 $s$ 是最小循环节，所以 $A$ 循环移位 1 位，2 位……$s$ 位得到的串应该互不相同（否则会有更小的循环节），这就说明要么 $t=s-t$，要么 $t=s$。

所以 $s$ 为奇数时 $t=s$，$s$ 为偶数时 $t=\frac{s}{2}$。

接下来就很套路了，对于每个 $x\mid n$，统计有多少个长为 $n$ 回文串满足最小循环节长度为 $x$，即有多少长度为 $x$ 的最小循环节为本身的回文串。

设方案数为 $f_x$，正难则反，用总减不合法即可。
$$
f_x=k^{\lceil \frac{x}{2} \rceil}-\sum_{i|x,i\not=x}{f_i}
$$
时间复杂度 $O(d(n)^2)$，$d(n)$ 表示 n 的因子个数。
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N = 200010, mod = 1e9 + 7;
namespace cza{
	int n, k;
	int kpow(int a, int b){
		int c = 1;
		while(b){
			if(b & 1) c = a * c % mod;
			a = a * a % mod, b >>= 1;
		}
		return c;
	}
	int tmp[N], tcnt;
	int tmp2[N], t2;
	int cnt[N];
	int main(){
		cin >> n >> k;
		for(int i = 1; i * i <= n; i++){
			if(n % i == 0){
				tmp[++tcnt] = i;
				if(i * i != n) tmp2[++t2] = n / i;
			}
		}
		while(t2) tmp[++tcnt] = tmp2[t2--];
		int ans = 0;
		for(int i = 1; i <= tcnt; i++){
			cnt[i] = kpow(k, tmp[i] + 1 >> 1);
			for(int j = 1; j < i; j++){
				if(tmp[i] % tmp[j] == 0) cnt[i] -= cnt[j];
			}
			cnt[i] = (cnt[i] % mod + mod) % mod;
			ans += cnt[i] * (tmp[i] & 1 ? tmp[i] : tmp[i] >> 1) % mod;
			ans %= mod;
		}
		cout << ans;
		return 0;
	}
}
signed main(){
	return cza::main();
}
```

---

### 题解 5：题解 AT2155 【Rotated Palindromes】

- 作者：Honor誉（UID 103334）
- 发布时间：2019-09-14 21:00
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/rwpavfyo

Description
然而，由于小C沉迷于制作游戏，他完全忘记了自己作为国家集训队的一员，还有156道作业题等他完成。还有一天作业就要截止了，而他一题还没有做。于是他赶紧挑了一道看起来最简单的题：

“给定一个整数N，请你求出有多少字符集为1到K之间整数的字符串，使得该字符串可以由一个长度为N的回文串循环移位后得到。所谓循环移位，就是把字符串的某个前缀（可以为空）移到字符串末尾，如"1221"循环移位可以得到"1221"、"2211"、"2112"、"1122"四个字符串。结果对109+7取模。”

为了不让小C的集训队资格被CCF取消，请你帮助他完成这道题吧。

Input

第一行包含两个整数N,K。

Output

输出满足条件的字符串数对109+7取模的结果。

Sample Input
## Sample Input 1
4 2

## Sample Input 2
1 10

## Sample Input 3
6 3

## Sample Input 4
1000000000 1000000000

Sample Output
## Sample Output 1
6

## Sample Output 2
10

## Sample Output 3
75

## Sample Output 4
875699961

HINT

在第一个样例中，有"1111"、"1122"、"1221"、"2211"、"2112"、"2222"，共6个字符串符合条件。

我们先考虑枚举回文串，因为回文串是回文的，所以我们只用枚举回文串的一半，回文串的个数就是$m^{(n+1)/2}$。

每一个回文串应该有$n$种循环移位后的到的字符串，但是这样计算后我们会发现这比答案大很多，因为有重复。

我们考虑如何计算不重复的字符串的个数，我们可以枚举回文串的循环节。

分两种情况讨论。

### 1.循环节为奇数
因为一个回文串的循环节必定为回文串，所以我们循环移位1个循环节的长度为$len$就会有重复，所以会产生$len$个新字符串。

### 2.循环节为偶数
因为上述的原因，循环节必定回文，我们只要有$len/2$的长度就会重复。

比如说，串$122111221$,我们移了两位之后，串变成$21122112$,虽然看起来与原串并不相同，但是我们在枚举回文串的时候，也会枚举到$21122112$,所以也算重复。

### 接下来DP。

我们先预处理出$n$的所有因数，$a[]$

我们设$dp[i]$表示最小循环节为$a[i]$时，有多少个符合条件的回文串。

我们在$dp[i]$中减去$dp[a[i]的因子]$，为了保证$a[i]$时最小的循环节。

ans就直接加上回文串所贡献的字符串个数即可。

时间复杂度大约$O（因子个数^2*log(n/2)）$

```cpp

#include<bits/stdc++.h>
#define mod 1000000007
#define int long long
using namespace std;
int dp[2010],cnt,n,k,a[2010],ans;
int fastpow(int x,int y)
{
    int sum=1;
    while(y)
    {
        if(y&1)
        {
            sum=(1ll*sum*x)%mod;
        }
        x=(1ll*x*x)%mod;
        y>>=1;
    }
    return sum;
}
signed main()
{
    scanf("%lld%lld",&n,&k);
    for(int i=1;i*i<=n;i++)//枚举因子
    {
        if(n%i==0)
        {
            a[++cnt]=i;
            if(i*i!=n)
            {
                a[++cnt]=n/i;
            }
        }
    }
    sort(a+1,a+cnt+1);
    for(int i=1;i<=cnt;i++)
    {
        dp[i]=fastpow(k,(a[i]+1)/2);//有多少个回文串
        for(int j=1;j<i;j++)
        {
            if(a[i]%a[j]==0)//去重
            {
                dp[i]=(dp[i]-dp[j]+mod)%mod;
            }
        }
        if(a[i]&1)//统计答案
        {
            ans=(ans+dp[i]*a[i])%mod;
        }else{
            ans=(ans+dp[i]*(a[i]/2))%mod;
        }
    }
    printf("%lld\n",ans);
    return 0;
}
```

---

### 题解 6：题解：AT_arc064_d [ARC064F] Rotated Palindromes

- 作者：Ado_qwq（UID 2122762）
- 发布时间：2026-06-09 17:16
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/1ol4bwtm

[$\text{Link}$](https://www.luogu.com.cn/problem/AT_arc064_d)

## 思路
我们让每个回文串的贡献被在它的最小循环节处统计。令它的长度为 $i$。容易发现 $i$ 为奇数，把它循环移位之后没有回文串。如果 $i$ 为偶数，可以把它变成翻转前面一半和后面一半的回文串。

设 $f_i$ 为最小循环节长度为 $i$ 的回文串有多少个，$F_i$ 为长度为 $i$ 的回文串有多少个，我们有：
$$
F_i=k^i=\sum_{j|i}f_j
$$
莫反得到：
$$
f_i=\sum_{j|i}\mu(\frac i j) F_j
$$

分解质因数之后对着这个式子做就好了，时间复杂度 $O(\sqrt n + d(n)^2 \log n)$，$d(n)$ 为 $n$ 的因数个数。

## Code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define pb emplace_back
const int mod=1e9+7,inv2=(mod+1)>>1;
inline int add(int a,int b){return ((a+=b)>=mod)?(a-mod):a;}
inline int norm(int a,int b){return ((a-=b)<0)?(a+mod):a;}
inline int qpow(int a,int b){
	int res=1;
	while(b){
	  if(b&1)res=1ull*res*a%mod;
	  a=1ull*a*a%mod;
	  b>>=1;
	}
	return res;
}
int n,k;
map<int,int>f,mu;
inline void push(int i,int j){
	if(!mu[i/j])return;
	if(mu[i/j]==1)f[i]=add(f[i],qpow(k,(j>>1)+(j&1)));
	else f[i]=norm(f[i],qpow(k,(j>>1)+(j&1)));
}
signed main(){
	cin>>n>>k;
	vector<int>vec;
	for(int i=1;i*i<=n;++i){
	  if(!(n%i)){
		vec.pb(i);
		if(i*i!=n)vec.pb(n/i);
	  }
	}
	sort(vec.begin(),vec.end());
	for(int x:vec){
	  int k=x;
	  mu[x]=1;
	  for(int i:vec){
	  	if(i*i>k)break;
		if(i==1||k%i)continue;
		int cnt=0;
		while(!(k%i)){
		  k/=i;
		  ++cnt;
		}
		if(cnt>1){
		  mu[x]=0;
		  break;
		}
		else mu[x]=-mu[x];
	  }
	  if(k!=1)mu[x]=-mu[x];
	}
	for(int i:vec){
	  for(int j:vec){
		if(j>i)break;
		if(!(i%j))push(i,j);
	  }
	}
	int ans=0;
	for(int i:vec){
	  if(i&1)ans=add(ans,1ull*f[i]*i%mod);
	  else ans=add(ans,1ull*f[i]*inv2%mod*i%mod);
	}
	cout<<ans<<"\n";
	return 0;
}
```

---

### 题解 7：ARC064D Rotated Palindromes

- 作者：lgswdn_SA（UID 180652）
- 发布时间：2022-01-18 11:56
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ep1zljoi

这题可以直接考虑变化带来的贡献，因为对于每一个可以得到的非循环数列都可以唯一确定其初始的循环数列，重复发生当且仅当一个回文串经过移动后变成了另一个回文串，即一个回文串是另一个的循环位移。先将这个回文串拆成自己的一个循环节（也是一个回文串），我们发现当且仅当这个循环节是偶回文串才会出现回文循环位移（把循环节长度的一半的前缀扔到后面去）。一个最小循环节可以一一对应一个长 $n$ 的串，于是设最小循环节长度为 $m$。若 $m$ 为奇则其对答案的贡献为 $s(m)=m$；若 $m$ 为偶则其对答案的贡献为 $s(m)=\frac{m}{2}$。

然后就是数长度为 $m$ 的最小回文循环节的个数。设 $f(m)$ 表示这个个数，我们可以容斥一下，于是有
$$
f(m)=K^{\lceil\frac{m}{2}\rceil}-\sum_{d|m} f(d)
$$
$$
ans=\sum_{d|n} f(d)s(d)
$$
时间复杂度 $O(d^2(n)\log K+\sqrt n)$。

https://atcoder.jp/contests/arc064/submissions/28627100

---

### 题解 8：题解：AT_arc064_d [ARC064F] Rotated Palindromes

- 作者：_lyl_（UID 1167194）
- 发布时间：2026-07-23 20:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rksi1uy5

~~唉不是远古题还能交题解？~~

部分参考了@_qzc 大佬的[这篇文章](https://www.luogu.com.cn/article/3zbvhgfg)。但作者太蒟蒻了，想要拯救像作者一样蒟蒻的人，于是写的较为详细。

### 题意简述

给出两个整数 $N,K$，初始时有一个序列 $A$，满足 $1 \le \forall A_i \le K$。接下来对 $A$ 进行若干次**循环移位**，求最终不同序列数量，对 $10^9+7$ 取模。

### 思路

观察回文数列的性质，即 $A_1=A_N,A_2=A_{N-1},\dots$。这意味着，只要确定了前半部分，后半部分就已经固定下来了，每一位上都有 $K$ 种填法，所以**初始的**回文数列共有 $K^{\lceil \frac{N}{2} \rceil}$ 种，即 `pow(K,(N+1)/2)`。

但我们不能直接循环移位，将数列总数 $\times N$ 得到答案。比如 $N=4,K=2$ 时，我们有两个初始数列 $[1,2,2,1]$ 和 $[2,1,1,2]$，都可以循环移位变成 $[2,2,1,1]$，造成计数重复。

那我们需要找出重复的原因。

- **周期性重复**。比如最简单的 $[1,1,1,1]$，最小周期 $[1]$，那么循环移位时就会造成重复。形象地，设初始序列 $A=[1,2,1,1,2,1,1,2,1]$，将最小周期记作 $D=[1,2,1]$，那么 $A=[D,D,D]$。此时循环移位 $3$ 次、$6$ 次、$9$ 次，就相当于将若干个 $D$ 移到了后面，与原来没有差别。这样计数，就必然会出现重复。

- **不同数列移位的重复**。如上文的例子 $[1,2,2,1]$ 和 $[2,1,1,2]$。但我们实际中，难以直接统计。

这启示我们，应该从数列的**最小周期**考虑问题。设最小周期长度为 $d$，则显然必有 $d \mid N$。令 $f(d)$ 表示**最小周期为 $d$** 的回文数列（初始数列）的数量，即不可再分的回文数列（参照上文的 $[1,2,1,1,2,1,1,2,1]$，那就是可再分的）。

如何求 $f(d)$？我们可以先从长度为 $d$ 的**普通**回文数列出发。根据开篇，这种数列的数量为 $g(d) = K^{\lceil \frac{d}{2} \rceil}$ 种。但**普通**回文数列，可能可以**再分**，包含了**周期更小**的回文数列（如上文）。任何一个长度为 $d$ 的回文数列，它的最小周期 $d'$ 一定有 $d' \mid d$。比如在 $[1,2,1,1,2,1,1,2,1]$ 中，最小周期为 $[1,2,1]$，但它被计算入 $g(9)$ 中，本质上它属于 $f(3)$。

由此可见，所有长度为 $d$ 的回文数列，都是由最小周期为 $d'$ 的回文数列拼成的，所以有：

$$g(d) = \sum_{d' \mid d} f(d)$$

根据这条式子，我们就可以计算 $f(d)$ 了。先将上式拆解成：

$$g(d) = f(d) + \sum_{d' \mid d, d' < d} f(d)$$

再移项 $f(d)$ 至等号左边，拆开 $g(d)$，可得：

$$f(d) = K^{\lceil \frac{d}{2} \rceil} - \sum_{d' \mid d, d' < d} f(d)$$

所以答案就是 $N$ 的所有因数 $d$ 的 $f(d)$ 乘上对应的贡献之和。记最小周期为 $d$ 的贡献为 $G(d)$，表示一个最小周期为 $d$ 的回文数列，进行循环移位所能产生的不同数列个数。

结论：$d$ 为奇数时，$G(d) = d$；当 $d$ 为偶数时，$G(d) = \frac{d}{2}$。

一个 $d$ 为奇数的回文数列 $A$，设为 $[1,2,1,1,2,1]$，可以枚举发现，它循环移位所产生的所有数列都是**不同的**。比如 $[2,1,1,2,1,1]$，$[1,1,2,1,1,2]$，$[1,2,1,1,2,1]$（原数列），共有 $d=3$ 种。

一个 $d$ 为偶数的回文数列 $A$，设为 $[1,2,2,1,1,2,2,1]$。将 $A$ 进行 $\frac{d}{2}$ 次循环移位后，会得到一个新的回文数列 $[2,1,1,2,2,1,1,2]$。一个新的回文数列又会产生新的贡献，为了防止重复计算，我们视作 $A$ 进行了 $0 \sim \frac{d}{2}-1$ 次循环移位所产生的都是**不同**的最终数列，所以贡献是 $\frac{d}{2}$。

## 实现

那我们就做完这道题了。按照上文，我们先预处理出 $N$ 的所有因数，再从小到大进行容斥 DP 计算 $f(d)$，乘上贡献 $G(d)$ 后累加即可。

::::success[Code]{open}
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int mod=1e9+7;
int n,k;
int qpow(int base,int exp){ //快速幂
	int res=1;
	while(exp){
		if(exp&1)res=res*base%mod;
		base=base*base%mod;
		exp>>=1;
	}
	return res;
}
void solve(){
	cin>>n>>k;
	vector<int>ys; //预处理 N 的因数
	ys.push_back(-1); //变成 1-indexed
	for(int i=1;i*i<=n;i++)
		if(n%i==0){
			ys.push_back(i);
			if(i*i!=n)ys.push_back(n/i);
		}
	sort(ys.begin(),ys.end()); //从小到大
	int m=ys.size(),ans=0;
	vector<int>f(m+1,0);
	for(int i=1;i<=m;i++){
		int d=ys[i]; //第 i 个因数
		f[i]=qpow(k,(d+1)/2); //初值 g(d)
      //为存储方便，f[i] 等同于上文中的 f[d]，d 为 ys[i]
		for(int j=1;j<i;j++)
			if(d%ys[j]==0)f[i]=(f[i]-f[j]+mod)%mod; //容斥减去所有小于自己的因数的值
		int gx=(d%2?d:d/2); //贡献值 G(d)
		ans=(ans+f[i]*gx%mod)%mod; //累加答案
	}
	cout<<ans<<'\n';
}
signed main(){
	ios::sync_with_stdio(false);cin.tie(nullptr);
	int t=1;while(t--)solve();
	return 0;
}
```
::::

---

### 题解 9：题解：AT_arc064_d [ARC064F] Rotated Palindromes

- 作者：CMWabc123（UID 1260931）
- 发布时间：2026-05-04 11:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/mw2kzgrt

[题目传送门](https://www.luogu.com.cn/problem/AT_arc064_d)

对于任意一个长度为 $n$ 的字符串 $S$，一定能找到一个长度为 $k$ 的循环节（$1\le k\le n$）。易得 $k|n$。那么，对 $S$ 循环移位，可以得到 $k$ 个不同的循环移位。

考虑最小的 $k$，令其为 $d$，即 $d\gets k_{\min}$。这个子串我们称其为 $T$。

若 $S$ 存在一个循环移位为回文串，那么 $T$ 同理。反之，若 $T$ 存在一个循环移位的回文串，那么 $S$ 同理。因此，我们对于所有 $d|n$，统计所有长度为 $d$，最小循环节长度为 $d$ 且循环移位后存在回文串的 $T$ 的个数，记作 $F(d)$。那么 $S$ 的个数为 $\sum_{d|n}F(d)$。

令 $A(d)$ 表示长度为 $d$，最小循环节长度为 $d$ 的回文串个数。那么它循环移位可以得到 $d$ 个满足条件的串。但当 $d$ 为偶数时，循环移位会出现重复，需要除二。那么答案变为：

$$
\sum_{d|n}A(d)\cdot
\begin{cases}
 d & d\bmod 2=1\\
 \frac{d}{2}&d\bmod 2=0\\ 
\end{cases}
$$

令 $B(m)\gets K^{\lceil{\frac{m}{2}}\rceil}$ 表示长度为 $m$ 的回文串总数（前 $\lceil{\frac{m}{2}}\rceil$ 位随便填）。令其最小循环节为 $e$。有：

$$
B(m)=\sum_{e|m}A(e)
$$

由莫比乌斯反演，得：

$$
A(m)=\sum_{e|m}\mu(e)B(\frac{m}{e})
$$

代入最终答案，为：

$$
\sum_{d|n}\left(\sum_{e|d}\mu(e)B(\frac{d}{e})\right)\cdot
\begin{cases}
 d & d\bmod 2=1\\
 \frac{d}{2}&d\bmod 2=0\\ 
\end{cases}
$$

:::info[代码]
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const int mod=1e9+7;
int n,k;
int qpow(int a,int b) {
	int ans=1;
	while(b) {
		if(b&1)ans=(1ll*ans*a)%mod;
		a=(1ll*a*a)%mod;
		b>>=1;
	}
	return ans;
}
int B(int m) {
	return qpow(k,m/2+m%2);
}
vector<int>p;
map<int,int>mu;
void init() {
	int tn=n;
	for(int i=2; i*i<=n; i++) {
		if(tn%i==0) {
			p.push_back(i);
			while(tn%i==0)tn/=i;
		}
	}
	if(tn>1)p.push_back(tn);
	for(int i=1; i*i<=n; i++) {
		if(n%i==0) {
			for(int d:{i,n/i}) {
				int cnt=0;
				bool f=0;
				for(auto j:p) {
					if(d%(j*j)==0) {
						f=1;
						break;
					}
					if(d%j==0)cnt++;
				}
				if(f)mu[d]=0;
				else if(cnt&1)mu[d]=-1;
				else mu[d]=1;
			}
		}
	}
}
ll ans,sum;
int main() {
	cin>>n>>k;
	init();
	for(int i=1; i*i<=n; i++) {
		if(n%i==0) {
			int cntd=0;
			for(int d:{i,n/i}){
				cntd++;
				if(i==n/i&&cntd==2)break;
				sum=0;
				for(int e=1; e*e<=d; e++) {
					if(d%e==0){
						int e1=e,e2=d/e;
						sum=(sum+mu[e1]*B(d/e1))%mod;
						if(e1!=e2)sum=(sum+mu[e2]*B(d/e2))%mod;
					}
				}
				ans=(ans+(1ll*(d%2==0?d/2:d)*sum)%mod)%mod;
			}
		}
	}
	cout<<(ans%mod+mod)%mod;
	return 0;
}
```
:::

---

### 题解 10：AT_arc064_f [ARC064F] Rotated Palindromes 题解

- 作者：_qzc（UID 953181）
- 发布时间：2026-05-02 20:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3zbvhgfg

题意：先任意选择一个长为 $n$，值域 $[1,k]$ 的回文序列，可以将其任意循环移位（把一个前缀移到最后），问最终可以获得几个不同的序列。

由于要循环移位，所以我们考虑一个序列的最短循环节 $c$，记 $f(c)$ 为最短循环节为 $c$ 的满足题意的序列的个数，则这对答案的贡献为
$$
f(c) \times \begin{cases} c & c \equiv 1 \pmod{2}
 \\ c\div 2 & c \equiv 0 \pmod{2} \end{cases}
$$

那么只要求出 $f(c)$ 即可。

循环节为 $c$ 的序列个数为 $k^{\left\lceil\frac{x}{y}\right\rceil}$，但是其中包括了最短循环节不为 $c$ 的，简单的容斥可以得到
$$
f(c) = k^{\left\lceil\frac{x}{y}\right\rceil} - \sum_{d|c} f(d)
$$

$c$ 的所有取值个数为 $d(n)$，即 $n$ 的约数个数，则综复杂度为 $O(\sqrt n + d(n)^2\log n)$，当 $n\le 10^9$ 时随便跑。

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;

const int N = 1e6 + 10, p = 1e9 + 7;
int n, k, m, f[N], ans, a[N];
long long qpow(long long x, int a)
{
	long long r = 1;
	while (a)
	{
		if (a & 1) r = r * x % p;
		x = x * x % p, a >>= 1;
	}
	return r;
}
signed main()
{
	ios::sync_with_stdio(false);
	cin.tie(nullptr); cout.tie(nullptr);
	
	cin >> n >> k;
	for (int i = 1;i * i <= n;i++) if (n % i == 0)
	{
		a[++m] = i;
		if (i * i != n) a[++m] = n / i;
	}
	sort(a + 1, a + 1 + m);
	for (int i = 1;i <= m;i++)
	{
		f[i] = qpow(k, (a[i] + 1) / 2);
		for (int j = 1;j < i;j++) if (a[i] % a[j] == 0)
			f[i] = ((f[i] - f[j]) % p + p) % p;
		ans = (ans + f[i] * (a[i] & 1 ? a[i] : a[i] / 2)) % p;
	}
	cout << ans << "\n";
	
	return 0;
}
```

---

### 题解 11：ARC064D

- 作者：james1BadCreeper（UID 187051）
- 发布时间：2023-11-03 16:09
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/f017s79p

考虑如何不重不漏地统计。如果一个回文串是由多个相同的回文串组成的，那么设它的最小循环节长度为 $t$，那么将其移动 $t$ 次后就会变成原来的回文串。

设 $f_i$ 表示长度为 $i$ 的回文串个数，我们只需要考虑 $i$ 为 $n$ 的约数的情况。

长度为 $i$ 的回文串有 $k^{\lceil i/2 \rceil}$ 种，根据上面所说的不重不漏，容斥得到 $f_i=k^{\lceil i/2 \rceil}-\sum_{j\mid i} f_j$。

如何统计答案？如果 $i$ 是奇数，那么操作 $i$ 次之后所构成的串均不相同，系数为 $i$；如果 $i$ 是偶数，那么操作 $i/2$ 次之后会变成一个新的回文串，为了防止算重，其系数为 $i/2$。

```cpp
#include <bits/stdc++.h>
using namespace std; 
const int P = 1000000007; 

inline int poww(int a, int b) {
    int r = 1; 
    for (; b; b >>= 1, a = 1ll * a * a % P) if (b & 1) r = 1ll * r * a % P; 
    return r; 
}

int n, k, f[100005]; 
vector<int> d; 

int main(void) {
    cin >> n >> k; 
    for (int i = 1; i * i <= n; ++i) if (n % i == 0) {
        d.emplace_back(i); 
        if (i * i != n) d.emplace_back(n / i); 
    }
    sort(d.begin(), d.end()); 
    int ans = 0; 
    for (int i = 0; i < d.size(); ++i) {
        f[i] = poww(k, d[i] + 1 >> 1); 
        for (int j = 0; j < i; ++j) if (d[i] % d[j] == 0) f[i] = (f[i] - f[j]) % P; 
        ans = (ans + 1ll * f[i] * (d[i] % 2 ? d[i] : d[i] / 2)) % P; 
    }
    cout << (ans + P) % P << "\n"; 
    return 0; 
}
```

---

