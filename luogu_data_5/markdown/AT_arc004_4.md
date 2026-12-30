# AT_arc004_4 [ARC004D] 表現の自由 ( Freedom of expression )

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：65536 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc004_4

## 题目描述

给定整数 $N$ 和 $M$，请问将整数 $N$ 表示为 $M$ 个整数的乘积的方法有多少种？  
请输出该答案对 $1,000,000,007$ 取模的结果。输入以如下格式从标准输入中给出。

> $N$ $M$

- 输入仅一行，由整数 $N$（$1 \leq |N| \leq 10^9$）和整数 $M$（$1 \leq M \leq 10^5$）以空格分隔给出。
 
请输出将整数 $N$ 表示为 $M$ 个整数的乘积的方法数，对 $1,000,000,007$ 取模的结果。  
最后请输出换行符。

例如：

```
10 2
```

```
8
```

- 将 $10$ 表示为 $2$ 个整数的乘积的方法有如下 $8$ 种：
- $1 \times 10$
- $2 \times 5$
- $5 \times 2$
- $10 \times 1$
- $(-1) \times (-10)$
- $(-2) \times (-5)$
- $(-5) \times (-2)$
- $(-10) \times (-1)$

```
1000000000 1
```

```
1
```

- 将 $1,000,000,000$ 表示为 $1$ 个整数的乘积只能写作 $1,000,000,000$，因此只有 $1$ 种方法。

```
-2 3
```

```
12
```

- 将 $-2$ 表示为 $3$ 个整数的乘积的方法有如下 $12$ 种：
- $1 \times 1 \times (-2)$
- $1 \times 2 \times (-1)$
- $1 \times (-1) \times 2$
- $1 \times (-2) \times 1$
- $2 \times 1 \times (-1)$
- $2 \times (-1) \times 1$
- $(-1) \times 1 \times 2$
- $(-1) \times 2 \times 1$
- $(-1) \times (-1) \times (-2)$
- $(-1) \times (-2) \times (-1)$
- $(-2) \times 1 \times 1$
- $(-2) \times (-1) \times (-1)$

```
50 1000
```

```
96554651
```

## 输入格式

输入仅一行，包含两个整数 $N$ 和 $M$，以空格分隔。

## 输出格式

输出一个整数，表示将 $N$ 表示为 $M$ 个整数的乘积的方法数，对 $1,000,000,007$ 取模。最后输出换行符。

## 提示

无。

由 ChatGPT 4.1 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：AT187 表現の自由 ( Freedom of expression )题解

- 作者：灰鹤在此（UID 241114）
- 发布时间：2021-10-23 10:35
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/fo92vzf8

本题涉及的知识点：分解质因数、组合数（球盒问题）。

题意：把 $n$ 分解成 $m$ 个整数的方案数。

因为每一个整数都是由不同种类个数的质因数乘积而来，即质因数是组成整数的单位（乘积角度）。我们分解成的这 $m$ 个数也是由不同种类个数的质因数乘积而来，所以原问题就变成了先把 $n$ 分解质因数，我们设 $n=\prod\limits_{i=1}p_i^{k_i}$，于是我们就得到了每一个质因子的质数 $k_i$。然后我们要把这些 $k_i$ 分配到 $m$ 个组别里面。这个问题可以看成把 $n$ 个球（隶属不同的组的球不同）放入 $m$ 个不同盒子里面的方案数（盒子可空）。

这个用乘法原理和插板法可以解决，因为组别之间没有互相的限制，所以我们对于每一组的球用插板法求出他们的方案数。是 $\dbinom{k_i+m-1}{m-1}$，然后我们把所有的乘起来就是**不考虑符号**的方案数。

关于符号，我们让最后一位的符号为控制位，前面 $m-1$ 个符号随意安排，因为我们让最后一位符号控制了我们最终乘积的符号，于是我们的符号方案数就是 $2^{m-1}$。

最终我们得到的答案就是不考虑符号的方案数乘以符号方案数。

Code:

