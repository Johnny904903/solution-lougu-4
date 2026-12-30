# AT_abc431_f [ABC431F] Almost Sorted 2

- 难度：提高+/省选−（difficulty=4）
- 标签：组合数学
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc431_f

## 题目描述

给定一个长度为 $N$ 的整数序列 $A=(A_1,A_2,\ldots,A_N)$，以及一个正整数 $D$。

请你求出可以通过重排 $A$ 得到，并且满足下列条件的整数序列 $B=(B_1, B_2, \ldots, B_N)$ 的个数，答案对 $998244353$ 取模：

- 对于所有 $i$（$1\leq i\leq N-1$），都有 $B_{i+1}\geq B_i-D$。

## 输入格式

输入按照如下格式从标准输入给出：

> $N$   $D$   $A_1$   $A_2$   $\ldots$   $A_N$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
4 1
5 2 1 2
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
5 10
20 40 60 80 100
```

### 样例输出 #2

```text
1
```

### 样例输入 #3

```text
15 12345
18270 31252 27543 31406 22271 13402 12279 25697 18349 27615 39360 22790 32581 23990 36154
```

### 样例输出 #3

```text
858152905
```

## 提示

### 样例解释 1

满足条件的整数序列有 $(1,2,2,5),(2,1,2,5),(2,2,1,5)$，共有三种序列。

### 数据范围

- $2\leq N\leq 2\times 10^{5}$
- $1\leq D\leq 10^{6}$
- $1\leq A_i\leq 10^{6}$
- 所有输入值都是整数。

由 ChatGPT 5 翻译

## 题解（共 18 篇，已抓取 18 篇）

### 题解 1：AT_abc431_f 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2025-11-09 14:04
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/yqdm2ia2

从某入的犇得知此题存在[原题](https://www.luogu.com.cn/problem/P6522)，虽然是弱化版。坏……

好吧不管了总之多赚一个题嘻嘻 > <

首先最直白的会想到 DP，但是 DP 怎么说也要记两维啊，又开不下还跑不下，玩什么呐。

因此呢我们只能考虑从数学一点的角度去出发，啊比如说排列组合那之类的。

首先先把 $a$ 数组按从小到大排个序，~~虽然不知道要干什么但就是觉得要排序~~。

考虑从小到大依次把 $a$ 数组里边的数字全部插进去。

由于是从小到大考虑的，因此无论插在哪里，它前面一个数的情况都不会受影响，因为你肯定不会小于它，就更不可能小于它减去 $D$ 之后的数了。

所以只需要考虑后面。后面是空气肯定没问题，也就是插最后一个；后面有数的话，假设数是 $x$，当前要插进去的是 $num$，则必须满足 $x \ge num-D$，也就是 $x$ 至少要有 $num-D$ 这么大，小了不行。这个东西显然可以二分查出个数，也可以算的同时双指针省下一个 $\log$。

这样算到底行不行呢？怀疑会出现某个数 $num$ 一开始不能被插在这里，插了一些数之后又能插了。事实证明这种情况是不存在的，你不能插这里说明你太大了不合格，等你之后再来就只有更大的数等着你，肯定就更不行啦。

搞完了！……吗？还没搞完，因为这题它把相同数字看做是一样的，但按照我们现在这种方法去算是会重复算的，简单，开桶记录一下，然后每种数字个数，在 $ans$ 那里除掉阶乘即可。每种都要除，$0$ 和 $1$ 的可以选择不管。

由于有 $\bmod$ 运算所以要乘法逆元啦。

然后就结束了，是不是很简单呀？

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
using namespace std;
const int N = 2e5+5;
const int V = 1e6+5;
const LL MOD = 998244353;
LL n,k,a[N],pre[N],inv[N],Ans,Mx,t[V];
LL read(){
    LL su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
LL QP(LL x,LL y){
    LL as=1;
    while(y){
        if(y&1)as=as*x%MOD;
        x=x*x%MOD,y>>=1;
    }return as;
}
int main(){
    n=read(),k=read();
    for(LL i=1;i<=n;i++)
        t[a[i]=read()]++,Mx=max(Mx,a[i]);
    pre[0]=1,inv[0]=1;
    for(LL i=1;i<=n;i++)pre[i]=(pre[i-1]*i)%MOD;
    inv[n]=QP(pre[n],MOD-2);
    for(LL i=n-1;i>=1;i--)inv[i]=(inv[i+1]*(i+1))%MOD;
    sort(a+1,a+n+1);
    Ans=1,a[0]=-0x3f3f3f3f;
    for(LL i=1,j=0;i<=n;i++){
        while(a[j]<a[i]-k)j++;
        Ans=Ans*(i-j+1)%MOD;
    }for(LL i=1;i<=Mx;i++)Ans=Ans*inv[t[i]]%MOD;
    cout<<Ans<<"\n";
    return 0;
}
```

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 2：ABC431F Almost Sorted 2

- 作者：Lotus_Land（UID 554616）
- 发布时间：2025-11-16 19:09
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/dozsxmte

## 题意

给定一个长度为 $N$ 的整数序列 $A=(A_1,A_2,\ldots,A_N)$ 以及一个正整数 $D$。

请求出通过重排 $A$ 能得到的所有整数序列 $B=(B_1, B_2, \ldots, B_N)$ 中，满足以下条件的序列个数，结果对 $998244353$ 取模。

- 对于所有的 $i\ (1\leq i\leq N-1)$，均满足 $B_{i+1}\geq B_i-D$。

## 分析

先考虑对 $A_i$ 排序，从大到小确定 $A_i$ 在排列中的位置，这里指的是确定相对位置，而不是 $A_i$ 在 $B$ 中具体排在第几个。

对于一个 $A_i$，它要么插在前面放过的在 $[A_i,A_i+D]$ 的数之后，要么放在第一个，否则后面放的数比它更小，不管怎么放都不可能使不符合要求的情况变成符合要求的情况。

所以设插入 $A_i$ 时已插入的 $\in [A_i,A_i+D]$ 的数有 $cnt_i$ 个，$A$ 中等于 $j$ 的数有 $c_j$ 个，$A$ 的值域为 $V$，答案为 $\frac{\prod_{i=1}^{N} (cnt_i+1)}{\prod_{j=1}^{V} c_j!}$。

