# AT_abc458_e [ABC458E] Count 123

- 难度：提高+/省选−（difficulty=4）
- 标签：组合数学
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc458_e

## 题目描述

求满足以下所有条件的序列 $A = (a_1, \cdots, a_{X_1 + X_2 + X_3})$ 的数量，结果对 $998244353$ 取模。

- $A$ 恰好包含 $X_1$ 个 $1$，$X_2$ 个 $2$，$X_3$ 个 $3$。
- 相邻的元素的绝对值差不超过 $1$。也就是说，对于每个满足 $1 \leq i \leq X_1+X_2+X_3-1$ 的整数 $i$，都有 $|a_{i+1} - a_i| \leq 1$。

## 输入格式

输入从标准输入读入，格式如下：

> $X_1$ $X_2$ $X_3$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
2 2 1
```

### 样例输出 #1

```text
9
```

### 样例输入 #2

```text
5 3 4
```

### 样例输出 #2

```text
204
```

### 样例输入 #3

```text
998244 998353 998107
```

### 样例输出 #3

```text
701926019
```

## 提示

### 样例解释 1

满足条件的序列共有以下九种：

- $(1, 1, 2, 2, 3)$
- $(1, 1, 2, 3, 2)$
- $(1, 2, 1, 2, 3)$
- $(1, 2, 3, 2, 1)$
- $(2, 1, 1, 2, 3)$
- $(2, 3, 2, 1, 1)$
- $(3, 2, 1, 1, 2)$
- $(3, 2, 1, 2, 1)$
- $(3, 2, 2, 1, 1)$

### 数据范围

- $1 \leq X_1, X_2, X_3 \leq 10^6$
- 所有输入均为整数。

由 ChatGPT 5 翻译

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：题解：AT_abc458_e [ABC458E] Count 123

- 作者：ysw_2029（UID 1695715）
- 发布时间：2026-05-19 11:58
- 点赞：23
- 原文链接：https://www.luogu.com.cn/article/eofcwpaq

永远找不到原题的典题系列。

---

注意到 $1$ 和 $3$ 不能相邻，考虑按照 $2$ 的数量将整个数列分为 $X_2+1$ 段区间。

考虑枚举这 $X_2+1$ 段中有多少段中含有至少一个 $1$。设枚举到有 $i$ 段，则从这 $X_2+1$ 段里选 $i$ 段的方案数为 $\begin{pmatrix}X_2+1\\i\\\end{pmatrix}$，往这 $i$ 段里放 $X_1$ 个 $1$ 且每段至少有一个 $1$ 的方案数为 $\begin{pmatrix}X_1-1\\i-1\\\end{pmatrix}$，往剩下的 $X_2-i+1$ 段里放 $X_3$ 个 $3$ 且可以有没有放的段的方案数为 $\begin{pmatrix}X_3+X_2-i\\X_2-i\\\end{pmatrix}$。也就是说，如果枚举到 $i$ 段，则方案数为以上三个组合数的乘积。

所以答案就为 $\sum\limits_{i=1}^{X_2}\begin{pmatrix}X_2+1\\i\\\end{pmatrix}\begin{pmatrix}X_1-1\\i-1\\\end{pmatrix}\begin{pmatrix}X_3+X_2-i\\X_2-i\\\end{pmatrix}$，预处理组合数然后直接计算即可。

:::success[AC code]

```
#include<bits/stdc++.h>
#define int long long
using namespace std
constexpr int N=3000002,mod=998244353;
inline int mypow(int a,int b)
{
	int ans=1;
	while(b)
	{
		if(b&1)ans=ans*a%mod;
		a=a*a%mod,b>>=1;
	}
	return ans;
}
int fac[N],inv[N];
inline int C(int n,int m)
{
	if(n<m)return 0;
	return fac[n]*inv[m]%mod*inv[n-m]%mod;
}
inline void init()
{
	fac[0]=1;
	for(int i=1;i<N;i++)fac[i]=fac[i-1]*i%mod;
	inv[N-1]=mypow(fac[N-1],mod-2);
	for(int i=N-2;i>=0;i++)inv[i]=inv[i+1]*(i+1)%mod;
}
int n1,n2,n3,ans;
signed main()
{
	init();
	cin>>n1>>n2>>n3;
	for(int i=1;i<=n2;i++)
		ans=(ans+C(n2+1,i)*C(n1-1,i-1)%mod*C(n3+n2-i,n2-i))%mod;
	cout<<ans;
	return 0;
}
```

:::

---

### 题解 2：题解：AT_abc458_e [ABC458E] Count 123

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-05-19 13:37
- 点赞：14
- 原文链接：https://www.luogu.com.cn/article/o6khhecs

简单数数。

---

把 $2$ 看成隔板，$1$ 和 $3$ 看成异色球，于是变成有 $n$ 个有标号盒子 $a$ 个无标号蓝球 $b$ 个无标号红球，求不存在一个盒子同时装有红球蓝球，盒子可以为空的分配方案数。

假设我们现在没有「不存在一个盒子同时装有红球蓝球」的要求，显然可以直接分别对每一种球做一遍插板。

加上限制感觉比较困难，考虑容斥。

所以我们计算至少有 $i$ 个盒子装了异色球的方案数。

这个的计算直接强行划定 $i$ 个盒子，然后往里面预先放入一个红球和一个蓝球，最后一样插板即可。

时间复杂度于是做到了线性。

```cpp
inline void solve(){
    int na,n,nb;
    cin>>na>>n>>nb;
    n++;
    int ans=0,op=1;
    for(int i=0;i<=min({na,n,nb});i++)
    ans=(ans+op*C(n,i)%mod*C(n-1+na-i,na-i)%mod*C(n-1+nb-i,nb-i)%mod)%mod,ans+=mod,ans%=mod,op*=-1;
    cout<<ans;
}
// 科里拿第尔契市！

