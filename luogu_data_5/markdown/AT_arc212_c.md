# AT_arc212_c [ARC212C] ABS Ball

- 难度：提高+/省选−（difficulty=5）
- 标签：组合数学, 二项式定理, 生成函数
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc212_c

## 题目描述

有 $N$ 个白球。首先，你需要将每个球涂成红色或蓝色。

然后，你将这 $N$ 个已被涂成红色或蓝色的球放入 $M$ 个可区分的盒子之中。

设 $a_i$ 和 $b_i$ 分别表示第 $i$ 个盒子中红球和蓝球的数量。

请你求出所有放球方式中，$\prod_{1\leq i \le M}|a_i-b_i|$ 的和，对 $998244353$ 取模。

这里，两种放球方式不同，当且仅当存在某个 $i$，使得 $a_i$ 或 $b_i$ 不同。

特别地，**球互相之间不区分**。

## 输入格式

输入从标准输入读取，格式如下：

> $N$   $M$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
2 1
```

### 样例输出 #1

```text
4
```

### 样例输入 #2

```text
5 7
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
10000000 5000000
```

### 样例输出 #3

```text
965172629
```

## 提示

## 样例解释 1

有三种方式将球放入盒子 1 中。  
如果你放入一个红球和一个蓝球，$|a_1-b_1|=0$。  
如果你放入两个红球或两个蓝球，$|a_1-b_1|=2$。  
所以答案为 $0+2+2=4$。

## 数据范围

- $1 \leq N,M \leq 10^7$
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 15 篇，已抓取 15 篇）

### 题解 1：题解：AT_arc212_c [ARC212C] ABS Ball

- 作者：qejwdi（UID 1008635）
- 发布时间：2026-01-13 21:37
- 点赞：18
- 原文链接：https://www.luogu.com.cn/article/dxrsztr5

很不错的题，赛后 vp 10min 写完了，来个正经组合意义题解。

前置芝士：product trick

> product trick：
> 把 $n$ 个数 $a_i$ 的乘积看成有 $n$ 个盒子，第 $i$ 个盒子有 $a_i$ 个球，每个盒子选一个球染色的方案数。

首先 $|a_i-b_i|$ 的绝对值很碍眼，发现 $a_i,b_i$ 交换就可以成为一种方案（显然 $a_i \ne b_i$，否则对答案无贡献，积为 $0$），因此可以强制钦定 $a_i>b_i$，答案最后答案乘上 $2^m$ 即可。

然后考虑 **所有 $a_i-b_i$ 的乘积** 这件事情，乘积的刻画方法可以联想到 product trick，但是 $a_i-b_i$ 确实不好直接用，因此考虑直接强令 $c_i=a_i-b_i$。

这个时候可以这样算答案：枚举所有 $c_i$ 的情况，然后对于每一种 $c_i$ 的情况，算出来它们的乘积，然后再算出来有多少种 $\{a_i\},\{b_i\}$ 满足 $c_i=a_i-b_i$，把这两个东西乘起来再对所有情况求和即是答案。

先考虑对于一种 $\{c_i\}$ 怎么算 $\{a_i\},\{b_i\}$ 的方案数，既然已经知道了 $c_i=a_i-b_i$，所以 $a_i=b_i+c_i$（这说明之用对 $a,b$ 中的一个计数，另一个因为 $c$ 确定就自然确定）。然而还知道 $\sum (a_i+b_i)=n$，代入得 $\sum (2b_i+c_i)=n$，即 $\sum b_i=\frac{n-\sum c_i}{2}$，显然做一个简单的插板法即可得到答案。

此时我们发现 $c$ 对应的方案数仅仅与 $\sum c_i$ 有关，考虑枚举 $\sum c_i=S$，此时每一种 $c$ 的情况算出来 $\prod c_i$ 再乘上 $\{a_i\},\{b_i\}$ 的方案数即可。可以发现现在就是要求所有情况下 $\prod c_i$ 的和。

此时考虑 product trick，此时将 product trick 和插板法结合起来就相当于是你需要放 $m-1$ 个插板球，$m$ 个红色球，$n-m$ 个普通球，满足两个插板间恰好一个红色球，求方案数。你发现直接限制是困难的，但是你可以考虑直接把所有插板球和红色球的位置预先选出来，此时它们的位置就固定了，所有方案数就是从所有位置中选出 $m+m-1=2m-1$ 个位置的方案数。组合数算一下即可。

这样就做完了。感谢观看，爱你。

---

### 题解 2：AT_arc212_c ABS Ball 题解

- 作者：Gold14526（UID 345930）
- 发布时间：2026-01-11 22:32
- 点赞：12
- 原文链接：https://www.luogu.com.cn/article/ur7x58ry

我不会 GF，所以我不用 GF，我用组合意义。

---

考虑 $|a_i-b_i|$ 的乘积相当于是先将红蓝的匹配，然后求出剩下的球的个数的乘积。

枚举匹配的数量 $p$，那么将匹配放进各个箱子的方案数是简单的，为 $\binom{p+m-1}{m-1}$。

接下来考虑剩下的球放入箱子的方案，包含每个箱子剩下几个球和什么颜色的球两部分。

由于如果有一个箱子不剩下球，那么乘积就为 $0$，所以我们只需要考虑每个箱子都有至少一个球的情况，既然如此，每个箱子都有剩下红球和剩下蓝球两种方案，那么每个箱子中球的方案数就为 $2^m$。

于是只需要考虑每个箱子剩下几个球，即要求 $n-2p$ 个球放入 $m$ 个箱子的所有方案里每个箱子中球的个数的乘积，这相当于，对于每个方案，求出从每个箱子里各拿出一个球有多少种方案。

这可以用插板法解决，我们一共插 $2m-1$ 个板，把所有第奇数个板换成选出的球即可，方案数为 $\binom{n-2p+m-1}{2m-1}$。

所以答案为：

$$\sum_{p}2^m\binom{p+m-1}{m-1}\binom{n-2p+m-1}{2m-1}$$

---

### 题解 3：题解：AT_arc212_c [ARC212C] ABS Ball / [SNOW] - 3

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-01-13 23:24
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/nd4n4dca

组合意义拯救世界！！！

极限推出式子并写完，喜提 2 Kyu！

---

首先产生贡献的方案一定得保证每个盒子里都有球，另外显然也不会考虑某个盒子里存在红球蓝球一样多的方案。

于是产生贡献的方案每个盒子里的球必然有一多一少，考虑反转颜色，注意到是不同方案但贡献相同，于是不妨将形式一样仅反转颜色的贡献拆出去。

所以此时我们钦定每个盒子里都有红球数量大于蓝球数量，最后的答案是以此为标准求出的贡献乘上反转能得到的贡献，也就是乘上 $2^M$。

那么我们接下来考虑这个弱化一点的问题。

注意到相减之后相当于从盒子中同时扔掉了所有的蓝球与对应数目的红球，于是可以枚举扔掉的球的数量（也就是枚举蓝球数量），这样只需要对每种情况算将一堆球（扔掉后剩下的球）分成 $M$ 堆后各堆之积的贡献总和就做完了。

形式化的说，假设剩下 $x\ge M$ 个球，我们需要求：

$$\sum_{a_1+a_2+\dots+a_M=x}\prod_{i=1}^M a_i$$

对于后面的那个式子有这样一个很常用（？）的转化，我们定义数列 $b$ 满足 $0\le b_i<a_i$，对于每一个 $a$ 满足条件的数列 $b$ 个数就是后面那个式子的答案。

这有什么用呢？其实这个 $b_i$ 相当于在每个 $a_i$ 中选择一个数，也就相当于是在每个 $a_i$ 中插一个板子的方案数。注意可以插到堆底但不能插到堆顶。

然后 $a_i$ 是怎么算的呢？在 $x$ 个球里插板子。

诶？那不就是在 $x$ 个球里插板子吗！！！

但是插板子的规则不统一，如果是插在堆底那么相当于两个板子插在了同一个空里，如果区分板子的种类那么又会变的复杂。

考虑这么一步转化：

我们令 $c_i=a_i-1\ge0$，同时设 $D=\sum c=x-M$。

此时我们相当于是提前往每一个盒子内都放了至少一个球。

于是对于 $c$ 而言，我们可以在 $D$ 里面分配到 $0$ 个球，然后对于每一个 $c_i$，我们插的板子可以插在两端（原先的堆顶被假设已经放进去了）。

于是这就相当于把 $D$ 个球放进 $2M$ 个盒子里且允许为空的方案数。

那么答案显然就是：

$$\binom{D+2M-1}{2M-1}=\binom{x+M-1}{2M-1}$$

然后就是最开始钦定的蓝球其分布盒子的方案也有贡献，假设有 $i$ 个蓝球，那么这部分的贡献为：

$$\binom{i+M-1}{M-1}$$

依据这个同时也可以得到 $x=N-2i$。

于是综合以上可以得到最终答案的式子：

$$2^M\sum_{i=0}^{x\ge M}\binom{i+M-1}{M-1}\binom{x+M-1}{2M-1}$$

预处理组合数，做完了。

时间复杂度线性。

```cpp
#include<bits/stdc++.h>
#define lowbit(x) x&(-x)
#define mod 998244353
#define int long long
using namespace std;
int qpow(int a,int b=mod-2){
    int ans=1;
    while(b){
        if(b&1)ans=ans*a%mod;
        a=a*a%mod;
        b>>=1;
    }
    return ans;
}
int A[20000005],inv[20000005];
int c(int x,int y){
    return A[x]*inv[x-y]%mod*inv[y]%mod;
}
void solve(){
    int n,m;
    cin>>n>>m;
    A[0]=1;
    for(int i=1;i<=n+m;i++)
    A[i]=A[i-1]*i%mod;
    inv[n+m]=qpow(A[n+m]);
    for(int i=n+m;i;i--)
    inv[i-1]=inv[i]*i%mod;
    int ans=0;
    for(int i=0;i*2+m<=n;i++){
        int x=n-2*i;
        ans=(ans+c(i+m-1,m-1)*c(x+m-1,2*m-1)%mod)%mod;
    }
    cout<<ans*qpow(2,m)%mod;
}
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0),cout.tie(0);
    int t=1;
    // cin>>t;
    while(t--)solve();
    return 0;
}
// 那是间诚实商店。
// 没有人顾店的这里只放了一个钱箱，上头写著「苹果一个一枚铜币，请依照购买数量投入箱中」。
// 由于无论哪家店都不肯卖她食物，她最近几餐都只能吃这里的苹果果腹。