```cpp
#include<bits/stdc++.h>
#define LL long long
using namespace std;
const int N=200005,mod=998244353;
LL qpow(LL a,int b) {
	LL res=1;
	while(b) {
		if(b&1)res=res*a%mod;
		a=a*a%mod;
		b>>=1;
	}
	return res;
}
int n,d,a[N],c[1000006];
LL ans=1,inv[N];
int main(){
	cin.tie(0)->sync_with_stdio(0);
	cin>>n>>d;
	for(int i=1;i<=n;i++){
		cin>>a[i];
		c[a[i]]++;
	}
	LL f=1;
	for(int i=1;i<=n;i++)(f*=i)%=mod;
	inv[n]=qpow(f,mod-2);
	for(int i=n-1;i>=0;i--){
		inv[i]=inv[i+1]*(i+1)%mod;
	}
	sort(a+1,a+1+n,greater<int>());
	for(int i=1;i<=n;i++){
		int l=1,r=i-1,pos=i;
		while(l<=r){
			int mid=(l+r)>>1;
			if(a[mid]<=a[i]+d){
				pos=mid;
				r=mid-1;
			}else {
				l=mid+1;
			}
		}
		(ans*=i-pos+1)%=mod;
	} 
	for(int i=1;i<=1000000;i++){
		(ans*=inv[c[i]])%=mod;
	}
	cout<<ans;
	return 0;
}

```

---

### 题解 3：题解：AT_abc431_f [ABC431F] Almost Sorted 2

- 作者：chenzefan（UID 1046121）
- 发布时间：2025-11-13 20:25
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/1u5txbqf

