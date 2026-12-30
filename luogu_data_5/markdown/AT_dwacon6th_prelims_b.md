# AT_dwacon6th_prelims_b Fusing Slimes

- 难度：提高+/省选−（difficulty=5）
- 标签：期望
- 提供者：洛谷
- 时间限制：2525 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_dwacon6th_prelims_b

## 题目描述

在数轴上有 $N$ 只史莱姆排成一列。从左到右第 $i$ 只史莱姆位于位置 $x_i$。

这里保证 $1 \leq x_1 < x_2 < \ldots < x_N \leq 10^{9}$。

“ニワンゴ君”将进行 $N-1$ 次操作。第 $i$ 次操作的步骤如下：

- 从 $1$ 到 $N-i$ 之间等概率地选择一个整数（记为 $k$）。
- 将从左数第 $k$ 只史莱姆移动到其右侧相邻史莱姆的位置。
- 随后，将同一位置上的 $2$ 只史莱姆合并为 $1$ 只史莱姆。

经过 $N-1$ 次操作后，求史莱姆移动的距离总和的期望值乘以 $(N-1)!$（可以证明这是整数），再对 $10^{9}+7$ 取模的结果。注意，合并后的史莱姆如果发生移动，只计为 $1$ 只史莱姆的移动。

## 输入格式

输入通过标准输入按以下格式给出。

> $N$ $x_1$ $x_2$ $\ldots$ $x_N$

## 输出格式

请输出答案。

## 样例

### 样例输入 #1

```text
3
1 2 3
```

### 样例输出 #1

```text
5
```

### 样例输入 #2

```text
12
161735902 211047202 430302156 450968417 628894325 707723857 731963982 822804784 880895728 923078537 971407775 982631932
```

### 样例输出 #2

```text
750927044
```

## 提示

## 限制条件

- $2 \leq N \leq 10^{5}$
- $1 \leq x_1 < x_2 < \ldots < x_N \leq 10^{9}$
- $x_i$ 是整数

## 部分得分

- 如果你能正确解决所有 $N \leq 2000$ 的测试用例，将获得 $400$ 分。

## 样例解释 1

- 以概率 $\frac{1}{2}$ 首先选择从左数第 $1$ 只史莱姆，此时移动距离总和为 $2$。
- 以概率 $\frac{1}{2}$ 首先选择从左数第 $2$ 只史莱姆，此时移动距离总和为 $3$。
- 移动距离总和的期望值为 $2.5$，乘以 $2!$ 得到 $5$，即为答案。

## 样例解释 2

- 请计算期望值的 $(N-1)!$ 倍对 $10^9+7$ 取模的结果。

由 ChatGPT 4.1 翻译

## 题解（共 5 篇，已抓取 5 篇）

### 题解 1：题解 AT5741 【Fusing Slimes】

- 作者：Clouder（UID 220159）
- 发布时间：2020-11-12 15:27
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/n6zc963v

可以想到，每种情况都对应一个长度为 $n - 1$ 的排列。

考虑计算每条路径被经过了多少次， 先对原数组做差分。

记 $d(i)$ 为 $i \to i + 1$ 的长度，$f(i)$ 为 $i \to i + 1$ 的路径被经过的期望次数。

$E = \sum \limits _{i = 1}^{n-1}d(i) \times f(i)$

考虑如何计算 $f(i)$。

定义 $g(j,i)$ 为点 $j$ 向右融合经过 $i \to i + 1$ 这条路径的期望次数。

有：$f(i) = \sum \limits _{j = 1}^i g(j,i)$

问题在于计算 $g(j,i)$，考虑 $j$ 点能顺畅地右移到 $i + 1$，那么 $[j + 1,i]$ 间的点都已经右移。

表现在序列上，就是 $j$ 的出现位置一定在 $[j + 1,i]$ 之后。

可以考虑先在移动序列中对 $[j,i]$ 间的 $i - j + 1$ 个元素去序，然后将 $j$ 放在最后，剩余 $i - j$ 个元素进行全排列，放回原序列中。

$$g(j,i) = \dfrac{(n-1)!}{(i - j + 1)!} \times (i-j)!$$