// 历史汇集之地！苍空的宝石箱！浪漫与传说的大杂烩！
```

---

### 题解 3：题解：AT_abc458_e [ABC458E] Count 123

- 作者：__kevin_（UID 1426730）
- 发布时间：2026-05-16 22:17
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/eejvluom

### [题目传送门](https://www.luogu.com.cn/problem/AT_abc458_e)

### [AtCoder](https://atcoder.jp/contests/abc458/tasks/abc458_e)

# 题目大意

用 $X_1$ 个 $1$，$X_2$ 个 $2$ 和 $X_3$ 个 $3$ 组成一个序列，要求相邻两个数 $a_i$ 和 $a_{i+1}$ 的绝对值之差 $|a_{i+1}-a_i| \leq 1$。求方案总数。

# 思路

## 分析条件

注意到 $|a_{i+1}-a_i| \leq 1$ 意味着：

* $1$ 和 $2$ 可以相邻（因为 $|1-2|=1$）
* $2$ 和 $3$ 可以相邻（因为 $|2-3|=1$）
* $1$ 和 $3$ 不能相邻（因为 $|1-3|=2$）

因此，构造出的序列中相邻的 $1$ 和 $3$ 之间必须用 $2$ 隔开。

---

所以，我们可以把 $2$ 当作隔板，把 $X_2$ 个 $2$ 排成一排如下：

$\_,2,\_,2,\_,\dots,\_2,\_,2,\_$

这 $X_2$ 个 $2$ 总共形成了 $X_2+1$ 个空隙，每个空隙都可以放若干个 $1$ 或若干个 $3$，但是 $1$ 和 $3$ 不能出现在同一个空隙中。

## 组合计数

考虑**组合计数**。

设 $s=X_2+1$，表示空隙总数。

枚举 $i$ 满足 $1 \leq i \leq \min(X_1,s)$，$j$ 满足 $1 \leq j \leq \min(X_3,s-i)$。

接下来可以分四步计算。

### 1.选空隙

从 $s$ 个空隙中选择 $i$ 个放 $1$，剩余 $s-i$ 个中选 $j$ 个放 $3$：

$$\binom{s}{i} \cdot \binom{s-i}{j}$$

### 2.分配 $1$

**隔板法**。

把 $X_1$ 个 $1$ 放入 $i$ 个非空盒子：

$$\binom{X_1-1}{i-1}$$

### 3.分配 $3$

把 $X_3$ 个 $3$ 放入 $j$ 个非空盒子：

$$\binom{X_3-1}{j-1}$$

### 4.求总方案数

总方案数即：

$$\sum_{i=1}^{\min(X_1,s)} \sum_{j=1}^{\min(X_3,s-i)} \binom{s}{i} \binom{s-i}{j} \binom{X_1-1}{i-1} \binom{X_3-1}{j-1}$$

## 优化

上述公式显然超时，考虑优化掉内层循环。

定义：

$$
g[r] = \sum_{j=1}^{\min(X_3,\, r)} \binom{r}{j} \cdot \binom{X_3 - 1}{j - 1}
$$

其中 $r$ 为可用的空隙数量（$r=X_2+1-i=s-i$）

含义：有 $r$ 个空隙，把 $X_3$ 个 $3$ 放入其中（可不放一些空隙）的方案数。

则：

$$\sum_{i=1}^{\min(X_1,s)} \sum_{j=1}^{\min(X_3,s-i)} \binom{s}{i} \binom{s-i}{j} \binom{X_1-1}{i-1} \binom{X_3-1}{j-1}=\sum_{i=1}^{\min(X_1,s)} \sum_{j=1}^{\min(X_3,s-i)} \binom{s}{i} \binom{X_1-1}{i-1} \cdot g[r]$$

令 $t=j-1$：

$$g[r]=\sum_{t=0}^{\min(X_3-1, r-1)} \binom{r}{t+1} \binom{X_3-1}{t}$$

由于 $\binom{r}{t+1} = \binom{r}{r-1-t}$，所以：

$$g[r]=\sum_{t} \binom{r}{r-1-t} \binom{X_3-1}{t}$$

考虑使用[范德蒙德卷积](https://oi-wiki.org/math/combinatorics/vandermonde-convolution/)：

$$\sum_{i=0}^k \binom{n}{i} \binom{m}{k-i}=\binom{n+m}{k}$$

此处：

* $n=r$
* $m=X_3-1$
* $k=r-1$

所以：

$$g[r]=\binom{r+X_3-1}{r-1}$$

总方案数：

$$\sum_{i=1}^{\min(X_1,s)} \binom{s}{i} \binom{X_1-1}{i-1} \binom{r+X_3-1}{r-1}$$

所以，在线性时间复杂度内就可求出答案。

---

### 特殊情况

* 若 $X_3=0$，则内层的贡献必然始终为 $1$。每次加上 $\sum_{i=1}^{\min(X_1,s)} \binom{s}{i} \binom{X_1-1}{i-1}$ 即可。
* 若 $X_1=0$，与 $X_3=0$ 同理。
* 若 $r=0$（即 $i=s$）：
  * 若 $X_3=0$，则 $g[0]=1$。
  * 若 $X_3 \neq 0$，则 $g[0]=0$。


# 代码

:::success[AC Code]
```cpp
#include <iostream>
#define int long long
using namespace std;
const int p=998244353;
int ksm(int a,int b,int MOD)
{
	int res=1;
	while(b)
	{
		if(b&1)
		{
			res=(res*a)%MOD;
		}
		a=(a*a)%MOD;
		b>>=1;
	}
	return res;
}
int f[2000005],fn[2000005],x1,x2,x3,ans,x,g,s;
int c(int n,int m)
{
	if(m<0||m>n)
	{
		return 0;
	}
	return f[n]*fn[m]%p*fn[n-m]%p;
}
signed main()
{
	f[0]=1;
	for(int i=1;i<=2000000;i++)
	{
		f[i]=f[i-1]*i%p;
	}
	fn[2000000]=ksm(f[2000000],p-2,p);
	for(int i=1999999;i>=0;i--)
	{
		fn[i]=fn[i+1]*(i+1)%p;
	}
	cin >> x1 >> x2 >> x3;
	s=x2+1;
	for(int i=1;i<=min(x1,s);i++)
	{
		x=s-i;
		if(x<0)break;
		x=c(s,i)*c(x1-1,i-1)%p;
		if(x3==0)
		{
			ans=(ans+x)%p;
		}
		else
		{
			if(s-i==0)
			{
				g=(x3==0?1:0);
			}
			else
			{
				g=c(s-i+x3-1,s-i-1);
			}
			ans=(ans+x*g)%p;
		}
	}
	cout << ans;
	return 0;
}
```
:::

---

### 题解 4：ABC458_E 题解

- 作者：Damon77（UID 981592）
- 发布时间：2026-05-16 22:05
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/b6k896ok

## 观前提示

本文采用折叠框写法，如果您想部分独立思考又没有头绪，十分建议您观看。

## 题目大意

给你 $a$、$b$、$c$，让你求出恰好包含 $a$ 个 $1$、$b$ 个 $2$ 和 $c$ 个 $3$ 且满足相邻两项绝对值之差不大于一的序列的个数。

题目中的 $X_1$ 为 $a$，$X_2$ 为 $b$，$X_3$ 为 $c$。

## 思路

:::info[Hint 1]
注意到只有三个数，所以绝对值之差大于 $1$ 的只有 $1$ 和 $3$ 相邻时才会出现。
:::

:::info[Hint 2]
那么我们考虑先把所有的 $2$ 都放下来，之间的空隙插入 $1$ 和 $3$。
:::

:::info[Hint 3]
总共有 $b+1$ 个空隙，我们可以选择 $i$ 个空隙放入 $1$ 和 $k$ 个空隙放入 $3$，注意可以不填满，但不能让 $i$ 或 $k$ 等于 $0$。

如果有 $n$ 个**相同**数字要放入到 $m$ 个**不同**空隙中，就有 $\binom{n-1}{m-1}$ 种选择，也就是隔板法。
:::

:::info[Hint 4]
令 $j=b-i+1$，也就是选完 $i$ 个后还剩多少个空隙。

选择 $i$ 个空隙放入 $1$、选择 $k$ 个空隙放入 $3$ 时，对答案的贡献为

$$
\binom{b+1}{i} \cdot \binom{a-1}{i-1} \cdot \binom{j}{k} \cdot \binom{c-1}{k-1}
$$

组合数可以通过预处理逆元、阶乘快速计算。
:::

:::info[Hint 5]
时间复杂度仍需优化。

注意到式子可以被拆成前后两个部分（无关联性），对于相同的前半部分，后半部分为

$$
\sum_{k=1}^{\min(c,j)} \binom{j}{k} \cdot \binom{c-1}{k-1}
$$

利用对称恒等式变换

$$
\sum_{k=1}^{\min(c,j)} \binom{j}{k} \cdot \binom{c-1}{c-k}
$$

然后用范德蒙德卷积公式，带入 $r=j$，$s=c-1$，$n=c$，得到

$$
\binom{j+c-1}{c}
$$

把它放回原式，最终答案就是所有的

$$
\binom{b+1}{i} \cdot \binom{a-1}{i-1} \cdot \binom{j+c-1}{c}
$$

之和，这个可以线性求。
:::

## 代码

:::success[AC Code]
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define ls p<<1
#define rs p<<1|1
#define pb push_back

const ll N=3e6+10;
const ll M=2e3+10;
const ll inf=1e12;
const ll mod=998244353;

inline ll lowbit(ll x){
    return x&(-x);
}ll fac[N],inv[N];
inline ll qpow(ll a,ll b){
    ll res=1;
    while(b){
        if(b&1){
            res*=a;
            res%=mod;
        }
        a*=a;
        a%=mod;
        b>>=1;
    }
    return res;
}
inline ll C(ll n,ll m){
    ll res=fac[n];
    res*=inv[m];
    res%=mod;
    res*=inv[n-m];
    res%=mod;
    return res;
}
ll a,b,c;

ll ans=0;

int main(){
    //ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
    fac[0]=1;
    for(int i=1;i<=3000000;i++){
        fac[i]=fac[i-1]*i;
        fac[i]%=mod;
    }
    inv[3000000]=qpow(fac[3000000],mod-2);
    for(int i=3000000-1;i>=0;i--){
        inv[i]=inv[i+1]*(i+1);
        inv[i]%=mod;
    }
    cin>>a>>b>>c;
    for(int i=1;i<=min(a,b);i++){
        ll j=b-i+1;
        ll tmp=C(b+1,i);
        tmp*=C(a-1,i-1);tmp%=mod;
        ll tmp2=C(j+c-1,c);
        ans+=(tmp*tmp2)%mod;
        ans%=mod;
    }
    cout<<ans<<'\n';
    return 0;
} 
```
:::

