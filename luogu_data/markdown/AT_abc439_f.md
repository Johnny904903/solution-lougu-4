# AT_abc439_f [ABC439F] Beautiful Kadomatsu

- 难度：提高+/省选−（difficulty=4）
- 标签：树状数组, 组合数学, 前缀和
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc439_f

## 题目描述

一个长度为 $ k $ 的序列 $ a = (a_1, a_2, \ldots, a_k) $ 被定义为**门松型**的，定义如下：

- 令 $ x $ 为满足 $ 2 \leq i \leq k - 1, a_{i-1} < a_i $ 且 $ a_i > a_{i+1} $ 的整数 $ i $ 的个数。
- 令 $ y $ 为满足 $ 2 \leq i \leq k - 1, a_{i-1} > a_i $ 且 $ a_i < a_{i+1} $ 的整数 $ i $ 的个数。
- 序列 $ a $ 被称为**门松型**的，当且仅当 $ x > y $。

给你一个 $(1, 2, \ldots, N)$ 的排列 $ P $。

求 $ P $ 中门松型的（不一定连续的）子序列的数量，结果对 $998244353$ 取模。

## 输入格式

输入通过标准输入按以下格式给出：

> $N \\ P_1 \ P_2  \cdots \ P_N \\$

## 输出格式

输出答案（对 $998244353$ 取模）。

## 样例

### 样例输入 #1

```text
4
1 3 4 2
```

### 样例输出 #1

```text
4
```

### 样例输入 #2

```text
1
1
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
20
11 10 18 13 12 16 5 19 7 6 17 4 9 1 14 2 20 15 8 3
```

### 样例输出 #3

```text
431610
```

## 提示

## 样例解释1

在 $P$ 的子序列中，以下四个是“门松型”的：

- $(1, 3, 4, 2)$
- $(1, 3, 2)$
- $(1, 4, 2)$
- $(3, 4, 2)$

## 样例解释3

例如，子序列 $a = (10, 13, 12, 5, 7, 9, 20, 3)$ 是“门松型”的。

- 当 $i = 2, 7$ 时，有 $a_{i-1} < a_i$ 且 $a_i > a_{i+1}$，所以 $x = 2$。
- 当 $i = 4$ 时，有 $a_{i-1} > a_i$ 且 $a_i < a_{i+1}$，所以 $y = 1$。
- 由于 $x > y$，该子序列 $a$ 是“门松型”的。

## 限制

- 所有输入值均为整数。
- $ 1 \leq N \leq 3 \times 10^5 $
- $ P $ 是 $(1, 2, \ldots, N)$ 的一个排列。

## 题解（共 21 篇，已抓取 21 篇）

### 题解 1：AT_abc439_f 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2026-01-04 17:11
- 点赞：27
- 原文链接：https://www.luogu.com.cn/article/qm28lxfx

啊你管这叫 F？

哦好像还真是 F。

组合数学。

---

首先有一个性质：根据题目的定义，对于任意一个子序列，$x-y$ 都只有三种可能的取值 $-1,0,1$。题目就是要求 $x-y=1$。

然后我们可以发现，只要该子序列中存在 $i < j \le k < l$ 四个（也可能是三个）下标，并且 $a_i < a_j$，$a_k > a_l$，这个子序列就是合法的。注意，$i$ 和 $j$ 是该子序列前两个元素的下标，同理 $l$ 和 $k$ 是该子序列后两个元素的下标。

注意到可能 $j=k$，那么我们把这种情况单独拎出来考虑。

对于每个下标 $i$，求 $bf_i$（$bf$ 是 before 的缩写）和 $bh_i$（$bh$ 是 behind 的缩写），分别表示下标在 $i$ 前面和 $i$ 后面的比 $i$ 小的数字个数。可以跑两次树状数组轻松算出。

那么对于 $i < j = k < l$ 的这种情况就非常方便了，枚举这个 $j$（也就是 $k$），答案为 $bf_j \times bh_j$。

接着就是考虑 $i < j < k < l$ 的情况。这种会复杂些。

考虑枚举 $k$，那么 $l$ 的个数显而易见是 $bh_k$，如果枚举所有 $j$，那么还要乘上 $bf_j$ 是 $i$ 的个数。$j+1 \sim k-1$ 这一段的数字是可以随便取的，一共有 $k-j-1$ 个，所以还得乘上 $2^{k-j-1}$。

整理一下，得到如下式子：

$$\sum_{k=1}^{n} bh_k \times (\sum_{j=1}^{k-1} bf_j \times 2^{k-j-1} )$$

但是直接这样做是 $O(n^2)$ 的，过不去，需要优化。考虑对这个式子进行变形，如下：

$$\sum_{k=1}^{n} bh_k \times (\sum_{j=1}^{k-1} bf_j \times 2^{-j} ) \times 2^{k-1}$$

不难发现中间含 $j$ 的那个式子完全是可以用前缀和来维护的，并且甚至不需要开数组，在计算答案时同步维护即可。