```cpp
#include<bits/stdc++.h>
using namespace std;
const long long mod=1e9+7;
const int MaxN=2e5+5;
long long n,m;
long long qpow(long long x,long long y){
	long long res=1;
	while(y){
		if(y&1){
			res=res*x%mod;
		}
		x=x*x%mod;
		y>>=1;
	}
	return res;
}
long long fac[MaxN],inv[MaxN];
void init(){
	fac[0]=fac[1]=inv[0]=inv[1]=1;
	for(long long i=2;i<=MaxN-5;i++){
		fac[i]=fac[i-1]*i%mod;
	}
	inv[MaxN-5]=qpow(fac[MaxN-5],mod-2);
	for(long long i=MaxN-5;i>=2;i--){
		inv[i-1]=inv[i]*i%mod;
	}
}
long long C(long long x,long long y){
	if(y>x){
		return 0;
	}
	return fac[x]*inv[y]%mod*inv[x-y]%mod;
}
long long memory[MaxN],cnt;
int main(){
	scanf("%lld%lld",&n,&m);
	init();
	if(n<0){
		n=-n;
	}
	long long sum=1,ans;
	for(long long i=2;i*i<=n;i++){
		if(n%i==0){
			cnt++;
			while(n%i==0){
				n/=i;
				memory[cnt]++;
			}
		}
	}
	if(n>1){
		memory[++cnt]=1;
	}
	for(long long i=1;i<=cnt;i++){
		sum=sum*C(memory[i]+m-1,m-1)%mod;
	}
	ans=sum*qpow(2,m-1)%mod;
	printf("%lld\n",ans);
	return 0;
}
```

---

### 题解 2：题解：AT_arc004_4 [ARC004D] 表現の自由 ( Freedom of expression )

- 作者：Leo235（UID 942365）
- 发布时间：2026-02-09 12:56
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/wf5958lz

# ARC004-4 解题报告
## 思考
首先，看到是整数分解类问题，想到使用生成函数。那么使用什么生成函数呢？\
既然是求的乘积类型的分解即一个**乘性结构**，那么考虑使用**狄利克雷生成函数（DGF）**。

## 构造
记 $f_m(n)$ 表示将整数 $n$ 分解为 $m$ 个**正整数**的乘积的方案数。考虑探究 $f_m(n)$ 的性质：

设函数 $g(x)=1$，则
- 当 $m=1$ 时，$f_m(n)=g(n)=1$；
- 当 $m=2$ 时，$f_m(n)=\sum_{d\mid n}1=g*g$；
- 当 $m=3$ 时，$f_m(n)=g*f_2$。
  
以此类推，不难发现有

$$
f_m=g*g*g...*g=g^{*m}
$$
其中 $g^{*m}$ 表示一个函数在卷积意义下的 $m$ 次方。现在就建立起了答案函数和常函数的关系，可以进行生成函数推导了。

## 推导
记 $D_m(s)=\sum_{i=1}^{\infty} \frac{f_m(i)}{i^s}$，由狄利克雷生成函数可得 $D_m(s)=[\zeta(s)]^m$。

将 $\zeta(s)$ 展开，得

$$
\zeta(s)=\prod_{p\in Prime}\Big(1+\frac{1}{p^s}+\frac{1}{p^{2s}}+... \Big)=\prod_{p} (1-p^{-s})^{-1}
$$
则

$$
[\zeta(s)]^m=\prod_{p}(1-p^{-s})^{-m}
$$

由广义二项式定理进一步展开得：

$$
[\zeta(s)]^m=\prod_{p} \sum_{i=0}^{\infty} \binom{m+i-1}{i}p^{-is}
$$

那么答案就是 $n^{-s}$ 的系数。假设 $n=\prod_{i=1}^{k}p_i^{\alpha_i}$，则 $n^{-s}=\prod_{i=1}^{k}p_i^{-\alpha_i s}$，即在 $[\zeta(s)]^s$ 的展开中取所有 $i=\alpha_i$ 的作为系数，即

$$
f_m(n)=\prod_{i=1}^{k}\binom{m+\alpha_i - 1}{\alpha_i}
$$

好的，现在这是不考虑负数情况。那么把负数考虑上就相当于存在符号位需要考虑，固定一位用于控制整个数的符号，那么就还剩下 $m-1$ 个位置能随意安排，有 $2^{m-1}$ 种方案。

所以最终答案为

$$
2^{m-1} \times \prod_{i=1}^{k}\binom{m+\alpha_i - 1}{\alpha_i}
$$

---

### 题解 3：题解：AT_arc004_4 [ARC004D] 表現の自由 ( Freedom of expression )

- 作者：Conan15（UID 565040）
- 发布时间：2025-02-18 19:01
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/776zedhj

首先，容易想到先把正负问题分离出来，即只计算 $n$ 绝对值，拆分为若干**正整数乘积**的答案，最后乘上一些组合数就是有正有负的答案。


----------

似乎可以求出 $n$ 的所有因数。\
然后容易想到用 dfs 去模拟类似因数相乘的过程，记录当前是第几个因数、乘积是多少、用了几个因数……等等。\
显然每次添加一个因数，乘积至少 $\times 2$，所以最多选择 $\log n$ 个因数，复杂度一定是正确的。\
~~然后你就会像我一样调得很痛苦，可能是我实现方法的问题吧。~~