---

### 题解 5：题解：AT_abc458_e [ABC458E] Count 123

- 作者：_Minmatar_Star（UID 354107）
- 发布时间：2026-05-19 13:40
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/gjm1vlz6

场上很多高手用组合意义秒了这题，但是我太菜了不会组合意义，所以我只能用代数推导啦。

我们首先先只填 $2$，然后不难发现一个事实：目前形成了 $x_2+1$ 个空位，其中可以填任意个同种的 $1$ 或 $3$ 或不填，设 $m=x_2+1$，$j,k$ 分别为 $1$ 和 $3$ 占用的空位的个数，其余不填。

不难使用插板法写出公式 $ans=\sum_{j=1}^{x_1}\sum_{k=1}^{x_3}\binom{m}{j+k}\binom{j+k}{j}\binom{x_1-1}{j-1}\binom{x_3-1}{k-1}$，但是这个东西显然是 $O(n^2)$ 的，无法通过。

因为我很菜，所以我接下来只能暴力推导：$\sum_{j=1}^{x_1}\sum_{k=1}^{x_3}\binom{m}{j+k}\binom{j+k}{j}\binom{x_1-1}{j-1}\binom{x_3-1}{k-1}=\sum_{j=1}^{x_1}\sum_{k=1}^{x_3}\frac{m!}{(j+k)!(m-(j+k))!}\frac{(j+k)!}{j!k!}\binom{x_1-1}{j-1}\binom{x_3-1}{k-1}=\sum_{j=1}^{x_1}\sum_{k=1}^{x_3}\frac{m!}{(m-(j+k))!}\frac{1}{j!}\frac{1}{k!}\binom{x_1-1}{j-1}\binom{x_3-1}{k-1}$，到这里，我们将这些内容分成了三部分：与 $j$ 相关的，与 $k$ 相关的，与 $j+k$ 相关的。