这样时间复杂度就是线性的了，应对 $3 \times 10^5$ 的数据还是完全没有问题的啦。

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
const int N = 3e5+5;
const LL MOD = 998244353;
LL n,p[N],pw[N],ipw[N],bf[N],bh[N],c[N],Ans,sum;
LL read(){
    LL su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
void upd(int x){while(x<=n)c[x]++,x+=x&-x;return;}
LL ask(int x){LL res=0;while(x)res+=c[x],x-=x&-x;return res;}
LL QP(LL x,LL y){
    LL as=1;
    while(y){
        if(y&1)as=as*x%MOD;
        x=x*x%MOD,y>>=1;
    }return as;
}
int main(){
    n=read();pw[0]=1,ipw[0]=1;
    for(int i=1;i<=n;i++)p[i]=read();
    for(int i=1;i<=n;i++)
        pw[i]=pw[i-1]*2ll%MOD,ipw[i]=QP(pw[i],MOD-2);
    for(int i=1;i<=n;i++)bf[i]=ask(p[i]),upd(p[i]);
    for(int i=1;i<=n;i++)c[i]=0;
    for(int i=n;i>=1;i--)bh[i]=ask(p[i]),upd(p[i]);
    for(int i=1;i<=n;i++)Ans=(Ans+bf[i]*bh[i])%MOD;
    for(int i=2;i<n;i++)
        Ans=(Ans+bh[i]*sum%MOD*pw[i-1])%MOD,
        sum=(sum+bf[i]*ipw[i])%MOD;
    cout<<Ans<<"\n";
    return 0;
}
```

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 2：题解：AT_abc439_f [ABC439F] Beautiful Kadomatsu

- 作者：Inracle（UID 1255837）
- 发布时间：2026-01-04 14:37
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/73u8bsk9

来一个树状数组优化 DP 的做法。

### 思路

先定义一下，现在选择的一个数，大于前一个数叫上升，小于前一个数叫下降。然后我们观察满足要求的序列，发现，因为要 $x>y$，所以她一定是**满足开头上升、结尾下降**的序列。

我们设

- $u_i$ 为选了第 $i$ 个数，且之后选的下一个数必须**上升**的，满足**开头上升**的子序列个数，

- $d_i$ 为选了第 $i$ 个数，且之后选的下一个数必须**下降**的，满足**开头上升**的子序列个数。

考虑转移。对于 $i$，既可以从满足 $p_j < p_i$ 的 $u_j$ 转移，也可以从 $p_j > p_i$ 的 $d_j$ 转移，还有以 $p_i$ 开始这个子序列的贡献：因为合法子序列必须要有开头上升，所以这个 $1$（以 $p_i$ 开始这个子序列）只能加给 $u_i$。

因此，我们有：

- $u_i= \sum_{j=1}^{i-1}[p_j<p_i]u_j+\sum_{j=1}^{i-1}[p_j>p_i]d_j+1$

- $d_i= \sum_{j=1}^{i-1}[p_j<p_i]u_j+\sum_{j=1}^{i-1}[p_j>p_i]d_j$

而因为**最后结尾要下降**，所以有 $ans= \sum_{i=1}^{n}\sum_{j=1}^{i-1}[p_j>p_i]d_j$。

那么这一堆艾佛森括号的求和，可以用**权值树状数组**直接维护。做完了，时间复杂度 $O(n \log n)$。

```cpp
#include<bits/stdc++.h>
#define i128 __int128
#define ll long long
#define ull unsigned long long
#define db long double
#define Pii pair<int,int>
#define fi first
#define se second
#define inline
#define f(x,y) fixed<<setprecision(y)<<x
#define gc() (p1==p2&&(p2=(p1=buf)+fread(buf,1,rp,stdin),p1==p2)?EOF:*p1++)

using namespace std;
const int N=3e5+10;
const int mod=998244353;
const int rp=1e6+10;

int n,ans,p[N],u[N],d[N],cu[N],cd[N];
char buf[rp],*p1=buf,*p2=buf;

inline int read()
{
	int x=0,f=1; char c=0;
	while(!isdigit(c)) {if(c=='-') f=-1; c=gc();}
	while(isdigit(c)) x=(x<<3)+(x<<1)+(c^48),c=gc();
	return x*f;
}

inline char read_ch()
{
	char c=0;
	while((!isalpha(c))&&(!isdigit(c))) c=gc();
	return c;
}

inline void upd(int c[],int x,int v)//传一个数组指针进去，少写函数
{
	while(x<N)
	{
		c[x]=(c[x]+v)%mod;//记得模
		x+=x&-x;
	}
}

inline int get(int c[],int x)
{
	int v=0;
	while(x)
	{
		v=(v+c[x])%mod;
		x-=x&-x;
	}
	return v;
}

signed main()
{
	cin.tie(0)->sync_with_stdio(0);
	cin>>n;
	for(int i=1;i<=n;++i) cin>>p[i];
	for(int i=1;i<=n;++i)
	{
		u[i]=(get(cu,p[i]-1)+(get(cd,N-1)-get(cd,p[i]))%mod+1)%mod;//式子在上文
		d[i]=(get(cu,p[i]-1)+(get(cd,N-1)-get(cd,p[i]))%mod)%mod;
		ans=(ans+(get(cd,N-1)-get(cd,p[i]))%mod)%mod;//加上答案
		upd(cu,p[i],u[i]); upd(cd,p[i],d[i]);//把 u_i d_i 丢进去
	}
	cout<<(ans+mod)%mod;//ans 有可能处理完是负的！！！挂了一发/tuu
	return 0;
}
//但我还想做些什么 其实还想要说很多
```

---

### 题解 3：题解：AT_abc439_f AT_abc439_f [ABC439F] Beautiful Kadomatsu

- 作者：migrate（UID 1330274）
- 发布时间：2026-01-04 19:25
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/xnkh1h0f

应该是近几场 ABC 里质量最高的题。

先考虑原题中的条件相当于什么，我们定义每个满足 $a_{i-1}<a_i$ 且 $a_i>a_{i+1}$ 的 $i$ 为“峰”，$a_{i-1}>a_i$ 且 $a_i<a_{i+1}$ 的 $i$ 为“谷”。每一个极长单调递增子数组为“上升区间”，每一个极长单调递减的子数组为“下降区间”。容易发现每个上升区间后一定为下降区间，上升区间与下降区间中为峰，每个下降区间后一定为上升区间，下降区间与上升区间中为谷。所以峰和谷一定是交替出现的，为方便观察，画出四种情况的折线图。

![](https://cdn.luogu.com.cn/upload/image_hosting/4s33et8v.png)

只有情况 $2$ 满足条件，即第一段是上升序列，最后一段是下降序列的情况。第一段是上升序列说明 $a_1<a_2$，最后一段是下降序列说明 $a_{k-1}>a_k$。

所以我们就把原条件转化为了一个更容易统计的情况。我们定义 $a_2$ 在原数组的位置为 $l$，$a_{k-1}$ 在原数组的位置为 $r$。对于固定的 $l,r$，左边可以取所有小于 $P_l$ 的数，右边可以取所有小于 $P_r$ 的数，中间可以任意取。定义 $cntl_i$ 为满足 $j<i$ 且 $a_j<a_i$ 的 $j$ 的个数， $cntr_i$ 为满足 $i<j$ 且 $a_j<a_i$ 的 $j$ 的个数。左右两侧取数的方案数为 $cntl_l cntr_r$，中间方案数为 $2^{r-l-1}$，它们的乘积就是指定 $l,r$ 的答案，注意 $l,r$ 可能重合。

根据上面的方法，我们可以很容易地发现一个 $O(n^2)$ 的做法，如何优化呢，先把计算式子列出来。

$$
\begin{aligned}
\sum\limits_{l=1}^n\sum\limits_{r=l}^n cntl_lcntr_r2^{r-l-1} &= \sum\limits_{l=1}^n\sum\limits_{r=l}^n cntl_lcntr_r 2^r2^{-(l+1)} \\
&=\sum\limits_{l=1}^r cntl_l 2^{-(l-1)}\sum\limits_{r=l}^n cntr_r 2^r 

\end{aligned}
$$

我们从后往前做就可以 $O(n)$ 计算这个式子。

在实现方面，我们可以通过树状数组预处理 $cntl$ 和 $cntr$，通过乘法逆元计算出 $2^{-(l-1)}$。

[我的代码见此处](https://atcoder.jp/contests/abc439/submissions/72196443)。

注意由于我一开始的疏忽，忽略了 $l=r$ 时的情况，于是漏算了 $k=3$，在最后补了一段对于 $k=3$ 时的处理。

---

### 题解 4：题解：AT_abc439_f [ABC439F] Beautiful Kadomatsu

- 作者：azky2026（UID 1534256）
- 发布时间：2026-01-04 17:13
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/r2ko271e

## 思路
首先第一感觉就是这个东西很不好维护。找一下规律，就可以发现，子序列 $A$ 是 門松的 当且仅当 $P_{A_1}<P_{A_2} \land P_{A_{|A|-1}}>P_{A_{|A|}}$ 。这样就好办了，我们成功把时间复杂度降到了 $\Theta(n^4)$ 。

不够啊，还得降！

显然，我们如果枚举了 $A_2$ 和 $A_{|A|-1}$ ，那另外两个可以通过树状数组来求，于是现在时间复杂度是 $\Theta(n^2\log n)$。

还是不够，继续降！

如果我们想要再消掉一个 $n$ ，就必须少枚举一个位置。由于 $A_2$ 和 $A_{|A|-1}$ 在意义上等价，我们姑且枚举 $A_2$ ，不枚举 $A_{|A|-1}$。

但是我本来确定 $A_2$ 和 $A_{|A|-1}$ 之后，算子序列个数是算 $A_1$ 的取值个数乘以 $A_{|A|}$ 的取值个数再乘以 $2^{A_{|A|-1}-A_2-1}$。现在我们不知道 $A_{|A|-1}$，第一项照样算，第二项用前缀和预处理也一样算，但是第三项就算不出来了。  

因为第一项和第二项都只依赖于一个值，于是可以直接算或者预处理，但是第三项依赖于两个值，我就得同时知道这两个值才能算。

遇到这种问题，我们可以将它拆开，拆成两个都只依赖于一个值的项。

比如说 $2^{A_{|A|-1}-A_2-1}$ ，我们就可以拆成：

$$\frac{2^{A_{|A|-1}}}{2^{A_2+1}}$$

于是就可以通过乘法逆元来算了，  
**但是：我们原本的公式在 $|A|=2$ 时，会算出 $2^{-1}$ 这种东西，需要特判。**

## 代码
```cpp
#include <bits/stdc++.h>
#define double long double
#define int long long
using namespace std;
const int mod = 998244353;
vector<int> a, b, c, d, e;
int n, ans = 0;

int lowbit(int x) {
	return x & -x;
}

// 更新
void update(int x, int v, vector<int> &c) {
	while (x <= n) {
		c[x] = (c[x] + v) % mod;
		x += lowbit(x);
	}
	return;
}

// 查询
int query(int x, vector<int> &c) {
	int res = 0;
	while (x > 0) {
		res = (res + c[x]) % mod;
		x -= lowbit(x);
	}
	return res;
}

// 快速幂
int power(int a, int b, int p) {
	int res = 1;
	while (b) {
		if (b & 1) {
			res = res * a % p;
		}
		a = a * a % p;
		b >>= 1;
	}
	return res;
}

signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cin >> n;
	a.resize(n + 1);
	b.resize(n + 2);
	c.resize(n + 1);
	d.resize(n + 1);
	e.resize(n + 2);
	for (int i = 1; i <= n; i++) {
		cin >> a[i];
	}

	// 从后往前遍历，预处理后缀逆序对基础信息和2^i权重的后缀信息）
	for (int i = n; i >= 1; i--) {
		b[i] = b[i + 1] + query(a[i], c);
		e[i] = (e[i + 1] + power(2, i, mod) * query(a[i], c) % mod) % mod;
		update(a[i], 1, c);
	}

	// 第一次遍历：计算非长度2的門松子序列贡献（利用逆元拆分2的幂次项）
	fill(d.begin(), d.end(), 0);
	for (int i = 1; i <= n; i++) {
		// 计算2^(i+1)的模逆元，用于拆分2^(A|A|-1 - A2 -1)为2^A|A|-1 / 2^(A2+1)
		ans = (ans + e[i + 1] * power(power(2, i + 1, mod), mod - 2, mod) % mod * query(a[i], d) % mod) % mod;
		update(a[i], 1, d);
	}

	// 第二次遍历：特判长度为2的門松子序列贡献
	fill(d.begin(), d.end(), 0);
	for (int i = 1; i <= n; i++) {
		update(a[i], -1, c);
		// 前i-1个元素中小于a[i]的数量 * 后n-i个元素中小于a[i]的数量，即长度2的合法对数量
		ans = (ans + query(a[i], d) * query(a[i], c) % mod) % mod;
		update(a[i], 1, d);
	}

	cout << ans;
	return 0;
}
```
算法时间复杂度为 $\Theta(n\log n)$。

---

### 题解 5：题解：AT_abc439_f [ABC439F] Beautiful Kadomatsu

- 作者：Risen_Wind（UID 427045）
- 发布时间：2026-01-04 14:45
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/v5gfij70

挺神秘的一道题。

首先我们知道你最终选出来的数列一定是这样的：

![](https://cdn.luogu.com.cn/upload/image_hosting/2097on77.png)

（稍微有点抽象，将就看一下）。

也就是一个峰之后必然会跟着一个谷。所以我们最终峰和谷之间个数的差距不会超过 $1$。

题目又要求我们峰的个数必须多于谷的个数，因此我们必须第一个是峰，最后一个也是峰，这样就正好多出来了一个峰（也就是我上面画的那样）。

其中，最明显的特征就是开头一定是递增的，结尾一定是递降的。因此我们可以找到一个 $i$ 和一个 $j$，找到 $i$ 前面小于它的一个数作为开头，找到 $j$ 后面一个小于它的数作为结尾，中间的任意选，这样就能满足我们上面所描述的要求。

现在考虑答案的问题：如果说 $i$ 前面有 $f_i$ 个小于它的数，$j$ 后面有 $g_j$ 个小于它的数，那么 $i$ 和 $j$ 能凑成的总个数就是 $f_i\cdot g_j\cdot2^{j-i-1}(i\lt j)$。如果 $i=j$，能凑成的个数就是 $f_i\cdot g_i$。

现在问题就是我们如何求 $f_i$ 和 $g_i$？这个问题用线段树或树状数组就能完美解决，这里不细讲。

第二个问题就是怎么算 $f_i\cdot g_j\cdot 2^{j-i-1}$？这里我们考虑每个 $f_i$ 的贡献，容易发现：每个 $f_i$ 的总贡献其实就是 $f_i\times\sum_{j=i+1}^{n}g_j\cdot2^{j-i-1}=f_i\times(g_{i+1}\cdot2^0+g_{i+2}\cdot2^1+\dots)$，那么到 $i-1$ 时，原本的式子就变成了 $f_{i-1}\times(g_i\cdot2^0+2(g_{i+1}\cdot2^0+g_{i+2}\cdot2^1+\dots))$。

因此我们可以设 $w_i=\sum_{j=i+1}^ng_j\cdot2^{j-i-1}$，于是可以得到 $w_{i-1}=w_i\cdot2+g_i$。然后最终答案就是 $\sum_{i=1}^nf_i\cdot w_i$。

**代码实现：**

```cpp
#include<bits/stdc++.h>
#define int long long
#define code using
#define by namespace
#define plh std
code by plh;
inline int read()
{
	int z=0,f=1;
	char c=getchar();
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
struct seg_tree{
	struct Node{
		int l,r,num;
	}node[1200006];
	void build(int l,int r,int pos)
	{
		node[pos].l=l,node[pos].r=r,node[pos].num=0;
		if(l==r)
		{
			return;
		}
		int mid=l+r>>1;
		build(l,mid,pos<<1);
		build(mid+1,r,pos<<1|1);
	}
	int query(int pos,int l,int r)
	{
		if(node[pos].l>=l&&node[pos].r<=r)
		{
			return node[pos].num;
		}
		int mid=node[pos].l+node[pos].r>>1,ans=0;
		if(l<=mid)
		{
			ans+=query(pos<<1,l,r);
		}
		if(r>mid)
		{
			ans+=query(pos<<1|1,l,r);
		}
		return ans;
	}
	void update(int pos,int x,int y)
	{
		if(node[pos].l==node[pos].r)
		{
			node[pos].num+=y;
			return;
		}
		int mid=node[pos].l+node[pos].r>>1;
		if(x<=mid)
		{
			update(pos<<1,x,y);
		}
		else
		{
			update(pos<<1|1,x,y);
		}
		node[pos].num=node[pos<<1].num+node[pos<<1|1].num;
	}
}tr;
const int mod=998244353;
int n,a[300006],f[300006],g[300006];
void solve()
{
	n=read();
	for(int i=1;i<=n;i++)
	{
		a[i]=read();
	}
	tr.build(1,n,1);
	for(int i=1;i<=n;i++)
	{
		f[i]=tr.query(1,1,a[i]);
		tr.update(1,a[i],1);
	}
	tr.build(1,n,1);
	for(int i=n;i>=1;i--)
	{
		g[i]=tr.query(1,1,a[i]);
		tr.update(1,a[i],1);
	}
	int w=0,ans=0;
	for(int i=n;i>=1;i--)
	{
		ans=(ans+f[i]*w)%mod;
		w=(w*2+g[i])%mod;
	}
	for(int i=1;i<=n;i++)
	{
		ans=(ans+f[i]*g[i])%mod;
	}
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

### 题解 6：题解：AT_abc439_f [ABC439F] Beautiful Kadomatsu

- 作者：__Lavender__（UID 1208773）
- 发布时间：2026-01-03 21:42
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/fkvfldib

提供一种难懂难写的做法。~~在机房讲了半个小时结果有滚木个人听懂。~~

首先我们观察一下合法序列的要求，即峰数量 $x$ 应大于谷数量 $y$。画图模拟一下所有峰谷情况就可以得到普遍形态，如下图所示。

![IAKIOI](https://cdn.luogu.com.cn/upload/image_hosting/iz2bf700.png)

用文字描述：一个序列合法，当且仅当第一段是升序，最后一段降序。

所以我们可以枚举第一段和最后一段的左右端点，然后中间的部分选不选无所谓，方案数就是 $2^{len}$，$len$ 就是第一段和最后一段中间的部分。代码如下。

```cpp
#include<iostream>
using namespace std;
const int N=3e5+5;
int n,a[N],ans;
int main(){
	cin>>n;
	for(int i=1;i<=n;i++)	cin>>a[i];
	for(int f1=1;f1<=n;f1++){//第一段 l
		for(int f2=f1+1;f2<=n;f2++){//第一段 r
			for(int s1=f2;s1<=n;s1++){ //最后一段 l
				for(int s2=s1+1;s2<=n;s2++){//最后一段 r
					if(f2==s1){//特殊情况，即图的右边
						if(a[f1]<a[f2]&&a[s1]>a[s2]){
							ans++;
						}
					}
					else if(a[f1]<a[f2]&&a[s1]>a[s2]){
						ans+=(1<<(s1-f2-1));
					}
				}
			}
		}
	}
	cout<<ans;
	return 0;
}
```

然后考虑优化，注意到 $f_1$ 和 $s_2$ 和答案计算没有关系，所以我们直接去掉他们，保留枚举 $f_2$ 和 $s_1$，并根据大小关系找满足条件的 $f_1$ 和 $s_2$ 的个数，也就是 $1 \leq f_1 < f_2 $ 且 $ a_{f_1} < a_{f_2}$ 的 $f_1$ 个数和 $s_1 \leq s_2 < n $ 且 $ a_{s_1} > a_{s_2}$ 的 $s_2$ 个数。这里我用树状数组实现，如下。
  
```cpp
#include<iostream>
#include<cstring>
#define int long long
using namespace std;
const int N=3e5+5;
const int mod=998244353;
int n,a[N],ans,pow[N];
int t[N],pre[N],suf[N];
//pre表示在i之前有多少小于a_i的，用于统计f1
//suf表示在i之后有多少小于a_i的，用于统计s2
int lowbit(int x){return x&(-x);}
void change(int x,int value){
	for(int i=x;i<=n;i+=lowbit(i))	t[i]+=value;
}
int query(int x){
	int sum=0;
	for(int i=x;i>=1;i-=lowbit(i))	sum+=t[i];
	return sum;
} 
signed main(){
	cin>>n;
	pow[0]=1;
	for(int i=1;i<=n;i++)	pow[i]=(pow[i-1]*2)%mod;
	for(int i=1;i<=n;i++)	cin>>a[i];
	for(int i=1;i<=n;i++){
		pre[i]=query(a[i]);
		change(a[i],1);
	}
	memset(t,0,sizeof(t));
	for(int i=n;i>=1;i--){
		suf[i]=query(a[i]);
		change(a[i],1);
	}
	for(int f2=2;f2<=n;f2++){
		for(int s1=f2;s1<=n;s1++){
			if(f2==s1){
				ans+=pre[f2]*suf[s1]%mod;//统计答案时乘上答案个数
			}
			else{
				ans+=(1<<(s1-f2-1))*pre[f2]*suf[s1]%mod;
			}
			ans%=mod;
		}
	}
	cout<<ans;
	return 0;
}
```

然后我们考虑分离 $f_2$ 和 $s_1$，先将上述代码中的式子用数学公式表达一遍，每个 $f_2$ 对答案的贡献如下：

$$
\begin{aligned}
ans&=\sum_{s_1=f_2}^{n}\begin{cases}
pre_{f_2} \cdot suf_{s_1} &f_2=s_1,
\\
2^{s_1-f_2-1} \cdot pre_{f_2} \cdot suf_{s_1}&\text{otherwise.}
\end{cases}\\
&=pre_{f_2} \cdot suf_{f_2}+\sum_{s_1=f_2}^{n}(2^{s_1} \cdot \frac{pre_{f_2}}{2^{f_2+1}} \cdot suf_{s_1})\\
&=pre_{f_2} \cdot suf_{f_2}+\frac{pre_{f_2}}{2^{f_2+1}}\sum_{s_1=f_2}^{n}(2^{s_1}  \cdot suf_{s_1})
\end{aligned}
$$

注意到和 $s_1$ 有关的东西都已经独立出来了，并且可以使用前缀和进行优化，于是我们就做完了，总时间复杂度 $O(n\log n)$。

>为了解释代码，我们令 $\sum_{s_1=f_2}^{n}(2^{s_1}  \cdot suf_{s_1})$ 为部分1，$\dfrac{pre_{f_2}}{2^{f_2+1}}$ 为部分2，$pre_{f_2} \cdot suf_{f_2}$ 为部分3。
```cpp
#include<iostream>
#include<cstring>
#define int long long
using namespace std;
const int N=3e5+5;
const int mod=998244353;
int n,a[N],ans,pow[N],sum[N];
int t[N],pre[N],suf[N];
int lowbit(int x){return x&(-x);}
void change(int x,int value){
	for(int i=x;i<=n;i+=lowbit(i))	t[i]+=value;
}
int query(int x){
	int sum=0;
	for(int i=x;i>=1;i-=lowbit(i))	sum+=t[i];
	return sum;
} 
int qpow(int a,int b){
	int ret=1;
	while(b){
		if(b&1)	ret=(ret*a)%mod;
		a=(a*a)%mod;
		b>>=1;
	}
	return ret;
} 
int inverse(int x){
	return qpow(x,mod-2);
}
signed main(){
	cin>>n;
	pow[0]=1;
	for(int i=1;i<=n;i++)	pow[i]=(pow[i-1]*2)%mod;
	for(int i=1;i<=n;i++)	cin>>a[i];
	for(int i=1;i<=n;i++){
		pre[i]=query(a[i]);
		change(a[i],1);
	}
	memset(t,0,sizeof(t));
	for(int i=n;i>=1;i--){
		suf[i]=query(a[i]);
		change(a[i],1);
	}
	for(int i=1;i<=n;i++)	sum[i]=(sum[i-1]+pow[i]*suf[i]%mod)%mod;//前缀和
	for(int f2=2;f2<=n;f2++){
		int tmp=0; 
		tmp=(sum[n]-sum[f2]+mod)%mod;//对应部分1
		tmp=tmp*pre[f2]%mod*inverse(pow[f2]*2)%mod;//对应部分2
    tmp=(tmp+suf[f2]*pre[f2])%mod;//对应部分3
		ans=(ans+tmp)%mod;//累加答案
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 7：题解：AT_abc439_f [ABC439F] Beautiful Kadomatsu

- 作者：fan_xiaoyi（UID 1495223）
- 发布时间：2026-01-04 17:39
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/i1vo53tp

# AT_abc439_f AT_abc439_f [ABC439F] Beautiful Kadomatsu
## 思路
省流：线段树。  
首先我们发现，若按照 $(i,a_i)$ 的坐标在平面直角坐标系中建图，并且将每个点与它前面和后面（如果存在的话）的点相连，那么趋势一定呈一个波浪状。  
又发现题目中要求的两种点就是波浪的波峰和波谷。  
显然这两种点的数量最多相差 $1$，且差值取决于开头和结尾的趋势。  
若要使得波峰数量比波谷数量多，则开头必定为增加，而结尾必定为减少。  
考虑对正序对及逆序对计数。  
显然可以用线段树求出正、逆序对的数量，表示为 $smr$ 和 $bgr$。  
然后由于 $l,r,l<r$ 中间怎么选点不影响，则每个正、逆序对之间的点可任意选或不选，方案数为 $2^{r-l-1}$ 次。  
而当 $l=r$ 时，中间无点可选。  
那所有贡献则为 $\sum_{i=1}^n smr_i\cdot bgr_i$ 加上 $\sum_{i=1}^n\sum_{j=i+1}^n smr_i\cdot bgr_j\cdot 2^{j-i-1}$。  
第一部分可以 $O(n)$ 地求出，直接暴力即可。  
第二部分还需要我们进一步化简：  
+ $2^x$ 可以直接预处理；
+ 用一个 $sum$ 处理当前 $i$ 对应的所有 $j$，$sum=\sum_{i=2}^n bgr_i\cdot 2^{i-2}$；

对于每下一个 $i$，先从 $sum$ 中去掉下一次统计中没有的 $bgr_{i+1}$，再将 $sum$ 除以 $2$，即乘以 $2$ 在模 $998244353$ 意义下的逆元 $499122177$ 即可。  
每一步在答案中加上 $sum\cdot smr_i$。  
## 代码
```cpp
#include<bits/stdc++.h>
#define fir first
#define sec second 
#define int long long
#define pii pair<int,int>
#define fep(i,s,e) for(int i=s;i<e;i++)
#define pef(i,s,e) for(int i=s;i>e;i--)
#define rep(i,s,e) for(int i=s;i<=e;i++)
#define per(i,s,e) for(int i=s;i>=e;i--)
namespace FastIO{
	template<typename T>inline void read(T &x){
		x=0;int f=1;char c=getchar();
		for(;!isdigit(c);c=getchar())if(c=='-')f=-1;
		for(;isdigit(c);c=getchar())x=(x<<1)+(x<<3)+(c^48);x*=f;
	}
	template<typename T,typename...Args>
    inline void read(T &x,Args&...args){
        read(x);
        read(args...);
    }
	template<typename T>void print(T x){
		if(x<0)x=-x,putchar('-');
		if(x>9)print(x/10);
		putchar((x%10)^48);
	}
}
using namespace std;
using namespace FastIO;
const int N=3e5+47,mod=998244353,inv=499122177;
int n,a[N],smr[N],bgr[N],ans;
int p[N],sum;
struct segment_tree{
	int c[4*N];
	int laz[4*N];
	void make_tag(int p,int k,int s,int t){
		c[p]+=k*(t-s+1);
		laz[p]+=k;
	}
	void push_down(int p,int s,int t){
		if(laz[p]==0)return;
		int mid=(s+t)/2;
		make_tag(p*2,laz[p],s,mid);
		make_tag(p*2+1,laz[p],mid+1,t);
		laz[p]=0;
	}
	void update(int p,int k,int l,int r,int s,int t){
		if(l<=s&&t<=r){
			make_tag(p,k,s,t);
			return;
		}
		push_down(p,s,t);
		int mid=(s+t)/2;
		if(l<=mid)update(p*2,k,l,r,s,mid);
		if(r>mid)update(p*2+1,k,l,r,mid+1,t);
		c[p]=c[p*2]+c[p*2+1];
	}
	int getsum(int p,int l,int r,int s,int t){
		if(l<=s&&t<=r){
			return c[p];
		}
		push_down(p,s,t);
		int mid=(s+t)/2;
		int sum=0;
		if(l<=mid)sum+=getsum(p*2,l,r,s,mid);
		if(r>mid)sum+=getsum(p*2+1,l,r,mid+1,t);
		return sum;
	}
}G,T;
signed main(){
	read(n);
	p[0]=1;
	rep(i,1,n){
		p[i]=p[i-1]*2%mod;
	}
	rep(i,1,n){
		read(a[i]);
	}
	rep(i,1,n){
		G.update(1,1,a[i],a[i],1,n);
		smr[i]=G.getsum(1,1,a[i],1,n)-G.getsum(1,a[i],a[i],1,n);
	}
	per(i,n,1){
		T.update(1,1,a[i],a[i],1,n);
		bgr[i]=T.getsum(1,1,a[i],1,n)-T.getsum(1,a[i],a[i],1,n);
	}
	rep(i,1,n){
		ans+=smr[i]*bgr[i]%mod;
		ans%=mod;
	}
	rep(i,2,n){
		sum+=bgr[i]*p[i-2];
		sum%=mod;
	}
	rep(i,1,n){
		ans+=smr[i]*sum%mod;
		ans%=mod;
		sum-=bgr[i+1];
		sum=(sum%mod+mod)%mod;
		sum*=inv;
		sum%=mod;
	}
	print(ans);
}
```

---

### 题解 8：题解：AT_abc439_f [ABC439F] Beautiful Kadomatsu

- 作者：woden（UID 1124941）
- 发布时间：2026-01-04 17:10
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/76efgsov

## 前情提要
感谢 [@\_\_Lavender\_\_](https://www.luogu.com.cn/user/1208773) 的讲解，他是巨佬，大家快去膜拜他。
## 题意简析
一个序列 $\{a_k\}$ 是好的当且仅当满足 $a_{i-1}<a_i$ 且 $a_i>a_{i+1},2\le i \le k-1$ 的 $i$ 的个数**严格大于**满足 $a_{j-1}>a_j$ 且 $a_j<a_{j+1},2\le j \le k-1$ 的 $j$ 的个数。现给定一个排列 $\{a_n\}$，求出其所有好的子序列的个数。

考虑到，一个序列只有四种形式：开头升结尾升，开头升结尾降，开头降结尾升，开头降结尾降。中间的升降情况不重要，因为必然是升降交替出现，个数相等。

![](https://cdn.luogu.com.cn/upload/image_hosting/bekhgkuy.png)图为四种情况。

容易发现，只有开头升结尾降的序列符合题意，因此题目转化为求出此类子序列个数。
## 算法
### 1
考虑暴力枚举四个点：序列开头和结尾的点 $l_1,r_2$，第一个和最后一个转折点 $r_1,l_2$。

则答案显然为 $2^{l_2-r_1-1}$，求和即可。
### 2
注意到 $l_1,r_2$ 没有任何用处。

因此我们只需枚举 $r_1,l_2$，并维护 $r_1$ 左侧的比它小的数和 $l_2$ 右侧的比它小的数，分别记为 $t_1,t_2$。

则答案为 $2^{l_2-r_1-1}\times t_1\times t_2$。
### 3
上文的方法复杂度为 $O(n^2)$，仍然无法通过本题。

将上面的式子变形得到：$2^{l_2}\times t_2\div(2^{r_1+1}\div t_1)$。

注意到 $l_2\in [r_1,n]$，因此我们枚举 $r_1$，并求出 $2^{r_1+1}\div t_1$，对于 $2^{l_2}\times t_2$，发现最终 $r_2$ 的贡献为 $\frac{\sum 2^{l_2}\times t_2}{2^{r_1+1}\div t_1}$，因此我们可以提前预处理出 $2^{l_2}\times t_2$ 的前缀和。

用树状数组求出每个数前（后）比它小的数的个数，复杂度为 $O(n\log n)$。
## 代码
::::success[code]
```cpp
int qpow(int a,int n,int p){int res=1;while(n){if(n&1){res=res*a%p;}a=a*a%p;n>>=1;}return res;}
const int N=3e5+99,mod=998244353;
int n,a[N];
int t[N];
int pow2[N];
int sum[N],pre[N],suf[N];
void update(int x){
	while(x<=n){
		t[x]++;
		x+=lowbit(x);
	}
}
int query(int x){
	int res=0;
	while(x){
		res+=t[x];
		x-=lowbit(x);
	}
	return res;
}
int inv(int x){
	return qpow(x,mod-2,mod);
}
signed main(){
	fst;
	cin>>n;
	pow2[0]=1;
	for(int i=1;i<=n;i++){
		pow2[i]=pow2[i-1]*2%mod;
	}
	for(int i=1;i<=n;i++){
		cin>>a[i];
	}
	for(int i=1;i<=n;i++){
		pre[i]=query(a[i]);
		update(a[i]);
	}
	for(int i=1;i<=n;i++){
		t[i]=0;
	}
	for(int i=n;i;i--){
		suf[i]=query(a[i]);
		update(a[i]);
	}
	for(int i=1;i<=n;i++){
		sum[i]=(sum[i-1]+suf[i]*pow2[i]%mod)%mod;
	}
	int ans=0;
	for(int r=2;r<=n;r++){
		ans+=((sum[n]-sum[r]+mod)%mod*inv(pow2[r]*2)%mod+suf[r])%mod*pre[r]%mod;
		ans%=mod;
	}
	cout<<ans<<endl;
	return 0;
}
```
[通过记录](https://atcoder.jp/contests/abc439/submissions/72234834)
::::
## 后记
%%% [@\_\_Lavender\_\_](https://www.luogu.com.cn/user/1208773)

---

### 题解 9：【状态机DP、权值树状数组】ABC439F

- 作者：WanderOvO（UID 158879）
- 发布时间：2026-01-03 23:01
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/s1xeiefc

# 【状态机DP、权值树状数组】ABC439F

[原题链接](https://atcoder.jp/contests/abc439/tasks/abc439_f)

## 简要题意

给你一个 $1$ 到 $N$ 的排列 $P$，求其好子序列的个数。

一个序列 $a_{1...n}$ 是好的，当且仅当其峰的个数大于谷的个数，峰就是满足 $2 \le i \le n - 1$ 且 $a_i > a_{i - 1},a_i > a_{i + 1}$ 的 $i$ 的个数，谷就是满足 $2 \le i \le n - 1$ 且 $a_i < a_{i - 1},a_i < a_{i + 1}$ 的 $i$ 的个数。

$N \le 3 \times 10^5$。

## 思路

这种计数题要么 DP 要么推式子，本题把排列 $P$ 通过输入给出来了，所以会倾向于往 DP 上思考。

我们首先应该发现一个事情，$P$ 的任何一个子序列，其峰和谷的个数至多差 $1$。

为什么呢，我们考虑序列的升降趋势，发现只有下面四种情况：

- **升降升降...升**：由于每个“升降”的改变点会带来一个峰，每个“降升”的改变点会带来一个谷，所以这种情况下峰的个数等于谷的个数。
- **升降升降...升降**：分析可知峰的个数比谷的个数恰好多一个。
- **降升降升...降**：和第一种情况一样，峰的个数等于谷的个数。
- **降升降升...降升**：分析可知峰的个数比谷的个数恰好少一个。
- **单点**：**这个很容易忘记**！因为为了形成升或者降的趋势，**至少是有两个数才行**，而只有一个数时是没有趋势的，所以这种情况要单列出来。

因此，这道题其实就是计数**第二种情况的子序列有多少**。

我们考虑设：

- $dp[i][0]$ 为以第 $i$ 个数结尾的**只有一个数**的序列个数。
- $dp[i][1]$ 为以第 $i$ 个数结尾的，趋势是**升降升降...升**的序列个数。
- $dp[i][2]$ 为以第 $i$ 个数结尾的，趋势是**升降升降...升降**的序列的个数。

对于 $dp[i][0]$：

- $dp[i][0] = 1$。

对于 $dp[i][1]$：

- $dp[i][1] += dp[j][0]$，其中 $p[j] < p[i]$。
- $dp[i][1] += dp[j][1]$，其中 $p[j] < p[i]$。
- $dp[i][1] += dp[j][2]$，其中 $p[j] < p[i]$。

对于 $dp[i][2]$：

- 由于**先升了才能降**，所以单点序列 $dp[i][0]$ 不能转移过来。
- $dp[i][2] += dp[j][1]$，其中 $p[j] > p[i]$。
- $dp[i][2] += dp[j][2]$，其中 $p[j] > p[i]$。

显然这个转移可以用权值树状数组进行优化，我们开 3 棵树状数组，分别维护 $dp[i][0]$ 、$dp[i][1]$ 和 $dp[i][2]$ 的和即可。

实现时注意取模，以及涉及到取模减法的话记得最后把答案调整成非负数。

## 代码

```cpp
#include <bits/stdc++.h>

#define x first
#define y second

using namespace std;

typedef long long LL;
typedef unsigned long long ULL;
typedef pair<int, int> PII;

const int N = 3e5 + 10; 
const int mod = 998244353;

struct Fenwick {
    LL tr[N], n;
    
    int lowbit(int x) {
        return x & -x;
    }
    
    void add(int pos, LL x) {
        while (pos <= n) {
            tr[pos] += x;
            tr[pos] %= mod;
            pos += lowbit(pos);
        }
    }
    
    LL query(int pos) {
        LL res = 0;
        while (pos > 0) {
            res += tr[pos];
            res %= mod;
            pos -= lowbit(pos);
        }
        return res;
    }
    
    void init(int sz) {
        n = sz;
        for (int i = 0; i <= n; i++) {
            tr[i] = 0;
        }
    }

    void clear() {
        for (int i = 0; i <= n; i++) {
            tr[i] = 0;
        }
    }
};

Fenwick fen0, fen1, fen2;

void solve() {
    int n;
    cin >> n;
    vector<int> a(n + 1, 0);
    for (int i = 1; i <= n; i++) {
        cin >> a[i];
    }

    LL res = 0;
    fen0.init(n + 2);
    fen1.init(n + 2);
    fen2.init(n + 2);
    
    vector<vector<LL>> dp(n + 2, vector<LL>(2, 0));
    
    for (int i = 1; i <= n; i++) {
        LL down_cnt = 0, up_cnt = 0;
        
        up_cnt += fen0.query(a[i] - 1) + fen1.query(a[i] - 1) + fen2.query(a[i] - 1);
        down_cnt += fen1.query(n) - fen1.query(a[i])
                    + fen2.query(n) - fen2.query(a[i]);
        
        up_cnt %= mod;
        down_cnt %= mod;
        
        dp[i][0] = 1;
        dp[i][1] = up_cnt;
        dp[i][2] = down_cnt;
        
        fen0.add(a[i], dp[i][0]);
        fen1.add(a[i], dp[i][1]);
        fen2.add(a[i], dp[i][2]);
    }
    
    for (int i = 1; i <= n; i++) {
        res += dp[i][2];
        res %= mod;
    }
    
    res = (res % mod + mod) % mod;
    cout << res << "\n";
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

## Bonus

通过上面的分析，我们其实注意到一个事情：**一个序列（长度不小于 $4$）是好的，当且仅当序列开头俩元素递增，结尾俩元素递减**。

假如题目**改成**问有多少个 $1$ 到 $n$ 的排列 $P$ 是好的，等价于只要考虑构造最开始 $2$ 个数递增，最后 $2$ 个数递减，中间随便排的方案了（$n \ge 4$），似乎是 $C(n, 4) \times C(4, 2) \times (n - 4)!$，化简一下就是 $\frac{n!}{4}$。

特判更小的情况即可解决 $n \le 3$ 。

---

### 题解 10：题解：AT_abc439_f [ABC439F] Beautiful Kadomatsu

- 作者：CommandSR（UID 844860）
- 发布时间：2026-01-04 14:14
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/1czbagmn

## Solution

> 打的最失败的一场。

题目要求峰的数量 $x$ 大于谷的数量 $y$，画图发现峰谷只能是交替的，所以只能是 $x=y+1$。

进一步发现其实只需要满足**以上升开始并以下降结束**，中间那一坨不管怎么取都是满足 $x=y+1$ 的。形式化的，只要 $s_1<s_2\land s_{k-1}>s_k$。其中 $k$ 是子序列长度。

树状数组简单预处理 $i$ 左边小于 $a_i$ 的个数记为 $L_i$，$i$ 右边小于 $a_i$ 的数记为 $R_i$。

首先计算 $k=3$ 的情况，只需枚举 $s_2$，将 $L_iR_i$ 计入答案即可。

然后计算 $k\ge 4$ 的情况，设 $s_2$ 对应位置是 $i$，$s_{k-1}$ 对应位置是 $j$，那么贡献是 $L_iR_{j}2^{j-i-1}$。

需要更优秀的复杂度，记当前的 $\sum L_i2^{j-i-1}=S$，从左往右扫，每次将 $S\cdot R_i$ 计入答案，并更新 $S\leftarrow 2S+L_i$ 即可。

## Code

```cpp
const int N = 3e5 + 5;
const int mod = 998244353;
int n, a[N], L[N], R[N], ans, c[N];
void upd(int p) {
	for (; p <= n; p += (p & -p)) c[p]++;
}
int qry(int p) {
	int res = 0;
	for (; p; p -= (p & -p)) res += c[p];
	return res;
}
void mian() {
	cin >> n;
	F(i, 1, n) {
		cin >> a[i];
		upd(a[i]);
		L[i] = qry(a[i]-1);
	}
	memset(c, 0, sizeof c);
	D(i, n, 1) {
		upd(a[i]);
		R[i] = qry(a[i]-1);
		(ans += L[i] * R[i] % mod) %= mod;
	}
	int sum = 0;
	F(i, 1, n) {
		(ans += sum * R[i]) %= mod;
		sum = (sum * 2 % mod + L[i]) % mod;
	}
	cout << ans << '\n';
}
```

---

### 题解 11：题解：AT_abc439_f AT_abc439_f [ABC439F] Beautiful Kadomatsu

- 作者：Big_Dinosaur（UID 835600）
- 发布时间：2026-01-04 19:15
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/sm9yh85t

没打，看了下题然后写了。

先给出结论：若序列 $p$ 满足条件，当且仅当 $p_1 < p_2,p_{m-1} > p_m$，其中 $m$ 为 $p$ 的长度。

:::info[proof]

把序列 $b$ 转化成长度为 $m-1$ 的字符串 $S$，每一位为 `u` 或 `d`，$S_i$ 为 `u` 当且仅当 $b_i<b_{i+1}$。那么，$x$ 为 $S$ 中 `ud` 子串的个数，$y$ 为 $S$ 中 `du` 子串的个数。

然后注意到连续的 `d`、连续的 `u` 没有价值，不会影响 $x,y$ 的值。于是可以把连续的 `u` 或 `d` 压缩成一个。

这样，若第一位为 `d`，则压缩后字符串长度 $m_1$ 如果为偶数，$y=x+1$，否则 $y=x$。不符题意。

若第一位为 `u`，则压缩后字符串长度 $m_1$ 如果为偶数，$y=x-1$，满足要求；否则 $y=x$，不符题意。而 $m_1$ 为偶数是字符串最后以为一定是 `d`。

第一位为 `u` 说明 $p_1 < p_2$，最后一位为 `d` 则说明 $p_{m-1} > p_m$。证毕。

:::

设 $p_i$ 为 $j\in [1,i-1]$ 中满足 $a_j < a_i$ 的 $j$ 个数，$q_i$ 为 $j\in [i+1,n]$ 中满足 $a_j < a_i$ 的 $j$ 个数，

考虑枚举 $b_{m-1}$ 的位置 $i$，计算贡献。

若 $m=3$，则贡献为 $p_{i} \times q_{i}$。

否则，贡献为 $q_i \times \displaystyle \sum_{j=1}^{i-1}2^{i-j-1}p_i$。直接算 $O(n^2)$ 不可行。优化。设那个式子值为 $f_{i}$，则 $f_{i}=f_{i-1}\times 2 + p_{i-1}$。

$p_i,q_u$ 用树状数组计算即可。

---

### 题解 12：题解：[ABC439F] Beautiful Kadomatsu

- 作者：ForgetOIDuck（UID 464712）
- 发布时间：2026-01-03 21:48
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5gsj33ir

### 题意

定义一个序列是好的，仅当峰的数量比谷的数量多 $1$。给定一个长为 $n$ 的序列，求其有多少个子序列是好的。

### 思路

注意到一个事情：条件这个等价于子序列的前两个是递增的，后两个是递减的，与中间无关！

我们按照长度 $=3$ 和 $\ge4$ 分成两类。

1. 长度 $=3$

枚举中间的那个数，在两边各选一个比他小的数即可。直接用树状数组实现。

2. 长度 $\ge4$

记这 $4$ 个位置分别为 $p1,p2,p3,p4$。

先想想 $O(n^2)$ 怎么做。我们枚举 $p2,p3$，在两边选择比 $p2$ 小的 $p1$ 和比 $p3$ 小的 $p4$，同样使用树状数组维护；对于 $p2+1\sim p3-1$ 的数可以随便选。方案即为 $c(p1)\times c(p4) \times 2^{p3-p2-1}$。

我们把这个东西拆成 $(c(p1)\times 2^{-p2-1})\times(c(p4)\times 2^{p3})$，变成了相对独立的两个部分！于是我们枚举 $p3$，前半部分直接预处理一个前缀和即可。

时间复杂度 $O(n\log n)$，瓶颈在树状数组。

### 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll mod = 998244353;
ll n, a[300002], s[300002], ans, pw[300002], wp[300002], as, tr[3000002], t[300002];
ll lowbit(ll x) {
	return x & (-x);
}
ll query(ll x) {
	ll res = 0;
	while (x) res += tr[x], x -= lowbit(x);
	return res;
}
void update(ll x) {
	while (x <= n) tr[x] ++, x += lowbit(x);
}
ll qmi(ll x, ll y) {
	ll res = 1;
	while (y) res = (y & 1 ? x : 1) * res % mod, x = x * x % mod, y >>= 1;
	return res;
}
int main() {
	cin >> n;
	pw[0] = wp[0] = 1;
	as = qmi(2, mod - 2);
	for (ll i = 1; i <= n + 1; i ++ ) pw[i] = pw[i - 1] * 2 % mod, wp[i] = wp[i - 1] * as % mod; // 预处理 2 ^ i 和 2 ^ (-i)
	for (ll i = 1; i <= n; i ++ ) cin >> a[i];
	for (ll i = 1; i <= n; i ++ ) s[i] = ((t[i] = query(a[i])) * wp[i + 1] + s[i - 1]) % mod, update(a[i]); // c(p1) * 2 ^ {- p2 - 1} 的前缀和
	for (ll i = 1; i <= n; i ++ ) tr[i] = 0;
	for (ll i = n; i; i -- ) (ans += query(a[i]) * (t[i] + pw[i] * s[i - 1] % mod)) %= mod, update(a[i]); // c(p4) * 2 ^ p3 * 前缀和 加上 len = 3 的方案数
	cout << ans;
}
```

---

### 题解 13：AT_abc439_f

- 作者：Modest_xi（UID 717476）
- 发布时间：2026-01-04 16:24
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rj1kwb8v

发现，因为保证是一个排列。所以不会出现重复的数。因此我们选出来的数列就应该是一个起起伏伏的样子，并且如果出现的一个峰（比两边都大），那么接下来就一定是一个谷（比两边都小）。所以序列中峰谷数量之差就一定小于等于 $1$。

因此我们得出结论，一个合法的子序列的第一个和第二个之间一定是上升的，倒数第二个和最后一个之间一定是下降的，且满足这个条件的序列一定是合法子序列。那么我们先考虑一个 $O(n^2)$ 做法。即枚举每个合法子序列的第二个和倒数第二个。

我们假设 $x_i$ 表示 $\sum_{j=1}^{i-1}[a_j<a_i]$，$y_i$ 表示 $\sum_{j=i+1}^{n}[a_j>a_i]$。

那么以 $i$ 为第二个，以 $j$ 为倒数第二个的子序列数量就可以 $O(1)$ 的计算出来了。（$i=j$ 表示单峰情况，也是合法的）

即 $x_i\times y_j\times 2^{j-i-1}$。第一个 $x_i$ 是之前可以选作合法序列第一个的可选点数，$y_j$ 表示合法序列最后一个的可选点数，$2^{j-i-1}$ 表示之间的点随便选。

当 $i=j$ 的时候特判一下，为 $x_i\times y_j$

对于 $x_i,y_i$。我们对值域进行树状数组动态统计比 $a_i$ 小的数量即可。

---


考虑优化，这里既可以正推也可以反推。

正推做法。（要用逆元）

我们发现对于一个 $i$，我们后面的每个都会与它匹配考虑贡献答案。然后发现 $i-1$ 这个考虑的时候比 $i$ 考虑的时候每个 $2^{j-i-1}$ 多了一倍。（指数大 $1$）还多考虑了一个 $x_{i-1}\times y_{i-1}$。那么我们用一个 $sum$ 表示当前可以给 $i$ 匹配的 $y_i+\sum_{j=i+1}^n y_j\times2^{j-i-1}$。这个乘上 $x_i$ 就是整体的贡献。

相比于 $i-1$ 的 $y_{i-1}+\sum_{j=(i-1)+1}^n y_j\times2^{j-(i-1)-1}$。只需要减去 $y_{i-1}$ 再整体除 $2$ 就行了。

核心代码。

```cpp
int sum=0;
for(int i=2;i<n;i++)
{
    sum=(sum+(mypow(2,i-2)*y[i])%mod)%mod;
}
for(int i=2;i<n;i++)
{
    sum-=y[i];
    sum=(sum+mod)%mod;//注意！ 
    sum=(sum*mypow(2,mod-2))%mod;
    ans=(ans+(sum*x[i])%mod)%mod;
    ans=(ans+(x[i]*y[i])%mod)%mod;
}	
cout<<ans;
```

反推做法。（不用逆元）

我们可以从后往前处理。相比于 $i+1$，这个 $i$ 要考虑的情况为 $i-1$ 要考虑的乘 $2$ 加 $y_i$。

核心代码。
```cpp
int sum=0;
for(int i=n-1;i>1;i--)
{
    sum=(sum*2+y[i+1])%mod;
    ans=(ans+x[i]*sum)%mod;
    ans=(ans+x[i]*y[i])%mod;
}	
cout<<ans;
```

---

### 题解 14：题解：AT_abc439_f [ABC439F] Beautiful Kadomatsu

- 作者：Love_Song（UID 1256427）
- 发布时间：2026-01-04 16:28
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/ex90gf9n

## 题意简述

给定一个长度为 $N$ 的排列 $P$，统计 $P$ 的所有子序列中满足门松条件的个数，并对 $998244353$ 取模输出。

门松序列定义：
设序列 $a = (a_1, a_2, \ldots, a_k)$，定义：

- $x$：满足 $a_{i-1} < a_i > a_{i+1}$ 的 $i$ 的个数（$2 \le i \le k-1$）。
- $y$：满足 $a_{i-1} > a_i < a_{i+1}$ 的 $i$ 的个数（$2 \le i \le k-1$）。

当且仅当 $x > y$ 时，称 $a$ 是门松的。

输出满足条件的子序列个数对 $998244353$ 取模的结果。

## 思路

可以观察到对于任意长度 $k \ge 3$ 的序列 $a = (a_1, a_2, \ldots, a_k)$，其峰谷数量差 $x - y$ 完全由序列的首尾趋势决定：

1. **"上升" 开始，"上升" 结束**（模式：$\nearrow \cdots \nearrow$）
   - 特征：$a_1 < a_2$ 且 $a_{k-1} < a_k$。
   - 结果：$x = y$。

2. **"下降" 开始，"下降" 结束**（模式：$\searrow \cdots \searrow$）
   - 特征：$a_1 > a_2$ 且 $a_{k-1} > a_k$。
   - 结果：$x = y$。

3. **"下降" 开始，"上升" 结束**（模式：$\searrow \cdots \nearrow$）
   - 特征：$a_1 > a_2$ 且 $a_{k-1} < a_k$。
   - 结果：$x = y - 1$（即 $y > x$）。

4. **"上升" 开始，"下降" 结束**（模式：$\nearrow \cdots \searrow$）
   - 特征：$a_1 < a_2$ 且 $a_{k-1} > a_k$。
   - 结果：$x = y + 1$（即 $x > y$）。

**所以我们可得出序列 $a$ 是门松序列（$x > y$）的充要条件**：

$$
\begin{cases}
a_1 < a_2 \\
a_{k-1} > a_k 
\end{cases}
$$

这就可以将复杂的峰谷计数问题转化为简单的首尾条件判断：

- 原问题：统计所有 $x > y$ 的子序列。
- 转化后：统计所有满足 $a_1 < a_2$ 且 $a_{k-1} > a_k$ 的子序列。

## 做法

设子序列在原排列中的位置为 $i_1, i_2, \ldots, i_k$，关注两个关键位置：

- $a_2$ 的位置：记为 $l$。
- $a_{k-1}$ 的位置：记为 $r$。

#### 情况 A：$l = r$（长度 = 3）

此时子序列为 $(a_1, a_2, a_3)$，要求 $a_1 < a_2 > a_3$。

令：

- $pre[l]$ = $l$ 左边比 $P[l]$ 小的数的个数。
- $suf[l]$ = $l$ 右边比 $P[l]$ 小的数的个数。

贡献：$\text{ans}_A = \sum_{l=1}^n pre[l] \times suf[l]$。

#### 情况 B：$l < r$（长度 ≥ 4）

- $a_1$ 的选择：$pre[l]$ 种。
- $a_k$ 的选择：$suf[r]$ 种。
- 中间元素选择：$2^{r-l-1}$ 种。

贡献：$\text{ans}_B = \sum_{l=1}^{n-1} \sum_{r=l+1}^n pre[l] \times suf[r] \times 2^{r-l-1}$。

**公式变形**：

$$
\begin{aligned}
\text{ans}_B &= \sum_{l=1}^{n-1} pre[l] \times 2^{-(l+1)} \times \sum_{r=l+1}^n (suf[r] \times 2^r) \\
&= \sum_{l=1}^{n-1} pre[l] \times inv[l+1] \times sum[l+1]
\end{aligned}
$$

其中：

- $pow2[i] = 2^i \bmod M$。
- $inv[i] = 2^{-i} \bmod M$（预计算逆元）。
- $sum[i] = \sum_{r=i}^n (suf[r] \times pow2[r])$（后缀和）。

**时间复杂度**：$O(N \log N)$。

## Code：

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int N=3e5+5;
const int M=998244353;
int n,p[N],pre[N],suf[N],sum[N],pow2[N],inv[N];
struct BIT{
	int c[N],n;
	inline void init(int k){
		n=k;
		memset(c,0,sizeof c);
	}
	inline int lowbit(int x){
		return x&(-x);
	}
	inline void update(int x,int d){
		for(;x<=n;x+=lowbit(x)){
			c[x]+=d;
		}
	}
	inline int ask(int x){
		int res=0;
		for(;x;x-=lowbit(x)){
			res+=c[x];
		}
		return res;
	}
}bit;
int qpow(int a,int b){
	int res=1;
	while(b){
		if(b&1)res=res*a%M;
		a=a*a%M;
		b>>=1;
	}
	return res;
}
signed main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>p[i];
	}
	//预处理幂和逆元   
	pow2[0]=inv[0]=1;
	int inv2=qpow(2,M-2);
	for(int i=1;i<=n;i++){
		pow2[i]=pow2[i-1]*2%M;
		inv[i]=inv[i-1]*inv2%M;
	}
	//计算pre数组：每个位置左边小于它的数的个数 
	bit.init(n);
	for(int i=1;i<=n;i++){
		pre[i]=bit.ask(p[i]-1);
		bit.update(p[i],1);
	}
	//计算suf数组：每个位置右边小于它的数的个数 
	bit.init(n);
	for(int i=n;i>=1;i--){
		suf[i]=bit.ask(p[i]-1);
		bit.update(p[i],1);
	}
	//计算后缀和：sum[i] = Σ_{r=i}^n (suf[r] * 2^r)
	for(int i=n;i>=1;i--){
		sum[i]=(sum[i+1]+suf[i]*pow2[i]%M)%M;
	}
	int ans=0;
	for(int l=1;l<=n;l++){
		//长度为3的情况 (l == r)
		ans=(ans+pre[l]*suf[l]%M)%M;
		//长度大于3的情况 (l < r)，计算 pre[l] * Σ_{r=l+1}^n (suf[r] * 2^(r-l-1))
		ans=(ans+pre[l]*sum[l+1]%M*inv[l+1]%M)%M;
	}
	cout<<ans;
}
```

---

### 题解 15：raputa

- 作者：xzy_sf（UID 780320）
- 发布时间：2026-01-04 16:19
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/el081i7j

### F - Beautiful Kadomatsu

思考时间 <E<<<<<C。

题意即让你对一个排列的子序列计数，使得这个子序列的波峰数量大于波谷。

会发现一个关键结论，就是如果一个数列中有两个波峰，那么中间一定夹了一个波谷，即波峰波谷一定是交替的。

因此，对于合法的序列，其第一个单调区间一定是增的，其最后一个单调区间一定是减的。于是我们根据是上坡还是下坡来做。

设 $dp_{i,0}$ 表示以 $i$ 为结尾，且最后一个单调区间是下降的合法子序列个数，$dp_{i,1}$ 则表示为最后一个是上升的。答案应该为 $\sum dp_{i,0}$。

容易想到按值域转移啊。对于 $dp_{i,1}$ 这么转移：
$$
dp_{i,1}=\sum_{j=1,P_j<P_i}^{i-1} (dp_{j,0}+dp_{j,1})+\sum_{j=1}^{i-1}[P_j<P_i]
$$
对于 $dp_{i,0}$ 这么转移：
$$
dp_{i,0}=\sum_{j=1,P_j>P_i}^{i-1} (dp_{j,0}+dp_{j,1})
$$
为什么对 $dp_{i,0}$ 转移的时候就没有后面的一坨了呢？因为后面的一坨表示的是子序列第二个为 $P_i$ 的方案数，由于第一段单调区间必须得增，因此不能加。

这个可以开三个树状数组轻松维护。

```cpp
#include<bits/stdc++.h>
#define ll long long
#define INF 0x3f3f3f3f
#define il inline
#define llINF 0x3f3f3f3f3f3f3f3f
#define pii pair<int,int>
#define mpr make_pair
#define fi first
#define se second
using namespace std;
const ll N=3e5+10;
const ll P=998244353;
ll n,a[N];
struct BIT{
	ll t[N];
	ll lowbit(ll x){
		return x&-x;
	}
	ll get(ll x){
		ll res=0;
		while(x) res=(res+t[x])%P,x-=lowbit(x);
		return res;
	}
	void upd(ll x,ll c){
		while(x<=n) t[x]=(t[x]+c)%P,x+=lowbit(x);
	}
};
BIT t0,t1,t2;
ll dp[N][2];
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin>>n;
	for(ll i=1;i<=n;i++) cin>>a[i];
	t2.upd(a[1],1);
	for(ll i=2;i<=n;i++){
		dp[i][1]=((t2.get(a[i]-1)+t0.get(a[i]-1))%P+t1.get(a[i]-1))%P;
		dp[i][0]=((t1.get(n)-t1.get(a[i])+P)%P+(t0.get(n)-t0.get(a[i])+P)%P)%P;
		t2.upd(a[i],1);
		t0.upd(a[i],dp[i][0]);
		t1.upd(a[i],dp[i][1]);
	}
	cout<<t0.get(n)<<"\n";
	return 0;
}
```

---

### 题解 16：题解：AT_abc439_f [ABC439F] Beautiful Kadomatsu

- 作者：Unac_Zhou（UID 642011）
- 发布时间：2026-01-04 15:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/m0t8hiu5

简单题。想象一个排列从左到右，不妨设第一个记入 $x$ 或 $y$ 的为 $x$，则第二个记入的为 $y$，第三个为 $x$，第四个为 $y$，以此类推。

$x>y$ 等价于第一个和最后一个记入的都为 $x$，等价于 $a_1<a_2$ 且 $a_k<a_{k-1}$，其中 $k\ge3$。

计数不难。考虑枚举 $a_{k-1}$ 拼接两部分。

令 $f_i$ 表示 $a_2=k_i$ 的方案数，树状树组维护 $a_1$；令 $p_i$ 表示 $a_{[1,i]}$ 选出 $p_{[1,k-1)}$ 的方案数，$p_i=2p_{i-1}+f_i$。

$a_{k-1},a_k$ 的匹配数 $s$ 树状树组维护，答案统计 $s(p_{i-1}+f_i)$。

---

### 题解 17：题解：AT_abc439_f [ABC439F] Beautiful Kadomatsu

- 作者：maxiaomeng（UID 588753）
- 发布时间：2026-01-04 14:08
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5a8dsfem

# 题意
定义一个合法序列为满足峰（大于左右两边相邻的数）的个数大于谷（小于左右两边相邻的数）的个数的序列。

求给定排列的合法子序列个数。

# 做法
由于是排列，不存在两个相等的数，此时峰和谷一定是交替的。因为峰是由单调递增变为单调递减，谷是由单调递减变为单调递增。

![](https://cdn.luogu.com.cn/upload/image_hosting/pmnlpl34.png)

因此峰个数大于谷的个数就等价于序列**开头两数递增，结尾两数递减**，此时第二个数到倒数第二个数中间的所有数选或不选都行。所以，若第二个数位置为 $x$，倒数第二个数位置为 $y$，则中间的数选或不选的方案数为 $2^{y-x-1}$（单峰的情况过于特殊，单独考虑）。

将贡献 $2^{y-x-1}$ 拆成 $\frac{2^y}{2^{x+1}}$，分别算贡献。

1. 先考虑枚举在从某下标开始的数中选取结尾两数的方案数（$f_y$），使用类似树状数组求逆序对的方法：倒序扫一遍，先令 $f_y\gets f_{y+1}$，设当前数（倒数第二个数）下标为 $y$，用树状数组查询小于当前数的数的个数乘以 $2^y$，再把当前数加入树状数组即可。由于有单峰情况，还要用树状数组求出小于当前数的数的个数 $g_y$。

2. 再枚举第二个数，下标为 $x$，使用树状数组求出此时选第一个数的方案数，乘以 $(\frac{1}{2})^{x+1}$，再乘以 $f_{x+1}$（非单峰情况）。单峰情况用选第一个数的方案数乘以 $g_x$ 即可。

:::success[code]
```cpp
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
const int N=300005,mod=998244353,inv2=499122177; // inv2 为 2 的逆元
int n,a[N],r,f[N],g[N],p[N]={1},ip[N]={1};
struct tree{ // 树状数组
	int a[N];
	inline void add(int x,int y){
		for(;x<=n;x+=x&-x)(a[x]+=y)%=mod;
	}
	inline int query(int x){
		int r=0;
		for(;x;x-=x&-x)(r+=a[x])%=mod;
		return r;
	}
}x,y;
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++)cin>>a[i],p[i]=p[i-1]*2%mod; // 初始化次方数组
	for(int i=1;i<=n;i++)ip[i]=ip[i-1]*inv2%mod;
	for(int i=n;i>=1;i--){
		f[i]=(f[i+1]+y.query(a[i]-1)*p[i]%mod)%mod; // 求在从某下标开始的数中选取结尾两数的方案数 f
		g[i]=y.query(a[i]-1); // 小于当前数的数的个数 g
		y.add(a[i],1); // 加入树状数组
	}
	for(int i=1;i<=n;i++){
		int w=x.query(a[i]-1); // 选第一个数的方案数
		(r+=ip[i]*w%mod*f[i+1]%mod*inv2%mod)%=mod; // 非单峰
		(r+=w*g[i]%mod)%=mod; // 单峰
		x.add(a[i],1);
	}
	cout<<r; // 输出
	return 0;
}
```
:::

---

### 题解 18：题解：AT_abc439_f [ABC439F] Beautiful Kadomatsu

- 作者：Lele_Programmer（UID 961972）
- 发布时间：2026-01-04 13:05
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/v0er39vy

# AT_abc439_f 题解

## 思路

题目说得挺复杂，感性理解一下，就是让你找出排列 $P$ 的子序列，把这个子序列看成是一个折线图，你要让上凸的数量是下凸的数量 $+1$。

我们知道上下凸只会交替出现，所以二者出现次数的绝对值恒小于等于 $1$，而我们要让上凸的数量更多，很显然序列应该呈“上凸下凸上凸下凸……上凸”结构，也就是左右两侧要上凸。

也就是说，我们要找出 $P$ 的子序列 $a=(a_1,a_2,\cdots,a_k)$ 的数量，满足 $a_1<a_2$ 且 $a_{k-1}>a_k$。

对于每一个 $a_{k-1}$，它可以去找后面的比它小的数字作为 $a_k$ 拼接。对于每一个 $a_i (i \in [2,k-2])$，它可以去找后面任意一个数拼接，因为我们右端点的限制已经满足了。对于每一个 $a_1$ ，它可以去找后面比它大的 $a_i (i \in [2,k-2])$ 拼接。

写个树状数组维护一下就行了。


## 代码

```cpp
const int N=300005;
const int mod=998244353;

int n,ans;
int p[N];
int f[N];
int cnt[N];
BIT<int> tr(N);
BIT<int> ttr(N);

int query(int l,int r) {
    return tr.query(r)-tr.query(l-1);
}

i32 main() {
    read(n);
    _rep(i,1,n) read(p[i]);
    _rrep(i,n,1) {
        cnt[i]=ttr.query(p[i]);
        ttr.modify(p[i],1);
    }
    _rrep(i,n,1) {
        f[i]=(query(1,n)+cnt[i])%mod;
        tr.modify(p[i],f[i]);
        ans=(ans+query(p[i]+1,n))%mod;
    }
    write(ans);
    return 0;
}
```

---

### 题解 19：题解：AT_abc439_f AT_abc439_f [ABC439F] Beautiful Kadomatsu

- 作者：int4399（UID 977901）
- 发布时间：2026-01-04 19:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8sj2bze1

很好的计数题，反正我没有场切。

题意：给你一个排列，求有多少个子序列满足：峰的数量比谷多。

这个限制容易转化成：序列一开始上升，最后下降。也就是：$a_1<a_2,a_{k-1}>a_k$。

我们来对着这个东西计数。

枚举 $a_2$，$a_1$ 的数量用数状数组是好维护的，再维护 $a_k,a_{k-1}$。

当 $k=3$ 时，类比 $a_1$，倒着扫一遍就行，考虑 $k>3$ 的情况，记 $s_i$ 表示 $i\sim n$ 有多少个子序列的最后两个元素形如 $a_{k-1}>a_{k}$。

我们设 $r_i=\sum\limits_{j=i+1}^n [a_i<a_j]$，用树状数组好求。我们假设已经知道 $i+1$ 的答案了，考虑递推得到 $i$ 的答案，要么 $i$ 插或不插进子序列并且不是最后的两个元素，$s_{i+1}\times 2\to s_i$；否则让它是倒数第二个元素，$r_i\to s_i$，容易证明每个合法子序列恰被计数一次。

答案就是 $\sum\limits_{i=1}^n l_i\times (r_i+s_{i+1})$。

```
#include<bits/stdc++.h>
using namespace std;
const int N=3e5+5,P=998244353;
int n,a[N],tr[N],l[N],r[N],sum[N],ans;
void add(int x,int v){while(x<=n) tr[x]+=v,x+=x&-x;}
int query(int x,int r=0){while(x) r+=tr[x],x-=x&-x;return r;}
int main(){
	cin>>n;
	for(int i=1;i<=n;i++) cin>>a[i],l[i]=query(a[i]),add(a[i],1);
	memset(tr,0,sizeof(tr));
	for(int i=n;i;i--) r[i]=query(a[i]),add(a[i],1),sum[i]=(2ll*sum[i+1]+r[i])%P;
	for(int i=2;i<n;i++) ans=(ans+1ll*l[i]*(r[i]+sum[i+1])%P)%P;
	return cout<<ans,0;
}

---

### 题解 20：题解：AT_abc439_f [ABC439F] Beautiful Kadomatsu

- 作者：xiaoyin2011（UID 377258）
- 发布时间：2026-01-03 21:34
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/zvj6klfb

## AT_abc439_f [ABC439F] 美丽折线 题解

[题目链接](https://www.luogu.com.cn/problem/AT_abc439_f)

### 题目大意

有一个 $1 \sim N$ 的排列 $P$。现在问有多少个 $P$ 的子序列使得其是下面定义的好折线序列。

序列 $A$ 中，满足 $A_i > A_{i - 1}$ 且 $A_i > A_{i + 1}$，则 $i$ 是一个峰，满足 $A_i < A_{i - 1}$ 且 $A_i < A_{i + 1}$，则 $i$ 是一个谷。如果 $A$ 的峰比谷多，则是一个好折线序列。

答案对 $998244353$ 取模。

### 思路及实现

考虑转化，既不是峰也不是谷则是上升和下降段中一个平凡的点。则峰和谷以及序列的端点可以将序列分为若干单调上升和下降的序列。注意到端点不计入峰谷，则峰比谷多当且仅当刚好多一个，这使得两个端点都是其单调区间中的最低点。

这样，我们就大概能描摹出好折线的共性。如果 $A$ 满足 $A_1 < A_2$ 且 $A_{N - 1} > A_N$，则它是好折线。上述条件意味着开头端点处于一个上升单调区间，结尾在一个下降单调区间，因而合题意。

现在考虑怎样计数。

如果 $A$ 长度为 $3$，则一定是 $A_1 < A_2 > A_3$。定义 $L_i$ 为 $P_i$ 左侧小于 $P_i$ 的个数，$R_i$ 是右侧小于的个数，则贡献 $L_i \times R_i$。

如果 $A$ 长度不小于 $4$，则中间部分不影响答案。仅考虑左侧两个右侧两个。那么枚举 $x$ 和 $y$ 作为第二个和倒数第二个，在 $P_x$ 左侧选择一个小于 $P_x$，在 $P_y$ 右侧选择一个小于 $P_y$，并且中间的 $y - x - 1$ 个可以任意选择。其数量为 $L_x \times 2^{(y-x-1)} \times R_y$。

变形，得到：

$$L_x \times 2^{-1\times(x+1)} \times R_y \times 2^y$$

这里 $x < y$，枚举 $x$ 时，如果知道所有 $y \ge x + 1$ 的 $R_y \times 2^y$ 就好了。

于是我们求出 $R_y \times 2^y$ 的后缀和即可。然后枚举得出答案。

至于 $L$ 和 $R$，可以通过权值树状数组解决。

注意取模和逆元。

### AC Code

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
const ll mod = 998244353;
ll N, P[300005];
inline ll fpow(ll b, ll n)
{
	ll res = 1;
	while (n > 0)
	{
		if (n & 1) res *= b, res %= mod;
		b *= b, b %= mod;
		n >>= 1;
	}
	return res;
}
inline ll inv(ll x)
{
	return fpow(x, mod - 2);
}
ll pow2[300005], ipow2[300005];
ll tree[300005];
inline ll lowbit(ll x)
{
	return x & -x;
}
void add(ll x)
{
	while (x <= N)
	{
		tree[x] += 1;
		x += lowbit(x);
	}
}
ll query(ll x)
{
	ll res = 0;
	while (x != 0)
	{
		res += tree[x];
		x -= lowbit(x);
	}
	return res;
}
ll L[300005], R[300005];
ll val[300005];
ll ans = 0;
int main()
{
	scanf("%lld", &N);
	for (int i = 1; i <= N; i++)
		scanf("%lld", &P[i]);
	pow2[0] = 1;
	for (int i = 1; i <= N; i++)
	{
		pow2[i] = pow2[i - 1] * 2 % mod;
		ipow2[i] = inv(pow2[i]);
	}
	for (int i = 1; i <= N; i++)
	{
		L[i] = query(P[i] - 1);
		R[i] = P[i] - 1 - L[i];
		add(P[i]);
	}
	for (int i = 1; i <= N; i++)
		ans += L[i] * R[i] % mod, ans %= mod;
	for (int i = N; i >= 1; i--)
	{
		val[i] = R[i] * pow2[i] % mod;
		val[i] += val[i + 1];
		val[i] %= mod; 
	}
	for (int i = 1; i <= N; i++)
		ans += L[i] * ipow2[i + 1] % mod * val[i + 1] % mod, ans %= mod;
	printf("%lld\n", ans);
	return 0;
}
```

---

### 题解 21：题解：AT_abc439_f AT_abc439_f [ABC439F] Beautiful Kadomatsu

- 作者：Antimony_（UID 1098931）
- 发布时间：2026-01-04 17:45
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/12kxm4f0

## AT_abc439_f AT_abc439_f [ABC439F] Beautiful Kadomatsu
### Statement
一个长度为 $k$ 的序列 $a=(a_1,a_2,\ldots,a_k)$ 被定义为**门松型**的，定义如下：
- 令 $x$ 为满足 $2 \leq i \leq k-1,a_{i-1}<a_i$ 且 $a_i>a_{i+1}$ 的整数 $i$ 的个数。
- 令 $y$ 为满足 $2 \leq i \leq k-1,a_{i-1}>a_i$ 且 $a_i<a_{i+1}$ 的整数 $i$ 的个数。
- 序列 $a$ 被称为**门松型**的，当且仅当 $x>y$。

给你一个 $(1,2,\ldots,N)$ 的排列 $P$。

求 $P$ 中门松型的（不一定连续的）子序列的数量，结果对 $998244353$ 取模。
### Solution
我们称第一种情况为“峰”，第二种情况为“谷”。易知：选出的子序列，一定是峰、谷交替的。又因为要求峰多余谷的数量，即这个子序列开头与结尾都是峰才有可能满足条件。

我们定义 $l_i$ 为在位置 $i$ 左侧且值小于 $p_i$ 的元素个数，表示如果选择 $p_i$ 作为中间元素，左侧可以选择多少种比它小的值；$r_i$ 在位置 $i$ 右侧且值小于 $p_i$ 的元素个数，表示如果选择 $p_i$ 作为中间元素，右侧可以选择多少种比它小的值。

显然，我们的问题转换到了计数上，对于长度为 $3$ 的一个子序列 $(a,b,c)$，以 $p_i$ 为中间值 $b$：
- $a<b>c$：符合条件的三元组数量为 $l_i \times r_i$。
- $a>b<c$：符合条件的三元组数量为 $[(i-1)-l_i] \times [(n-i)-r_i]$。

知道了转移，我们考虑如何求出 $l_i$ 与 $r_i$。

首先考虑普通前缀和，他的时间复杂度是 $O(n^2)$ 的，对于 $n \le 3 \times 10^5$ 的范围会超时。那有什么更快的算法吗？显然是有的，树状数组（Fenwick Tree）了解一下，其时间复杂度是 $O(\log{n})$ 查询与修改。于是，我们可以愉快地切掉这道题啦。
### Code
```cpp
#include<bits/stdc++.h>
#define int long long
namespace FastIO{
    template<typename T>inline void read(T &x){
        x=0;int f=1;char c=getchar();
        for(;!isdigit(c);c=getchar())if(c=='-')f=-1;
        for(;isdigit(c);c=getchar())x=(x<<1)+(x<<3)+(c^48);x*=f;
    }
    template<typename T,typename...Args>
    inline void read(T &x,Args&...args){
        read(x);
        read(args...);
    }
    template<typename T>void print(T x){
        if(x<0)x=-x,putchar('-');
        if(x>9)print(x/10);
        putchar(x%10^48);
    }
}
using namespace FastIO;
using namespace std;
const int mod=998244353;
const int N=3e5+5;
int n,p[N];
struct BIT{
    int k,c[N];
    void init(int x){
        k=x;
        memset(c,0,sizeof c);
    }
    int lowbit(int x){
        return x&(-x);
    }
    void updata(int x,int d){
        for(;x<=k;x+=lowbit(x)){
            c[x]+=d;
        }
    }
    int ask(int x){
        int res=0;
        for(;x;x-=lowbit(x)){
            res+=c[x];
        }
        return res;
    }
}bit;
int calc(int a,int b){
    int res=1;
    while(b){
        if(b&1)res=res*a%mod;
        b>>=1;
        a=a*a%mod;
    }
    return res;
}
int bin[N],inv[N],m,l[N],r[N],sum[N],ans;
signed main(){
	read(n);
    for(int i=1;i<=n;i++){
        read(p[i]);
    }
    bin[0]=inv[0]=1;
    m=calc(2,mod-2);
    for(int i=1;i<=n;i++){
        bin[i]=bin[i-1]*2%mod;
        inv[i]=inv[i-1]*m%mod;
    }
    bit.init(n);
    for(int i=1;i<=n;i++){
        l[i]=bit.ask(p[i]-1);
        bit.updata(p[i],1);
    }
    bit.init(n);
    for(int i=n;i>=1;i--){
        r[i]=bit.ask(p[i]-1);
        bit.updata(p[i],1);
    }
    for(int i=n;i>=1;i--){
        sum[i]=(sum[i+1]+r[i]*bin[i]%mod)%mod;
    }
    for(int i=1;i<=n;i++){
        ans=(ans+l[i]*(sum[i+1]*inv[i+1]%mod)%mod+l[i]*r[i]%mod)%mod;
    }
    print(ans);
}
```

---

