# AT_arc147_d [ARC147D] Sets Scores

- 难度：提高+/省选−（difficulty=5）
- 标签：数学, 组合数学
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc147_d

## 题目描述

我们称满足以下所有条件的长度为 $N$ 的整数集合序列 $S=(S_1,S_2,\dots,S_N)$ 为“素晴らしい集合の列”：

- $S_i$ 是仅包含 $1$ 到 $M$ 之间整数的集合（可以是空集）。$(1 \le i \le N)$
- 对于每个 $1 \le i \le N-1$，$S_i$ 和 $S_{i+1}$ 的对称差中恰好有 $1$ 个元素。

这里，定义一个“素晴らしい集合の列” $S$ 的得分为 $\displaystyle\prod_{i=1}^{M}$（$S_1,S_2,\dots,S_N$ 中包含 $i$ 的集合的个数）。

请你求出所有“素晴らしい集合の列”的得分之和，结果对 $998244353$ 取模。

## 输入格式

输入从标准输入读入，格式如下：

> $N$ $M$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
2 3
```

### 样例输出 #1

```text
24
```

### 样例输入 #2

```text
12 34
```

### 样例输出 #2

```text
786334067
```

## 提示

## 限制条件

- $1 \le N, M \le 2 \times 10^5$
- 输入均为整数。

## 样例解释 1

所有得分大于 $0$ 的“素晴らしい集合の列”共有以下 $6$ 个：

- $S_1=\{1,2\},S_2=\{1,2,3\}$
- $S_1=\{1,3\},S_2=\{1,2,3\}$
- $S_1=\{2,3\},S_2=\{1,2,3\}$
- $S_1=\{1,2,3\},S_2=\{1,2\}$
- $S_1=\{1,2,3\},S_2=\{1,3\}$
- $S_1=\{1,2,3\},S_2=\{2,3\}$

它们的得分均为 $4$，因此答案为 $24$。

由 ChatGPT 4.1 翻译

## 题解（共 13 篇，已抓取 13 篇）

### 题解 1：ARC147D 题解

- 作者：DaiRuiChen007（UID 539618）
- 发布时间：2022-12-06 22:41
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/zr0dp0by

# ARC147D 题解

## 思路分析

粗体字母表示集合

显然，在已知 $\mathbf S_1$ 的情况下，只需要确定每一组 $\mathbf S_i,\mathbf S_{i+1}$ 之间不同的元素 $p_i$ 就可以得到 $\mathbf S_{2}\sim \mathbf S_n$

考虑固定 $p_1\sim p_{n-1}$，对于此时所有的 $\mathbf S_i$ 都只和 $\mathbf S_1$ 有关系，因此对于每一个 $[1,m]$ 中的元素 $i$，其在 $\mathbf S_1\sim S_n$ 中出现的次数之和 $c_i$ 只和 $i$ 是否在 $\mathbf S_1$ 中有关系，因此我们可以得到 $i$ 在或者不在 $\mathbf S_1$ 中时 $c_i$ 的值：$a_i,b_i$

我们有 $a_i+b_i=n$

> 证明：
>
> 假设 $i$ 在 $\mathbf S_1$ 中时，定义 $\mathbf A_i:\{x|i\in\mathbf S_x\}$，即所有满足 $i\in \mathbf S_x$ 的 $x$ 构成的集合，若 $i$ 不在 $\mathbf S_1$ 中，则这些 $x$ 构成 $\mathbf B_i$，根据定义有 $|\mathbf A_i|=a_i,|\mathbf B_i|=b_i$
>
> 事实上：对于每一个 $[1,n]$ 的 $x$，$x\in \mathbf A_i$ 和 $x\in \mathbf B_i$ 中**有且仅有**一个成立
>
> 采用数学归纳法，对于 $n=1$ 的情形，显然 $x\in \mathbf A_1,x\not\in \mathbf B_1$
>
> 接下来假设对于某一个 $k$ 这种情况成立，不妨设 $x\in \mathbf A_k,x\not\in\mathbf B_k$：
>
> 接下来我们只需要考虑 $i=p_k$ 或者 $i\neq p_k$
>
> - $i\neq p_k$ 时，此时 $x\in \mathbf A_{k+1},x\not\in\mathbf B_{k+1}$
> - $i=p_k$ 时，此时 $x\not\in \mathbf A_{k+1},x\in\mathbf B_{k+1}$
>
> 综上，对于 $k+1$ 同样成立
>
> 故原命题得证 

显然对于此时所有的 $\mathbf S_1$ 的情况，每种序列的总价值之和应该为：
$$
a_1\times a_2\times \cdots\times a_m+b_1\times a_2\times \cdots\times a_m\cdots\cdots+ b_1\times b_2\times\cdots\times b_{m-1}\times a_m+b_1\times b_2\times\cdots\times b_m
$$
即对于每个数 $i$，选择 $a_i$ 或者 $b_i$ 乘进总价值里面，对应的就是 $i$ 是否在 $\mathbf S_1$ 里面，对上式进行提取公因数可得上式实际上等于下式：
$$
\prod_{i=1}^m(a_i+b_i)=n^m
$$
因此对于每一种 $p_1\sim p_{n-1}$ 的序列，都有 $n^m$ 的权值之和，又因这样的 $x$ 序列共有 $m^{n-1}$ 种，故答案为 $n^m\times m^{n-1}$

快速幂，时间复杂度 $\Theta(\log n+\log m)$

## 代码呈现

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int MOD=998244353;
inline int ksm(int a,int b,int m=MOD) {
	int res=1;
	while(b) {
		if(b&1) res=res*a%m;
		a=a*a%m;
		b=b>>1;
	}
	return res;
}
signed main() {
	int n,m;
	scanf("%lld%lld",&n,&m);
	printf("%lld\n",ksm(n,m)*ksm(m,n-1)%MOD);
	return 0;
}
```