然后我们不难想到，将与 $j$ 相关的和与 $k$ 相关的分别视为两个多项式，求出两个多项式卷积后再对对应的位置乘上与 $j+k$ 相关的项。利用 NTT 可以做到 $O(n \log n)$，做完了。

代码：https://www.luogu.com.cn/paste/0d57mwu3

---

### 题解 6：ABC458E - Count 123的别样的做法

- 作者：nzy2011（UID 976347）
- 发布时间：2026-05-17 00:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/388ja8xj

# 题目简述
给你 $x_1$ 个 $1$，$x_2$ 个 $2$，$x_3$ 个 $3$ ，问你能组成多少个不同的序列，使得不存在任何 $1$ 和 $3$ 相邻。

# 做法
因为 $1$ 和 $3$ 不能相邻，所以我们可以先不考虑 $2$，这样整个序列就变成了一个由若干段 $1$ 和 $3$ 组成的序列，然后我们在往里填 $2$ 就做完了。

考虑枚举一共有 $i$ 段，那么分两种情况：

## $i$ 为偶数

我们先考虑求把 $1$ 和 $3$ 排好的方案数，设 $k = \frac{i}{2}$，那么方案数就是把 $1$ 分成 $k$ 段的方案数乘上把 $3$ 分成 $k$ 段的方案数，也就是：
$$
\binom{x_1-1}{k-1} \times \binom{x_3-1}{k-1} 
$$