----------

既然因数不好做，那我们就从质因数入手！\
可以想象为现在有 $m$ 个 $1$，对于每一个质因数 $x$，你可以随机把它扔到 $m$ 个空位中的一个。\
这是什么模型？有若干个相同的球，放到若干个本质不同的箱子里，盒子允许为空的方案数！\
显然，当有 $n$ 个球，$k$ 个箱子的时候答案为 $C_{n+k-1,k-1}$。\
所以对于 $x$ 质因数，如果它存在 $k$ 个，那么对答案的贡献就是 $C_{m+k-1,k-1}$。

最后怎么处理正负问题？考虑枚举负数个数 $i$，则有 $C_{m,i}$ 种情况，枚举所有的 $i$ 计算组合数之和即可。\
但显然，这个组合数之和与 $2^{m-1}$ 是相等的。

代码中保留了我 dfs 写法中的红温部分，以及省略了 Modint 部分。

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 2e5 + 15, mod = 1e9 + 7;

template <class type,const type mod> struct Modint{ ...Write sth... };
typedef Modint<long long, mod> Mint;    //记得自定义 mod

int n, m, t;
int a[N], tot = 0;
Mint ans, res;

Mint fac[N], inv[N];
Mint qmi(Mint a, int k) {
    Mint res = 1;
    while (k) {
        if (k & 1) res *= a;
        a *= a;
        k >>= 1;
    }
    return res;
}
void init() {
    fac[0] = 1;
    for (int i = 1; i <= 200000; i++) fac[i] = fac[i - 1] * i;
    inv[200000] = qmi(fac[200000], mod - 2);
    for (int i = 199999; i >= 0; i--) inv[i] = inv[i + 1] * (i + 1);
}
Mint C(int n, int m) { return fac[n] * inv[m] * inv[n - m]; }

// Mint val(int cnt) { return C(m, cnt); }  // m 个空位里面填 cnt 个

void get() {
    for (int i = 2; i <= n / i; i++) {
        int c = 0;
        while (n % i == 0) n /= i, c++;
        ans *= C(c + m - 1, m - 1);
    }
    if (n > 1) ans *= m;
}


// void dfs(int u, int now, int cnt) {  //当前到第几个数，还剩可分解的乘积为 now，选了总共 cnt 个数
//     if (now == 1) return;
//     //直接统计答案，考虑剩下的直接把 now 这个数填进去，剩下都是 1
//     if (cnt > 0) ans += val(cnt + 1), cout << u << ' ' << now << ' ' << cnt << endl;
//     if (cnt == m - 1 || u == tot) return;   //无法继续分解
//     //不选择这个数
//     dfs(u + 1, now, cnt);
//     //选择这个数
//     if (now % a[u] == 0) {
//         int nxt = now / a[u];
//         dfs(u + 1, nxt, cnt + 1);
//     }
// }