// —— 真想偶而让妹妹吃点苹果以外的东西。
// 边这么想，爱丽洁边将苹果塞进袋里，接著把苹果个数的铜币投进箱中。

// 然而 ——
```

---

### 题解 4：ARC212C 题解

- 作者：Danielcdo（UID 971103）
- 发布时间：2026-01-12 11:31
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/2rc630yo

### 前言
场上 1h 40min 死磕没做出来，只会 $O(nm)$。写篇题解记录一下，参考了官方题解。

### 分步计算1
我们发现一种分配的方案产生的贡献是 $a_i$ 和 $b_i$ 的差的绝对值，所以考虑先从 $n$ 个球中选出 $i$ 个球（$i$ 为偶数），分成 $\frac{i}{2}$ 组，每组为一红一蓝，可以看成一个紫色的大球。将这些紫球分配到 $m$ 个盒子中，这样每个盒子产生的贡献仍然是 0（因为红蓝数量一样多）。

这样分配的方案数为 $C_{\frac{i}{2}+m-1}^{m-1}$。为什么？因为分配方法可以看成把紫球排成一排，我们需要在其中选 $m-1$ 个位置放隔板。由于两个隔板之间可能没有球，所以我们把球和隔板看成整体，这样就一共有 $\frac{i}{2}+m-1$ 个位置，在其中 $m-1$ 个位置放隔板，其余位置放球，就能够构成一种分配方案，所以分配方案可以用简单组合数表示。

### 分步计算2
分配完紫球后，这样就还剩下 $k=n-i$ 个白球，我们将这 $k$ 个白球也分配到盒子中，这样每个盒子的贡献就是放入的白球数量（因为白球放入后都会被染成相同颜色）。假设 $x_i$ 表示第 $i$ 个盒子中白球数量，这样问题就变成了所有满足 $\sum x_i=k$ 的 $x$，$\prod x_i$ 的和。

这个式子难以直接计算，所以我们考虑给它赋予实际意义。将 $k$ 个白球分入 $m$ 个盒子中，从每个盒子中选出一个白球（盒子内的球看做不同），能得到的选法总数。

依旧考虑隔板法，一共有 $k$ 个球、 $m-1$ 个隔板，看成整体后就有 $k+m-1$ 个位置。由于被选中的 $m$ 个球和隔板一定是交替放置，所以将他们看成整体，也就是有 $2m-1$ 个隔板，因为确定这 $2m-1$ 个要选的位置后，直接交替放置选中球和隔板就能得出一种方案，然后在剩下的位置都放入未被选中的球即可。所以答案为 $C_{k+m-1}^{2m-1}$。

### 答案
综合上述两步计算，最终得到答案算式：

$ans=\sum_{i=0}^{n}  C_{\frac{i}{2}+m-1}^{m-1} \times C_{k+m-1}^{2m-1} \times 2^m \space[i \equiv 0 \bmod 2]$

为什么要乘上 $2^m$？因为每个盒子中红球和蓝球的数量可以交换，这样贡献不变，但是是新的方案。实现就预处理组合数即可，时间复杂度 $O(n)$。

### 代码
虽然有了式子已经不用看代码了，但还是贴一下吧。
```cpp
#include <iostream>
#include <cstdio>
using namespace std;
typedef long long LL;
LL read()
{
	char c=getchar();
	LL f=1,x=0;
	while(c<'0'||c>'9')
	{
		if(c=='-') f=-1;
		c=getchar();
	}
	while(c>='0'&&c<='9')
	{
		x=(x<<1)+(x<<3)+(c^'0');
		c=getchar();
	}
	return x*f;
}
void print(LL x)
{
	if(x<0)
	{
		putchar('-');
		x=-x;
	}
	if(x>9) print(x/10);
	putchar(x%10+'0');
}
const LL mod=998244353;
const int N=1e7+5;
LL n,m,ans,inv[N<<1],jc[N<<1];
void init()
{
	inv[1]=1;
	for(LL i=2;i<=2e7;i++) inv[i]=(mod-mod/i)*inv[mod%i]%mod;
	inv[0]=jc[0]=1;
	for(LL i=1;i<=2e7;i++)
	{
		jc[i]=jc[i-1]*i%mod;
		inv[i]=inv[i-1]*inv[i]%mod;
	}
}
LL C(LL x,LL y)
{
	if(x<y||x<0||y<0) return 0;
	return jc[x]*inv[y]%mod*inv[x-y]%mod;
}
int main()
{
	init();
	n=read();
	m=read();
	for(LL i=0;i<=n;i+=2)
	{
		LL k=n-i;
		ans+=C(i/2+m-1,m-1)*C(k+m-1,2*m-1)%mod;
		if(ans>=mod) ans-=mod;
	}
	while(m--)
	{
		ans*=2;
		if(ans>=mod) ans-=mod;
	}
	print(ans);
	return 0;
}
```

---

### 题解 5：题解：AT_arc212_c [ARC212C] ABS Ball

- 作者：晴空一鹤（UID 158400）
- 发布时间：2026-01-14 08:59
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/n4rtc100

有趣的事实：做完这个题后尝试把这个题直接丢给 AI，发现几乎所有的 AI 都会做。

首先枚举没有贡献的部分，即 $\sum\min(a_i,b_i)$，记为 $x$ ，则相当于把 $x$ 分成 $m$ 份，允许为空，方案数为 $x+m-1\choose x$。剩下 $n-2x$ 个球分成 $m$ 份，贡献为每一份球数的乘积，写成生成函数就是求 $(x+2x^2+3x^3+...)^m$ 的 $n-2x$ 次项系数，写成封闭形式 $\frac{x}{(1-x)^{2m}}$ 后用广义二项式定理展开可得系数为 $n-2x+m-1\choose 2m-1$，所以答案就是 $2^m\sum {x+m-1\choose {x}} {n-2x+m-1\choose 2m-1}$。那么预处理阶乘和逆元即可 $O(n)$ 解决。

---

### 题解 6：题解：AT_arc212_c [ARC212C] ABS Ball

- 作者：wzr0507（UID 961007）
- 发布时间：2026-01-13 13:21
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/kkdomo8x

生成函数白学了，场上没过。场后想出来了，恼怒。柿子都不会推了，丢脸了。

给出一种不怎么需要脑子的生成函数做法，没有用到任何很难的信息学知识，但是需要推柿子功底。首先强制 $a_i>b_i$，计算结果时再乘上 $2^m$ 即可。显然是对的。

然后令 $c_i=a_i-b_i$，则容易发现答案只会依赖于 $c$ 数组。对于固定的 $k$，考虑求出满足 $$\sum{c_i}=k$$ 的所有方案的答案。此时将不包含在 $c$ 当中的球单独考虑，考虑插板，相当于用 $m-1$ 个板子将 $$\frac{n-k}{2}$$ 个元素分开，即 $$\binom{m-1+\frac{n-k}{2}}{m-1}$$。接下来才是重点：怎么计算满足 $$\sum{c_i}=k$$ 的所有方案的 $$\prod{c_i}$$ 之和。首先显然有：
$$ans=[x^k]\begin{aligned}(\lim_{len\to\infty}\sum_{i=0}^{len}i\times{x^i})^m\end{aligned}$$
然后先把中间化简：
$$\begin{aligned}[x^k](\lim_{len\to\infty}\sum_{i=0}^{len}i\times{x^i})^m&=[x^k](\lim_{len\to\infty}\sum_{i=1}^{len}\sum_{j=i}^{len}x^j)^m\\&=[x^k](\lim_{len\to\infty}\sum_{i=1}^{len}\frac{x^{len+1}-1}{x-1}-\frac{x^{i}-1}{x-1})^m\\&=[x^k](\lim_{len\to\infty}\sum_{i=1}^{len}\frac{-1}{x-1}-\frac{x^{i}-1}{x-1})^m\\&=[x^k](\lim_{len\to\infty}\sum_{i=1}^{len}\frac{-x^i}{x-1})^m\\&=[x^k](\lim_{len\to\infty}-\frac{\frac{x^{len+1}-x}{x-1}}{x-1})^m\\&=[x^k](\lim_{len\to\infty}-\frac{x^{len+1}-x}{(x-1)^2})^m\\&=[x^k](\lim_{len\to\infty}\frac{x}{(x-1)^2})^m\\&=[x^k]\frac{x^m}{(x-1)^{2m}}
\end{aligned}$$
你知道这个结论可以不用推，不过我不知道。接下来一步，注意到在 $x=0$ 处泰勒展开（描述不严谨请谅解）得到的柿子是：
$$\begin{aligned}\operatorname{f}(x)=\sum_{i=0}^{\infty}\frac{\operatorname{f}(0)^{(i)}}{i!}x^i\end{aligned}$$
因此若视作 $\begin{aligned}\operatorname{f}(x)=\frac{(x+1)^m}{x^{2m}}\end{aligned}$，相当于求 $\operatorname{f}^{(k)}(-1)$。化简后将 $x=-1$ 带入。
$$\begin{aligned}\operatorname{f}^{(k)}(x)&=(\frac{(x+1)^m}{x^{2m}})^{(k)}\\&=(\frac{1}{x^{2m}}\times\sum_{i=0}^m\binom{m}{i}x^i)^{(k)}\\&=(\sum_{i=0}^m\binom{m}{i}x^{i-2m})^{(k)}\\&=\sum_{i=0}^m\binom{m}{i}(x^{i-2m})^{(k)}\\&=\sum_{i=0}^m\binom{m}{i}(i-2m)^{\underline{k}}x^{i-2m-k}\\&=\sum_{i=0}^m\binom{m}{i}(2m-i+k-1)^{\underline{k}}x^{i-2m-k}(-1)^{k}\\&=\sum_{i=0}^m\binom{m}{i}(2m-i+k-1)^{\underline{k}}(-1)^{i-2m-k}(-1)^{k}\\&=\sum_{i=0}^m\binom{m}{i}(2m-i+k-1)^{\underline{k}}(-1)^i\end{aligned}$$
带入原式化简
$$\begin{aligned}[x^k]\frac{x^m}{(x-1)^{2m}}&=\frac{\operatorname{f}^{(k)}(x)}{k!}\\&=\sum_{i=0}^m\binom{m}{i}\frac{(2m-i+k-1)^{\underline{k}}}{k!}(-1)^i\\&=\sum_{i=0}^m\binom{m}{i}\frac{(2m-i+k-1)!}{(2m-i-1)!k!}(-1)^i\\&=\sum_{i=0}^m\binom{2m-i+k-1}{k}\binom{m}{i}(-1)^i\end{aligned}$$
考虑这个东西的组合意义（感觉比直接考虑组合意义好做得多）。$(-1)^i$ 以及 $\binom{m}{i}$ 实在是没法不让人联想到容斥原理。我们发现这个柿子相当于在一个长度为 $2m+k-1$ 的序列中，在前 $m$ 个位置中钦定 $i$ 个不能选择，然后在其他所有位置放入 $k$ 个球。相当于每次考虑前 $m$ 个位置中被选择的数量 $<=m-i$ 的方案数，然后乘上一个容斥系数。这不就相当于用容斥钦定前 $m$ 个必须选择恰好 $m$ 个吗？那答案就是 $$\begin{aligned}\binom{m}{m}\binom{2m+k-1-m}{k-m}=\binom{m+k-1}{k-m}\end{aligned}$$
做完了。结果柿子给一下：
$$\begin{aligned}2^m\sum_{k=1}^{n}\binom{m-1+\frac{n-k}{2}}{m-1}\binom{m+k-1}{k-m}\end{aligned}$$
代码没有必要给。

---

### 题解 7：题解：AT_arc212_c [ARC212C] ABS Ball

- 作者：_O_v_O_（UID 782941）
- 发布时间：2026-01-13 12:36
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/c58vxcge

被自己的组合意义能力给菜笑了。

注意到绝对值很难处理，但是注意到假如我们交换 $a_i,b_i$ 那么最后那个式子算出来的值是不变的，所以我们不妨钦定 $a_i> b_i$（如果 $a_i=b_i$ 那么根本不会贡献因为最后式子的结果为 $0$），最后答案乘一个 $2^M$，代表交换 $a_i,b_i$。

式子变成了 $\prod_{i} (a_i-b_i)$ 但是还是很难处理啊，不妨令 $c_i=a_i-b_i$，枚举 $\sum b_i$，这样 $\sum c_i$ 就知道了，那么现在问题变成了下面两部分相乘：

- 求 $b_i$ 的分配方案数。
- 求所有 $c_i$ 的方案数中，$c_i$ 的乘积之和。

第一个是个经典问题，隔板法即可。

第二个转化为「所有 $c_i$ 的方案数中，在每个盒子中选一个的方案数之和」。我们钦定要选出的球，把这些球视为隔板，然后再添加 $m-1$ 个隔板，把剩下的球分开的方案数，很好算。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long

const int N=3e7+5,mod=998244353;
int fac[N],inv[N];
int ksm(int x,int y){
	int res=1;
	while(y){
		if(y&1) (res*=x)%=mod;
		(x*=x)%=mod;
		y>>=1;
	}
	return res;
}
int iv(int x){
	return ksm(x,mod-2);
}
void init(){
	fac[0]=inv[0]=1;
	for(int i=1;i<=N-5;i++) fac[i]=fac[i-1]*i%mod;
	inv[N-5]=ksm(fac[N-5],mod-2);
	for(int i=N-6;i>=0;i--) inv[i]=inv[i+1]*(i+1)%mod;
}
int C(int x,int y){
	if(x<0||y<0||x<y) return 0;
	return fac[x]*inv[x-y]%mod*inv[y]%mod;
}
int n,m;

signed main(){
	ios::sync_with_stdio(0);cin.tie(0);
	init();
	cin>>n>>m;
	int ans=0;
	for(int i=n%2;i<=n;i+=2){
		int a=(n-i)/2;
		(ans+=C(a+m-1,m-1)*C(i+m-1,2*m-1))%=mod;
	}
	cout<<(ans*ksm(2,m)%mod);
	return 0;
}
```