然后在考虑往里面填 $2$，因为在 $2$ 前面填和在 $2$ 后面填是没有区别的，所以就转换成了有 $x_1+x_3$ 个相同的数和 $x_2-(i-1)$ 个另一种相同的数的排列方法，那么方案数就是：
$$
\binom{x_1+x_3+(x_2-(i-1))}{x_2-(i-1)}
$$

把这两个乘起来在乘上 $2$ （因为可以第一段放 $1$ 或者第一段放 $3$）就是当 $i$ 为偶数时的答案。

## $i$ 为奇数
与 $i$ 为偶数类似，不过这时候就不能简单把答案乘 $2$ 了，前面能乘是因为 $i$ 为偶数，有很好的对称性。可以在做之前先保证 $x_1 \ge x_3$（因为如果把一个序列的所有 $1$ 和 $3$ 交换方案是相同的），剩下的过程是类似的，这里就不过多说明了，唯一的特殊情况就是当 $x_3 < \lfloor \frac{i+1}{2} \rfloor$ 时的情况要省略。

# 代码
马蜂不好且有大量debug请见谅
::info[code]
```cpp
#include<bits/stdc++.h>
#define int long long
#define getchar_unlocked() getchar()
using namespace std;
inline int read() {int x=0,ff=1;char ch=getchar_unlocked();while(ch<48||ch>57) {if(ch==45)ff=-1;ch=getchar_unlocked();}while(ch>=48&&ch<=57) x=(x<<3)+(x<<1)+(ch^48),ch=getchar_unlocked();return x*ff;}
inline void write(int x,char ch){if(!x){putchar(48),putchar(ch);return;}if(x<0)putchar(45),x=-x;char a[20];int i=0;while(x)a[++i]=x%10+48,x/=10;for(;i;i--)putchar(a[i]);putchar(ch);}
const int N = 3e6 + 10,mod = 998244353;
int n,m,ans,a[4],jc[N],inv[N];
int qm(int x){return x>=mod?x-mod:x;}
int fpow(int aa,int nn){
	int ss = 1;
	while(nn){
		if(nn&1)ss = ss*aa%mod;
		aa = aa*aa%mod;nn>>=1;
	}return ss;
}int c(int x,int y){return jc[x]*inv[y]%mod*inv[x-y]%mod;}
void ycl(int nn){
	jc[0] = 1;for(int i=1;i<=nn;i++)jc[i] = jc[i-1]*i%mod;
	inv[nn] = fpow(jc[nn],mod-2);
	for(int i=nn;i;i--)inv[i-1] = inv[i]*i%mod;
}int INV(int x){return fpow(x,mod-2);}
signed main(){
	for(int i=1;i<=3;i++)a[i] = read();
	n = a[1]+a[2]+a[3];ycl(n);
	if(a[1]<a[3])swap(a[1],a[3]);
	for(int i=2;i<=min(a[3]+1+min(a[1]-1,a[3]),a[2]+1);i++){
		int x = c(a[1]-1,(i+1)/2-1);
		x = x*c(a[3]-1,i/2-1)%mod;
//		cerr<<"1! "<<i<<' '<<x<<' ';
		x = x*c(a[1]+a[3]+a[2]-i+1,a[2]-i+1)%mod;
//		cerr<<x<<' ';
		ans = qm(ans+x);
//		cerr<<ans<<'\n';
		if(!((i&1)&&a[3]*2+1==i)){
			int x = c(a[3]-1,(i+1)/2-1);
			x = x*c(a[1]-1,i/2-1)%mod;
//			cerr<<"2! "<<i<<' '<<x<<' ';
			x = x*c(a[1]+a[3]+a[2]-i+1,a[2]-i+1)%mod;
//			cerr<<x<<' ';
			ans = qm(ans+x);
//			cerr<<ans<<'\n';
		}
	}
	cout<<ans;
	return 0;
}
```
::

---

### 题解 7：题解：AT_abc458_e [ABC458E] Count 123

- 作者：梦见云月（UID 920947）
- 发布时间：2026-05-19 18:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/f33m8ynb

我将严肃嘲笑我自己奶龙做法。

考虑不可能出现 ```31``` 或 ```13``` 的连续段。

以 $2$ 作为分隔符，考虑会分隔出 $n=X_2+1$ 个区间。

用 $g_i$ 表示钦定存在 $i$ 个区间同时包含有 ```13``` 或 ```31```，剩下的随意放。

比较显然，$g_i=\begin{pmatrix} n\\ i \end{pmatrix} \begin{pmatrix} X_1+X_2-i\\ X_1-i \end{pmatrix} \begin{pmatrix} X_3+X_2-i\\ X_3-i \end{pmatrix} $。