[题目传送门](https://www.luogu.com.cn/problem/AT_abc431_f)
## 思路
[双倍经验](https://www.luogu.com.cn/problem/P6522)

唯一的区别就是本题当 $A_i$ 相同时看做 $1$ 个答案。而另一题中原来 $A_i$ 值相同但位置不同被看做多个答案。

题目要求 $O(n)$ 或 $O(n \log n)$。由于 $N$ 没到 $10^6$，猜测为 $O(n \log n)$。

发现可以用**双指针**做。直接排序（注意是降序）。我们对于每一个 $r$，找到最远的 $l(l \ge r)$，使其满足条件，即 $A_l-d \le A_r$。该部分答案即为 $(r-l+1)$。答案求累乘。乘法原理证明。由于 $l$ 单调不降，则时间复杂度瓶颈在排序的 $O(n \log n)$。这样就搞定了双倍经验那题。

然后你的样例一错了……

你发现当 $A_i$ 相同时看做 $1$ 个答案。所以我们要除去每种值出现多的部分。考虑用 $\text{map}$ 记录 $A_i$ 元素出现次数。则不难发现，对于值 $x$，你需要除以掉 $\displaystyle\prod_{i=1}^{mp_x} i$。考虑费马小定理求逆元。

即原本答案为 $ans$，则现在的答案就是 $\frac{ans}{\displaystyle\prod_{x\in A}\displaystyle\prod_{i=1}^{mp_x} i}$。

总时间复杂度为 $O(n \log n)$。
## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=2e5+5;
const int mod=998244353;
int n,d,a[N],ans=1;
map <int,int> mp;
int qpow(int a,int b){
    int ans=1;
    while(b){
        if(b&1) ans=ans*a%mod;
        a=a*a%mod,b>>=1;
    }return ans;
}
signed main(){
	scanf("%lld%lld",&n,&d);
	for(int i=1;i<=n;i++) scanf("%lld",a+i),mp[a[i]]++;
	sort(a+1,a+n+1,greater<int>());
	for(int l=1,r=1;r<=n;r++){
		while(a[l]-d>a[r]) l++;
		ans=ans*(r-l+1)%mod;
	}
    for(auto i:mp)
		for(int j=1;j<=i.second;j++) ans=ans*qpow(j,mod-2)%mod;
	printf("%lld",ans);
	return 0;
}

```
撒花！

---

### 题解 4：题解：AT_abc431_f [ABC431F] Almost Sorted 2

- 作者：xixisuper（UID 580107）
- 发布时间：2025-11-11 21:24
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/pc9ug2jd

比较巧妙的数数题。

## 思路

一般的有限制类数列计数都是从两种方向考虑，一种是从左往右逐一确定值，另一种是从小到大逐一确定位置。对于这道题来说，我们考虑第二种计数方式。

先假设 $A$ 中元素没有重复的，并令其递增。设 $f_i$ 表示将 $A$ 的前 $i$ 小重排后得到的满足条件的数列有多少个。考虑把 $A_i$ 插入长为 $i-1$ 的满足条件的数列中。显然如果长为 $i-1$ 的数列不满足条件，则插入一个数一定不会使其变得满足条件，此时我们再来看一看限制：

$$
B_{i+1}\ge B_i-D
$$

由于排序后 $A_i$ 肯定大于所有前面的数，所以我们不需要考虑 $A_i$ 前面放的什么，只需要考虑 $A_i$ 后面放的什么。显然能够放在 $A_i$ 后面的数一定 $\in[A_i-D,A_i]$，或者干脆把 $A_i$ 放到最后，于是我们双指针一下找到 $A_i$ 前面有多少个这样的数，记为 $x$，则有：

$$
f_i=f_{i-1}\cdot (x+1)
$$

最后考虑去重，显然我们的算法区分了不同位置上的相同的数，对于一个出现了 $k$ 次的数，我们对答案乘上 $k!^{-1}$ 就结了。

时间复杂度 $O(n\log n)$。

[Submission.](https://atcoder.jp/contests/abc431/submissions/70806797)

---

### 题解 5：ABC431F

- 作者：XXh0919（UID 814145）
- 发布时间：2025-11-09 13:31
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/wi8rr48n

最近因为 CSP 爆炸心态崩了，没怎么写题解。现在好点了，就来写一篇吧。

### 题意

给定一个长度为 $n$ 的正整数序列 $A=\{A_1,A_2,A_3,...,A_n\}$ 和一个正整数 $d$，现在要求将序列 $A$ 重排变成 $B$，使其满足对于 $1\le i\le n-1$，都有 $B_{i+1}\ge B_i-d$，求这样的 $B$ 的数量。

### 解法

遇到这种题，首先将问题转化成填空空，然后再考虑解法。最常见的解法无非就是两种，一种是状压 dp，另一种就是计数。注意到 $n\le2\times10^5$，那么状压就不可能了，所以考虑计数。可以发现，将问题转化成填空后，原数组每个数的位置就与我们按照什么方式填空无关了，所以我们可以先将 $A$ 从小到大排序。

接着考虑限制条件，为了方便，我们把条件改成：对于 $2\le i\le n$，都有 $B_i\ge B_{i-1}-d$。这就启发我们可以找到当前位置 $i$ 之前满足条件的、距离 $i$ 最远的那个下标。由于数组有序，所以我们可以通过二分查找找到那个下标，记为 $j$。于是 $i$ 和 $j$ 一定满足条件：$A_i\ge A_j-d$。那么容易看出，在区间 $[j,i-1]$ 中的每一个 $k$，也一定满足 $A_i\ge A_k-d$。此时我们去填数，假设我们前 $i-1$ 个数已经填好了，那么 $A_i$ 能够填的位置就是这 $i-1$ 个数的间隙（就是两个数之间把它插进去），而这样的间隙一共有 $i-j+1$ 个，按照乘法原理，则这一部分的贡献就是把你算到的 $i-j+1$ 全部乘起来。

**但是**，题目没有保证 $A$ 是一个 $[1,n]$ 的排列，其中会有重复的数出现。而对于重复的数，比如样例 $(1,2,2,5)$，两个 $2$ 交换位置也只算一次，所以我们要将这部分重复的贡献叉出去。而这部分贡献其实就是所有数出现次数的阶乘的积（因为一个数假设出现 $s$ 次就会贡献 $s!$ 种方案，而它只算一次），所以我们就将第一部分的贡献除以这部分的就是答案了。

注意取模。

### Code

```cpp
#include <bits/stdc++.h>
#define loop(i,a,b) for(int i=(a);~i;i=(b))
#define eb emplace_back
#define pb push_back
#define print(x,c) write(x),putchar(c),flush()
using namespace std;
typedef long long ll;
constexpr int N = 2e5 + 15, mod = 998244353;

namespace FAST_IO {
#define IOSIZE 300000
    char ibuf[IOSIZE], obuf[IOSIZE], *p1 = ibuf, *p2 = ibuf, *p3 = obuf;
#define getchar() ((p1==p2)and(p2=(p1=ibuf)+fread(ibuf,1,IOSIZE,stdin),p1==p2)?(EOF):(*p1++))
#define putchar(x) ((p3==obuf+IOSIZE)&&(fwrite(obuf,p3-obuf,1,stdout),p3=obuf),*p3++=x)
#define isdigit(ch) (ch>47&&ch<58)
#define isspace(ch) (ch<33)
    template <typename T> inline void read (T &x) {	x = 0; T f = 1;char ch = getchar ();while (!isdigit (ch)) {if (ch == '-') f = -1; ch = getchar ();}while (isdigit (ch)) {x = (x << 1) + (x << 3) + (ch ^ '0'); ch = getchar ();} x *= f;}
	template <> inline void read (double &x) { x = 0; int f = 1;char ch = getchar ();while (!isdigit (ch)) { if (ch == '-') f = -1; ch = getchar ();} while (isdigit (ch)) x = x * 10 + (ch - '0'), ch = getchar ();if (ch == '.') {ch = getchar (); for (double t = 0.1; isdigit (ch); t *= 0.1) x += t * (ch - '0'), ch = getchar ();}x *= f;}
	inline bool read(char *s) { char ch; while (ch = getchar(), isspace(ch)); if (ch == EOF) return false; while (!isspace(ch)) *s++ = ch, ch = getchar(); *s = '\000'; return true; }
	template <typename T, typename ...Args> inline void read (T &x, Args &...args) {read(x); read(args...);}
	template <typename T> inline void write (T x) {	if (x < 0) putchar ('-'), x = -x; if (x > 9) write (x / 10); putchar (x % 10 + 48);}
	inline void write(char *x) { while (*x) putchar(*x++); }
	inline void write(const char *x) { while (*x) putchar(*x++); }
	inline void flush() { if (p3 != obuf) { fwrite(obuf, 1, p3 - obuf, stdout);p3 = obuf;}}
}
using namespace FAST_IO;

int n, d, maxx;
int a[N];
ll fac[N], inv[N];
int t[N * 10];

ll qpow (ll a, ll b) {
	ll ans = 1;
	while (b) {
		if (b & 1) ans = ans * a % mod;
		a = a * a % mod;
		b >>= 1;
	}
	return ans;
}

void init () {
	fac[0] = inv[0] = 1;
	for (int i = 1; i <= n + 10; ++ i) fac[i] = fac[i - 1] * i % mod;
	inv[n + 10] = qpow (fac[n + 10], mod - 2);
	for (int i = n + 9; i >= 0; -- i) inv[i] = inv[i + 1] * (i + 1) % mod;
}

int main () {
	read (n, d);
	init ();
	for (int i = 1; i <= n; ++ i) read (a[i]), t[a[i]] ++, maxx = max (maxx, a[i]);
	sort (a + 1, a + n + 1);
	ll ans = 1;
	for (int i = 2; i <= n; ++ i) {
		int id = lower_bound (a + 1, a + i + 1, a[i] - d) - a;
		ans = ans * (i - id + 1) % mod;
		
	}
	ll tmp = 1;
	for (int i = 0; i <= maxx; ++ i) {
		if (t[maxx] == 0) continue;
		tmp = tmp * fac[t[i]] % mod;
	}
	ans = ans * qpow (tmp, mod - 2) % mod;
	print (ans, '\n');
	return 0;
}

```

---

### 题解 6：题解：AT_abc431_f [ABC431F] Almost Sorted 2

- 作者：Rainsleep（UID 666796）
- 发布时间：2025-11-12 09:17
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/awtfc7dj

[cnblog](https://www.cnblogs.com/Rainsheep/p/19206153)

赛时只会 $O(n^2)$ 的做法，有点菜了。但是还是记录一下，如果假了请指正 qwq。

考虑 $x$ 后能接的点 $x_2$ 满足 $x - D \le x_2$ ，所以 $x_2$ 的范围就是 $[x - D, +\infty)$，直接暴力连边，注意到可能出现环，缩点之后有 $f_{u,k}$ 表示，到 $u$ 时 $B$ 序列长度为 $k$，转移简单，然后就是 $O(n^2)$ 的了，不过肯定是没法过的。

考虑找性质，首先考虑 $B$ 中相邻的 $v_i,v_{i-1}$，肯定有 $v_{i - 1} - D \le v_i$，所以 $v_{i - 1} \le v_i + D$。也就是，超过 $v_i + D$ 的值不能放在 $v_i$ 前，这启发我们排序之后按顺序插入。那么，我们每次插入一个 $v$ 的方案，实际上跟 $B$ 具体的样子没有关系，而只跟其中的数值有关系，因为我们升序插入，所以插在任意一个地方都满足 $v_{i - 1} + D \le v_i$，那么要满足 $v_i - D \le v_{i + 1}$ 的位置有 $\sum^{v_i - 1}_{x = v_i - D}c_x+1$（$c_x$ 表示 $x$ 的数量）个。(后面加一是因为可以放到序列末)

我们已经解决了没有重复元素时的问题，那么考虑当存在重复元素时，问题等价于要把 $c_x$ 个小球放到上述那些位置中，那么答案为：

$$\prod_{v=1}^{\max(A)}\binom{\sum_{i=v-D}^{v}c_i}{c_v}$$

代码很好写就不放了。（另外感谢管理大大耐心审了好几遍）

---

### 题解 7：题解：AT_abc431_f [ABC431F] Almost Sorted 2

- 作者：xiaoyin2011（UID 377258）
- 发布时间：2025-11-08 22:07
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/oa4j4m70

## AT_abc431_f [ABC431F] 几乎排序 2 题解

[题目链接](https://www.luogu.com.cn/problem/AT_abc431_f)

### 题目大意

给出 $N$ 个数的序列 $A$ 和 $D$。问多少种 $A$ 的排列能让 $A_i \ge A_{i - 1} - D$ 都成立。

答案对 $998244353$ 取模。

### 思路及实现

序列中可能有重复，不过类似与求可重集的排列数量，我们先不考虑它们。因为它们最后是等价的，结果除以它们每种出现的次数的阶乘即可。不再赘述。

对数列进行升序排序。

我们考虑已经处理了前 $i - 1$ 个元素，即将加入 $i$ 元素，现在，假设有 $j$ 个元素严格小于 $A_i - D$，则有 $i - j$ 个位置右侧紧邻的元素大于等于 $A_i - D$，则在这个位置加入 $A_i$ 不会导致错误。而最后一位之后也可以加入 $A_i$。可以保证，这样加入后不会导致原规则失效。

故通过双指针法维护每个最大 $j$ 的 $A_j < A_i - D$，然后统计 $i - j + 1$，并乘积。

### AC Code

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll mod = 998244353;
ll N, D, A[200005];
inline ll fpow(ll b, ll n)
{
	ll ans = 1;
	while (n != 0)
	{
		if (n % 2 == 1) ans *= b, ans %= mod;
		b *= b, b %= mod;
		n /= 2;
	}
	return ans;
}
inline ll inv(ll x)
{
	return fpow(x, mod - 2);
}
ll invfac[1000005];
inline void init()
{
	invfac[0] = 1;
	for (int i = 1; i <= 1000000; i++)
		invfac[i] = invfac[i - 1] * i % mod;
	invfac[1000000] = inv(invfac[1000000]);
	for (int i = 1000000; i >= 1; i--)
		invfac[i - 1] = invfac[i] * i % mod;
}
ll cnt[1000005], ans = 1;
int main()
{
	init();
	scanf("%lld%lld", &N, &D);
	for (int i = 1; i <= N; i++)
	{
		scanf("%lld", &A[i]);
		cnt[A[i]]++;
	}
	for (int i = 1; i <= 1000000; i++)
	{
		ans *= invfac[cnt[i]];
		ans %= mod;
	}
	sort(A + 1, A + N + 1);
	for (int i = 1, j = 1; i <= N; i++)
	{
		while (j < i && A[j] < A[i] - D)
			j++;
		ans *= (i - j + 1);
		ans %= mod;
	}
    printf("%lld\n", ans);
    return 0;
}
```

---

### 题解 8：[AT_abc431_f] [ABC431F] Almost Sorted 2 题解

- 作者：aeiouaoeiu（UID 475432）
- 发布时间：2025-11-14 21:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/p9zfh48z

条件就是在说，前一项最多比后一项大 $D$。

考虑从大到小地填数。设当前填到数值 $i$，$c_i$ 表示序列中有多少个 $i$，那么这些数只能插到当前序列的头部，或者满足 $x\le i+D$ 的 $x$ 后方。设 $s_i=s_{i-1}+c_i$ 即 $c$ 的前缀和，则可以插入的空数量为 $T=s_{i+D}-s_i+1$。

下面分析插入的方案数怎么计算。第一个被插入的 $i$ 有 $T$ 种方案，第二个在此基础上可以选择插入到第一个后方，有 $T+1$ 种方案，以此类推。由于每个 $i$ 完全相同，而前面却对 $i$ 钦定了顺序，所以最后还要除以 $c_i!$。推知方案数为 $\displaystyle\frac{T(T+1)\cdots(T+c_i-1)}{c_i!}=\frac{(T+c_i-1)!}{(T-1)!c_i!}=\binom{T+c_i-1}{c_i}=\binom{s_{i+D}-s_{i-1}}{c_i}$。

最终答案如下。

$$
\boxed{\prod_{i=1}^{10^6}\binom{s_{i+D}-s_{i-1}}{c_i}}
$$

计算组合数，设 $p=998244353$，可以先求出 $\text{frac}_i=(i\times\text{frac}_{i-1})\bmod p$ 表示 $i$ 的阶乘，然后费马小定理求出 $\text{inv}_{10^6}=(\text{frac}_{10^6})^{p-2}\bmod p=(\text{frac}_{10^6})^{-1}\bmod p$。然后递推 $\text{inv}_{i-1}=(i\times\text{inv}_i)\bmod p$，于是 $\displaystyle\binom{n}{m}=(\text{frac}_n\times\text{inv}_m\times\text{inv}_{n-m})\bmod p$。

::::info[code]
```cpp
#include<bits/stdc++.h>
#define pb emplace_back
#define mp make_pair
using namespace std;
typedef long long ll;
const ll maxn=1000007,p=998244353;
ll n,D,c[maxn],s[maxn],ans,frac[maxn],inv[maxn];
ll qpow(ll a,ll b){ll E=1; for(;b;b>>=1,a=a*a%p)if(b&1) E=E*a%p; return E;}
void init(void){
	frac[0]=1;
	for(ll i=1;i<maxn;i++) frac[i]=frac[i-1]*i%p;
	inv[maxn-1]=qpow(frac[maxn-1],p-2);
	for(ll i=maxn-1;i>=1;i--) inv[i-1]=inv[i]*i%p;
}
ll C(ll a,ll b){return (a<b||b<0)?0:frac[a]*inv[b]%p*inv[a-b]%p;}
int main(void){
	//freopen("data.in","r",stdin);
	//freopen("data.out","w",stdout);
	ios::sync_with_stdio(0),cin.tie(0);
	cin>>n>>D,init();
	for(ll i=1,x;i<=n;i++) cin>>x,c[x]++;
	for(ll i=1;i<maxn;i++) s[i]=s[i-1]+c[i];
	ans=1;
	for(ll i=maxn-1;i>=1;i--)if(c[i]) ans=ans*C(s[min(maxn-1,i+D)]-s[i-1],c[i])%p;
	cout<<ans<<"\n";
	return 0;
}
```
::::

---

### 题解 9：题解：AT_abc431_f [ABC431F] Almost Sorted 2

- 作者：lzdll（UID 925129）
- 发布时间：2025-11-12 20:08
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/53d8sp3i

先把数组排个序。现在前 $i-1$ 个数都填好了，要把 $a_i$ 填进去。考虑它能填在那些位置。显然它填的那个位置前边的元素是几无所谓，因为数组已经升序排了。然后考虑它后边的元素的方案数，我们找到最小的 $j$，使得 $a_j\ge a_i-d$，这个可以使用 `lower_bound` 实现。

然后这一位的方案数就是 $(i-j+1)$。

然后这样发现只有第一个样例过不了，原因是里面有重复的数字。假如一个数字重复出现了 $i$ 次，就会产生 $i!$ 次额外的方案，统计所以重复出现的次数的阶乘，最后乘上逆元即可。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int mod=998244353,N=200005;
int n,d,a[N],fac[N];
int ksm(int a,int b) {
	int res=1;
	while(b) {
		if(b&1) res=res*a%mod;
		a=a*a%mod;
		b>>=1;
	}
	return res;
}
signed main() {
	cin>>n>>d;
	for(int i=1; i<=n; ++i) cin>>a[i];
	sort(a+1,a+1+n);
	fac[0]=1;
	for(int i=1; i<=n; ++i) fac[i]=fac[i-1]*i%mod;
	int f=1,g=1;
	for(int i=1; i<=n; ++i) {
		int j=lower_bound(a+1,a+1+n,a[i]-d)-a;
		f=f*(i-j+1)%mod;
	}
	int nw=a[1],cnt=1;
	for(int i=2; i<=n; ++i) {
		if(a[i]!=nw) {
			nw=a[i];
			g=g*fac[cnt]%mod;
			cnt=1;
		} else ++cnt;
	}
	g=g*fac[cnt]%mod; 

	cout<<f*ksm(g,mod-2)%mod;
	return 0;
}
```

---

### 题解 10：题解：AT_abc432_f [ABC432F] Almost Sorted 2

- 作者：Union_Find（UID 958944）
- 发布时间：2025-11-09 18:48
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/6cu1i5ev

先说结论。将 $a_i$ 从小到大排序，设 $t_i$ 表示最大的 $j$ 满足 $a_j \le a_i + d$。答案就是 $\prod (t_i - i + 1)$ 然后除以数字出现次数的阶乘。

证明是简单的。我们先找出 $t_i$，那么对于 $a_i$ 来说，其前面的数字一定是 $a_{1,2, \cdots t_i}$ 里面的一个数，因为 $b_{i+1} \ge b_i - d$，所以 $b_i \le b_{i+1} + d$。然后把所有数字从大到小插入序列。当插入 $a_i$ 时，序列里面只有比 $a_i$ 大的数字，可以给 $a_i$ 选择的位置只有 $t_i - i + 1$ 个，因为序列里面只有 $a_{i+1,i+2,\cdots,n}$ 这些数。

然后注意到如果有数字相同，虽然插入顺序不一样，但是最后的序列是一样的，所以方案数要除以出现次数的阶乘，即排列数。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define ll long long
#define il inline
#define N 1000005
il int rd(){
	int s = 0, w = 1;
	char ch = getchar();
	for (;ch < '0' || ch > '9'; ch = getchar()) if (ch == '-') w = -1;
	for (;ch >= '0' && ch <= '9'; ch = getchar()) s = ((s << 1) + (s << 3) + ch - '0');
	return s * w;
}
const int P = 998244353;
int n, d, a[N], fact[N], cnt[N], ans = 1;
il int ksm(int x, int r){
	int ans = 1;
	for (; r; x = 1ll * x * x % P, r >>= 1) if (r & 1) ans = 1ll * ans * x % P;
	return ans;
}
signed main(){
	n = rd(), d = rd(), fact[0] = 1;
	for (int i = 1; i <= n; i++) a[i] = rd(), cnt[a[i]]++;
	for (int i = 1; i <= n; i++) fact[i] = 1ll * fact[i - 1] * i % P;
	sort (a + 1, a + n + 1);
	for (int i = 1, j = 1; i <= n; i++){
		for (; j < n && a[j + 1] <= a[i] + d; j++);
		ans = 1ll * ans * (j - i + 1) % P;
	}
	for (int i = 1; i <= 1000000; i++) ans = 1ll * ans * ksm(fact[cnt[i]], P - 2) % P;
	printf ("%d\n", ans);
	return 0;
}

```

---

### 题解 11：题解：AT_abc431_f [ABC431F] Almost Sorted 2

- 作者：cheng2010（UID 1045879）
- 发布时间：2025-11-11 18:57
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/kvpooyvr

赛时一眼秒了，开心。

对于某个点 $a_i$，找到可以排在它前边的 $a_j$ 的数量，记为 $s_i$，这个是好求的，然后根据乘法原理，答案就是 $\prod s_i$。

对吗？不对，因为相同的会算重，故答案就是 $\dfrac{\prod  s_i}{\prod cnt_i!}$，其中 $cnt_x$ 为 $x$ 出现的次数。

于是代码有手就能写。

:::info[code]

```cpp

#include<bits/stdc++.h>
#define int long long
using namespace std;
const int Mod=998244353;
const int N=1e6+7;
int a[N];
int fac[N];
int inv[N];
inline int ks(int a,int b)
{
	int res=1;
	while(b)
	{
		if(b&1)res=res*a%Mod;
		a=a*a%Mod;
		b>>=1;
	}
	return res;
}
int cnt[N];
int n,d;
signed main()
{
	fac[0]=1;
	for(int i=1;i<N;i++)fac[i]=fac[i-1]*i%Mod;
	inv[N-1]=ks(fac[N-1],Mod-2);
	for(int i=N-1;i;i--)inv[i-1]=inv[i]*i%Mod;
	scanf("%lld %lld",&n,&d);
	for(int i=1;i<=n;i++)scanf("%lld",&a[i]),cnt[a[i]]++;
	sort(a+1,a+n+1);
	int ans=1;
	for(int i=1;i<=n;i++)
	{
		int p=lower_bound(a+1,a+1+n,a[i]-d)-a;
		int res=i-p+1;
		ans=ans*res%Mod;
	}
	for(int i=1;i<N;i++)
	{
		ans=ans*inv[cnt[i]]%Mod;
	}
	printf("%lld\n",ans);
}
```

:::

---

### 题解 12：题解：AT_abc431_f [ABC431F] Almost Sorted 2

- 作者：WuMin4（UID 766913）
- 发布时间：2025-11-11 11:45
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/zzaq1s7f

笑点解析：E 花了 $45$ 分钟，F 花了 $5$ 分钟。

## 思路

考虑对每个 $B_i$ 求出有多少数不能在它的下一位，即求出满足 $B_j<B_i-D$ 的 $j$ 的数量。这部分可以将 $B$ 排序后使用指针求解。

假设有 $c_i$ 个数不能放在 $B_i$ 的后面，那么它们只能放在 $B_i$ 的前面，也就是 $B_i$ 只能放在位置 $[c_i+1,n]$ 上。

然后就是经典问题了。将 $B_i$ 按照区间大小从小到大（$c_i$ 从大到小）排序，则放置 $B_i$ 时前 $i-1$ 个数一定都在该区间内，也就是还剩下 $(n-c_i)-(i-1)$ 个空位可以放 $B_i$。根据单调性可以发现 $c_i$ 从大到小排序实际上就是 $B_i$ 从大到小排序，不会出现不合法的数提前被放置的情况。于是最后的方案数即为 $\prod_{i=1}^n (n-c_i-i-1)$。

由于可能会有重复的 $B_i$，所以答案会多算。我们可以使用类似多重集的排列数的处理方法，假设 $x$ 在 $B$ 中出现了 $cnt_x$ 次，则最后答案要乘上 $\frac{1}{cnt_x!}$。

## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int md=998244353;
int fpow(int x,int y,int p){
	int res=1;
	while(y){
		if(y&1) res=(res*x)%p;
		x=(x*x)%p,y>>=1;
	}
	return res;
}
int n,d,a[200005],c[200005],fp[200005],cnt[1000005],ans=1;
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(nullptr),cout.tie(nullptr);
	cin>>n>>d;
	fp[0]=1;
	for(int i=1;i<=n;i++)
		fp[i]=fp[i-1]*i%md;
	for(int i=1;i<=n;i++)
		cin>>a[i],cnt[a[i]]++;
	sort(a+1,a+1+n);
	int r=1;
	for(int i=1;i<=n;i++){
		while(r<=n&&a[r]-a[i]<-d) r++;
		c[i]=r-1;
	}
	sort(c+1,c+1+n,greater<int>());
	for(int i=1;i<=n;i++)
		ans=(ans*(n-c[i]-i-1))%md;
	for(int i=1;i<=1000000;i++)
		if(cnt[i])
			ans=(ans*fpow(fp[cnt[i]],md-2,md))%md;
	cout<<ans;
	return 0;
}
```

---

### 题解 13：题解：AT_abc431_f [ABC431F] Almost Sorted 2

- 作者：yinpeichu2021（UID 557463）
- 发布时间：2025-11-11 11:34
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/xie6d7gy

[题目链接](https://www.luogu.com.cn/problem/AT_abc431_f)

## 思路

实际上这题类似于排列计数，考虑两个经典方向：按位置填数、按数值填数。按位置填数发现限制很多，感觉上就不好做到 $\mathcal O(n^2)$ 以内，考虑另一个思路。按数值填数，若此时填入的数为 $x$，考虑对其的限制，就是不能最终填在 $a<x-D$ 的前一个。若 $x$ 不能在最终填在 $a$ 前，那么 $y>x$ 必定也不能，所以若从小到大填，就不用考虑“此时不满足条件，但是之后插入一数到中间就合法了”的情况了。

考虑具体计算，令 $cnt_i$ 表示等于 $i$ 的数的个数，$pre_i$ 表示 $\le i$ 的数的个数，那么填入数 $x$ 的方案数就是 $S(cnt_x,pre_{x-1}+1-pre_{x-D-1})$，其中 $S(n,m)$ 表示将 $n$ 拆分成 $m$ 个非负整数的方案数，这里对应着将 $n$ 个数放入 $m$ 个空位中，可以放多个，也可以不放，其值等于 $\dbinom{n+m-1}{m-1}$，容易推导得到。

## Code

```cpp
#include<bits/stdc++.h>
#define eps 1e-6
#define inf 0x3f3f3f3f
#define INF 0x3f3f3f3f3f3f3f3f
using namespace std;
mt19937_64 rng(chrono::steady_clock::now().time_since_epoch().count());
typedef long long LL;
typedef long double LD;
typedef unsigned long long ULL;
typedef pair<int,int> pii;
#define fi first
#define se second
#define MOD 998244353
namespace Math{
	template<const int mod>struct modint{
		int val;
		static int norm(const int&x){return x<0?x+mod:x;}
		static constexpr int get_mod(){return mod;}
		bool operator!(){return !val;}
		bool operator<(const modint&o){return val<o.val;}
		bool operator>(const modint&o){return val>o.val;}
		bool operator<=(const modint&o){return val<=o.val;}
		bool operator>=(const modint&o){return val>=o.val;}
		bool operator==(const modint&o){return val==o.val;}
		bool operator!=(const modint&o){return val!=o.val;}
		modint():val(0){}
		modint(const LL &o):val(norm(o%mod)){}
		modint inv()const{return ksm(*this,mod-2);}
		modint operator+()const{return val;}
		modint operator-()const{return norm(-val);}
		modint&operator++(){return ++val==mod?val=0:val,*this;}
		modint operator++(int){modint t=*this;++val==mod?0:val;return t;}
		modint&operator--(){return val?val--:val=mod-1,*this;}
		modint operator--(int){modint t=*this;val?val--:val=mod-1;return t;}
		modint&operator+=(const modint&o){return val=val+o.val>=mod?val+o.val-mod:val+o.val,*this;}
		modint&operator-=(const modint&o){return val=val-o.val<0?val-o.val+mod:val-o.val,*this;}
		modint&operator*=(const modint&o){return val=1ll*val*o.val%mod,*this;}
		modint&operator/=(modint o){return val=1ll*val*o.inv().val%mod,*this;}
		modint operator+(const modint&o){return modint(*this)+=o;}
		modint operator-(const modint&o){return modint(*this)-=o;}
		modint operator*(const modint&o){return modint(*this)*=o;}
		modint operator/(const modint&o){return modint(*this)/=o;}
		template<typename T>modint friend ksm(modint a,T b){
			if(b<0)return ksm(a,-b).inv();
			modint res(1);
			for(;b;a*=a,b>>=1)if(b&1)res*=a;
			return res;
		}
		using is=std::istream;using os=std::ostream;
		friend is&operator>>(is&i,modint&a){LL v;return i>>v,a.val=norm(v%mod),i;}
		friend os&operator<<(os&o,const modint&a){return o<<a.val;}
		template<typename T>friend modint operator+(T a,modint b){return b+a;}
		template<typename T>friend modint operator-(T a,modint b){return -b+a;}
		template<typename T>friend modint operator*(T a,modint b){return b*a;}
		template<typename T>friend modint operator/(T a,modint b){return b.inv()*a;}
		template<typename T>operator T(){return T(val);}
	};
	using Mint998=modint<998244353>;
	using Mint107=modint<1000000007>;
	template<typename T>struct Comb{
		vector<T>fc,fci,_inv;
		void Init(int N){
			fc.resize(N+1),fci.resize(N+1),_inv.resize(N+1);
			fc[0]=1;for(int i=1;i<=N;i++)fc[i]=fc[i-1]*i;
			fci[N]=fc[N].inv();
			for(int i=N-1;i>=0;i--)fci[i]=fci[i+1]*(i+1),_inv[i+1]=fci[i+1]*fc[i];
		}
		T C(int n,int m){
			if(n<m||n<0||m<0)return 0;
			return fc[n]*fci[m]*fci[n-m];
		}
	};
}
#undef MOD
#define MOD 998244353
using Mint=Math::Mint998;
Math::Comb<Mint>Z;
// Note: use Z._inv[x] for inv when x is small
#define MAXN 1000005
int n,d,a[MAXN],cnt[MAXN],pre[MAXN];
Mint S(int n,int m){
	return Z.C(n+m-1,m-1);
}
signed main(){
	cin>>n>>d;
	Z.Init(n*2+6);
	for(int i=1;i<=n;i++)cin>>a[i],cnt[a[i]]++;
	for(int i=1;i<=1000000;i++)pre[i]=pre[i-1]+cnt[i];
	Mint ans=1;
	for(int i=1;i<=1000000;i++)if(cnt[i])
  	ans*=S(cnt[i],pre[i-1]+1-pre[max(0,i-d-1)]);
	cout<<ans;
	
	return 0;
}
```

---

### 题解 14：AT_abc431_f

- 作者：Expert_Dream（UID 768530）
- 发布时间：2025-11-09 15:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fzlpr57k

赛时竟然没想到。

很巧妙的方式。Dp 的方式是插入。

考虑以 $B$ 从小到大插入。并且设 $cnt_i$ 为值 $i$ 在 $B$ 中出现次数。

若每次插入 $B_i$。

则显然 $B_{i-1} - D \le B_i$ 必然成立。

考虑选 $B_i - D \le B_{i+1}$ 的数量。

其数量为 $\sum_{j = B_i-D} ^ {B_i} cnt_j$。即 $B_i$ 可以插入的空位。

答案为 $\sum_i \dbinom{\sum_{j = B_i-D} ^ {B_i} cnt_j}{cnt_{B_i}}$。

对桶做一个前缀和即可。

```cpp
int n,d;
int cnt[M];
int f[N];
void solve(){
    cin >> n >> d;
	For(i,1,n) cnt[read()]++;
	For(i,0,1e6) f[i] = f[i-1] + cnt[i];
	int ans = 1;
	For(i,0,1000000){
		if(lucas(f[i] - f[max(0ll,i-d-1)],cnt[i],mod) > 1){
			ans *= lucas(f[i] - f[max(0ll,i-d-1)],cnt[i],mod)  % mod;
			ans %= mod;
		}
	}cout << ans << endl;
}

```

---

### 题解 15：题解：AT_abc431_f [ABC431F] Almost Sorted 2

- 作者：xxr___（UID 929151）
- 发布时间：2025-11-14 10:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lops8qkg

考虑连续段 dp。

按照 $a_i$ 排序，从小到大加入，每次加入的 $a_i$ 不能放在之前的 $a_j$，满足 $a_i > a_j + D$，由于有相同的数，相同的数之间互相交换算是一种方案，所以考虑在之前所有合法的 $a_i \leq a_j + D$ 的 $j$ 前面插入 $cnt_i$ 个 $i$，当然每个 $j$ 前面可以不插入，当前也可以把数插入到最后一个位置，如果按照连续段 dp 的说法相当于新开一个段，设之前有 $x$ 个满足条件的 $j$，那么就相当于求不定方程 $\sum_{i = 1} ^ {x + 1} z_i = cnt_i,z_i \ge 0$，插板法即可，答案为：
$$\binom{cnt_i + x + 1 - 1}{x + 1 - 1} = \binom{cnt_i + x}{x}$$
根据乘法原理，所有这个式子乘起来就是答案。

:::success[代码]
```cpp
#include <bits/stdc++.h>

#define int long long

constexpr int N = 2e6 + 5,mod = 998244353;

inline int ksm(int x,int y){
	int ans = 1;
	while(y){
		if(y & 1) ans = ans * x % mod;
		x = x * x % mod;
		y >>= 1;
	}
	return ans;
}
int cnt[N],fac[N],ifac[N],sum[N];

inline int C(int x,int y){
	if(x < y) return 0;
	return fac[x] * ifac[y] % mod * ifac[x - y] % mod;
}
signed main(){
	std::ios::sync_with_stdio(false);
	std::cin.tie(nullptr);
	int n,d;
	std::cin >> n >> d;
	for(int i = 1; i <= n; ++ i){
		int x;
		std::cin >> x;
		++ cnt[x];
	}
	fac[0] = ifac[0] = 1;
	for(int i = 1; i < N; ++ i) fac[i] = fac[i - 1] * i % mod;
	ifac[N - 1] = ksm(fac[N - 1],mod - 2);
	for(int i = N - 2; i >= 1; -- i){
		ifac[i] = ifac[i + 1] * (i + 1) % mod; 
	}
	int mul = 1;
	for(int i = 1; i < N; ++ i){
		sum[i] = sum[i - 1] + cnt[i];
		int count = 0;
		if(i <= d) count = sum[i - 1];
		else count = sum[i - 1] - sum[i - d - 1];
		if(cnt[i]){
//			std::cout << count + cnt[i] << ' ' << cnt[i] - 1 << '\n';
			mul = mul * C(count + 1 + cnt[i] - 1,count) % mod;
//			std::cout << mul << '\n';
		}
	}
	std::cout << mul;
	return 0;
}
```
:::

---

### 题解 16：AT_abc431_f 题解

- 作者：YangRuibin（UID 930037）
- 发布时间：2025-11-08 21:32
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qls0c7oj

# 性质与联想

首先观察到随着数值的增大，可选的最小值也随之增大，因此考虑按数值从小到大填数。

由于直接枚举填的具体位置代价太大，我们考虑当前这些数的相对关系：即新填一个数可以插入到哪些数前面（或序列末尾）。

进一步观察到：若一个位置**前**不能插入值为 $i$ 的数，则值比 $i$ 大的数都不能插入到此处。因此一个不合法的子序列在后续一定**不可能**变得合法。这就使得我们**每一步**都需要保证题目的限制成立。这一点是我们能够递推求解的根本保证。

# 思路整合

因为我们按值从小到大填数，所以原有的比它小的数都已被填上，我们可以通过值域前缀和预处理，快速得到有几个可行位置，记为 $cnt$。又因为值相同的数没有顺序之分，我们考虑一次性计算方案。记值为 $i$ 的数有 $num_i$ 个。

对于 $i$，可利用隔板法求得方案数为：$ans_i = \binom{cnt+num_i-1}{cnt-1}$。所有 $ans_i$ 相乘即可得到最终答案。

# 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int N=2e5+5,M=1e6,mod=998244353;
int n,d,fac[N],fni[N],st[M+5],sum[M+5],f[M+5];
int qpow(int x,int y)
{
	int ret=1;
	while(y)
	{
		if(y&1)ret*=x,ret%=mod;
		x*=x,x%=mod,y>>=1;
	}
	return ret;
}
int C(int x,int y)
{
	if(x<y||y<0)return 0;
	return fac[x]*fni[y]%mod*fni[x-y]%mod;
}
signed main()
{
	scanf("%lld%lld",&n,&d);
	fac[0]=fni[0]=1;
	for(int i=1;i<=n;i++)fac[i]=fac[i-1]*i%mod,fni[i]=qpow(fac[i],mod-2);
	for(int i=1,x;i<=n;i++)
		scanf("%lld",&x),++st[x];
	for(int i=1;i<=M;i++)sum[i]=sum[i-1]+st[i];
	f[0]=1;
	for(int i=1;i<=M;i++)
	{
		int cnt=sum[i-1]-sum[max(0ll,i-d-1)]+1;
		f[i]=f[i-1]*C(cnt+st[i]-1,cnt-1)%mod;
	}
	printf("%lld",f[M]);
	return 0;
}
```

---

### 题解 17：题解：AT_abc431_f [ABC431F] Almost Sorted 2

- 作者：XiaoZi_qwq（UID 527070）
- 发布时间：2025-11-11 16:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ot5dg9tp

因为限制条件类似偏序，所以我们先给 $A$ 升序排序。

我们考虑在排序后，$A_i$ 在答案序列中的前一个数，一定来自于 $A$ 中的一个前缀（因为它的值在 $[1,A_i+D]$），那么我们可以对每一个 $i$ 求出它在答案序列里的前一个数的下标范围的右端点，记为 $r_i$。因为 $A_i$ 不降，所以 $r_i$ 也不降。

如果加上“$A$ 中元素互不相同”这个限制，那么就是很经典的容斥模型：在一个棋盘上摆 $n$ 个车，且第 $i$ 个车只能放在前 $r_i$ 行（$r_i$ 递增），求存在多少种摆放方法使得所有车互不攻击。

我们记 $f_i$ 为放到第 $i$ 个车时的合法方案数。因为可以限制第 $i$ 个车的摆放位置的车都在 $i$ 前面就已经放好了，所以我们一共只有 $i-1$ 行是不能放的（前面已经放过了），因此有转移方程 $f_i=f_{i-1} \times (r_i-i+1)$。

那么回到这道题，我们只是有重复元素，可以视为每一列可能要摆多个车，且在同列内的车不互相攻击。我们记之前一共摆了 $num$ 个车，且当前列要摆 $cnt_i$ 辆车,那么转移方程就是：$f_i=f_{i-1} \times \binom{r_i-num}{cnt_i}$。

时间复杂度为 $O(n \log n)$。

[AC code](https://atcoder.jp/contests/abc431/submissions/70796612)

---

### 题解 18：题解：abc431_f

- 作者：ZnPdCo（UID 560700）
- 发布时间：2025-11-09 08:44
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/5lniyvqu

先将相同的数看作不同的，最后除去每种数出现次数的阶乘即可。

这种两两相邻之间的二元关系可以考虑套路地进行容斥，即将 $B_{i}-D\le B_{i+1}$ 容斥为 $B_{i}-D>B_{i+1}$ 或者无要求。

这相当于将 $A$ 数组分为 $j$ 组，使得每组内相邻两个数的差值 $>D$，贡献就是 $(-1)^{n-j}$。

将 $A$ 数组从大到小排序，设计 dp $f_{i,j}$ 表示考虑前 $i$ 大的数，前面总共分为了 $j$ 组。每次考虑第 $i$ 大的数，那么假设我们可以计算出有 $k$ 个组的最后一个数 $>A_i+D$，那么将这个数插入组的方案就是 $k$；或者说我们也可以为这个数单分一组，方案是 $j+1$，因为我们可以随意排列这个组的位置。

此时，我们考虑怎么计算 $k$，不难发现对于一个固定的 $i,j$，$k$ 也是固定的。具体来说，我们从 $f_{i-1,j}$ 转移到 $f_{i,*}$ 时，我们前面总共有 $i-1$ 个数，而因为有 $j$ 组，每组的第一个数是不需要前面有一个 $>A_i+D$ 的前驱数的，所以有 $i-1-j$ 个数需要它前面有一个 $>A_i+D$ 的前驱数。

我们通过双指针计算出一个最大的 $t$ 满足 $A_t-D>A_i$，显然前面 $t$ 个数是可以作为前驱数，而前面已经用了 $i-1-j$ 个，所以还有 $t-i+1+j$ 个可用。所以 $k=t-i+1+j$。

当然你可能会觉得这里不一定能够恰好匹配，如果这 $t$ 个数都在后面，而需要匹配前驱数的数都在前面，这里不一定能算出正确的结果——但这是不重要的，出现这种情况时必然有 $f_{i-1,j}=0$，因为这里不能恰好匹配，必然前面也不能匹配。不能恰好匹配的时候，必然有一个时刻算出了 $k=0$，使得后面的结果都是 $0$，从而错误的转移不生效。所以转移正确与否都不影响我们的答案。

所以 dp 的转移自然而然出来了：
$$
\begin{aligned}
f_{i,j}&\gets f_{i-1,j}\times (t-i+j+1)\\
f_{i,j+1}&\gets f_{i-1,j}\times (j+1)\\
\end{aligned}
$$
最后的答案是：
$$
\sum_{j}(-1)^{n-j}f_{n,j}
$$
我们做到了 $O(n^2)$，能更优吗？

考虑将 $f_{i,*}$ 写成生成函数 $F_i(x)=\sum_j f_{i,j}x^j$。那么最后的答案就是 $F_n(-1)$。

考虑转移的具体过程，这里以第一个转移为例：
$$
\begin{aligned}
f_{i,j}&\gets f_{i-1,j}\times (t-i+j+1)\\
f_{i,j}&\gets f_{i-1,j}\times (t-i+1)+f_{i-1,j}\times j\\
\end{aligned}
$$
其中，前面的 $f_{i-1,j}\times (t-i+1)$ 相当于 $(t-i+1)F_{i-1}(x)$，而后面的 $f_{i-1,j}\times j$ 相当于 $xF'_{i-1}(x)$。

下面那条式子则是：
$$
\begin{aligned}
f_{i,j+1}&\gets f_{i-1,j}\times (j+1)\\
f_{i,j+1}&\gets f_{i-1,j}+f_{i-1,j}\times j\\
\end{aligned}
$$
也就是：
$$
x(F_{i-1}(x)+xF'_{i-1}(x))
$$
合起来就是：
$$
F_i(x)=(t-i+1+x)F_{i-1}(x)+x(1+x)F'_{i-1}(x)
$$
因为我们最后要求的是 $x=-1$ 的结果，将 $-1$ 代入后，导数那一项就消失了：
$$
F_i(-1)=(t-i)F_{i-1}(-1)
$$
此时我们得到了非常优美的转移式，直接 $O(n)$ 递推即可。

---