int main() {
    scanf("%d%d", &n, &m);
    ans = 1, res = 0;
    if (n < 0) n = -n, t = 1;
    init(), get();
    // a[++tot] = 0x3f3f3f3f;
    // dfs(1, n, 0);
    // if (n != 1) ans += m; //直接把 1 和 n 填进去, C(m, 1) = m
    // else ans++;
    
    for (int i = t; i <= m; i += 2) res += C(m, i);
    printf("%lld\n", ans * res);
    return 0;
}
```

---

### 题解 4：题解：AT_arc004_4 [ARC004D] 表現の自由 ( Freedom of expression )

- 作者：ZLCT（UID 748687）
- 发布时间：2024-12-09 15:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jma7wgq8

# [ARC004D] 表現の自由 ( Freedom of expression )
## 题目翻译
求 $m$ 个整数的排列使得乘积是 $n$ 的方案数。
## solution
该做法相比主流做法时间会差一些，但是思路较为自然。\
第一步是处理符号，$m$ 个数要使得答案为正/负数，那就取决于负号的奇偶性。上面题解写的用最后一个元素来调整是一种方法，但是不太容易想到。\
我们考虑直接根据奇偶性去枚举负号个数，假设现在枚举了 $i$ 个负号，分给 $m$ 个数的方案数就是 $\displaystyle\binom{m}{i}$，于是总的方案数就是
```math
\sum\limits_{i=[m\bmod{2}==1],i+=2}^{m}\binom{m}{i}
```
接下来我们考虑数字部分。\
观察到既然是乘积，那么其增长速度是很快的，若抛开非 $1$ 元素则至多由 $\log{n}$ 个元素组成。\
于是我们就可以根据使用元素个数进行 dp。\
我们设 $f_{i,j}$ 表示用 $i$ 个非 $1$ 元素构成 $j$ 的方案数，那么我们每次枚举它的非 $1$ 因数 $d$，转移就有 $f_{i,j}\leftarrow f_{i-1,\frac{j}{d}}$。\
最后我们去枚举有几个非 $1$ 元素，假设有 $x$ 个非 $1$ 元素，那么此时的方案数就是 $f_{x,n}$，而剩下的 $m-x$ 个 $1$ 我们可以看作是随便插入这 $x$ 数的中间。\
一共有 $x+1$ 个空，放入 $m-x$ 个 $1$，这是一个经典的插板法，方案数为 $\displaystyle\binom{m}{x}$。\
那这个题的复杂度不会爆炸吗？\
由于我们进行 dp 时用到的数都是 $n$ 的因数，所以我们至多进行 $d(n)$ 轮 dp。\
每轮 dp 我们都需要 $\sqrt{n}$ 的时间来枚举因数和 $d(n)\log{n}$ 的时间进行转移，当然也需要 $O(m)$ 的时间来预处理组合数，所以总时间复杂度为 $O(d(n)\times(\sqrt{n}+d(n)\log{n})+m)$。\
注意由于我们最后默认了插入的 $1$ 与前面构造 $n$ 的数不重复，所以当 $n=1$ 时会导致一开始的 $1$ 被认为是异类，这时候需要特判一下。
## code
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=1e5+666;
const int mod=1e9+7;
const int maxn=1e5;
int ksm(int a,int b){
    int res=1;
    while(b){
        if(b&1){
            res=res*a%mod;
        }
        b>>=1;
        a=a*a%mod;
    }
    return res;
}
int n,m,A[N],invA[N],ans;
bool flag;
int C(int x,int y){
    if(x<y)return 0;
    return A[x]*invA[y]%mod*invA[x-y]%mod;
}
unordered_map<int,int>f[32];
unordered_map<int,bool>vis;
void dp(int x){
    if(vis[x])return;
    vis[x]=1;
    vector<int>vec;
    vec.push_back(1);
    for(int i=2;i*i<=x;++i){
        if(x%i)continue;
        dp(x/i);dp(i);
        vec.push_back(i);
        if(i!=x/i)vec.push_back(x/i);
    }
    for(int i=1;i<=30;++i){
        for(int j:vec){
            if(!f[i-1][j])continue;
            f[i][x]+=f[i-1][j];
            f[i][x]%=mod;
        }
    }
}
signed main(){
    cin>>n>>m;
    if(n<0){flag=1;n=-n;}
    A[0]=1;
    for(int i=1;i<=maxn;++i){
        A[i]=A[i-1]*i%mod;
    }
    invA[maxn]=ksm(A[maxn],mod-2);
    for(int i=maxn-1;i>=0;--i){
        invA[i]=invA[i+1]*(i+1)%mod;
    }
    ans=0;
    for(int i=flag;i<=m;i+=2){
        ans=(ans+C(m,i))%mod;
    }
    if(n==1){
        cout<<ans<<'\n';
        return 0;
    }
    f[0][1]=1;
    vis[1]=0;
    dp(n);
    int sum=0;
    for(int i=0;i<=30;++i){
        sum+=f[i][n]*C(m,i)%mod;
        sum%=mod;
    }
    cout<<ans*sum%mod<<'\n';
    return 0;
}
```

---

### 题解 5：题解 AT187 【表現の自由 ( Freedom of expression )】

- 作者：HohleFeuerwerke（UID 143271）
- 发布时间：2020-03-23 15:34
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/rgha2yl8

### 前言