设 $f_i$ 表示恰好有 $i$ 个不合法段的方案数。

$$g_x=\sum_{i=x}^n \begin{pmatrix} i\\ x\end{pmatrix} f_i$$

反演得到：

$$f_x=\sum_{i=x}^{n} (-1)^{i-x} \begin{pmatrix}  i\\x \end{pmatrix} g_i$$ 

要求不存在，所以 $x=0$。

化简有：

$$f_0=\sum_{i=0}^{n} (-1)^{i}g_i$$

考虑到你 $X_1,X_3$ 可能取不满，所以要对 $n$ 取 $\min$。

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int mod=998244353;
int jc[3000005];
int inv[3000005];
int X1,X2,X3;
inline int ksm(int a,int x){
	int res=1;
	while (x){
		if (x&1){
			res=res*a%mod;
		}
		a=a*a%mod;
		x>>=1;
	}
	return res;
}
inline int C(int n,int m){
    if (m<0 || m>n) return 0;
    return jc[n]*inv[m]%mod*inv[n-m]%mod;
}

signed main(){
	cin>>X1>>X2>>X3;
	int maxn=X1+X2+X3+5;
    jc[0]=1;
    for (int i=1;i<=maxn;i++){
    	jc[i]=jc[i-1]*i%mod;
	}
    inv[maxn]=ksm(jc[maxn],mod-2);
    for (int i=maxn;i>=1;i--){
    	inv[i-1]=inv[i]*i%mod;
	}
	int ans=0;
	int lim=min(X1,min(X3,X2+1));
	for (int k=0;k<=lim;k++){
		int w=C(X2+1,k)*C(X1+X2-k,X1-k)%mod*C(X3+X2-k,X3-k)%mod;
		if (k&1){
			ans=(ans-w+mod)%mod;
		}
		else{
			ans=(ans+w)%mod;
		}
	}
	cout<<ans;
	return 0;
}
```

---

### 题解 8：题解：AT_abc458_e [ABC458E] Count 123

- 作者：Yumo_qwq（UID 1478505）
- 发布时间：2026-05-19 08:31
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/o5890t6v

# ABC458-E Count 123

组合数学、容斥原理。

## 题意

给定 $a$ 个数字 `1`、$b$ 个数字 `2`、$c$ 个数字 `3`，问有多少种排列方案，使得在一个长度为 $a+b+c$ 的序列中，数字 `1` 与数字 `3` 不相邻。

## 题解

使用隔板法，先固定数字 `2`，再考虑放置数字 `1` 和数字 `3`。

数字 `2` 会形成如下结构：

```
_2_2_2_2_
```

共有 $b$ 个 `2`，则形成：$b+1$ 个位置。

接下来分别放置 `1` 和 `3`。

对于 `1`：

将 $a$ 个 `1` 放入 $b+1$ 个位置中，允许空位置，使用隔板法可得方案数：
$$
\binom{a+b}{b}
$$
同理，对于 `3`：
$$
\binom{c+b}{b}
$$
因此总方案数（包含非法情况）为：
$$
\binom{a+b}{b}\binom{c+b}{b}
$$
然而，上述方案中包含某个位置同时放置 `1` 和 `3` 的情况，即出现了 `1` 与 `3` 相邻，这是非法的。

因此考虑容斥原理去掉所有非法情况。

直接枚举所有子集显然不可行，但注意到同一大小的集合贡献完全相同。

因此可以转而枚举集合大小。

假设有集合：
$$
\{a,b,c,d\}
$$
容斥会形成如下形式：
$$
a+b+c+d \\ -ab-ac-ad-bc-bd-cd \\ +abc+abd+acd+bcd\\ -abcd
$$
设 $t$ 表示选出 $t$ 个位置作为非法位置，即这些位置必须同时包含 `1` 和 `3`。

每一个 $t$，位置的位置数量为：
$$
\binom{b+1}{t}
$$
为了保证这 $t$ 个位置非法，对于 `1`，先在每个位置中放入一个 `1`，剩余 $a-t$ 个 `1` 再自由分配到全部 $b+1$ 个位置中。

方案数为：
$$
\binom{a+b-t}{b}
$$
同理，对于 `3`：
$$
\binom{c+b-t}{b}
$$
因此，固定 $t$ 个非法位置时的方案数为：
$$
\binom{b+1}{t}
\binom{a+b-t}{b}
\binom{c+b-t}{b}
$$
注意 $t$ 不能超过可支配数字的数量和位置总数，因此：
$$
t\le \min(a,b+1,c)
$$
最终答案为：
$$
\binom{a+b}{b}\binom{c+b}{b}
-
\sum_{t=1}^{\min(a,b+1,c)}
(-1)^{t+1}
\binom{b+1}{t}
\binom{a+b-t}{b}
\binom{c+b-t}{b}
$$

## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
using i64 = long long;
#define int long long
const int INF = 1e18;
const int MOD = 998'244'353;
const int N = 3000000;

i64 qpow(i64 x, i64 y) {
    i64 res = 1;
    while(y) {
        if(y & 1) res = res * x % MOD;
        x = x * x % MOD;
        y >>= 1;
    }
    return res % MOD;
}

vector<int> fact(N + 10), inv_fact(N + 10);

void init() {
    fact[0] = 1;
    for(int i = 1; i <= N; i++) {
        fact[i] = fact[i-1] * i % MOD;
    }

    inv_fact[N] = qpow(fact[N], MOD - 2) % MOD;
    
    for(int i = N - 1; i >= 0; i--) {
        inv_fact[i] = inv_fact[i+1] * (i+1) % MOD;
    }
}

int C(int n, int m) {
    return fact[n] % MOD * inv_fact[m] % MOD * inv_fact[n-m] % MOD;
}

void solve() {
    int a, b, c;
    cin >> a >> b >> c;
    int tot = C(a + b, b) % MOD * C(c + b, b) % MOD;

    int sum = 0;
    for(int t = 1; t <= min({a, b + 1, c}); t++) {
        int cur = C(b + 1, t) % MOD;
        cur = cur * C(a + b - t, b) % MOD;
        cur = cur * C(c + b - t, b) % MOD;

        if(t & 1) {
            sum = (sum + cur) % MOD;
        } else {
            sum = ((sum - cur) % MOD + MOD) % MOD;
        }
    }
    tot = ((tot - sum) % MOD + MOD) % MOD;

    cout << tot << "\n";
}

signed main() {
    ios::sync_with_stdio(false);
    cin.tie(0), cout.tie(0);

    init();
    int qwq = 1;
    while(qwq--) solve();

    return 0;
}
```

