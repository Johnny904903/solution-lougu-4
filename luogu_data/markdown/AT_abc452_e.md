# AT_abc452_e [ABC452E] You WILL Like Sigma Problem

- 难度：提高+/省选−（difficulty=4）
- 标签：数学, 前缀和
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc452_e

## 题目描述

你今天的幸运希腊字母是 sigma。解决这个用到了两次 sigma 的问题，好运一定会降临你身上。

给定一个长度为 $N$ 的正整数序列 $A = (A_1, \cdots, A_N)$ 和一个长度为 $M$ 的正整数序列 $B = (B_1, \cdots, B_M)$。

请计算并输出如下表达式的值（对 $998244353$ 取模）：

$$
\sum_{i=1}^{N} \sum_{j=1}^{M} A_i \cdot B_j \cdot (i \bmod j)
$$

## 输入格式

输入从标准输入读取，格式如下：

$N$   $M$   $A_1$   $A_2$   $\cdots$   $A_N$   $B_1$   $B_2$   $\cdots$   $B_M$

## 输出格式

输出一行一个整数，表示答案。

## 样例

### 样例输入 #1

```text
6 4
1 6 9 2 3 1
1 10 3 7
```

### 样例输出 #1

```text
508
```

### 样例输入 #2

```text
20 20
36625 195265 98908 111868 111868 47382 147644 472464 472464 416653 111868 195265 327972 327972 262769 75439 381156 451275 36625 195265
327972 111868 416653 177330 340019 262769 47382 262769 47382 340019 47382 262769 327972 327972 359676 381156 327972 36625 451275 381156
```

### 样例输出 #2

```text
58141644
```

## 提示

### 样例说明 1

如下 $24$ 个数的和为 $508$。

- $A_1 \cdot B_1 \cdot (1 \bmod 1) = 1 \cdot 1 \cdot 0 = 0$
- $A_1 \cdot B_2 \cdot (1 \bmod 2) = 1 \cdot 10 \cdot 1 = 10$
- $A_1 \cdot B_3 \cdot (1 \bmod 3) = 1 \cdot 3 \cdot 1 = 3$
- $A_1 \cdot B_4 \cdot (1 \bmod 4) = 1 \cdot 7 \cdot 1 = 7$
- $A_2 \cdot B_1 \cdot (2 \bmod 1) = 6 \cdot 1 \cdot 0 = 0$
- $A_2 \cdot B_2 \cdot (2 \bmod 2) = 6 \cdot 10 \cdot 0 = 0$
- $A_2 \cdot B_3 \cdot (2 \bmod 3) = 6 \cdot 3 \cdot 2 = 36$
- $A_2 \cdot B_4 \cdot (2 \bmod 4) = 6 \cdot 7 \cdot 2 = 84$
- $A_3 \cdot B_1 \cdot (3 \bmod 1) = 9 \cdot 1 \cdot 0 = 0$
- $A_3 \cdot B_2 \cdot (3 \bmod 2) = 9 \cdot 10 \cdot 1 = 90$
- $A_3 \cdot B_3 \cdot (3 \bmod 3) = 9 \cdot 3 \cdot 0 = 0$
- $A_3 \cdot B_4 \cdot (3 \bmod 4) = 9 \cdot 7 \cdot 3 = 189$
- $A_4 \cdot B_1 \cdot (4 \bmod 1) = 2 \cdot 1 \cdot 0 = 0$
- $A_4 \cdot B_2 \cdot (4 \bmod 2) = 2 \cdot 10 \cdot 0 = 0$
- $A_4 \cdot B_3 \cdot (4 \bmod 3) = 2 \cdot 3 \cdot 1 = 6$
- $A_4 \cdot B_4 \cdot (4 \bmod 4) = 2 \cdot 7 \cdot 0 = 0$
- $A_5 \cdot B_1 \cdot (5 \bmod 1) = 3 \cdot 1 \cdot 0 = 0$
- $A_5 \cdot B_2 \cdot (5 \bmod 2) = 3 \cdot 10 \cdot 1 = 30$
- $A_5 \cdot B_3 \cdot (5 \bmod 3) = 3 \cdot 3 \cdot 2 = 18$
- $A_5 \cdot B_4 \cdot (5 \bmod 4) = 3 \cdot 7 \cdot 1 = 21$
- $A_6 \cdot B_1 \cdot (6 \bmod 1) = 1 \cdot 1 \cdot 0 = 0$
- $A_6 \cdot B_2 \cdot (6 \bmod 2) = 1 \cdot 10 \cdot 0 = 0$
- $A_6 \cdot B_3 \cdot (6 \bmod 3) = 1 \cdot 3 \cdot 0 = 0$
- $A_6 \cdot B_4 \cdot (6 \bmod 4) = 1 \cdot 7 \cdot 2 = 14$

### 数据范围

- $1 \leq N, M \leq 5 \times 10^5$
- $1 \leq A_i, B_j \leq 5 \times 10^5$
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 21 篇，已抓取 21 篇）

### 题解 1：ABC452E

- 作者：XXh0919（UID 814145）
- 发布时间：2026-04-05 07:45
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/4ok5ygkf

说实话，这题的式子还是非常好推的。

## 题意
给你一个长度为 $n$ 的序列 $A$ 和 长度为 $m$ 的序列 $B$，求 $\sum_{i=1}^n\sum_{j=1}^m A_i\cdot B_j\cdot(i\bmod j)$。

## 解法
~~AT 我喜欢你出这么简单的式子题。~~

首先容易发现 $A_i$ 和 $B_j$ 只单独和 $i$，$j$ 有关，所以我们先将式子变成

$$
\sum_{i=1}^n A_i\sum_{j=1}^m B_j\cdot(i\bmod j)
$$

注意到 $i\bmod j$ 非常烦人，考虑她的另一种形式 $i\bmod j=i-j\cdot\left\lfloor\frac{i}{j}\right\rfloor$，那么原式就等于

$$
\sum_{i=1}^n A_i\sum_{j=1}^m B_j\cdot\left(i-j\cdot\left\lfloor\frac{i}{j}\right\rfloor\right)
$$

乘法分配律得

$$
\sum_{i=1}^n i\cdot A_i\sum_{j=1}^m B_j- \sum_{i=1}^n A_i\sum_{j=1}^m  j\cdot B_j\cdot\left\lfloor\frac{i}{j}\right\rfloor
$$

前面那一部分是好处理的，只需要前缀和维护。而敏感的人看到后面那坨式子就会启动整除分块。但是很遗憾，$1\le n,m\le 5\times10^5$，整除分块会 TLE。所以考虑另一种容易想到的方法——枚举倍数。显然可以枚举 $j\in[1,m]$，然后找到 $i=j\cdot k\le n$ 的每一个 $i$，此时每一层循环最多 $\left\lfloor\frac{n}{k}\right\rfloor$ 次。而由于这一部分余数相同，所以就将她们一起计算。

注意到上面的是一个调和数，所以总时间复杂度 $O(n\log n)$，可以通过。