$$g(j,i) = \dfrac{(n-1)!}{i-j+1}$$
这样就较为简单地推出了 $g(j,i)$，而不需要别的题解中我看不懂的奇怪式子。(

$$f(i) = \sum \limits _{j=1}^i g(j,i) = (n-1)! \times \sum \limits _{j=1}^i \dfrac{1}{i-j+1}$$
还可以进一步化简：

$$f(i) = (n-1)! \times \sum \limits _{j=1}^i \dfrac{1}{j}$$

而答案就是：

$$E = \sum d(i) \times f(i) = (n - 1)! \times \sum \limits _{i=1}^{n-1} (d(i) \times \sum \limits _{j=1}^i \dfrac{1}{j})$$

可以线性递推逆元，预处理调和级数前缀和做到 $O(n)$ 复杂度。

```cpp
const int maxn = 1e5 + 100;
const int mod = 1e9 + 7;
inline int add(int x, int y) { int res = x + y; return res >= mod ? res - mod : res; }
inline int mul(int x, int y) { return 1ll * x * y % mod; }
int n, a[maxn], inv[maxn], sum[maxn], res, prod = 1;
int main()
{
    read(n);
    for (int i = 1; i <= n; ++i) read(a[i]);
    inv[1] = sum[1] = 1;
    for (int i = 2; i <= n; ++i) sum[i] = add(sum[i - 1], inv[i] = mul(inv[mod % i], mod - mod / i));
    for (int i = 1; i < n; ++i) prod = mul(prod, i), res = add(res, mul(a[i + 1] - a[i], sum[i]));
    printf("%d\n", mul(prod, res));
    return 0;
}
```

---

### 题解 2：题解 AT5741 【Fusing Slimes】

- 作者：tommymio（UID 95244）
- 发布时间：2020-10-31 09:50
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/r7cukul2

可以发现，每组操作唯一对应一个长度为 $n-1$ 的排列。有了这个结论，后面就好做多了。

像这类排列，与期望相关的题目，我们一般都不需要得到整个完整的排列，而是从排列中拆一段贡献出来算，这题也是一样。

非常 $\text{Naive}$ 的想法：设 $E[X]$ 为期望移动距离和，有 $E[X]=\sum\limits_{i=1}^{n-1}E[i]$，其中 $E[i]$ 是第 $i$ 次期望移动的距离。这样不太好算。不妨换个想法，设 $E[i]$ 为 $x_i\to x_{i+1}$ 这一段被经过的期望次数。如果我们能够计算出每个 $E[i]$ ，把它乘上 $(x_{i+1}-x_i)$ ，就是 $x_i\to x_{i+1}$ 这一段期望移动的距离和。

按照套路，$E[i]=\sum\limits_{j=1}^{i} p_{i,j}$，其中 $p_{i,j}$ 为第 $j$ 个点经过 $x_i\to x_{i+1}$ 的概率，根据期望的线性性质，这是显然的。

现在尝试计算出 $p_{i,j}$。有：
$$
p_{i,j}=\frac{1}{(n-1)!}\sum_{k=i-j}^{n-2}\binom{k}{i-j}(i-j)!(n-2-(i-j))!
$$
很容易可以算出 $p_{i,j}=\frac{1}{i-j+1}$。回带可得：
$$
E[X]=\sum_{i=1}^{n-1}(x_{i+1}-x_i)\sum_{j=1}^i\frac{1}{j}
$$
前缀和处理一下，可以做到 $O(n \log n)$。记得答案最后是 $E[X]\times(n-1)!$（

```cpp
#include<cstdio>
#define int ll
typedef long long ll;
const int mod=1e9+7;
int pref[100005],x[100005];
inline int read() {
    register int x=0,f=1;register char s=getchar();
    while(s>'9'||s<'0') {if(s=='-') f=-1;s=getchar();}
    while(s>='0'&&s<='9') {x=x*10+s-'0';s=getchar();}
    return x*f;
}
inline int pow(int x,int p) {int res=1;for(;p;p>>=1) {if(p&1) res=res*x%mod; x=x*x%mod;}return res;}
signed main() {
    int n=read(),ans=0;
    for(register int i=1;i<=n;++i) x[i]=read();
    for(register int i=1;i<=n;++i) pref[i]=(pref[i-1]+pow(i,mod-2))%mod;
    for(register int i=1;i<n;++i) ans=(ans+(x[i+1]-x[i])*pref[i]%mod)%mod;
    for(register int i=1;i<n;++i) ans=ans*i%mod;
    printf("%lld\n",ans);
    return 0;
}
```

---

### 题解 3：题解 AT5741 【Fusing Slimes】

- 作者：LCuter（UID 83547）
- 发布时间：2020-05-30 22:47
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/o3oz4mng

可以在[我的个人博客](https://lcuter.gitee.io)观看。

## AT5741 题解

##### $\text{Description}$

数轴上有 $n$ 只史莱姆，第 $i$ 只史莱姆的位置为 $x_i$。

保证 $1\le x_1\le x_2\le \cdots\le x_n\le 10^9$。

Niwango 要进行 $n-1$ 次操作，第 $i$ 次操作的过程如下： 

1. 在 $[1,n-i]$ 中等概率随机选取一个**整数** $k$。 
2. 将从左至右第 $k$ 只史莱姆移至其右边距其最近的史莱姆处，并合并为一只史莱姆。 

你需要求出这 $n-1$ 次操作的过程中，Niwango 每次移动史莱姆的距离和的期望与 $(n-1)!$ 的乘积对 $10^9+7$ 取模后的值。 

形式化地，设你的答案为 $A$，则你需要输出 $$A\times (n-1)!\bmod{10^9+7}$$ 。

##### $\text{Solution}$

想了半天往错误的方向想了……

首先我们有 $E(\sum a_i)=\sum E(a_i)$，考虑将最终所求的 $A$ 分解为若干段 $x_{i+1}-x_i$ 的期望。

其次，我们认为一段 $x_{i+1}-x_{i}$ 被第 $j$ 个史莱姆走过当且仅当第 $j$ 个史莱姆是直接被移到第 $i+1$ 个史莱姆或更后面的史莱姆处的。这里的第几个指的是初始局面意义下的第几个。

那么记 $p_{i-j,i}$ 表示第 $i-j$ 个史莱姆走过 $x_{i+1}-x_i$ 这一段的概率，容易有 $p_{i-j,i}=\frac{1}{j+1}$，这是因为这个史莱姆必须在 $[i-j+1,i]$ 内的史莱姆全部都进行过移动后才进行移动的，也就是说它必须在第 $j+1$ 次或更后面才被移动，同时，按照题目中的选法，实际上任意一种选法都唯一对应一个排列，且任意选法概率相同，故有：
$$
\begin{aligned}
	p_{i-j,i}&=\frac{1}{(n-1)!}\sum_{k=j}^{n-2}{k\choose j}j!(n-j-2)!\\
			 &=\frac{j!(n-j-2)!}{(n-1)!}{n-1\choose j+1}\\
			 &=\frac{j!(n-j-2)!}{(n-1)!}\frac{(n-1)!}{(j+1)!(n-j-2)!}\\
			 &=\frac{1}{j+1}
\end{aligned}
$$


所以答案为：
$$
(n-1)!\sum_{i=1}^{n-1}(x_{i+1}-x_i)\sum_{j=1}^{i}\frac{1}{j}
$$


##### $\text{Code}$

```cpp
#include<bits/stdc++.h>
#define REG register
using namespace std;
inline void read(int& x){
	static char c;
	while(!isdigit(c=getchar()));x=c^48;
	while(isdigit(c=getchar()))x=(x*10)+(c^48);
}

const int Mod=1000000007;

int n;

int x[100005];

int Pow(int a,int b){
	int ans=1;
	while(b){
    	if(b&1) ans=1ll*ans*a%Mod;
    	a=1ll*a*a%Mod,b>>=1;
    }
	return ans;
}

int _Inv[100005];

inline void Work(){
	read(n);
	for(REG int i=1;i<=n;++i) read(x[i]);
	int Ans=0;
	for(REG int i=1;i<=n;++i) _Inv[i]=(_Inv[i-1]+Pow(i,Mod-2))%Mod;
	for(REG int i=1;i<n;++i) Ans=(Ans+1ll*(x[i+1]-x[i])*_Inv[i]%Mod)%Mod;
	for(REG int i=1;i<n;++i) Ans=1ll*Ans*i%Mod;
	printf("%d\n",Ans);
}

int main(){Work();}
```

---

### 题解 4：题解：AT_dwacon6th_prelims_b Fusing Slimes

- 作者：_zhihe_（UID 487199）
- 发布时间：2024-11-16 21:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/mtvgnkym

#### 前言

本篇题解仅作为对 @LCuterLCuter 的题解的解释。

---

#### 正文

把每段距离分开来计算贡献，设 $p_{i-j,i}$ 为第 $i-j$ 个史莱姆，经过 $x_{i+1}-x_i$ 这一段的概率，有 $\displaystyle ans=(n-1)!\sum_{i=1}^{n-1}(x_{i+1}-x_{i})\sum_{j=0}^{i-1} p_{i-j,i}$。

考虑到，$i-j$ 想要经过 $x_{i+1}-x_i$，必须要在 $[i-j+1,i]$ 这 $j$ 个都操作过了之后操作才能有贡献，如果把每次操作的点的原编号拿出来形成一个长度为 $n-1$ 的排列，刚才提及到的性质就相当于 $i-j$ 在排列里出现的位置一定在 $[i-j+1,i]$ 的后面。

我们钦定 $i-j$ 出现在排列的第 $k+1$ 个位置，于是有：

$$
p_{i-j,i}=\frac{1}{(n-1)!}\sum_{k=j}^{n-2}{k \choose j}j!(n-2-j)!
$$

稍微解释一下，${k \choose j}$ 表示前 $k$ 个位置中选择 $j$ 个位置填入 $[i-j+1,i]$，由于这 $j$ 个数的顺序没有限制，因此再乘上一个 $j!$，除去钦定的 $i-j$，剩下的 $n-2-j$ 的排列也是随意的。

注意到 $j!(n-2-j)!$ 与 $k$ 没有关系，因此可以提出去。

$$
\begin{align}
p_{i-j,i}&=\frac{j!(n-2-j)!}{(n-1)!}\sum_{k=j}^{n-2}{k \choose j}\\
&=\frac{j!(n-2-j)!}{(n-1)!}{n-1 \choose j+1}\\
&=\frac{1}{j+1}
\end{align}
$$

求和转为组合数的解释如下，画的有点抽象。

![alt text](https://cdn.luogu.com.cn/upload/image_hosting/vukka7nb.png)

每个三角形都代表杨辉三角。

![alt text](https://cdn.luogu.com.cn/upload/image_hosting/0e77wmla.png)

这里是两个式子：
$$
{n \choose n}=1={n+1 \choose n+1}\\
{n \choose m}={n-1 \choose m}+{n-1 \choose m-1}
$$
三角形上的较小的圆代表单个点，较长的代表圈中的部分的和，较长的圈中最上面的一个组合数会和小圆里的组合数形成下一层的一个，也就是上面的第二个式子，这个操作可以一直递推下去。

有了式子然后直接求就好了。

---

### 题解 5：题解：AT_dwacon6th_prelims_b Fusing Slimes

- 作者：AC_love（UID 186472）
- 发布时间：2024-11-09 20:25
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/brzwsas6

设 $f(i)$ 表示每条 $x_i \rightarrow x_{i + 1}$ 的路径在所有 $(N - 1)!$ 情况中被经过的次数。

显然最终的答案就是 $\sum f(i) \times dis(i, i + 1)$。

考虑如何计算 $f(i)$。

枚举 $i$ 左侧的点 $j$，每个 $j$ 都有对 $f(i)$ 有一定贡献，考虑这个贡献怎么计算：

原问题的本质其实是每次选择一个点再删掉，因此最后选择的所有点一定构成一个长度为 $N - 1$ 的排列。

考虑一个什么样的排列能让 $j$ 对 $i$ 产生贡献。

显然，我们需要让 $j$ 和 $i$ 中间的点都在 $j$ 之前被选择。

我们现在只考虑 $j$ 到 $i$ 的 $i - j + 1$ 个点，用这些点组成排列，但 $j$ 必须在最后，这样的排列占 $i - j + 1$ 个点能组成的排列数的 $\dfrac{(i - j)!}{(i - j + 1)!}$，化简一下等于 $\dfrac{1}{i - j + 1}$。

考虑 $n - 1$ 个点的排列，不难发现符合条件的排列就占全排列个数的 $\dfrac{1}{i - j + 1}$。

因此有：

$$f(i) = \sum_{j = 1}^{i}\dfrac{(n - 1)!}{i - j + 1}$$

化简得：

$$f(i) = \sum_{j = 1}^i\dfrac{(n - 1)!}{j}$$

可以利用前缀和快速计算出所有 $f(i)$，然后带入答案的计算式即可。

[code](https://atcoder.jp/contests/dwacon6th-prelims/submissions/59585205)

---