---

### 题解 2：题解：AT_arc147_d [ARC147D] Sets Scores

- 作者：tkdqmx（UID 760655）
- 发布时间：2026-01-05 14:47
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/bhknpgvc

将 $S_i$ 相对于 $S_{i-1}$ 的变化看作一次改变某个元素存在状态的操作。

观察到对于同一个操作序列初始选取和不选取第一个数的贡献和为 $n$。

那记对于某个操作序列考虑 $i$ 个元素的答案为 $f_i$，有 $f_i=f_{i-1}\times n$。

所以对于任意一个操作序列答案均为 $n^m$，又一共有 $m^{n-1}$ 种操作序列，所以答案为 $n^mm^{n-1}$。

~~~cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
int n,m;
const int mod=998244353;
int quick_pow(int x,int y,int res=1){
	for(;y;x=x*x%mod,y>>=1)  if(y&1)  res=res*x%mod;
	return res;
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(nullptr),cout.tie(nullptr);
	cin>>n>>m,cout<<quick_pow(n,m)*quick_pow(m,n-1)%mod;
}
~~~

---

### 题解 3：AT_arc147_d [ARC147D] Sets Scores 题解

- 作者：w9095（UID 569235）
- 发布时间：2025-12-13 19:56
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/m7glel8m

[AT_arc147_d [ARC147D] Sets Scores](https://www.luogu.com.cn/problem/AT_arc147_d)

组合意义好。

考虑得分的组合意义。我们从 $1$ 到 $n$ 依次从包含这个数的集合中选择一个，方案数即为得分。

对这个东西做组合意义。考虑对某一个固定的选取的集合的序列，统计有多少满足要求整数集合序列。这样的选取的集合的序列有 $n^m$ 个。

我们发现，对称差中恰好有 $1$ 个元素等价于序列中除第一个集合，之后每一个集合和前一个相差且仅相差一个元素。也就是说，利用第一个集合和 $n-1$ 个元素，我们就可以唯一确定这个整数集合序列，形成双射。

考虑对第一个集合和 $n-1$ 个元素计数。选取的集合的序列本质上是要求某个集合中存在某一个元素。注意到，如果 $n-1$ 个元素已经确定，我们可以使用第一个集合满足所有性质，因为在第一个集合中所有元素互不影响，且此时第一个集合是唯一确定的。

因此，方案数即为 $n-1$ 个元素任意选择，方案数为 $m^{n-1}$。利用乘法原理，最后的答案为 $n^mm^{n-1}$。

```cpp
#include <bits/stdc++.h>
using namespace std;
int n,m;
const int mod=998244353;
int power(int a,int p)
{
	int x=a,ans=1;
	while(p)
	   {
	   	if(p&1)ans=1ll*ans*x%mod;
	   	p>>=1;
	   	x=1ll*x*x%mod;
	   }
	return ans;
}

int main()
{
	scanf("%d%d",&n,&m);
	printf("%lld\n",1ll*power(n,m)*power(m,n-1)%mod);
	return 0;
}
```

---

### 题解 4：题解：AT_arc147_d [ARC147D] Sets Scores

- 作者：maxiaomeng（UID 588753）
- 发布时间：2025-12-13 09:32
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/bsgr4a55

我们把集合变为二进制数，则限制相当于初始数随便取，下一个数是上一个数有一位取反。权值相当于对于每一位，该位为 $1$ 的二进制数个数。

考虑每一次取反是取反哪一位，构成操作序列，有 $m^{n-1}$ 种。

考虑已钦定操作序列后，所有初始值的权值和。初始值某一位如果取反，则后面的数也跟着取反。

所以，初始值某一位取反和不取反该位对权值贡献和为 $n$，乘法分配律可得答案为 $m^{n-1}n^m$。

:::success[code]
```
#include<bits/stdc++.h>
#define int long long
#define endl '\n'
using namespace std;
const int mod=998244353;
inline int fp(int x,int y){
	x%=mod;
	int r=1;
	while(y){
		if(y&1)r=r*x%mod;
		x=x*x%mod;
		y>>=1;
	}
	return r;
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	int n,m;
	cin>>n>>m;
	cout<<fp(n,m)*fp(m,n-1)%mod;
	return 0;
}
```
:::

---

### 题解 5：AT_arc147_d [ARC147D] Sets Scores 题解

- 作者：zrl123456（UID 1115784）
- 发布时间：2025-12-10 10:39
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/usb3vyx6

:::::info[题目基本信息]
考察：数学（$2145$）。  
题目简介：  
给定 $n,m$，求所有集合序列满足以下条件的 $\{S_n\}$ 的价值（定义为 $\displaystyle\prod_{i=1}^m\sum_{j=1}^n[i\in S_j]$）之和（对 $998244353$ 取模）：  
- $\forall i\in[1,n],x\in S_i,x\in[1,m]\cap\mathbb Z$
- $\forall i\in[1,n),|S_i\Delta S_{i+1}|=1$

数据范围：  
- $1\le n,m\le 2\times 10^5$
:::::
观察题意，$|S_i\Delta S_{i+1}|=1$ 这个限制很强，考虑构造一个 $\{d_{n-1}\}$，其中 $\forall i\in[1,n),\{d_i\}=S_i\Delta S_{i+1}$，考虑对这个序列的贡献进行计数。  
对于一个 $x\in[1,m]\cap\mathbb Z$，如果一个 $S_1$ 包含 $x$，通过该对称差序列得到集合序列 $\{S_n\}$，一个 $S_1'$ 不包含 $x$，通过该对称差序列得到集合序列 $\{S_n'\}$，那么注意到 $\displaystyle (\sum_{j=1}^n[x\in S_j])+(\sum_{j=1}^n[x\in S_j'])=n$，同时也容易发现 $\displaystyle\sum_{j=1}^n[x\in S_j]$ 只与 $S_1$ 是否包含 $x$ 有关，设包含 $x$ 的集合的该值为 $p_{x,1}$，$p_{x,0}$ 同理定义，那么最终的所求值就是：  
$$\begin{aligned}\sum_{S,\forall x\in S,x\in[1,m]\cap\mathbb Z}\prod_{i=1}^mp_{i,[i\in S]}&=\prod_{i=1}^mp_{i,0}+p_{i,1}\\&=n^m\end{aligned}$$
那么最终易得答案为 $n^mm^{n-1}$。  

时间复杂度为 $\Theta(\log n+\log m)$，空间复杂度为 $\Theta(1)$。  
[code](https://atcoder.jp/contests/arc147/submissions/71595895)

---

### 题解 6：题解：AT_arc147_d [ARC147D] Sets Scores

- 作者：ACehomoxue（UID 729457）
- 发布时间：2026-09-15 21:30
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/u7dbrqfe

我们考虑转期望，我们先算出每个点的期望长度，然后乘起来再乘以总方案数即可。考虑算总方案数，不难发现每次 $i \rightarrow i + 1$ 就是改变了一个数的状态，初始状态有 $2 ^ m$ 种，那么总方案数就有 $2 ^ m m ^ {n - 1}$ 种。不难发现期望长度为 $\frac n 2$，显然有答案：

$$
(\frac n 2) ^ m \times 2 ^ m m ^ {n - 1} = n ^ m m ^ {n - 1}
$$

做完了。

[code](https://atcoder.jp/contests/arc147/submissions/79282488)

---

### 题解 7：题解：AT_arc147_d [ARC147D] Sets Scores

- 作者：Ding_Wenqi（UID 763026）
- 发布时间：2026-01-12 21:27
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/x11ni2qn

## 题意

定义一个由 $n$ 个集合组成的序列 $S=(S_1,S_2,\dots,S_n)$ 是合法的，当且仅当每个集合中仅包含 $1$ 到 $m$ 的整数，同时相邻两个集合的对称差恰有一个元素。

一个合法序列对答案的贡献为 $\prod\limits_{i=1}^m\sum\limits_{j=1}^n[i\in S_j]$。求所有合法序列对答案的贡献和。答案对 $998244353$ 取模。

## 分析

关注到相邻两个集合的对称差恰有一个元素这一性质，考虑从这一性质入手。

设一序列 $A=(a_1,a_2,\dots,a_{n-1})$，其中 $a_i$ 为 $S_i$ 与 $S_{i+1}$ 的对称差。这样，只要确定了 $S_1$ 和 $A$，就可以确定序列 $S$。

对于某一个 $A$，设 $i(i\in [1,m])$ 出现在 $S_1$ 中时，$i$ 在 $S_1$ 到 $S_n$ 中出现的次数为 $p_i$；$i$ 不出现在 $S_1$ 时，$i$ 在 $S_1$ 到 $S_n$ 中出现的次数为 $q_i$。显然有 $p_i+q_i=n$。因为这两种情况会使得出现 $i$ 的集合正好相反，即 $S_i$ 在第一种情况下出现了 $i$，则它在第二种情况下不会出现 $i$。反过来同理。

由此我们可以得到对于所有的 $S_1$，答案为：

$$\prod_{i=1}^m(a_i+b_i)=n^m$$

又由于有 $m^{n-1}$ 种 $A$，所以答案还需乘上 $m^{n-1}$。

答案即为 $n^mm^{n−1}$。时间复杂度 $\mathcal O(\log m+\log n)$。

---

### 题解 8：题解：AT_arc147_d [ARC147D] Sets Scores

- 作者：诗久桜月（UID 1000298）
- 发布时间：2025-12-13 09:26
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/oz7j3vwu

容斥了一辈子被诈骗了/ll/ll。

我们考虑我们现在假设一个 $x=\{x_i\}$ 表示 $S_i$ 和 $S_{i+1}$ 之间差的数，显然如果我们知道 $S_1$ 和 $x$ 显然我们是可以推出来 $S$ 的。我们考虑枚举数字 $i$ 是否在集合中，设在集合中的出现次数为 $a_i$，不在集合中的出现次数为 $b_i$，这个显然是互斥的，相加等于 $n$。

我们选择第一个集合的方案数也就是 $\prod_{i=1}^{m}(a_i+b_i)=n^m$，然后我们乘上对应的 $x$ 序列的方案数也就是 $m^{n-1}$。

答案就是 $n^mm^{n-1}$，邪恶。

---

### 题解 9：诈骗

- 作者：pokefunc（UID 188716）
- 发布时间：2023-11-01 09:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ygy6cv3s

题意：你要构造 $n$ 个集合 $S_1,S_2,\dots,S_n$，满足所有集合元素都是 $[1,m]$ 内的整数，且对于 $i \in [1,n)$ 有 $S_i$ 与 $S_{i+1}$ 相差恰好一个元素。记一种集合的构造方案的权值为 $\prod_{i=1}^{m}c_i$（其中 $c_i$ 为在所有集合中的出现次数），求所有满足条件的构造方案的权值和。

一开始还以为是啥神秘容斥，结果发现被骗了，哈哈。

由于转移到下一个位置的集合时要么加一个元素要么减一个元素，我们考虑把每一次发生变化的那个元素记下来，这样得到了一个长度为 $n-1$ 的序列 $P$。由于这个绝妙的定义，所有长为 $n-1$ 且 $P_i \in [1,m]$ 的所有序列都是合法的。

此时只需要确定 $S_1$ 即可。考虑 $S_1$ 包含的元素，定义 $a_{x,0/1}$ 分别表示 $x \in S_1$ 与 $x \not \in S_1$ 时 $x$ 在所有集合内的出现次数。我们发现，$x$ 在 $P$ 中每出现一次，就代表它在集合中的状态翻转一次。由于 $S_1$ 包含/不包含 $x$ 是两种相反的初始情况，因此无论出现多少次，在两种初始情况下都不可能出现某次翻转后 $x$ 在两边的两个集合的出现状态相同，进而推出 $a_{x,0}+a_{x,1}=n$，也就是说对于 $P$ 确定的情况，每一种 $x$ 都贡献 $n$ 的出现次数，则这一部分的答案为 $n^m$。又有 $P$ 一共有 $m^{n-1}$ 种，因此答案为 $n^mm^{n-1}$。

---

### 题解 10：[ARC147D] Sets Scores 题解

- 作者：Phartial（UID 376161）
- 发布时间：2022-12-07 12:43
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/ecd513ny

诈骗题。

把 $S_i$ 用二进制表示，$S_i$ 到 $S_{i+1}$ 的变化相当于异或了一个数 $2^{x_i}$，对于每个集合考虑变化有点困难，不妨考虑对于每种长度为 $n-1$ 的变化序列 $x_i$，统计不同的初始集合对应的答案。

设 $p_i$ 表示初始集合 $s_1$ 有元素 $i$ 时，所有集合里 $i$ 出现的次数。

对应的答案即为 $\sum_{S}(\prod_{i\in S}p_i)(\prod_{i\not\in S}n-p_i)$，$S$ 为初始集合 $s_1$。运用乘法分配律可以得到答案即为 $\prod_{i=1}^mp_i+n-p_i=n^m$，而不同的变化序列有 $m^{n-1}$ 种。所以总答案为 $n^mm^{n-1}$。

---

### 题解 11：ARC147D 题解

- 作者：EyanDZ（UID 121995）
- 发布时间：2022-11-09 19:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/y3nx8srg

题意：构造 $n$ 个集合，其中的数范围 $[1,m]$，相邻两个集合之间有且仅有一个不同的数。

定义这 $n$ 个集合的分数为 $∏\limits_{i=1}^{m}cnt(i)$，$cnt(i)$ 为 $i$ 数字出现的次数。

---

思路：没有看到题解的时候我想了很久，没什么出路。后来题解分析了一下方案，豁然开朗。

做法：首先可以发现相邻两个只相差一个数，记录这个数，设其为 $x_i$。

这个数有什么用呢？观察到 $x_i$ 就是在第 $i+1$ 个集合中对于数 $x_i$ 状态的改变。即 $i$ 位置有，$i+1$ 位置就没有了；或者 $i$ 位置没有，$i+1$ 位置就有了。

因为确定了一个长度为 $n-1$ 的序列 $x$，所以只需要确定第一个位置上的集合，权值就出来了。

设 $a_x$ 为第一个集合中包含 $x$ 时，**所有的集合**包含 $x$ 的个数，同理可以设置 $b_x$ 为第一个集合中不包含 $x$ 时，剩下的集合包含 $x$ 的个数。

于是我们就有了选择第一个集合的方案数：$∏\limits_{i=1}^{m}{(a_i+b_i)}$。

然后，因为 $x$ 序列固定，又知道 $x_i$ 的性质，所以决定它出现次数的，只有某个数在第一个集合中出现与否：如果出现了，就选择 $a_i$；否则选择 $b_i$。经过一番观察，我们发现 $a_i+b_i=n$。

于是对于一个可行的 $x$ 序列，答案就是 $n^m$。

所以对于全局的答案，就是 $n^m\times m^{n-1}$。

---

这题在思考的时候，觉得有点困难，没有深入挖掘性质。同时欠缺了观察和设计状态。

希望之后解这种数学题的时候，能够思维与观察、性质相结合。

另外，对于解这种英文题，理解切忌偏差。

---

### 题解 12：[ARC147D] Sets Scores 题解

- 作者：Brigittel（UID 176843）
- 发布时间：2023-01-01 15:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/7amu3ujp

## Description

[link](https://www.luogu.com.cn/problem/AT_arc147_d)

## Solution

设第 $i$ 个和第 $i+1$ 个集合不同的数是 $x_i$。

那么我们知道 $S_1$ 和 $x$ 后就相当于知道了所有集合。

然后可以先固定 $x$，易知不同元素之间是不会互相影响的，所以可以对每种元素算它在或不在 $S_1$ 的方案数。

感性理解一下会发现两种方案和是 $N$，所以对于一个固定的 $x$，答案就是 $N^M$。

而 $x$ 有 $M^{N-1}$ 种方案，所以总数就是 $N^M\times M^{N-1}$。

## Code

```cpp
#include <cstdio>
#include <iostream>

using namespace std;

const int kMod = 998244353;

int n, m;

int qpow(int bs, int idx) {
  int ret = 1;
  for (; idx; idx >>= 1, bs = 1ll * bs * bs % kMod)
    if (idx & 1)
      ret = 1ll * ret * bs % kMod;
  return ret;
}

int main() {
#ifdef ORZXKR
  freopen("in.txt", "r", stdin);
  freopen("out.txt", "w", stdout);
#endif
  ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
  cin >> n >> m;
  cout << 1ll * qpow(n, m) * qpow(m, n - 1) % kMod << '\n';
  return 0;
}
```

---

### 题解 13：[ARC147D] Sets Scores 题解

- 作者：littleqwq（UID 786689）
- 发布时间：2023-10-20 21:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/173v147s

# [ARC147D] Sets Scores 题解

### 大致思路：

每个集合之间可能会有不同的数 $k$，而我们可以直接找出任意一个集合 $S_i$，找出它里面是否存在 $k$，找出所有的可能性 $x$。对于一个序列 $S_i$，它的可能性为 $n ^ m$，而一共不同的数会存在 $n - 1$ 次的比较，因为是每相邻两个比较，所以总次数为 $m ^ {n - 1}$，合起来就为 $n ^ m × m ^ {n - 1}$，而由于数据过于大，我们要采用快速幂，并且最终注意变量类型。

如果以上方法不太懂可以使用列举的方法，一个个列举，接着和样例进行校对，接着得出规律。

当然如果比较空的时候也可以尝试一下打表。

### 代码实现：

```
#include<bits/stdc++.h>
using namespace std;
long long n,m,s;
const long long p=998244353;
long long f(long long a,long long b){
	long long x=1,y=a;
	while(b>0){
		if(b%2==1){
			x=(x*y)%p;
		}
		y=(y*y)%p;
		b=b>>1;//位运算更快的除2，千万不要b>>1,会TLE的
	}
	return x; 
}
int main(){
	cin>>n>>m;
	s=f(m,n-1)*f(n,m)%p;
	cout<<s<<endl;
	return 0;
}
```

这道题就完成啦！！！

---