由于代码过长，所以给出 [AC 记录](https://atcoder.jp/contests/abc452/submissions/74676781)（代码里的求和顺序好像和我这里写的不太一样，不过大差不差）。

---

### 题解 2：题解：AT_abc452_e [ABC452E] You WILL Like Sigma Problem

- 作者：Hsl_Beat（UID 816987）
- 发布时间：2026-04-04 22:52
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/jpvkdsh9

是不是比 F 难。

然后你们写数论分块干啥。

首先把式子里 $A_i$ 提出来。

$$
\displaystyle \sum_{i=1}^{N} A_i \sum_{j=1}^{M} B_j \times (i \bmod j)
$$

注意到每次 $i$ 加上 $1$ 之后式子右边的 $ \sum_{j=1}^{M} B_j \times (i \bmod j)$ 很容易可以通过上一个状态转移过来，具体来说就是 所有 $i + 1$ 的因数 $B_i$ 的贡献都会是 $0$，剩下的都会系数增加 $1$，又发现 $N$ 很小，所以可以预处理每个 $i$ 的因数，两秒轻松能过，然后一个一个推每个 $B_i$ 的贡献，具体实现可以看代码。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int mod = 998244353;
vector<int> d[500005];
void init(int n)
{
    for (int i = 1; i <= n; i++) {
        for (int j = i; j <= n; j += i) {
            d[j].push_back(i);
        }
    }
}
signed main()
{
    int n, m;
    cin >> n >> m;
    vector<int> a(n + 1), b(m + 1);
    for (int i = 1; i <= n; i++) {
        cin >> a[i];
    }
    int cnt1 = 0, cnt2 = 0;
    for (int i = 1; i <= m; i++) {
        cin >> b[i];
        cnt2 = (cnt2 + b[i]) % mod;
    }
    init(n);
    int ans = 0;
    for (int i = 1; i <= n; i++) {
        cnt1 = (cnt1 + cnt2 + mod) % mod; // 先假设全部系数都加上了1
        for (int j = 0; j < d[i].size(); j++) {
            if (d[i][j] > m) {
                continue;
            }
            cnt1 = (cnt1 - (d[i][j] * b[d[i][j]]) % mod + mod) % mod; // 去掉变成0的
        }
        ans = (ans + a[i] * cnt1) % mod;
    }
    cout << ans;
    return 0;
}
```

---

### 题解 3：ABC452E：原来是我们最喜欢的数学题！

- 作者：Pure_ManaWing（UID 1073476）
- 发布时间：2026-04-05 08:00
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/rwbtdz38

一眼整除分块吧，但最后为啥又不是了。

把原式的 $i\bmod j$ 换掉，得

$$\sum_{i=1}^{n}\sum_{j=1}^{m}A_i\times B_j\times (i-j\times \lfloor\frac{i}{j}\rfloor)$$

乘法分配律拆括号，得

$$\sum_{i=1}^n\sum_{j=1}^{m} (A_i\times B_j\times i)-\sum_{i=1}^n\sum_{j=1}^{m} (A_i\times B_j\times j\times \lfloor\frac{i}{j}\rfloor)$$

这里我们想把 $A_i\times B_i$ 拆掉。前面这个双重求和我们注意到其实有一个引理可以去掉：对于 $a_1b_1+a_1b_2+a_2b_1+a_2b_2$ 可以提公因式得 $a_1(b_1+b_2)+a_2(b_1+b_2)=(a_1+a_2)(b_1+b_2)$。

这个结论可以推广到任意长度的数组，所以我们尝试拆掉，得

$$\underbrace{(\sum_{i=1}^{n}A_i\times i)(\sum_{j=1}^m B_j)}_{S_1}-\underbrace{\sum_{j=1}^{m}(B_j\times j\times\sum_{i=1}^nA_i\times \lfloor\frac{i}{j}\rfloor)}_{S_2}$$

$S_1$ 是可以线性时间复杂度求得的，丢了；注意到我们转化成了固定 $j$ 变 $i$。容易发现 $k=\lfloor\frac{i}{j}\rfloor$ 的变化规律是：

- 当 $k=0$ 时，$i\in[1,\operatorname{min}(j-1,n)]$。
- 当 $k>0$ 时，$i\in[k\times j,\operatorname{min}(j\times k+j-1,n)]$。

容易发现记每个区间的左右端点分别为 $l,r$，那一个区间和就是 $k\sum_{i=l}^{r}A_i$。如果用前缀和维护，就可以 $\operatorname{O}(1)$ 解决每个区间。只要枚举每个 $k$ 即可得到结果，每一个 $j$ 需要循环 $\lfloor \frac{n}{j}\rfloor$ 次。

总时间复杂度即 $\operatorname{O}(\sum_{j=1}^m\lfloor\frac{n}{j}\rfloor)$，用调和级数计算可约等于 $\operatorname{O}(n\operatorname{log}n)$，足够通过本题。

在上面的计算的时候，不要忘记取模。

需要我直接给你解决这道题目的数学公式吗？

:::info[如果需要]

贴心的 PMW 帮你总结出了解决这道题目的数学公式。其中数组 $f$ 表示数组 $a$ 的前缀和。

$$\boxed{(\sum_{i=1}^{n}A_ii)(\sum_{j=1}^{m}B_j)-\sum_{j=1}^{m}(B_jj\times \sum_{k=1}^{\lfloor\frac{n}{j}\rfloor}k(f_{\operatorname{min}(j\times (k+1)-1,N)}-f_{jk-1}))}$$

注意到 $k=0$ 时对结果没有贡献，所以 $k$ 从 $1$ 开始。
:::

:::info[code]
```cpp
//#pragma GCC optimize("O3")
//#pragma GCC optimize("O2")
#include<bits/stdc++.h>
#define int long long
#define pb push_back
#define is insert
#define fr(i,a,b) for(int i=(a);i<=(b);i++)
#define rf(i,a,b) for(int i=(a);i>=(b);i++)
#define pri priority_queue
#define gYES printf("YES\n")
#define gNO printf("NO\n")
#define gYes printf("Yes\n")
#define gNo printf("No\n")
const int MOD=998244353;
const int Mod=1e9+7;
const int N=5e5;
using namespace std;
int max(int ax,int ay){ return (ax>ay)?ax:ay; }
int min(int ax,int ay){ return (ax<ay)?ax:ay; }
int abss(int ax){ return max(ax,-ax); }
void fastIO(){ 
	ios::sync_with_stdio(0); 
	cin.tie(0),cout.tie(0); }
int n,m,a[N+5],b[N+5],f[N+5],s1,s2;
signed main(){
	fastIO();
	cin >> n >> m;
	for(int i=1;i<=n;i++){
		cin >> a[i]; s1=(s1+a[i]*i)%MOD;
		f[i]=(f[i-1]+a[i])%MOD;
	}
	for(int i=1;i<=m;i++){
		cin >> b[i];
		s2=(s2+b[i])%MOD;
	}s1=s1*s2%MOD;
	for(int j=1;j<=m;j++){
		s2=0;
		for(int k=1;k<=n/j;k++){
			s2=(s2+k*(f[min(j*(k+1)-1,n)]-f[j*k-1]))%MOD;
		}s2=s2*(b[j]*j%MOD)%MOD;
		s1=(s1-s2)%MOD;
	}s1=(s1%MOD+MOD)%MOD; 
	cout << s1;
	return 0;
}
```
:::

---

### 题解 4：AT_abc452_e [ABC452E] You WILL Like Sigma Problem

- 作者：shiziyu111（UID 615607）
- 发布时间：2026-04-07 16:37
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/36h6medo

首先，我们需要推一下式子，$(i \bmod j)=i-\lfloor\frac{i}{j}\rfloor \times j$，我们把它分成 $i$ 和 $-\lfloor\frac{i}{j}\rfloor \times j$。

因此，式子就可以化成两部分：

第一部分：
$$\sum_{i=1}^{n}\sum_{j=1}^{m} a_i\times i\times b_j$$
$$=\sum_{i=1}^{n}a_i\times i\times \sum_{j=1}^{m} b_j$$

这里的 $\sum_{j=1}^{m} b_j$ 可以提前处理，而前面的只需要暴力即可。

第二部分：

$$-\sum_{i=1}^{n}\sum_{j=1}^{m} a_i\times b_j\times\lfloor\frac{i}{j}\rfloor \times j$$

$$=-\sum_{j=1}^{m}\sum_{i=1}^{n} a_i\times b_j\times\lfloor\frac{i}{j}\rfloor \times j$$

$$=-\sum_{j=1}^{m}b_j\times j\times\sum_{i=1}^{n} a_i\times \lfloor\frac{i}{j}\rfloor $$

前面的依旧枚举，但后面的就有点难以处理了，我们发现假如说 $j$ 固定的话，$\lfloor\frac{i}{j}\rfloor$ 在每几个数中是一样的，例如当 $j=3$ 时，$\lfloor\frac{i}{j}\rfloor$ 的前 $11$ 个数为：
```
0 0 1 1 1 2 2 2 3 3 3
```

于是我们将他们分段处理，枚举 $k=\lfloor\frac{i}{j}\rfloor$，设 $a$ 的前缀和为 $sum$，每一次我们取 $l=j\times k$，再取 $r=\min(n,i+k-1)$，于是乎，每一段就有 $k\times (sum_r-sum_{l-1})$。

此时我们枚举 $k$ 的总个数为 $\frac{n}{1}+\frac{n}{2}+\dots+\frac{n}{m}$，当 $n$ 和 $m$ 同阶时，时间复杂度约为 $O(n\log n)$。

最后将两部分相加即可。
# Code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=5e5+5,mod=998244353;
int a[N],b[N],suma[N];
signed main()
{
	int n,m;
	scanf("%lld%lld",&n,&m);
	int sumb=0,ans=0;
	for(int i=1;i<=n;i++)
	{
		scanf("%lld",&a[i]);
		suma[i]=suma[i-1]+a[i];
		suma[i]%=mod;
	}
	for(int i=1;i<=m;i++)
	{
		scanf("%lld",&b[i]);
		sumb+=b[i];
		sumb%=mod;
	}
	for(int i=1;i<=n;i++)
	{
		ans+=a[i]*i%mod*sumb%mod;
		ans%=mod;
	}
	int ans2=0;
	for(int i=1;i<=m;i++)
	{
		int k=b[i]*i%mod;
		for(int j=i;j<=n;)
		{
			int r=min(n,j+i-1);
			ans2+=k*(suma[r]-suma[j-1])%mod*(j/i)%mod;
			j=r+1;
			ans2%=mod;
		}
	}
	printf("%lld",((ans-ans2)%mod+mod)%mod);
	return 0;
}

```

---

### 题解 5：题解：AT_abc452_e [ABC452E] You WILL Like Sigma Problem

- 作者：cqbz_ycr（UID 1547463）
- 发布时间：2026-04-07 08:48
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/56p1mnwc

提供一种 $O(N \ln N)$ 的做法。

### 解题思路

---

直接枚举是 $O(N^2)$，显然超时，考虑将式子乱拆一下。

我们要求的是：
$$S = \sum_{i=1}^N \sum_{j=1}^M A_i \cdot B_j \cdot (i \bmod j)$$

显然：$i \bmod j = i - j \cdot \left\lfloor \frac{i}{j} \right\rfloor$

因此原式化为：

$$S = \sum_{i=1}^N \sum_{j=1}^M A_i B_j \cdot i - \sum_{i=1}^N \sum_{j=1}^M A_i B_j \cdot j \cdot \left\lfloor \frac{i}{j} \right\rfloor$$

将两个求和拆开：

$$S = \left( \sum_{i=1}^N A_i \cdot i \right) \cdot \left( \sum_{j=1}^M B_j \right) - \sum_{j=1}^M \left( B_j \cdot j \cdot \sum_{i=1}^N A_i \cdot \left\lfloor \frac{i}{j} \right\rfloor \right)$$

显然第一个部分是可以轻松 $O(N)$ 解决的，第二个部分一看就可以整除分块的样子，于是直接开始乱拆：

令
$$S_2 = \sum_{j=1}^{M} \left( B_j \cdot j \cdot \sum_{i=1}^{N} A_i \cdot \left\lfloor \frac{i}{j} \right\rfloor \right)$$

考虑固定 $j$，我们需要快速计算：
$$T_j = \sum_{i=1}^{N} A_i \cdot \left\lfloor \frac{i}{j} \right\rfloor$$

对于 $\left\lfloor \frac{i}{j} \right\rfloor = k$ 的那些 $i$，满足 $i \in [k \cdot j, (k+1) \cdot j - 1]$，且 $i \le N$。

于是：
$$T_j = \sum_{k=1}^{\lfloor N/j \rfloor} k \cdot \sum_{i=kj}^{\min(N, (k+1)j-1)} A_i$$

前缀和一下，令

$$preA_{x} = \sum_{i=1}^{x} A_i$$

那么 $T_j$ 就很容易处理了：

$$T_j = \sum_{k=1}^{\lfloor N/j \rfloor} k \cdot ( preA_{\min(N, (k+1)j-1)} - preA_{kj-1})$$

代回去：

$$S_2 = \sum_{j=1}^{M} B_j \cdot j \cdot \sum_{k=1}^{\lfloor N/j \rfloor} k \cdot( preA_{\min(N, (k+1)j-1)} - preA_{kj-1})$$

于是最后的答案：
$$S = \left( \sum_{i=1}^{N} A_i \cdot i \right) \cdot \left( \sum_{j=1}^{M} B_j \right) - S_2$$

当 $N, M$ 同阶时，复杂度 $O(N \ln N)$，可以通过。

注意到不开 long long 见祖宗。

### AC Code

代码有点丑。

```cpp
#include <bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
typedef long long ll;
const int MAXN = 5e5 + 5;
const int MOD = 998244353;
int a[MAXN], b[MAXN], n, m;
ll preA[MAXN], sumB;
signed main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	cin >> n >> m;
	for (int i = 1; i <= n; i++) {
		cin >> a[i];
		preA[i] = (preA[i - 1] + a[i]) % MOD;
	}
	for (int i = 1; i <= m; i++) {
		cin >> b[i];
		sumB = (sumB + b[i]) % MOD;
	}
	ll tmp1 = 0, tmp2 = 0;
	for (int i = 1; i <= n; i++) {
		tmp1 += a[i] * i;
		tmp1 %= MOD;
	}
	tmp1 = tmp1 * sumB % MOD;
	for (int i = 1; i <= m; i++) {
		ll sum = 0;
		for (int j = 1; j * i <= n; j++) {
			sum = (sum + j * (preA[min((j + 1) * i - 1, n)] - preA[i * j - 1] + MOD) % MOD) % MOD;
		}
		tmp2 = (tmp2 + (ll)b[i] * i % MOD * sum % MOD) % MOD; 
	}
	cout << (tmp1 - tmp2 + MOD) % MOD;
	return 0;
}
```

### 后记

据说 $O(n \sqrt n)$ 可以过？正解多想了我快半个小时。

注：本文由 deepseek 进行润色。

---

### 题解 6：[Solution]「ABC452-E」You WILL Like Sigma Problem

- 作者：MindOnFeet_（UID 1784986）
- 发布时间：2026-04-04 21:22
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/3eawtjqj

考虑简化式子。

我们知道：
$$i \bmod j=i-j\lfloor\dfrac{i}{j}\rfloor$$

代入原式：
$$\sum_{i=1}^n \sum_{j=1}^m a_i b_j (i-j\lfloor\dfrac{i}{j}\rfloor)$$

拆开：
$$\sum_{i=1}^n \sum_{j=1}^m a_ib_ji-\sum_{i=1}^n \sum_{j=1}^m a_ib_jj\lfloor\dfrac{i}{j}\rfloor$$

其中第一项可以简化为：
$$\bigg(\sum_{i=1}^n ia_i\bigg)\times \bigg(\sum_{j=1}^m b_j\bigg)$$

这一项可以直接求。接下来考虑第二项：
$$\sum_{i=1}^n \sum_{j=1}^m a_ib_jj\lfloor\dfrac{i}{j}\rfloor$$

把 $j$ 提到外层：
$$\sum_{j=1}^m\bigg(b_j\times j\times \sum_{i=1}^n a_i \lfloor\dfrac{i}{j}\rfloor\bigg)$$

记：
$$f(j)=\sum_{i=1}^n a_i \lfloor\dfrac{i}{j}\rfloor$$

那么第二项为：
$$\sum_{j=1}^m b_j\times j \times f(j)$$

思考怎么计算 $f(j)$。

对于固定的 $j$，$\lfloor{\dfrac{i}{j}}\rfloor=k$ 当且仅当：
$$k\times j\le i \le (k+1)\times j-1$$

所以可以按 $k$ 分段求和：
$$f(j)=\sum_{k=1}^{\lfloor\frac{n}{j}\rfloor}k\times \bigg(\sum_{i=kj}^{\min(n,(k+1)j-1)} a_i \bigg)$$

注意到这个可以用前缀和优化。然后这道题就完成了。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=5e5+5,mod=998244353;
int n,m,a[N],b[N],sum[N],sum1,sum2,ans,res,lim;
signed main(){
    ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
    cin>>n>>m;
    for(int i=1;i<=n;i++) cin>>a[i];
    for(int i=1;i<=m;i++) cin>>b[i];
    for(int i=1;i<=n;i++) sum[i]=(sum[i-1]+a[i])%mod;
    for(int i=1;i<=n;i++) sum1=(sum1+i*a[i]%mod)%mod;
    for(int i=1;i<=m;i++) sum2=(sum2+b[i])%mod;
    ans=sum1*sum2%mod; // 第一项的结果
    lim=min(n,m);
    for(int i=1;i<=lim;i++){
        int t=0;
        for(int j=1;i*j<=n;j++){ // 统计每一段
            int L=i*j,R=min(n,(j+1)*i-1);
            t=(t+j*((sum[R]-sum[L-1]+mod)%mod)%mod)%mod;
        }
        res=(res+b[i]*i%mod*t%mod)%mod;
    }
    ans=(ans-res+mod)%mod;
    cout<<ans;
    return 0;
}
```

---

### 题解 7：ABC452E You WILL Like Sigma Problem

- 作者：Dtw_（UID 938933）
- 发布时间：2026-04-07 16:20
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/oynp1pbz

首先提取公因式：把 $a_i$ 提出来，然后就变成了对每个 $i$ 求 $\sum_{j = 1}^m (i\bmod j)\times b_j$ 了。

然后考虑这个 $i\bmod j$。假如我们钦定了 $j$，那么随着 $i$ 的增大，这个系数是呈现周期性变化的。即 $0,1,\cdots, j-1$ 然后重复。然后这个东西是一个等差数列。

对于每个 $i$ 用数组维护他所需乘的值，然后枚举 $j$ 然后不断地进行区间加等差数列，然后下一个区间的 $l'$ 就是这次区间的 $r + 1$。

这个复杂度是 $O(\sum_{i = 1}^m \frac{n}{i})$。调和级数的总复杂度大约是 $O(n \log n)$，这里至多为调和级数。

### Code
```cpp
#include <bits/stdc++.h>

using namespace std;

#define int long long
using i64 = long long;

const int N = 1e6 + 10, P = 998244353;

int n, m, a[N], b[N];
i64 s[N];

signed main()
{
    cin.tie(0)->ios::sync_with_stdio(false);
    cin >> n >> m;
    for (int i = 1; i <= n; i++) cin >> a[i];
    for (int i = 1; i <= m; i++) cin >> b[i];
    for (int i = 2; i <= m; i++) {
        for (int j = i, l = 1; j - i <= n; j += i) {
            s[l] = (s[l] + b[i]);
            s[j] = (s[j] - (j - l + 1) * b[i] % P + P) % P;
            s[j + 1] = (s[j + 1] + (j - l) * b[i] % P) % P;
            l = j + 1;
        }
    }
    for (int i = 1; i <= n; i++) {
        s[i] += s[i - 1];
        if (s[i] >= P) s[i] -= P;
    }
    for (int i = 1; i <= n; i++) {
        s[i] += s[i - 1];
        if (s[i] >= P) s[i] -= P;
    }
    i64 ans = 0;
    for (int i = 1; i <= n; i++) ans = (ans + a[i] * s[i] % P) % P;
    cout << ans;
    return 0;
}
```

---

### 题解 8：题解：AT_abc452_e [ABC452E] You WILL Like Sigma Problem

- 作者：FantasySegmentTree（UID 766025）
- 发布时间：2026-04-07 15:04
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/e3d4l8cp

先推式子。

$$\begin{aligned} \sum_{i=1}^{N} \sum_{j=1}^{M} A_i \cdot B_j \cdot (i \bmod j)&= \sum_{i=1}^{N} \sum_{j=1}^{M} A_i \cdot B_j \cdot (i-\left \lfloor \dfrac{i}{j}\right \rfloor j)\end{aligned}$$

前面那坨是好处理的，只需要考虑后面的即可。考虑改变顺序并将 $\left \lfloor \dfrac{i}{j}\right \rfloor$ 换元为 $p$。设 $\displaystyle S_i = \sum_{j=1}^{i}A_j$，那么有

$$\begin{aligned}\sum_{i=1}^{N}\sum_{j=1}^{M}(A_i \cdot B_j \cdot \left \lfloor \dfrac{i}{j}\right \rfloor j)&=\sum_{j=1}^M [j \cdot B_j \sum_{p=1}^{ \lfloor\frac{M}{j} \rfloor}(p\sum_{i=pj}^{\min(n, j(p+1)-1)}a_i)]\\&=\sum_{j=1}^M [j \cdot B_j \sum_{p=1}^{ \lfloor\frac{M}{j} \rfloor}p(S_{\min(n, j(p+1)-1)}-S_{pj-1})]\end{aligned}$$

根据调和级数，整个式子求值的时间复杂度为 $O(n \ln n)$，可以通过本题。

代码也很短，不放了。

---

### 题解 9：AT_abc452_e

- 作者：zcEscortJ（UID 1159681）
- 发布时间：2026-04-06 09:59
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/txpdhivu

## 前言
我去了老铁，E题能过D题过不了。

## [AT_abc452_e](https://www.luogu.com.cn/problem/AT_abc452_e)

## 题目大意

给定两个数组 $A,B$，分别长为 $n,m$，求下面式子的值。
$$ \sum_{i=1}^n \sum_{j=1}^{m}A_i\times B_j \times (i \bmod j) \mod 998244353$$
$n,m \le 5 \times 10^5$。
## 解法
这种算贡献的题，第一想法肯定是想怎么拆贡献。

首先先引入一个式子，
$$\sum_{i=1}^n \frac{n}{i}$$
这玩意是 $O(n \log n)$ 量级的。

有了这个式子，我们就可以放心的分段处理了。

先枚举 $j$，那么 $A$ 中的所有元素就被分成了 $\frac{j}{n}$ 段，同时每一段中第 $i$ 个元素的系数就是 $i$。其系数大概如下。

```
...     ——      ——      ——
2     ——      ——      ——
1   ——      ——      ——  
0 ——      ——      ——
```

但是这样仍然无法快速求出每一段的贡献，于是再想，每一段看，所有的系数都是递增的，也就是说我们可以记录一个在整个 $A$ 上系数都递增的数组 $sum$，再去维护每一个区间的实际系数。比如这样：

```
n              ——
...       
3       ——
2     ——
1   ——
0 ——
```

每次处理某段时，例如这一段是 $[l,r]$，在 $sum$ 中的系数是 $[l,r]$，而我们希望是 $[1,r-l+1]$，所以我们要将整个区间的系数都减去 $l-1$。这样系数就对了。

系数问题解决了，现在加上 $A_i$ 的影响。定义 $sum$ 数组记录 $\sum_{i=1}^{n} A_i \times i$，数组 $num$ 记录 $\sum_{i=1}^n A_i$，每次枚举左端点 $i$（从 $1$ 开始），那么右端点为 $i+j-2$（第 $i+j-1$ 个数由于 $(i+j-1)\bmod j=0$，不产生贡献），将区间的 $sum$ 值 $psum=sum_{i+j-2}-sum_{i-1}$ 取下来，再减去 $i-1$ 倍的区间和 $pnum=num_{i+j-2}-num_{i-1}$，就得到了每一段的答案，也就是：
$$ans=ans+B_j \times (psum-(i-1)\times pnum) $$

关于复杂度，前面提到每次跳着寻找 $i$，总复杂度是 $O(n \log n)$ 的。

写之前，注意模意义下减法问题，注意 $num,sum$ 数组范围问题（$i+j-2$ 可能会 $\ge n$）。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N = 1e6+5 , mod = 998244353 ;
string s , t ;
int n , m , a[N] , b[N] , sum[N] , num[N] , ans ;
signed main(){
	cin >> n >> m ;
    memset( a , 0 , sizeof( a ) ) ;
    memset( b , 0 , sizeof( b ) ) ;
    for( int i = 1 ; i <= n ; i ++ ) cin >> a[i] ;
    for( int j = 1 ; j <= m ; j ++ ) cin >> b[j] ;
    for( int i = 1 ; i < n+m ; i ++ ) num[i] = (num[i-1]+a[i]) % mod ;//n+m防止越界
    for( int i = 1 ; i < n+m ; i ++ ) sum[i] = (sum[i-1]+a[i]*i%mod) % mod ;
    for( int j = 2 ; j <= m ; j ++ )
    {
        int lans = ans ;
        for( int i = 1 ; i <= n ; i += j )//左端点
        {
            int r = i+j-2 ;//右端点
            int pnum = (num[r]-num[i-1]+mod) %mod , psum = (sum[r]-sum[i-1]+mod) %mod ;
            psum = ( psum - pnum*(i-1)%mod + mod ) % mod ;
            ans = ( ans + psum*b[j]%mod ) % mod ;
        }
    }
    cout << ans ;
    return 0;
}
```

---

### 题解 10：题解：AT_abc452_e [ABC452E] You WILL Like Sigma Problem

- 作者：IcyDragon（UID 1178907）
- 发布时间：2026-04-07 12:47
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/t41lkvks

## 思路

先推式子：

$$
\begin{aligned}
\displaystyle \sum_{i=1}^{N} \sum_{j=1}^{M} A_i \times B_j \times (i \bmod j) &= \displaystyle \sum_{i=1}^{N} \sum_{j=1}^{M} A_i \times B_j \times \left( i-j\times\lfloor\frac{i}{j}\rfloor \right) \\
&= \displaystyle \sum_{i=1}^{N} \sum_{j=1}^{M} A_i \times B_j \times i - \displaystyle \sum_{i=1}^{N} \sum_{j=1}^{M} A_i \times B_j \times j\times\lfloor\frac{i}{j}\rfloor \\
&= \displaystyle \sum_{i=1}^{N} \left(A_i \times i \right) \times \sum_{j=1}^{M} B_j - \sum_{j=1}^M \left(j \times B_j \right) \times \sum_{i=1}^N \left(A_i \times \lfloor \frac{i}{j} \rfloor \right)
\end{aligned}
$$

被减数很容易在 $O(N+M)$ 的时间内求出。

对于减数部分，我们先枚举 $j \isin [1,M]$，顺便求出 $\left(j \times B_j\right)$，然后考虑如何求出 $\displaystyle\sum_{i=1}^N \left(A_i \times \lfloor \frac{i}{j} \rfloor \right)$。

当 $j$ 一定时，当 $k \times j \le i < (k+1) \times j$（$k$ 为正整数）时，$\lfloor \frac{i}{j} \rfloor = k$。所以：

$$
\displaystyle\sum_{i=1}^N \left(A_i \times \lfloor \frac{i}{j} \rfloor \right) = \sum_{k=1}^{\lfloor \frac{N}{j} \rfloor} k \times \sum_{i=k \times j}^{\min(N,(k+1) \times j -1)} A_i
$$

后面这一项可以通过前缀和求解。

时间复杂度：$O(N \log M)$。

## 代码

[记录](https://atcoder.jp/contests/abc452/submissions/74718801)

```cpp
#include<iostream>
using namespace std;

const __int128 mod = 998244353;

__int128 a[500100],b[500100],s[500100];

template <typename Type = int>
Type read(){
	Type s=0,f=1;
	int c = getchar();
	for(; !isdigit(c); c = getchar()){
		if(c == '-'){
			f = -1;
		}
	}
	for(; isdigit(c); c = getchar()){
		s = s*10+c-'0';
	}
	return s * f;
}
template<typename Type>
void write(Type i){
	if(i < 0){
		putchar('-');
		i = -i;
	}
	if(i > 9){
		write(i/10);
	}
	putchar((i%10)+'0');
}

int main(){
	int n,m;
	__int128 ans,s1=0,s2=0,_s;
	cin>>n>>m;
	for(int i = 1; i <= n; i++){
		a[i] = read<__int128>();
		s1 = (s1+a[i]*i)%mod;
		s[i] = (s[i-1]+a[i])%mod;
	}
	for(int i = 1; i <= m; i++){
		b[i] = read<__int128>();
		s2 = (s2+b[i])%mod;
	}
	ans = s1*s2%mod;
	for(int j = 1; j <= m; j++){
		_s = 0;
		for(int k = 1; k <= n/j; k++){
			_s = (_s+k*(s[min(n,(k+1)*j-1)]%mod-s[j*k-1])%mod)%mod;
		}
		ans = ((ans-b[j]*j%mod*_s%mod)%mod+mod)%mod;
	}
	write(ans);
	return 0;
}
```

---

### 题解 11：题解：AT_abc452_e [ABC452E] You WILL Like Sigma Problem

- 作者：Little_Cake_qwq（UID 1529169）
- 发布时间：2026-04-07 14:44
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ek6kkbqt

我是傻逼。我以后再也不用二维差分装逼了。

设 $s_i=\sum_j b_{j}\times(i\bmod j)$。

发现每次 $b_j$ 对于 $s$ 的贡献都是加若干段等差数列，考虑差分 $s_i$，用数据结构来维护差分数组。

时间复杂度 $O(n\log^2 n)$。我写的线段树，但树状数组应该更快更好写。

:::success[AC code]
```cpp
const int N=5e5+8;
const int mod=998244353;
int n,m,ans;
int a[N],b[N];
int s[N];
struct SGT
{
	int lazy;
}t[N<<2];
void update(int o,int l,int r,int L,int R,int v)
{
	if(L<=l&&r<=R) 
	{
		t[o].lazy+=v;
		return ;
	}
	t[ls].lazy+=t[o].lazy;
	t[rs].lazy+=t[o].lazy;
	t[o].lazy=0;
	int mid=(l+r)>>1;
	if(mid>=L) update(ls,l,mid,L,R,v);
	if(mid<R) update(rs,mid+1,r,L,R,v);
}
int query(int o,int l,int r,int pos)
{
	if(l==r) return t[o].lazy;
	t[ls].lazy+=t[o].lazy;
	t[rs].lazy+=t[o].lazy;
	t[o].lazy=0;
	int mid=(l+r)>>1;
	if(mid>=pos) return query(ls,l,mid,pos);
	return query(rs,mid+1,r,pos);
}
signed main()
{
	n=read();m=read();
	for(int i=1;i<=n;i++) a[i]=read();
	for(int j=1;j<=m;j++) b[j]=read();
	for(int j=2;j<=m;j++) {
		for(int i=0;i<n;i+=j) {
			update(1,1,n,i+1,min(i+j-1,n),b[j]);
			if(i+j<=n) update(1,1,n,i+j,i+j,(mod-b[j]*(j-1))%mod);
		}
	}
	for(int i=1;i<=n;i++) s[i]=(s[i-1]+query(1,1,n,i))%mod,ans=(ans+a[i]*s[i]%mod)%mod;
	cout<<ans;
	return 0;
}
```
:::

---

### 题解 12：题解：AT_abc452_e [ABC452E] You WILL Like Sigma Problem

- 作者：wNightOvO（UID 1098596）
- 发布时间：2026-04-30 15:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1nmzcjpi

## 题解：[ABC452 E - You WILL Like Sigma Problem](https://atcoder.jp/contests/abc452/tasks/abc452_e)

提供一个奇怪的做法的做法。

### 常规做法

~没想到。~

把取模拆一下，$i\bmod{j}=i-j\times \lfloor\frac{i}{j}\rfloor$，这样原式子可以化为：

$$
\begin{align}
& \sum_{i=1}^N \sum_{j=1}^M A_i\times B_j\times (i-j\times \lfloor\frac{i}{j}\rfloor)
\\
& = \sum_{i=1}^N \sum_{j=1}^M i\times A_i\times B_j-j\times \lfloor\frac{i}{j}\rfloor\times A_i\times B_j
\\
& = (\sum_{i=1}^N i\times A_i\times \sum_{j=1}^M B_j) - (\sum_{j=1}^M j\times B_j\times \sum_{i=1}^N \lfloor\frac{i}{j}\rfloor \times A_i)
\end{align}
$$

对于式 $(3)$，左边的求和显然可以前缀和 $O(n)$ 处理，右边的式子考虑枚举 $j$，则第二个求和中 $\lfloor\frac{i}{j}\rfloor$ 每 $j$ 个都是一样的，直接用前缀和处理就行，复杂度是一个调和级数为 $O(N\log N)$。

### 另一种奇怪做法

写的时候没想到拆取模这一步。

我们发现对于 $i = k + j \times x \ (1\le k\le j-1,x\in N)$，它对 $B_j$ 的贡献为 $A_i \times k$，那么考虑对于相同的 $x$ 进行分组，那么每一组对 $B_j$ 的贡献形如 $\sum_{k=1}^{j-1} A_{k + j \times x}\times k$，令 $f_n = \sum_{i=1}^n a_i, g_n=\sum_{i=1}^n a_i\times i$，则 $\sum_{k=1}^{j-1} A_{k + j \times x}\times k = g_{j+j\times x-1} - g_{j\times x} - j\times x \times (f_{j+j\times x-1} - f_{j\times x})$，我们枚举 $x$，这样 $x$ 的枚举量是 $O(\frac{N}{j})$，那么根据调和级数的分析可知总复杂度是 $O(N\log N)$ 的。

### CODE

```cpp
typedef long long LL;
const int MAX_N = 5e5+10, MOD = 998244353;
int n, m, a[MAX_N], b[MAX_N];
LL ans, sa[MAX_N], ga[MAX_N];
int main () {
    #ifdef wNightOvO
	ans = 0;
	scanf("%d%d",&n,&m);
	for(int i = 1; i <= n; i ++) {
		scanf("%d",&a[i]);
		sa[i] = sa[i-1] + a[i];
		if(sa[i] >= MOD) sa[i] -= MOD;
		ga[i] = (ga[i-1] + 1LL * i * a[i]) % MOD;
	}
	for(int i = 1; i <= m; i ++) {
		scanf("%d",&b[i]);
	}
	for(int j = 1; j <= m; j ++) {
		for(int l = 1, r = 0; l <= n; l = r + 2) {
			r = l + j - 2;
			if(r > n) r = n;
			ans = (ans + (ga[r] - ga[l-1] - (l - 1) * (sa[r] - sa[l-1])) % MOD * b[j]) % MOD;
			if(ans < 0) ans += MOD;
		}
	}
	printf("%lld\n",ans);
    #endif
	return 0;
}
*/
```

---

### 题解 13：【调和级数】ABC452E

- 作者：WanderOvO（UID 158879）
- 发布时间：2026-04-05 11:05
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/211qc95u

# 【调和级数】ABC452E

## 简要题意

给定序列 $A$（长度 $N$）和序列 $B$（长度 $M$），求：

$$\sum_{i=1}^{N} \sum_{j=1}^{M} A_i \cdot B_j \cdot (i \bmod j) \pmod{998244353}$$

其中 $N, M \le 5 \times 10^5$。

## 思路分析

利用取模运算的基本性质 $i \bmod j = i - \lfloor \frac{i}{j} \rfloor \cdot j$，我们可以将原式展开：

$$\sum_{i=1}^{N} \sum_{j=1}^{M} A_i B_j \left( i - \lfloor \frac{i}{j} \rfloor j \right)$$

拆分为两个部分：

- $\sum_{i=1}^{N} \sum_{j=1}^{M} A_i B_j \cdot i = \left( \sum_{i=1}^{N} A_i \cdot i \right) \cdot \left( \sum_{j=1}^{M} B_j \right)$，这部分只需要分别计算两个序列的加权和与普通和，复杂度为 $O(N + M)$。
- $\sum_{i=1}^{N} \sum_{j=1}^{M} A_i B_j \cdot j \cdot \lfloor \frac{i}{j} \rfloor$，这部分是本题计算的关键以及瓶颈。

### 整除分块

对于第二部分，如果我们固定 $i$，去枚举 $j$：

$$\sum_{i=1}^{N} A_i \left( \sum_{j=1}^{M} B_j \cdot j \cdot \lfloor \frac{i}{j} \rfloor \right)$$

对于每一个 $i$，内层关于 $j$ 的函数 $\lfloor \frac{i}{j} \rfloor$ 是一个阶梯函数，根据**整除分块**的知识，我们知道其只有 $O(\sqrt{i})$ 种不同的值。我们可以预处理出 $B_j \cdot j$ 的前缀和，然后在 $O(\sqrt{i})$ 的时间内去枚举 $\lfloor \frac{i}{j} \rfloor$ 的不同值去计算内层和，总复杂度 $O(N\sqrt{N})$，在 $5 \times 10^5$ 的数据范围下基本上不可能过。

### 求和换序+调和级数

刚才算的慢，主要是因为 $\lfloor \frac{i}{j} \rfloor$ 我们是固定分子 $i$，让分母 $j$ 变，然后求解的，这样就只能用整除分块优化成根号复杂度。

根据数据范围，我们可能会想到要把复杂度进一步优化到 $O(N \log N)$ 左右。

我们尝试交换求和顺序，先枚举 $j$：

$$\sum_{j=1}^{M} B_j \cdot j \left( \sum_{i=1}^{N} A_i \cdot \lfloor \frac{i}{j} \rfloor \right)$$

对于固定的 $j$，当 $i$ 在区间 $[kj, (k+1)j - 1]$ 变动时，$\lfloor \frac{i}{j} \rfloor$ 的值恒等于 $k$。

我们可以利用 $A_i$ 的前缀和 $SumA$ 快速计算一段区间内 $A_i$ 的贡献。

对于每个 $j$，我们枚举倍数 $k$：

$$\sum_{i=1}^{N} A_i \cdot \lfloor \frac{i}{j} \rfloor = \sum_{k=1}^{\lfloor N/j \rfloor} k \cdot (SumA[\min(N, (k+1)j - 1)] - SumA[kj - 1])$$

然后我们会奇妙地发现，总计算次数为 $\sum_{j=1}^{M} \frac{N}{j} = N \sum_{j=1}^{M} \frac{1}{j}$，根据**调和级数**性质，这部分复杂度为 $O(N \log N)$。

至此，我们就得到了第二部分 $O(N \log N)$ 的计算方法了，可以轻松通过。

## 代码实现

```cpp
#include <bits/stdc++.h>

using namespace std;

typedef long long LL;
typedef unsigned long long ULL;
typedef pair<int, int> PII;
typedef pair<LL, LL> PLL;

void solve() {
    int n, m;
    cin >> n >> m;
    vector<LL> a(n + 1), b(m + 1), sum_a(n + 1, 0);
    const int MOD = 998244353;
    for (int i = 1; i <= n; i++) {
        cin >> a[i];
        sum_a[i] = (sum_a[i - 1] + a[i]) % MOD;
    }
    
    LL sum_b = 0;
    for (int j = 1; j <= m; j++) {
        cin >> b[j];
        sum_b = (sum_b + b[j]) % MOD;
    }

    LL ans1 = 0;
    for (int i = 1; i <= n; i++) {
        ans1 = (ans1 + (a[i] * i % MOD) * sum_b) % MOD;
    }

    LL ans2 = 0;
    for (int j = 1; j <= m; j++) {        
        LL s = 0;
        for (int k = 1; k * j <= n; k++) {
            int l = k * j;
            int r = min(n, (k + 1) * j - 1);
            LL cur = (sum_a[r] - sum_a[l - 1] + MOD) % MOD;
            s = (s + k * cur) % MOD;
        }
        
        LL c = (b[j] * j % MOD) * s % MOD;
        ans2 = (ans2 + c) % MOD;
    }

    cout << (ans1 - ans2 + MOD) % MOD << endl;
}

int main() {
    #ifdef LOCAL_TEST
    freopen("in.txt", "r", stdin);
    freopen("out.txt", "w", stdout);
    #endif

    ios::sync_with_stdio(false);
    cin.tie(0);
    
    int T = 1;
    // cin >> T;
    while (T--) {
        solve();
    }
    
    return 0;
}
```

---

### 题解 14：题解：AT_abc452_e [ABC452E] You WILL Like Sigma Problem

- 作者：Lele_Programmer（UID 961972）
- 发布时间：2026-04-07 07:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/shcl5rod

# AT_abc452_e 题解

## 思路

求 $\sum\limits_{i=1}^N \sum\limits_{j=1}^M (A_i \times B_j \times (i \bmod j))$ 的值。

不妨变换一下求和顺序：$\sum\limits_{j=1}^M (B_j \times \sum\limits_{i=1}^N (A_i \times (i \bmod j)))$。

假设现在 $j$ 是确定的，那么 $i=1,2,3,\cdots$ 的 $A_i$ 的贡献是可以求的。比如说 $j=4$，那么 $i=1,2,3,\cdots$ 的 $A_i$ 贡献次数依次是 $1,2,3,0,1,2,3,0,1,2,3,0,\cdots$，那么我们只要维护 $a$ 的前缀和以及 $p_i = \sum\limits_{j=1}^i (i \times A_i)$，就可以快速求得每一个形如 $1,2,3,4,\cdots,k-1,k,0$ 的区间答案。

当 $j=1,2,3,\cdots$ 时，每次能覆盖的区间长度就是 $1,2,3,\cdots$，因此对于每个 $j$，$i$ 都直接扫一遍，复杂度是对数级别的。

## 代码

```cpp
int n,m,ans;
int a[N],b[N];
int pre[N],s[N];

inline int solve(int l,int r) {
    return (pre[r-1]-pre[l-1]-(l-1)*(s[r-1]-s[l-1]))%mod;
}

i32 main() {
    read(n,m);
    _rep(i,1,n) read(a[i]);
    _rep(i,1,m) read(b[i]);
    _rep(i,1,N-1) pre[i]=(pre[i-1]+a[i]*i)%mod,s[i]=(s[i-1]+a[i])%mod;
    _rep(i,2,m) {
        int l=1,r=i;
        while (l<=n) ans=(ans+solve(l,r)*b[i])%mod,l+=i,r+=i;
    }
    ans=(ans%mod+mod)%mod;
    write(ans);
    return 0;
}
```

---

### 题解 15：题解：AT_abc452_e [ABC452E] You WILL Like Sigma Problem

- 作者：xcb__fhuHGFgf56454（UID 1971739）
- 发布时间：2026-04-07 18:56
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rnk7w0i6

题目传送门：[luogu](https://www.luogu.com.cn/problem/AT_abc452_e) [AtCoder](https://atcoder.jp/contests/abc452/tasks/abc452_e)

---

一道数论题。

## 题目分析
考虑推式子。

$$
\begin{align*}
原式 &= \sum_{i=1}^{N} \sum_{j=1}^{M} A_i \cdot B_j \cdot \left(i \bmod j \right) \\
&= \sum_{i=1}^{N} \sum_{j=1}^{M} A_i \cdot B_j \cdot \left(i-j\left\lfloor\frac{i}{j} \right\rfloor\right) \\
&= \left(\sum_{i=1}^{N} A_i i\right) \left(\sum_{i=1}^{M} B_i\right) - \sum_{j=1}^{M} B_jj \sum_{i=1}^{N} A_i \left\lfloor\frac{i}{j} \right\rfloor\\
\end{align*}
$$

前面的那一部分很好算，接下来开始推后面那一部分。

我们令 $k=\lfloor\frac{i}{j} \rfloor$ 表示 $i$ 落在第 $k$ 个长度为 $j$ 的块里。那么由整除分块易知 $i \in \left[kj,(k+1)j-1\right]$。则

$$
\begin{align*}
\sum_{i=1}^{N} A_i \left\lfloor\frac{i}{j} \right\rfloor &= \sum_{jk\le N} \sum_{\left\lfloor \frac{i}{j} \right\rfloor = k} A_i\cdot k \\
&= \sum_{jk\le N} k \sum_{jk \le i \le \min((k+1)j-1,N)} A_i \\
\end{align*}
$$

其中的第二个 $\Sigma$ 可以用前缀和 $O(1)$ 计算。

### 复杂度
调和级数 $O(N\cdot(1+\frac{1}{2}+\frac{1}{3}+\dots++\frac{1}{N})) = O(n \log n)$

## 代码
[提交记录](https://atcoder.jp/contests/abc452/submissions/74752499)

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define MOD 998244353
int n,m,a[500010],b[500010],qzh[500010],g[500010],ans1,ans2,ans3,ans;
int calc(int i){
	int ans=0,k=1;
	while(1){
		if(k*i>n) break;
		ans=(ans+k*(qzh[min((k+1)*i-1,n)]-qzh[k*i-1]+MOD)%MOD)%MOD;
		k++;
	}
	return ans;
}
signed main(){
	cin>>n>>m;
	for(int i=1;i<=n;i++) cin>>a[i],qzh[i]=(qzh[i-1]+a[i])%MOD,ans1=(ans1+a[i]*i%MOD)%MOD;
	for(int i=1;i<=m;i++) cin>>b[i],ans2=(ans2+b[i])%MOD;
	ans=ans1*ans2%MOD;
	for(int i=1;i<=m;i++) ans3=(ans3+b[i]*i%MOD*calc(i)%MOD)%MOD;
	cout<<((ans-ans3)%MOD+MOD)%MOD<<'\n';
	return 0;
}
```

## 后记
考 ABC 的时候，我告诉[同](https://www.luogu.com.cn/user/1293987)[学](https://www.luogu.com.cn/user/1152799)我是 $n\sqrt{n}$，导致他们被硬控 $114514$ 分钟。

---

### 题解 16：题解：AT_abc452_e [ABC452E] You WILL Like Sigma Problem

- 作者：Freezyfish（UID 983555）
- 发布时间：2026-04-07 17:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/kni5cwua

感觉比 `D` 简单？
## 思路
推式子。

$\begin{aligned}
\sum_{i=1}^{N}\sum_{j=1}^{M}{A_i\cdot B_j\cdot(i\bmod j)}&=\sum_{i=1}^{N}\sum_{j=1}^{M}{A_i\cdot B_j\cdot(i-j\cdot\lfloor\frac{i}{j}\rfloor)}\\
&=\sum_{i=1}^{N}\sum_{j=1}^{M}{A_i\cdot B_j\cdot i}-\sum_{i=1}^{N}\sum_{j=1}^{M}{A_i\cdot B_j\cdot j\cdot\lfloor\frac{i}{j}\rfloor}\\
&=(\sum_{i=1}^{N}{A_i\cdot i})\times\sum_{j=1}^{M}{B_j}-\sum_{j=1}^{M}{ B_j\cdot j}\times\sum_{i=1}^{N}{A_i\cdot\lfloor\frac{i}{j}\rfloor}\\
\end{aligned}$

你发现前面那一部分直接算和。

后面那部分你可以枚举 $j$，$\lfloor\frac{i}{j}\rfloor$ 每 $j$ 个是一样的，而 $A_i$ 可以前缀和。你就枚举 $\lceil\frac{i}{j}\rceil$ 段，总复杂度是调和级数。
## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
const int N=5e5+15,mod=998244353;
int a[N],b[N];
signed main()
{
	int n,m;
	cin>>n>>m;
	int k1=0,k2=0;
	for(int i=1;i<=n;i++)
	{
		cin>>a[i];	
		k1+=a[i]*i;
		k1%=mod;
	}
	for(int i=1;i<=m;i++)
	{
		cin>>b[i];
		k2+=b[i];
		k2%=mod;
	} 
	int ans=k1*k2%mod;//前面部分贡献
	for(int i=1;i<=n;i++) a[i]+=a[i-1],a[i]%=mod;//前缀和
	for(int j=1;j<=m;j++)
	{
		for(int i=0;i<=n;i+=j)
		{
			int l=max(1ll,i),r=min(n,i+j-1);
			ans=(ans-(b[j]*j%mod*(a[r]-a[l-1])%mod*(i/j)%mod)+mod)%mod;
		}
	}
	cout<<ans<<"\n";
	return 0;
}
```

---

### 题解 17：题解：AT_abc452_e [ABC452E] You WILL Like Sigma Problem

- 作者：Tiger_Rory（UID 680295）
- 发布时间：2026-04-07 19:20
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/o50re277

第一反应是利用分配律快速算，于是考虑分类讨论：

- 对于 $i<j$ 的情况，直接枚举 $i$，然后计算 $a_i \times i\times\sum_{j=i+1}^{n}b_j$ 即可。后面那个求和后缀和预处理一下就行，时间复杂度 $O(n)$。

- 对于 $i>j$ 的情况，考虑枚举 $j$，由于此时 $i \bmod j$ 的取值范围是 $[1,j-1]$，所以会发现我们需要求的答案就是对于使得 $j\le t\times j\le n$ 的每个正整数 $t$ 的 $b_j \times \sum_{k=t\times j+1}^{t\times j+j-1} {a_k \times (k-t\times j)}$ 之和。接着再处理一下，直接把式子改成 $b_j \times (\sum_{k=t\times j+1}^{t\times j+j-1} {a_k \times k}-t\times j \times \sum_{k=t\times j+1}^{t\times j+j-1} {a_k })$，处理好两种前缀和就可以 $O(1)$ 计算，枚举 $t$ 的时间复杂度为 $O(\log n)$，那么时间复杂度就是 $O(n\log n)$。

总时间复杂度 $O(n\log n)$，可以通过此题。

```cpp
#include <bits/stdc++.h>
#define int long long
#define rep(i, a, b) for(int i = (a); i <= (b); i++)
#define bck(i, a, b) for(int i = (a); i >= (b); i--)
using namespace std;
/*------------------------------------------*/
template<typename Ty> inline void rd(Ty &x) {
   char c = getchar(); x = 0; Ty b = 1;
   for(; !isdigit(c); c = getchar()) if(c == '-') b = -1;
   for(; isdigit(c); x = (x << 3) + (x << 1) + c - '0', c = getchar());
   return x *= b, void();
}
template<typename Ty> inline void wt(Ty x) {
   int top = 0, sk[70]; if(x < 0) putchar('-'), x = -x;
   do { sk[++top] = x % 10, x /= 10; } while(x);
   while(top) putchar(sk[top--] ^ 48); return;
}
template<typename Ty> inline void cmax(Ty &x, Ty y) {return (void)(x < y ? x = y : 0); }
template<typename Ty> inline void cmin(Ty &x, Ty y) {return (void)(x > y ? x = y : 0); }
inline void fast() { cin.tie(0) -> sync_with_stdio(false), cout.tie(0); return; }
/*-------------------------------------------------------------------------------------*/
int n, m, ans; 
const int mod = 998244353; 
int a[500005], b[500005], sufa[2][4 * 500005], sufb[4 * 500005]; 
signed main() {
    rd(n), rd(m); 
    rep(i, 1, n) rd(a[i]); 
    rep(i, 1, m) rd(b[i]); 
    bck(i, m, 1) sufb[i] = (sufb[i + 1] + b[i]) % mod; 
    for(int i = 1; i <= n; i++) {
        sufa[0][i] = (sufa[0][i - 1] + a[i] * i % mod) % mod; 
        sufa[1][i] = (sufa[1][i - 1] + a[i]) % mod; 
    }
    for(int i = 1; i <= n; i++) {
        int tmp = a[i] * i % mod; 
        tmp = (tmp * sufb[i + 1]) % mod; 
        ans = (ans + tmp) % mod;  
    }
    for(int i = 2; i <= m; i++) {
        for(int j = 1; i * j <= n; j++) {
            int tmp1 = (sufa[0][min(i * j + i - 1, n)] - sufa[0][i * j] + mod) % mod; 
            int tmp2 = (sufa[1][min(i * j + i - 1, n)] - sufa[1][i * j] + mod) % mod * i * j % mod; 
            tmp1 = (tmp1 - tmp2 + mod) % mod;  
            ans = (ans + tmp1 * b[i] % mod) % mod; 
        }
    }
    cout << ans << '\n'; 
    return 0;
}
```

---

### 题解 18：这场的 E 正常情况下我也是给到拉完了，但是这场我不正常

- 作者：anke2017（UID 1076971）
- 发布时间：2026-04-04 22:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/nfacs3by

先观察 

$$\sum_{i=1}^{n}\sum_{j=1}^{n}a_ib_j(i\bmod j)$$

我们发现阻碍我们的是第三项，而且经典结论告诉我们 $i\bmod j=i-j\lfloor\frac{i}{j}\rfloor$，于是枚举后者，于是答案转为如下形式。（下面的数组如果有越界，则越界访问的值视为 $0$）

$$\sum_{j=1}^{n}\sum_{x=0}^{\lfloor{\frac{n}{j}}\rfloor}\sum_{i=xj+1}^{x(j+1)}(i-xj)a_ib_j\\=\sum_{j=1}^{n}b_j\sum_{x=0}^{\lfloor{\frac{n}{j}}\rfloor}\sum_{i=xj+1}^{x(j+1)}ia_i-xja_i$$

考虑到 $\sum_{j=1}^n\lfloor\frac{n}{j}\rfloor$ 作为调和级数，是经典 $O(n\log n)$ 量级的东西，于是我们同时枚举 $j$ 和 $x$，然后开两个数组，前缀和一下就能 $O(1)$ 计算后面一项（有点像树状数组维护区间加区间和的式子）。复杂度 $O(n\log n)$。

---

### 题解 19：题解：AT_abc452_e [ABC452E] You WILL Like Sigma Problem

- 作者：ywrow（UID 948733）
- 发布时间：2026-04-07 09:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/c08kpd7x

[可能更好的阅读体验](https://ywrow.ccto.top/2026/04/04/ABC452E-You-WILL-Like-Sigma-Problem/)
### 思路

利用 $i \bmod j = i - \lfloor \frac{i}{j} \rfloor \cdot j$ 将原式拆分为两部分：

$$ \text{Ans} = (\sum_{i=1}^N A_i \cdot i) \times (\sum_{j=1}^M B_j) - \sum_{j=1}^M (B_j \cdot j \cdot \sum_{i=1}^N A_i \cdot (\lfloor \frac{i}{j} \rfloor)) $$

**第一部分**：直接 $O(N+M)$ 计算。

**第二部分**：对于固定的 $j$，$\lfloor \frac{i}{j} \rfloor$ 的值呈块状分布，使用分块。利用 $A$ 的前缀和快速计算每一块内 $A_i$ 的和，乘上对应的商即可。

### 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll; 
const ll Mod=998244353;
ll n,m,a[500001],b[500001],p[500001];
int main(){
	cin>>n>>m;
	for(ll i=1;i<=n;i++)cin>>a[i];
	for(ll i=1;i<=m;i++)cin>>b[i];
	for(ll i=1;i<=n;i++)p[i]=(p[i-1]+a[i])%Mod;
	ll sumb=0,p1=0;
	for(ll i=1;i<=m;i++)sumb=(sumb+b[i])%Mod;
	for(ll i=1;i<=n;i++)p1=(p1+a[i]*i)%Mod;
	p1=p1*sumb%Mod;
	ll p2=0;
    for(ll j=1;j<=m;j++){
        ll sum=0;
        for(ll k=1;k*j<=n;k++){
            ll l=k*j;
            ll r=min(n,(k+1)*j-1);
            ll t=(p[r]-p[l-1]+Mod)%Mod;
            sum=(sum+k*t)%Mod;
        }
        p2=(p2+b[j]*j%Mod*sum)%Mod;
    }
    cout<<(p1-p2+Mod)%Mod;
}
```

---

### 题解 20：题解：AT_abc452_e [ABC452E] You WILL Like Sigma Problem

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-04-07 13:02
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qqa9wpzc

## 题意简述

给定两个长为 $n,m$ 的序列 $\{a_n\},\{b_m\}$，求：

$$\sum_{i=1}^n \sum_{j=1}^m a_i \times b_j \times (i \bmod j)$$

对 $998244353$ 取模。

## 思路

注意到 $i \bmod j = i - \lfloor \frac{i}{j} \rfloor \times j$，于是：

$$\begin{aligned} 原式 &= \sum_{i=1}^n \sum_{j=1}^m a_i \times b_j \times (i - \lfloor \frac{i}{j} \rfloor \times j) \\
&= \sum_{i=1}^n a_i \times i \times (\sum_{j=1}^m b_j) - \sum_{j=1}^m b_j \times j \times (\sum_{i=1}^n a_i \times \lfloor \frac{i}{j} \rfloor) \end{aligned}$$

这个式子的左半部分在预处理 $\sum_{j=1}^m b_j$ 后使用一遍 `for` 循环是好求的。

右半部分考虑枚举 $\lfloor \frac{i}{j} \rfloor$。设答案为 $x$，则 $\lfloor \frac{i}{j} \rfloor = x$ 当且仅当 $j \times x \le i < j \times (x+1)$。

这个区间是连续的，使用前缀和优化求和不难做到时间复杂度 $\sum_{j=1}^m \frac{n}{j} = O(n \log m)$。两个部分相减即可。

## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
using ll = long long;
constexpr ll MOD = 998244353;
int n,m;
ll a[500007];
ll ps[500007];//a的前缀和
ll b[500007];
ll sum = 0;//b的总和
ll ans = 0;
signed main()
{
	cin.tie(nullptr);
	cout.tie(nullptr);
	ios::sync_with_stdio(false);
	cin>>n>>m;
	for(int i=1;i<=n;i++)
	{
		cin>>a[i];
		ps[i] = (ps[i-1] + a[i]) % MOD;
	}
	for(int i=1;i<=m;i++)
	{
		cin>>b[i];
		sum = (sum + b[i]) % MOD;
	}
	for(int i=1;i<=n;i++)//左半部分
		ans = (ans + a[i] * i % MOD * sum) % MOD;
	for(int j=1;j<=m;j++)//右半部分
		for(int l,r,i=0;i<=n/j;i++)//枚举商
		{
			l = max(1,j*i);
			r = min(n,j*(i+1)-1);
			ans = (ans - b[j] * j % MOD * i % MOD * (ps[r] - ps[l-1]) % MOD + MOD) % MOD;
		}
	cout<<ans<<'\n';
}
```

---

### 题解 21：题解：AT_abc452_e [ABC452E] You WILL Like Sigma Problem

- 作者：eXquisite_crYstalZ（UID 551673）
- 发布时间：2026-04-06 12:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1mcf188c

很经典的结论：$i \bmod j = i- \lfloor \frac{i}{j} \rfloor j$

$$

\begin{align*}

\displaystyle \sum_{i=1}^{N} \sum_{j=1}^{M} A_i \cdot B_j \cdot (i \bmod j)


&=

\displaystyle \sum_{i=1}^{N} \sum_{j=1}^{M} A_i \cdot B_j \cdot (i- \lfloor \frac{i}{j} \rfloor j)

\\
&=

\displaystyle \sum_{i=1}^{N} \sum_{j=1}^{M} A_i \cdot B_j \cdot i - A_i \cdot B_j \cdot \lfloor \frac{i}{j} \rfloor j

\\
&=

\displaystyle \sum_{i=1}^{N} \sum_{j=1}^{M} A_i \cdot B_j \cdot i - \displaystyle \sum_{i=1}^{N} \sum_{j=1}^{M} A_i \cdot B_j \cdot \lfloor \frac{i}{j} \rfloor j

\end{align*}
$$

第一部分很好求。

$$\sum_{i=1}^{N} \sum_{j=1}^{M} A_i \cdot B_j \cdot i=(\sum_{i=1}^{N}A_i\cdot i)\cdot(\sum_{i=1}^{M}B_i)$$

现在唯一不好处理的是含有 $\lfloor \frac{i}{j} \rfloor$ 的部分。比较常见的想法是考虑按 $\lfloor \frac{i}{j} \rfloor$ 相等的部分分类统一处理，不过如果选择枚举 $i$，那么就需要使用整除分块，即以下形式：

$$\sum_{i=1}^{N} \sum_{j=1}^{M} A_i \cdot B_j \cdot \lfloor \frac{i}{j} \rfloor j=\sum_{i=1}^{N} A_i\sum_{j=1}^{M} f(j) \cdot \lfloor \frac{i}{j} \rfloor$$

$$f(j)=B_j \cdot j$$

不过这个的复杂度是 $O(N \sqrt N)$，可能不太能接受。

所以考虑枚举 $j$，可以参考类似整除分块的思路，将 $\lfloor \frac{i}{j} \rfloor$ 相等的部分放在一起做。想让 $\lfloor \frac{i}{j} \rfloor$ 等于 $k$，则 $jk \le i < (j+1)k$，所以枚举 $k$ 的次数是 $\lfloor\frac{N}{j}\rfloor$，总次数是调和级数，复杂度为 $O(N \log N)$。这种做法是这样的形式：

$$\sum_{i=1}^{N} \sum_{j=1}^{M} A_i \cdot B_j \cdot \lfloor \frac{i}{j} \rfloor j=\sum_{j=1}^{M} B_j \cdot j \sum_{k=1}^{\lfloor\frac{N}{j}\rfloor} k \sum_{i=jk}^{\min((j+1)k-1, N)}A_i$$

这里 $\displaystyle \sum_{i=jk}^{\min((j+1)k-1, N)}A_i$ 的部分显然可以直接用前缀和预处理。

```cpp
#include <cstdio>
#include <iostream>
#include <cstring>
#include <algorithm>

using namespace std;

typedef long long LL;

const int N = 500010;
const LL MOD = 998244353;

int n, m;
LL a[N], b[N];
LL sa[N];
LL ans;

int main(){
    scanf("%d%d", &n, &m);
    for(int i = 1; i <= n; i++){
        scanf("%lld", &a[i]);
        sa[i] = (sa[i - 1] + a[i]) % MOD;
    }
    LL sumb = 0;
    for(int i = 1; i <= m; i++){
        scanf("%lld", &b[i]);
        sumb = (sumb + b[i]) % MOD;
    }
    for(int i = 1; i <= n; i++)
        ans = (ans + a[i] * i % MOD * sumb % MOD) % MOD;

    for(int j = 1; j <= m; j++){
        LL tj = 0;
        for(int k = 1, l = j; l <= n; k++, l += j){
            int r = min(n, l + j - 1);
            LL seg = (sa[r] - sa[l - 1] + MOD) % MOD;
            tj = (tj + k * seg) % MOD;
        }
        ans = (ans - b[j] * j % MOD * tj % MOD) % MOD;
    }
    ans = (ans % MOD + MOD) % MOD;
    printf("%lld\n", ans);
    return 0;
}

```

---