---

### 题解 8：题解：AT_arc212_c [ARC212C] ABS Ball

- 作者：bjt123（UID 1066612）
- 发布时间：2026-01-13 08:49
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/nvg297je

## [AT_arc212_c [ARC212C] ABS Ball](https://atcoder.jp/contests/arc212/tasks/arc212_c)

纪念一下第一次赛时用生成函数过题。

题意：有 $n$ 个不区分的球和 $m$ 个区分的箱子，先将所有球染成红色或蓝色再放到箱子里（允许空箱），设 $a_i,b_i$ 分别为第 $i$ 个箱子中红球和蓝球的数目，求所有方案的 $\prod_{i=1}^m |a_i-b_i| $ 之和。  
数据范围：$n,m\le 10^7$。

官解貌似是对组合意义进行分析，注意到我不会组合意义，所以采用生成函数。

设 $k$ 个球放到一个盒子里的总贡献为 $f_k$，则有：
$$
f_k=\sum_{i=0}^k |i-(k-i)|=\sum_{i=0}^k |2i-k|
$$
当 $k$ 为偶数时：
$$
f_k=\sum_{i=0}^k |2i-k|=2\sum_{i=1}^{\frac{k}{2}}2i=\frac{k^2+2k}{2}
$$
当 $k$ 为奇数时：
$$
f_k=\sum_{i=0}^k |2i-k|=2\sum_{i=1}^{\frac{k+1}{2}}(2i-1)=\frac{k^2+2k+1}{2}
$$
将两式综合起来可得：
$$
f_k=\frac{k^2+2k+1-[k \bmod 2=0]}{2}
$$
这个 $\frac{1}{2}$ 对每个箱子都有，那么我们不妨把它去掉，并在最后把答案乘上 $\frac{1}{2^m}$，于是我们有：
$$
g_k=k^2+2k+1-[k \bmod 2=0]
$$
设 $g$ 的生成函数为 $F$，则我们要求的就是 $\frac{1}{2^m}[x^n]F^m$，使用多项式快速幂可以做到 $O(n\log n)$，然而无法通过本题，那么我们先推导一下 $F$。