---

### 题解 9：题解：AT_abc458_e [ABC458E] Count 123

- 作者：cheng2010（UID 1045879）
- 发布时间：2026-05-19 08:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/7yjr1sa7

设 $f_i$ 表示只有 $1,2$ 的长度为 $x_1+x_2$ 的序列中 $1$ 有 $i$ 个连续段的方案数，利用插板法有 $f_i=\binom{x_1-1}{i-1}\binom{x_2+1}{i}$，也就是先将 $1$ 填进去，然后选择断点，最后将 $2$ 插入。

然后就是插 $3$，不能和 $1$ 相邻，于是对于 $i$ 段来说，有 $x2+1-i$ 个空位可以插，继续插板法即可。

于是答案就是：

$$
\sum_{i=1}^{x_1}\binom{x_2-i+x_3}{x_3}\binom{x_1-1}{i-1}\binom{x_2+1}{i}
$$

复杂度线性。

---

### 题解 10：【组合数学、范德蒙德恒等式】ABC458E

- 作者：WanderOvO（UID 158879）
- 发布时间：2026-05-17 15:07
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/nx5avr75

# 【组合数学、范德蒙德恒等式】ABC458E

## 简要题意

给你 $a$ 个 $1$，$b$ 个 $2$，$c$ 个 $3$。你需要用它们组成一个长度为 $a+b+c$ 的排列，求满足序列中任意相邻两个数的差的绝对值都不超过 $1$ 的排列个数。

结果对 $998244353$ 取模。保证 $1 \le a, b, c \le 10^6$。

## 思路分析

题目要求相邻元素的差的绝对值不超过 $1$。在我们拥有的三种数字 $\{1, 2, 3\}$ 中，唯一的非法相邻情况就是 **$1$ 和 $3$ 相邻**（即不能出现 $13$ 或 $31$）。因此，问题等价于**求 $1$ 和 $3$ 不相邻的排列总数。**

不相邻问题很自然地考虑插空，我们不妨先将 $b$ 个 $2$ 排成一列。这 $b$ 个 $2$ 会在四周和中间创造出 $b+1$ 个可以插空的位置。

为了保证 $1$ 和 $3$ 绝不相邻，核心限制就在于这 $b+1$ 个空位中，任何一个空位要么全放 $1$，要么全放 $3$，要么都不放。

一个比较暴力的思路是，我们可以枚举到底使用了多少个空位。假设有 $i$ 个空位专门用来放 $1$，$j$ 个空位专门用来放 $3$。

首先从 $b+1$ 个空位中选出 $i$ 个分配给 $1$，再从剩下的 $b+1-i$ 个空位中选出 $j$ 个分配给 $3$。方案数为 $\binom{b+1}{i} \binom{b+1-i}{j}$。

然后，将 $a$ 个相同的 $1$ 放入这 $i$ 个选定的空位中，且每个空位**至少放一个**。由隔板法可知，这等价于求 $x_1 + x_2 + \dots + x_i = a$ 的正整数解个数，方案数为 $\binom{a-1}{i-1}$。

同理，将 $c$ 个相同的 $3$ 放入 $j$ 个选定的空位中，且每个空位**至少放一个**，方案数为 $\binom{c-1}{j-1}$。