[题目link](https://www.luogu.com.cn/problem/AT187)。这个题被我用了远远高于蓝题的算法解决了。~~虽然我还没有写。~~

但是思维难度真的低。

### 正文

题目大概意思就是 $n$ 和 $m$ 给定，然后让你求出用 $m$ 个整数的乘积表示 $n$ 的方法数。

首先，不管这个 $m$ 是整是负，我们都能知道这 $m$ 个整数一定是 $n$ 的约数。

想到了约数，并且这个题又是一个数数题，那么~~不~~自然地就能够想到 pollard-rho。

首先跑一遍 pollard-rho 把 $n$ 唯一分解。这里讲一个小技巧：我们可以用 STL 的 map 来存储底数（素因数）和其指数的关系。这个也是易于实现的。略过了。

然后继续来看。

我们假设这个 $n$ 唯一分解以后长成这个样子：

$$n=\prod_{i=1}^{\text{unknown}}p_i^{k_i}$$

其中 $\text{unknown}$ 表示 $n$ 含有不同的素因子个数，$p_i$ 是素因子，$k_i$ 是指数。

然后进一步思考。我们要求得的答案是他分解为 $m$ 个数的方案种类。那么这个问题就变成了一个组合数学问题。

现在我有 $z$ 个因数，我需要知道从其中挑出 $m$ 个数，他们的积正好是 $n$ 的种数。

由于我已经将 $n$ 唯一分解了，那么我就知道了每一个素因数对应的指数。对于每一个素因数，$n$ 所对的 $p_i$ 的指数 $k_i$，一定是所有分解得来的数的 $p_i$ 的 $k'_i$ 之和。

进一步来说，我们可以写出这样一个式子：

$$\sum k'_i=k_i$$

其中 $k'_i$ 是分解的数的某一个质因数的指数，$k_i$ 是原数 $n$ 所含的这个质因数的指数。

感性的认识一下上面那个式子所对应的问题：一个有 $k_i$ 个小球的盒子，现在要把它分成 $m$ 堆，有几种方法。

对于每一个素因数我们都来求解这样一个问题，然后用乘法原理来算一下即可。

这是我们的第一个子问题。就是 $n$ 为正，且所有分解得到的数都为正数。

然后我们来思考接下来一个问题，如果 $n$ 为正，有可能分解得到的数为负数怎么办？

由于负数一定有偶数个，那么我们可以先行遍历一遍求出所有的符号可能性，然后和之前的结果乘一下就行了。

然后我们再讨论一下 $n$ 为负数时所得的结果。这个也是很简单的，跟 $n$ 为正数其实一样，只是后面讨论负数个数的时候稍微有些差别。

就是这样。这个题其实真的挺简单的。

---

### 题解 6：AT_arc004_4 [ARC004D] 表現の自由 ( Freedom of expression ) 题解

- 作者：_qzc（UID 953181）
- 发布时间：2026-05-06 13:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/vcr9c84f

应该是有两种解法的。

两种解法都可以先只考虑只有正数的，最后每一种方案前 $m-1$ 个数的正负可以随便选，剩下一个数来控制正负，所以再乘上 $2^{m-1}$ 即可。

#### 解法 1

注意到把一些数乘起来，这些数中非一的个数不超过 $\log$ 个，因此可以先不考虑 $1$ 然后爆搜，最后再把 $1$ 填充进去。理论上是可做的，但是感觉有点麻烦，所以就没写了。

#### 解法 2

肯定会想到质因数分解，那么接下来要做的就是把所有的质因数分给 $m$ 个数。不同的质因数可以分开考虑，因此先只考虑质数 $p$ 出现了 $c$ 次，可以想成有 $m$ 个不同的盒子，有 $c$ 个相同的球要放进去，盒子允许为空的方案数。

更进一步，可以用隔板法：有 $c$ 个相同的球，$m-1$ 个相同的板要放入空隙，板允许放在一起。考虑依次放入板，那么方案数为 $(c+1)\times (c+2) \times \cdots \times (c+m-1)$，由于板的顺序是一定的所以还要除以 $(m-1)!$。

注意预处理阶乘及其逆元时要开到 $m+\log n$。

```cpp
#include <bits/stdc++.h>

using namespace std;

const int M = 2e5 + 10, p = 1e9 + 7;
int n, m, pr[M], tot, ok[M];
long long fac[M], inv[M], ans = 1;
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
int main()
{
	ios::sync_with_stdio(false);
	cin.tie(nullptr); cout.tie(nullptr);
	
	cin >> n >> m;
	fac[0] = 1;
	for (int i = 1;i <= m + 1000;i++)
		fac[i] = fac[i-1] * i % p;
	inv[m + 1000] = qpow(fac[m + 1000], p - 2);
	for (int i = m + 1000 - 1;i >= 0;i--)
		inv[i] = inv[i+1] * (i + 1) % p;
	for (int i = 2;i <= 100000;i++) if (!ok[i])
	{
		pr[++tot] = i;
		for (int j = i + i;j <= 100000;j += i)
			ok[j] = 1;
	}
	if (n < 0) n = -n;
	int x = n;
	for (int i = 1;i <= tot;i++)
	{
		int c = 0;
		while (x % pr[i] == 0) c++, x = x / pr[i];
		ans = ans * fac[c+m-1] % p * inv[c] % p * inv[m-1] % p;
	}
	if (x != 1)
		ans = ans * fac[m] % p * inv[1] % p * inv[m-1] % p;
	ans = ans * qpow(2, m - 1) % p;
	cout << ans << "\n";
	
	return 0;
}
```

---