先处理 $\sum_{i=0}^{\infty}(i^2+2i+1)x^i$，为此考虑对 $\frac{1}{1-x}$ 求导。
$$
\begin{aligned}
\frac{1}{1-x}&=\sum_{i=0}^{\infty}{x^i} \\
(\frac{1}{1-x})'=\frac{1}{(1-x)^2}&=\sum_{i=0}^{\infty}(i+1)x^i \\
(\frac{1}{1-x})''=\frac{2}{(1-x)^3}&=\sum_{i=0}^{\infty}(i^2+3i+2)x^i
\end{aligned} \\
\sum_{i=0}^{\infty}(i^2+2i+1)x^i=\sum_{i=0}^{\infty}(i^2+3i+2)x^i-\sum_{i=0}^{\infty}(i+1)x^i=\frac{2}{(1-x)^3}-\frac{1}{(1-x)^2}
$$
再考虑 $\sum_{i=0}^{\infty}[i \bmod 2=0]x^i$。
$$
\begin{aligned}
\sum_{i=0}^{\infty}{x^i}&=\frac{1}{1-x} \\
\sum_{i=0}^{\infty}[i \bmod 2=0]x^i=\sum_{i=0}^{\infty}{x^{2i}}&=\frac{1}{1-x^2} \\
\end{aligned} \\
$$
所以：
$$
\begin{aligned}
F&=\sum_{i=0}^{\infty}(i^2+2i+1-[i \bmod 2=0])x^i \\
&=\frac{2}{(1-x)^3}-\frac{1}{(1-x)^2}-\frac{1}{1-x^2} \\
&=\frac{1}{1-x}(\frac{2}{(1-x)^2}-\frac{1}{1-x}-\frac{1}{1+x}) \\
&=\frac{1}{1-x}(\frac{2}{(1-x)^2}-\frac{2}{1-x^2}) \\
&=\frac{2}{(1-x)^2}(\frac{1}{1-x}-\frac{1}{1+x}) \\
&=\frac{4x}{(1-x)^2(1-x^2)}
\end{aligned}
$$
再代入原式。
$$
\begin{aligned}
\frac{1}{2^m}[x^n]F^m&=\frac{1}{2^m}[x^n](\frac{4x}{(1-x)^2(1-x^2)})^m \\
&=\frac{1}{2^m}[x^n]4^mx^m\frac{1}{(1-x)^{2m}}\frac{1}{(1-x^2)^m} \\
&=2^m[x^n]x^m\frac{1}{(1-x)^{2m}}\frac{1}{(1-x^2)^m}
\end{aligned}
$$
当 $m>n$ 时答案为 $0$，否则结果为：
$$
\begin{aligned}
&2^m[x^n]x^m\frac{1}{(1-x)^{2m}}\frac{1}{(1-x^2)^m} \\
=&2^m[x^{n-m}]\frac{1}{(1-x)^{2m}}\frac{1}{(1-x^2)^m} \\
=&2^m[x^{n-m}](\sum_{i=0}^{\infty}\binom{i+2m-1}{i}x^i)(\sum_{i=0}^{\infty}\binom{i+m-1}{i}x^{2i}) \\
=&2^m\sum_{i=0}^{n-m} [i \bmod 2=0]\binom{\frac{i}{2}+m-1}{\frac{i}{2}}\binom{n-i+m-1}{n-m-i}
\end{aligned}
$$
预处理阶乘及逆元后可以 $O(n)$ 求出。

代码：
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;

const int M = 2.05e7 , mod = 998244353;
int qpow(int x , int y){
	int res = 1;
	while(y){
		if(y & 1) res = res * x % mod;
		x = x * x % mod , y >>= 1;
	}
	return res;
}
int n , m , jc[M] , jc_[M] , ans;

int C(int x , int y){ return jc[x] * jc_[y] % mod * jc_[x - y] % mod; }
signed main(){
	jc[0] = jc_[0] = 1;
	for(int i = 1; i < M; ++i) jc[i] = jc[i - 1] * i % mod;
	jc_[M - 1] = qpow(jc[M - 1] , mod - 2);
	for(int i = M - 1; i; --i) jc_[i - 1] = jc_[i] * i % mod;

	cin>>n>>m;
	if(n < m){ cout<<"0\n"; return 0; }
	for(int i = 0; i <= n - m; i += 2) (ans += C(n - i + m - 1 , n - m - i) * C(i / 2 + m - 1 , i / 2)) %= mod;
	cout<<(ans * qpow(2 , m) % mod)<<'\n';

	return 0;
}