将上述四项相乘并对所有合法的 $i, j$ 求和，得到计算式：


$$\sum_{i} \sum_{j} \binom{b+1}{i} \binom{b+1-i}{j} \binom{a-1}{i-1} \binom{c-1}{j-1}$$

这个东西是平方复杂度的，不能通过，考虑推式子优化。

首先我们把外层循环固定为 $i$，并将仅与 $i$ 相关的项提到前面，那么后边就剩下：


$$\sum_{j} \binom{b+1-i}{j} \binom{c-1}{j-1}$$

利用组合数的对称性 $\binom{n}{m} = \binom{n}{n-m}$，将后面一项改写：


$$\sum_{j} \binom{b+1-i}{j} \binom{c-1}{c-j}$$

这个事情可以理解为，想象你有两堆物品。第一堆有 $b+1-i$ 个物品，你从中选出 $j$ 个；第二堆有 $c-1$ 个物品，你从中选出 $c-j$ 个，方案数是多少。这等价于将两堆物品合并，直接从总数为 $(b+1-i) + (c-1) = b+c-i$ 的物品中，一举选出 $c$ 个。这就是范德蒙德恒等式，当看到要求两个组合数相乘再相加时，我们经常考虑用这个式子去优化。

现在，内层的复杂求和项就是：


$$\binom{b+c-i}{c}$$

将化简结果代回原式，我们成功消去了 $j$ 的循环，得到了一个只需要枚举 $i$ 的计算式：


$$\sum_{i} \binom{b+1}{i} \binom{a-1}{i-1} \binom{b+c-i}{c}$$

此时，只需要预处理出阶乘与乘法逆元，便可以通过一个枚举 $i$ 的循环算出结果。

## 代码

```cpp
#include <bits/stdc++.h>

#ifdef LOCAL_DEBUG
    #define dbg(x) (cout << #x <<  " = " << x << endl)
#else
    #define dbg(x)
#endif


using namespace std;

typedef long long LL;
typedef unsigned long long ULL;
typedef pair<int, int> PII;
typedef pair<LL, LL> PLL;
typedef pair<double, double> PDD;

const int N = 3e6 + 10;
const int mod = 998244353;

LL fact[N], invfact[N];

LL qpow(LL a, LL b, LL mod) {
    LL res = 1, base = a;
    while (b) {
        if (b & 1) {
            res = res * base % mod;
        }
        base = base * base % mod;
        b >>= 1;
    }
    return res % mod;
}

void solve() {
    LL a, b, c;
    cin >> a >> b >> c;
    fact[0] = invfact[0] = 1;
    for (int i = 1; i < N; i++) {
        fact[i] = fact[i - 1] * i % mod;
        invfact[i] = qpow(fact[i], mod - 2, mod);
    }

    auto C = [&] (LL n, LL m) -> LL {
        if (n < m) {
            return 0;
        }

        if (n < 0 || m < 0) {
            return 0;
        }
    
        return fact[n] * invfact[m] % mod * invfact[n - m] % mod;
    };

    LL res = 0;
    for (int i = 0; i <= b + 1; i++) {
        res += C(b + 1, i) * C(a - 1, i - 1) % mod * C(b + c - i, c) % mod;
        res %= mod;
    }

    cout << (res % mod + mod) % mod << "\n";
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

### 题解 11：题解：AT_abc458_e [ABC458E] Count 123

- 作者：Re_FYCCCCTA（UID 923403）
- 发布时间：2026-05-19 09:04
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/eovjvtof

[AT_abc458_e Count 123](https://atcoder.jp/contests/abc458/tasks/abc458_e)

---

第二个条件等价于不能出现 $13$ 和 $31$，于是 $2$ 就承担了分割 $1$ 和 $3$ 的任务。$X_2$ 个 $2$ 将序列分为 $X_2+1$ 段，每段可以为空，我们需要将 $1$ 和 $3$ 放入这些段中，且每段只能放一种数字（或为空）。不妨钦定放 $1$ 的段（简称 $1$ 段）不能为空，放 $3$ 的段（简称 $3$ 段）可以为空，以避免重复计数。

设 $1$ 段有 $i$ 个，则 $3$ 段有 $j=X_2+1-i$ 个，则有：

- 将 $X_1$ 个 $1$ 分为 $i$ 个非空的段，共 $\binom{X_1-1}{i-1}$ 种可能。
- 从 $X_2+1$ 个段中选 $i$ 个作为 $1$ 段，共 $\binom{X_2+1}{i}$ 种可能。
- 将 $X_3$ 个 $3$ 放入 $j$ 个段中（可以为空），共 $\binom{X_3+j-1}{j-1}=\binom{X_3+X_2-i}{X_2-i}$ 种可能。

于是答案为

$$\sum_{i=1}^{\min(X_1,X_2)}\binom{X_1-1}{i-1}\binom{X_2+1}{i}\binom{X_3+X_2-i}{X_2-i}$$

---