```

---

### 题解 9：题解：AT_arc212_c [ARC212C] ABS Ball

- 作者：DimStar（UID 755179）
- 发布时间：2026-01-13 09:48
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/ih043f4i

## 前言

只做了两道题 perf 有 1600？！

但是我 AT rating 只有 1000 多，被迫 Unrated。

## 题目大意

给定 $n$ 个完全相同的白球和 $m$ 个可区分的盒子，首先将每个白球涂成红色或蓝色，然后将这 $n$ 个球放进 $m$ 个盒子中。设盒子 $i$ 中有 $a_i$ 个红球和 $b_i$ 个蓝球，求所有不同方案的 $\prod_{i=1}^{m}|a_i-b_i|$ 之和，结果对 $998244353$ 取模。

两个方案被认为不同，当且仅当存在一个盒子 $i$，在两个方案中，$a_i$ 或 $b_i$ 至少有一个不同。

保证 $1\le n,m \le 10^7$。

## Solution

这种神秘数数题一般有两种思路，DP 做法或者拆贡献推式子的数学做法。

DP 不太可行，光状态数就有 $nm$ 个，赛时我还想了矩阵乘法优化发现甚至还是负优化……

那就只能考虑推式子了，现在我们先分析一下放置方案。

对于盒子 $i$，其中有 $\min(a_i, b_i)$ 对红蓝球不产生贡献，而剩下的 $|a_i - b_i|$ 个球产生贡献。

由于球完全相同，这两部分在贡献上独立，所以分开考虑这两种球。

设不产生贡献的球有 $k$ 个（即有 $\frac{k}{2}$ 个红蓝球对），则产生贡献的球有 $n-k$ 个，且有 $k \equiv 0 \pmod 2$。

发现不产生贡献的球的放置方案数是很简单的，就是普通的「允许有空组的分组问题」，可以通过插板法得到方案数为 $\binom{\frac{k}{2}+m-1}{m-1}$。

考虑如何计算产生贡献的球的放置方案数及其贡献，放置方案数也不难，是「不允许有空组的分组问题」，因为若有空组那么乘积就为 $0$ 了。

但发现乘积很难直接算，这里就需要一点巧思了，我们可以将其转化为组合问题，即将「$n-k$ 个球分为 $m$ 组，不允许有空组，再从每一个组中选一个」的方案数。

如何计算这个问题呢？这里有两种理解。

:::success[理解 1]{open}

注意到在每一组中我们恰好选取了一个球。将这个被选中的球视作“隔板”，则原来的每一组都会被划分成左右两个可能为空的“二级分组”。由于共有 $n-k$ 个球，而被选作隔板的有 $m$ 个，剩余的 $n-k-m$ 个球需要分配到这 $2m$ 个二级分组中，并且**允许出现空组**，方案数为 $\binom{n-k-m+2m-1}{2m-1}$。

:::

:::success[理解 2]{open}
对于这 $n-k$ 个球，我们先用 $m-1$ 个隔板将其划分为 $m$ 组，并从每一组中各选出一个球。若将这些隔板也视作特殊的球，则整个过程等价于从总计 $n-k+m-1$ 个“球”中选出 $2m-1$ 个作为选出的球和隔板的位置，方案数 $\binom{n-k+m-1}{2m-1}$。
:::

这样，问题就变得简单了。接下来枚举 $k$，将每个 $k$ 对应的结果累加起来。但这还不是最终答案，因为我们忽略了染色方案。

这个方案数是 $2^m$，因为对于每一个盒子内产生贡献的的球，我们都可以将其全部染色为红色或蓝色，有 $m$ 个盒子，总共就是 $2^m$ 种方案。

形式化地，答案如下：

$$
\sum_{k=0}^{n-m} [k \equiv 0 \pmod 2]\times \binom{\frac{k}{2}+m-1}{m-1}\times \binom{n-k+m-1}{2m-1}\times 2^m
$$

## 时间复杂度

- 需要预处理阶乘和阶乘逆元以计算组合数，复杂度 $\mathcal{O}(n)$。

- 枚举 $k$ 并计算结果复杂度 $\mathcal{O}(n)$。

总时间复杂度为 $\mathcal{O}(n)$。

## Code

```cpp
#include <bits/stdc++.h>
namespace FastIO
{
    template <typename T>
    inline void read(T &x)
    {
        short neg = 1;
        char ch;
        while (ch = getchar(), !isdigit(ch))
            if (ch == '-')
                neg = -1;
        x = ch - '0';
        while (ch = getchar(), isdigit(ch))
            x = (x << 3) + (x << 1) + (ch ^ '0');
        x *= neg;
    }
    template <typename T, typename... Args>
    inline void read(T &x, Args &...args)
    {
        read(x);
        read(args...);
    }
    template <typename T>
    inline void read(T *begin, T *end)
    {
        unsigned len = end - begin;
        for (unsigned i = 0; i < len; i++)
            read(*(begin + i));
    }
    template <typename T>
    inline void write(T x)
    {
        if (x < 0)
            putchar('-'), x = -x;
        if (x > 9)
            write(x / 10);
        putchar(x % 10 + '0');
    }
    template <typename T, typename... Args>
    inline void write(T x, Args... args)
    {
        write(x);
        putchar(' ');
        write(args...);
    }
    template <typename T>
    inline void write(T *begin, T *end)
    {
        unsigned len = end - begin;
        for (unsigned i = 0; i < len; i++)
            write(*(begin + i)), putchar(' ');
    }
}
using namespace FastIO;
using namespace std;
const long long mod = 998244353;
int n, m;
int p2m = 1;
int fac[20000005], inv[20000005], ifac[20000005];
void init()
{
    int c = 2;
    for (int j = 0; j <= 24; j++)
    {
        if (m & (1 << j))
            p2m = 1ll * p2m * c % mod;
        c = 1ll * c * c % mod;
    }
    fac[0] = 1, fac[1] = 1;
    inv[0] = 1, inv[1] = 1;
    ifac[0] = 1, ifac[1] = 1;
    for (int i = 2; i <= n + m; i++)
    {
        inv[i] = 1ll * (mod - mod / i) * inv[mod % i] % mod;
        fac[i] = 1ll * fac[i - 1] * i % mod;
        ifac[i] = 1ll * ifac[i - 1] * inv[i] % mod;
    }
}
int C(int n, int m)
{
    if (n < m || m < 0)
        return 0;
    if (n == m || m == 0)
        return 1;
    return 1ll * fac[n] * ifac[m] % mod * ifac[n - m] % mod;
}
void solve()
{
    read(n, m);
    init();
    long long ans = 0;
    for (int k = 0; k <= n - m; k += 2)
    {
        int x = C((k >> 1) + m - 1, m - 1);
        int y = C((n - k + m) - 1, 2 * m - 1);
        ans = (ans + 1ll * x * y % mod) % mod;
    }
    ans = ans * p2m % mod;
    write(ans);
    return;
}
signed main()
{
    int T = 1;
    while (T--)
        solve();
    return 0;
}
```

:::info[AI 使用说明]
题目大意部分根据 AI 翻译题面总结而成，并且该部分在写作完成后使用了 ChatGPT 5.2 进行润色。
:::

---

### 题解 10：题解：AT_arc212_c [ARC212C] ABS Ball

- 作者：Tom17（UID 523119）
- 发布时间：2026-01-13 16:39
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/vgph9too

考虑算一个箱子放入 $x$ 个球时，染色的方案的总贡献 $g(x)$。

$$g(x)=\sum_{a+b=x,a,b\ge 0}|a-b|$$

当 $x$ 为偶数时，答案为 $2 \sum_{i=0}^{\frac x 2-1} x-2i$。

当 $x$ 为奇数时，答案为 $2\sum_{i=0}^{\frac{x-1}{2}} x-2i$。

由于每个箱子独立，我们考虑用多项式求解。列出其 OGF，长这样

$$
G(x)=2x+4x^2+8x^3+12x^4+18x^5+24x^6+\cdots
$$

由生成函数的知识，取 $G(x)$ 的 $m$ 次幂，$x^n$ 项的系数即为答案。

（这里直接多项式快速幂或许可以做，但是复杂度会比较高，常数也比较大。并且由于 $998244353=119\times2^{23}+1$，$2^{23}$ 是小于 $n$ 的最大值的，直接多项式卷积可能会出错，故不考虑。）

考虑对 $G(x)$ 求封闭形式。

观察奇数和偶数的式子，或者直接观察 $G(x)$，发现其系数差分后，$x^k$ 上的系数为 $2\lceil\frac k 2\rceil$。

所以 

$$\begin{aligned}G_1(x)&=
G(x)-xG(x)\\&=\sum_{i=1}^{\infty} 2\lceil\frac i 2\rceil x^i
\end{aligned}
$$

观察形式，其系数每两项相同。每两项差分

$$\begin{aligned}
G_2(x)&=
G_1(x)-x^2G_1(x)\\&=\sum_{i=1}^{\infty} 2 x^i
\end{aligned}$$

对 $G^2$ 差分可得到

$$
G_2(x)-xG_2(x)=2x
$$

整理有

$$\begin{aligned}
(1-x)G(x)&=G_1(x)
\\
(1-x^2)G_1(x)&=G_2(x)
\\
(1-x)G_2(x)&=2x
\end{aligned}$$

故

$$
G(x)=\frac{2x}{(1-x)^2(1-x^2)}
$$

有

$$
G^m(x)=\frac{2^mx^m}{(1-x)^{2m}(1-x^2)^m}
$$

记 $F_1(x)=\frac{1}{(1-x)^{2m}}$，$F_2(x)=\frac{1}{(1-x^2)^m}$。

由于 $2^mx^m$ 的作用是将函数平移并乘上系数，所以我们取 $F_1(x)F_2(x)$ 的 $x^{n-m}$ 项系数再乘上 $2^m$ 即可。

倒推回 $\frac 1 {1-x}$ 和 $\frac 1 {1-x^2}$展开形式的系数。

有

$$\begin{aligned}
\frac 1 {1-x}&=1+x+x^2+x^3+\cdots\\
\frac 1 {1-x^2}&=1+x^2+x^4+x^6+\cdots
\end{aligned}$$

其 $m$ 次方考虑组合意义，就是从 $m$ 个相乘的多项式中每项相乘取其系数相乘后求和。使用插板法。

记 $[x^k]F(x)$ 为 $F(x)$ 在 $x^k$ 的系数。

有 

$$\begin{aligned}
[x^k]F_1(x)&=\binom{k+2m-1}{2m-1}
\end{aligned}$$

当 $k$ 为偶数时有

$$\begin{aligned}
[x^k]F_2(x)&=\binom{\frac k 2+m-1}{m-1}
\end{aligned}$$

$k$ 为奇数时系数为 $0$。

把两个式子列出来，求 $\sum_{i=0}^{n-m} ([x^i]F_1(x)) \times ([x^{n-m-i}] F_2(x))$，再乘上 $2^m$ 即可。

[代码](https://atcoder.jp/contests/arc212/submissions/72408335)。

---

### 题解 11：关于一种计数的讨论、ARC212C Solution

- 作者：Ptzyc（UID 1396482）
- 发布时间：2026-01-13 09:53
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/yr9i1x6x

# 在 Print 之前

在 [ARC212C](https://atcoder.jp/contests/arc212/tasks/arc212_c) 中，我们遇到了一种形如：

已知：

$$
\sum _{i=0} ^{m} x_i=k
$$

求所有：

$$
\prod _{i=0} ^{m} x_i
$$

的和的题，这引发我们对组合数学的进一步思考。

# 原式化简

我们可以注意到，如果想要 $\prod _{i=0} ^{m} x_i$ 产生贡献，那么 $\forall x_i$ 都不能为 0 。

由此我们可以将题面转化一下，可以理解为将 $k$ 个球放入 $m$ 个盒子中，且盒子内不为空，求每个盒子选出一个球的方案数。

可以考虑**插板法**，我们发现，选出来的 $m$ 个球与所插 $m-1$ 个板是交替出现的，由此我们可以把它们一起视作板，这样下来就将题目再次转化为了在 $k-m$ 个球中插入 $2 \times m-1$ 个板。

即原题的答案是：

$$
\binom {k+m-1}{2 \times m-1}
$$

# 例题（[ARC212C](https://atcoder.jp/contests/arc212/tasks/arc212_c)）

## 题目

有白球。首先，你把每个球涂成红色或蓝色。

然后，你把这些 $n$ 红色或蓝色的彩绘球放在 $m$ 可区分的盒子里。

设 $a_i$ 和 $b_i$ 分别为 $i$ \第1个盒子中红色球和蓝色球的个数。

求出 $\prod_{1\leq i \le m}|a_i-b_i|$ 对所有放置球的方式取模 $998244353$ 的和。

这里，两种放置球的方法是不同的，当且仅当 $a_i$ 和 $b_i$ 中至少有一个对于某些 $i$ 是不同的。

特别是，**球彼此之间是无法区分的**。

## Solution

我们发现一种分配的方案产生的贡献是 $a_i$ 和 $b_i$ 的差的绝对值，所以考虑先从 $n$ 个球中选出 $i$ 个球（$i$ 为偶数），分成 $i \div 2$ 组，每组为一红一蓝，这些球是不会做出贡献的，那么把它分在 $m$ 个盒子里的方案数是 $\binom {i \div 2 + m-1}{m-1}$（其实就是插板法）。

剩下 $n-i$ 个白色小球要放在 $m$ 个篮子里面，且在同一篮子里的白色小球颜色一致。

其实就是

已知：

$$
\sum _{i=0} ^{n} x_i=n-i
$$

求所有：

$$
\prod _{i=0} ^{n} x_i
$$

的和。

只不过需注意的是每个篮子中可以有两种染色方案，所以最终答案乘一个 $2^m$ 即可。

最终答案就是：

$$
\sum _{i=0}^{n} \binom {i \div 2 + m-1}{m-1} \times \binom {n-i+m-1}{2 \times m-1} \times 2^m \ [i \equiv 0 \mod 2]
$$

## Code

```cpp
#include <bits/stdc++.h>
#define pll pair<ll,ll>
#define pld pair<ld,ld>
typedef long long ll;
typedef long double ld;
typedef int praise_long_long;
namespace io {
    using namespace std;
    inline ll read () {
        char x=getchar();
        ll ans=0,f=1;
        while (x<'0'||x>'9') {
            if (x=='-') {
                f*=(-1);
            }
            x=getchar();
        }
        while (x>='0'&&x<='9') {
            ans*=10;
            ans+=(x-'0');
            x=getchar();
        }
        return ans*f;
    }
    void print (ll x) {
        if (x<0) {
            x=-x;
            putchar('-');
        }
        if (x>=10) {
            print(x/10);
        }
        putchar(x%10+'0');
    }
}
using namespace io;
const ll N=2e7+5,mod=998244353,inf=2e18;
const ld eps=1e-6;
ll n,m,sum[N],inv[N],ans;
inline void init () {
    inv[0]=inv[1]=1;
    for (ll i=2;i<=N-5;i++) {
        inv[i]=(mod-mod/i)*inv[mod%i]%mod;
    }
    sum[0]=1;
    for (ll i=1;i<=N-5;i++) {
        inv[i]*=inv[i-1];
        sum[i]=sum[i-1]*i;
        sum[i]%=mod;
        inv[i]%=mod;
    }
}
inline ll C (ll x,ll y) {
    if (x<y||y<0) {
        return 0;
    }
    return sum[x]*inv[y]%mod*inv[x-y]%mod;
}
inline ll qpow (ll x,ll y) {
    ll cnt=1;
    while (y) {
        if (y&1) {
            cnt*=x;
            cnt%=mod;
        }
        x*=x;
        x%=mod;
        y>>=1;
    }
    return cnt;
}
inline void solve () {
    n=read(),m=read();
    for (ll i=0;i<=n;i+=2) {
        ll num=n-i;
        ans+=C((i>>1)+m-1,m-1)%mod*C(num+m-1,m*2-1)%mod;
        ans%=mod;
    }
    print(ans*qpow(2,m)%mod);
}
praise_long_long main () {
    // freopen(".in","r",stdin);
    // freopen(".out","w",stdout);
    ll T=1;
    // T=read();
    init();
    while (T--) {
        solve();
    }
    return 0;
}
/**/
```

---

### 题解 12：题解：AT_arc212_c [ARC212C] ABS Ball

- 作者：cyq32ent（UID 435347）
- 发布时间：2026-01-13 21:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/f8wck4kt

很纯正的数学题。

有 $N$ 个不可区分的球，涂成红或蓝。然后，放到 $M$ 个可区分的盒子里。第 $i$ 个盒子里有 $a_i$ 个红球和 $b_i$ 个蓝球。求所有放置方法的 $\prod_{i=1}^M|a_i-b_i|$ 的和。

首先注意到 $|a_i-b_i|=a_i+b_i-2\min(a_i,b_i)$。我们只需要考虑所有 $a_i-b_i\neq 0$ 的情形。令 $k_i=|a_i-b_i|,c_i=\min(a_i,b_i)$，有 $N=\sum_{i=1}^M(2c_i+k_i)$。设 $T=\sum_{i=1}^Mc_i$，那么分配 $c_i$ 使得 $c_i$ 的和为 $T$ 的方案数为 $T+M-1\choose M-1$。然后我们考虑 $k_i$ 的部分。每个 $a_i-b_i$ 的符号可以为正或负，所以要乘上 $2^M$。我们要求的是

$$2^M\sum_{k_1,\cdots,k_M\geq 1,N-\sum_{i=1}^Mk_i 为非负偶数}{{\frac{N-\sum_{i=1}^Mk_i}2+M-1}\choose M-1}\prod_{i=1}^Mk_i$$

现在我们令 $x_i=k_i-1\geq 0$，则 $\prod k_i=\prod(x_i+1),\sum k_i=M+\sum x_i$。设 $S=\sum x_i,K=N-M$，那么我们要求 $K-S$ 为非负偶数。令 $j=\frac{K-S}2$，那么 $j\in[0,\lfloor \frac K2\rfloor]$。公式中的组合数变成了 $j+M-1\choose M-1$。这个时候就可以把关于 $j$ 的求和移到外面了：

$$2^M\sum_{j=0}^{\frac K2}{j+M-1\choose M-1}\sum_{x_1,\cdots,x_M\geq 0,\sum x_i=K-2j}\prod_{i=1}^M(x_i+1)$$

现在我们求里面的那个和式。我们注意到它的生成函数 $f(x)$ 是

$$(\sum_{x\geq 0}(1+x)t^x)^M=\frac1{(1-t)^{2M}}$$

由广义二项式定理，

$$(1-t)^{-2M}=\sum_{i=0}^{\infin}{2M+i-1\choose i}t^i$$

其中 $t^S$ 的系数是 $2M+S-1\choose 2M-1$。然后我们得到了最后的式子：

$$2^M\sum_{j=0}^{\lfloor \frac {N-M}2\rfloor}{M+j-1\choose M-1}{M+N-2j-1\choose N-M-2j}$$

特判一下 $N<M$ 即可。

```cpp
#include<bits/stdc++.h>
using namespace std;
using ll=long long;
const ll P=998244353;
ll qp(ll a,ll b){
	ll r=1;
	for(;b;b>>=1,a=a*a%P)if(b&1)r=r*a%P;
	return r;
}
ll N,M,K,V,f[20000005],fi[20000005];
int main(){
	cin>>N>>M;if(N<M)return cout<<0,0;
	K=N-M,V=N+M;
	f[0]=1;for(int i=1;i<=V;i++)f[i]=f[i-1]*i%P;
	fi[V]=qp(f[V],P-2);
	for(int i=V-1;~i;i--)fi[i]=fi[i+1]*(i+1)%P;
	ll pw2=qp(2,M),ans=0;
	for(int j=0;2*j<=K;j++){
		ll bi1=f[M+j-1]*fi[j]%P*fi[M-1]%P,
		bi2=f[2*M+K-2*j-1]*fi[K-2*j]%P*fi[2*M-1]%P;
		(ans+=bi1*bi2)%=P;
	}cout<<(ans*pw2)%P;
	return 0;
}
```

---

### 题解 13：题解：AT_arc212_c [ARC212C] ABS Ball

- 作者：biyi_mouse（UID 574849）
- 发布时间：2026-01-13 12:22
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/79e7306v

记 $x_i = |a_i - b_i|$，$y_i = \min(a_i, b_i)$设 $X = \sum x_i$，$Y = \sum y_i$，那么 $X + 2Y = N$。
    
$x_i$ 的每一项都必须 $>0$ 否则没有贡献。

先不考虑球染色，对于一对 $X, Y$，需要算：
$$
\sum_{x_i > 0, y_i \geq 0, \sum x = X, \sum y = Y} \prod x_i
$$
不妨让 $x_i \leftarrow x_i - 1$, $X \leftarrow X - M$。会发现 $y$ 这一块可以单独算，转化完后是要求：
$$
\binom{Y + M - 1}{Y}\sum_{x_i \geq 0, \sum x_i = X} \prod (x_i + 1)
$$
套路地把 $x_i + 1$ 当成 $0 \sim x_i$ 中取一个数的方案数，设 $p_i$ 为 $x_i$ 中选的数量，那么相当于对于每个 $x$ 算 $p$ 的数量，也就是统计 $(x, p)$ 的数量，但 $p$ 要被 $x$ 约束。

但你会发现把 $x$ 换成 $x - p$ 两个就独立了并且前后的方案数显然是一样的，或者说，你先枚举 $p$ 那么 $x$ 的一部分就被确定了，只要考虑另一部分即可。那么你需要统计 $(p, q)$ 的数量并且限制只有 $\sum p + \sum q = X$，这个的方案数就是 $\binom{2M + X - 1}{X}$。

于是方案数就是 $\binom{2M + X - 1}{X} \binom{Y + M - 1}{Y}$，然后球染色再乘一个 $2^M$。

然后枚举一下 $Y$ 对于这个东西求和即可。

---

### 题解 14：题解：AT_arc212_c [ARC212C] ABS Ball

- 作者：Risen_Wind（UID 427045）
- 发布时间：2026-01-13 11:16
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/bgleoel8

数数题（~~我恨数数~~）。

感谢大佬 [Getaway_Car](https://www.luogu.com.cn/user/725640) 和 [Mary3327](https://www.luogu.com.cn/user/971103) 的讲解。

首先我们很容易看到这个 $|a_i-b_i|$，我们会发现这个绝对值看着很烦，因为它会把负数翻转成正数。所以我们先来考虑一个很特殊的情况：$0$。

因为我们知道：$|0|=0$。它是唯一的不属于正数且不会发生改变的数。那要让 $|a_i-b_i|=0$，明显要让 $a_i=b_i$。

我们可以考虑总共选出来了 $i$ 个球，让这 $i$ 个球中红色和蓝色的个数对半分，然后红蓝一组放在一个盒子里。这样就能保证一个盒子里 $a=b$。因为一共有 $i$ 个球，所以红色球和蓝色球肯定各有 $\frac{i}{2}$ 个，并且 $i$ 一定为偶数。

现在就是考虑怎么放在盒子里的问题了。因为最终一定是红蓝一组进行搭配，所以我们直接把红球和蓝球合在一起看作一个球，一共就有 $\frac{i}{2}$ 个球。于是这个问题就变成了：要把 $\frac{i}{2}$ 个球放在 $m$ 个盒子里，**不保证每个盒子里都有球**，请问放的方案数是多少。

因为不保证每个盒子里都有球，所以普通的插板法肯定不能用。不过我们可以把这个“板子”看作是球，也就是说：我们现在有 $\frac{i}{2}+m-1$ 颗球（因为一共要插 $m-1$ 个板子）。那插板实际上就是在这些球里面选出 $m-1$ 个球作为板子，并且不用考虑是否相邻的问题。所以方案数实际上就等于在 $\frac{i}{2}+m-1$ 个球里面选出 $m-1$ 个球的方案数（不考虑顺序），答案明显为 $C_{\frac{i}{2}+m-1}^{m-1}$。

现在我们已经用掉了 $i$ 个球，还剩下 $j=n-i$ 个球。这些球是用来产生贡献的，也就是说：这些球染成的颜色全都一模一样。现在的问题就是这个：求出所有满足 $\sum x_i=j$ 的数列 $x$ 的 $\prod x_i$ 的和。

这个问题不好解决，我们考虑换种描述方法。因为 $\prod x_i$ 实际上就是“第 $i$ 个盒子里面有 $x_i$ 个球，求从每个盒子里面选出一个球的方案数”这个问题的答案。所以我们可以考虑这样一个问题：把 $j$ 个球分在 $m$ 个盒子里，并从每个盒子里选出一个球，求这个方案总数是多少。

因为要分球，所以我们还是考虑插板法。因为还要从每个盒子里面选出一个球，所以我们可以把这个选出的球看作是一个板子。于是我们一共有 $2m-1$ 个板子。同样，不考虑板子之间是否相邻，因此再次使用上面的方法可以得到答案就是 $C_{j+m-1}^{2m-1}$。

最后，因为我们把红色和蓝色颜色互换，原式保持不变，所以一个盒子里面就有 $2$ 种方案，总共有 $2^m$ 种方案。所以要对最终答案乘一个 $2^m$。

整理一下，最终答案应该就是下面这个式子：

$$2^m\cdot\sum_{i=1}^{\lfloor\frac{n}{2}\rfloor}C_{i+m-1}^{m-1}\cdot C_{n-2i+m-1}^{2m-1}$$

**代码实现：**

```cpp
#include<bits/stdc++.h>
#define int long long
#define code using
#define by namespace
#define plh std
code by plh;
namespace fastio
{
	inline int read()
	{
		int z=0,f=1;
		char c=getchar();
		if(c==EOF)
		{
			exit(0);
		}
		while(c<'0'||c>'9')
		{
			if(c=='-')
			{
				f=-1;
			}
			c=getchar();
		}
		while(c>='0'&&c<='9')
		{
			z=z*10+c-'0';
			c=getchar();
		}
		return z*f;
	}
	inline void write(int x)
	{
		if(x<0)
		{
			putchar('-');
			x=-x;
		}
		static int top=0,stk[106];
		while(x)
		{
			stk[++top]=x%10;
			x/=10;
		}
		if(!top)
		{
			stk[++top]=0;
		}
		while(top)
		{
			putchar(char(stk[top--]+'0'));
		}
	}
	inline void write(string s)
	{
		for(auto i:s)
		{
			putchar(i);
		}
	}
}
using namespace fastio;
int n,m,fac[20000006],inv[20000006];
const int mod=998244353;
int qpow(int x,int y)
{
	int z=1;
	while(y)
	{
		if(y&1)
		{
			z=z*x%mod;
		}
		x=x*x%mod;
		y>>=1;
	}
	return z;
}
int C(int x,int y)
{
	if(x>y)
	{
		return 0;
	}
	return fac[y]*inv[x]%mod*inv[y-x]%mod;
}
void solve()
{
	fac[0]=1;
	for(int i=1;i<=20000000;i++)
	{
		fac[i]=fac[i-1]*i%mod;
	}
	inv[20000000]=qpow(fac[20000000],mod-2);
	for(int i=19999999;i>=0;i--)
	{
		inv[i]=(i+1)*inv[i+1]%mod;
	}
	n=read(),m=read();
	int ans=0;
	for(int i=0;i<=n;i+=2)
	{
		ans=(ans+C(m-1,i/2+m-1)*C(2*m-1,n-i+m-1)%mod)%mod;
	}
	ans=ans*qpow(2,m)%mod;
	write(ans);
}
signed main()
{
	int T=1;
//	T=read();
	while(T--)
	{
		solve();
	}
	return 0;
}
```

---

### 题解 15：题解：AT_arc212_c [ARC212C] ABS Ball

- 作者：KingGojianOfYue（UID 765376）
- 发布时间：2026-01-13 09:02
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/wsahs113

你说得对，但是我是组合意义菜鸡加扩展二项式展开写假了导致结束 6min 后才切，又掉大分了。

考虑 $m=1$ 的情况，则有 $f_n=\sum_{i=1}^n|n-2i|=\frac{n^2+2n+\frac{1-(-1)^n}{2}}{2}$。

考虑生成函数，则答案为 $[x^n](\sum_{i\ge0}f_ix^i)^m$。

通过多项式快速幂可以做到 $O(n\log n)$，但数据范围是 $10^7$，显然会 T 掉。

考虑利用扩展二项式，先将 $f_i$ 变形：$f_i=\frac{n^2+2n+\frac{1-(-1)^n}{2}}{2}=\binom{i+2}{i}-\frac{1}{2}\binom{i+1}{i}-\frac{1}{2}\binom{i}{i}-\frac{(-1)^i}{2}\binom{i}{i}$。

将原式暴力化简：

$$[x^n](\sum_{i\ge0}f_ix^i)^m=[x^n](\sum_{i\ge0}\binom{i+2}{i}x^i-\frac{1}{2}\sum_{i\ge0}\binom{i+1}{i}x^i-\frac{1}{2}\sum_{i\ge0}\binom{i}{i}x^i-\frac{1}{2}\sum_{i\ge0}\binom{i}{i}(-x)^i)^m=[x^n](\frac{1}{(1-x)^3}-\frac{1}{2(1-x)^2}-\frac{1}{2(1-x)}-\frac{1}{2(1+x)})^m=[x^n]2^m\frac{1}{(1-x)^{3m}}\frac{1}{(1+x)^m}x^m=[x^{n-m}]2^m\frac{1}{(1-x)^{3m}}\frac{1}{(1+x)^m}$$

然后再用扩展二项式展开枚举组合数即可，时间复杂度为 $O(n+m)$。

代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
constexpr int mod=998244353;
inline long long quick_pow(long long x,int y)
{
	long long res=1;
	while(y){
		if(y&1)res=res*x%mod;
		x=x*x%mod;y>>=1;
	}return res;
	
}
constexpr int N=4e7+2;
long long fac[40000007],gac[40000007];
#define int long long
inline long long C(int n,int m){return fac[n]*gac[m]%mod*gac[n-m]%mod;}
signed main()
{
	ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
	int n,m,ans=0;
	cin>>n>>m;
	if(n<m){
		cout<<0;
		return 0;
	}
	fac[0]=1;
	for(int i=1;i<=N;++i)fac[i]=fac[i-1]*i%mod;
	gac[N]=quick_pow(fac[N],mod-2);
	for(int i=N-1;i>=0;--i)gac[i]=gac[i+1]*(i+1)%mod;
	for(int i=0;i<=n-m;++i){
		int calc=C(m+i-1,i)*C(3*m-1+(n-m-i),(n-m-i))%mod;
		if(i&1){ans+=mod-calc;}else ans+=calc;
		if(ans>=mod)ans-=mod;
	}
	cout<<ans*quick_pow(2,m)%mod;
	return 0;
}
```

---

