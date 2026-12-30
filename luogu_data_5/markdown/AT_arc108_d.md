# AT_arc108_d [ARC108D] AB

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, Fibonacci 数列, 分类讨论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc108_d

## 题目描述

给定一个整数 $N$ 和 $4$ 个字符 $c_{\texttt{AA}}, c_{\texttt{AB}}, c_{\texttt{BA}}, c_{\texttt {BB}}$。这里，保证给定的 $4$ 个字符均为 $\texttt A$ 或 $\texttt B$。

すぬけ君有一个字符串 $s$。初始时，$s$ 为 $\texttt {AB}$。

记 $s$ 的长度为 $|s|$。すぬけ君可以以任意顺序、任意次数（包括 $0$ 次）进行以下 $4$ 种操作：

1. 选择 $1 \leq i < |s|$，且 $s_i$ 为 $\texttt A$，$s_{i+1}$ 为 $\texttt A$，在 $s$ 的第 $i$ 个字符和第 $i+1$ 个字符之间插入 $c_{\texttt {AA}}$。
2. 选择 $1 \leq i < |s|$，且 $s_i$ 为 $\texttt A$，$s_{i+1}$ 为 $\texttt B$，在 $s$ 的第 $i$ 个字符和第 $i+1$ 个字符之间插入 $c_{\texttt {AB}}$。
3. 选择 $1 \leq i < |s|$，且 $s_i$ 为 $\texttt B$，$s_{i+1}$ 为 $\texttt A$，在 $s$ 的第 $i$ 个字符和第 $i+1$ 个字符之间插入 $c_{\texttt {BA}}$。
4. 选择 $1 \leq i < |s|$，且 $s_i$ 为 $\texttt B$，$s_{i+1}$ 为 $\texttt B$，在 $s$ 的第 $i$ 个字符和第 $i+1$ 个字符之间插入 $c_{\texttt{BB}}$。

请你求出，经过若干次操作后，使得 $s$ 的长度变为 $N$ 时，可能得到的不同字符串的数量。答案对 $10^9+7$ 取模。

## 输入格式

输入从标准输入读入，格式如下：

> $N$ $c_{\texttt {AA}}$ $c_{\texttt {AB}}$ $c_{\texttt {BA}}$ $c_{\texttt {BB}}$

## 输出格式

输出使 $s$ 的长度变为 $N$ 时，可能得到的不同字符串的数量，对 $10^9+7$ 取模。

## 样例

### 样例输入 #1

```text
4
A
B
B
A
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
1000
B
B
B
B
```

### 样例输出 #2

```text
1
```

## 提示

## 限制条件

- $2 \leq N \leq 1000$
- $c_{\texttt {AA}}, c_{\texttt {AB}}, c_{\texttt {BA}}, c_{\texttt {BB}}$ 均为 `A` 或 `B`

## 样例解释 1

- 可能得到的字符串为 $\texttt {ABAB}$` 和 `$\texttt  {ABBB}$，共 $2$ 种。

## 样例解释 2

- 可能得到的字符串为 $1$ 种。

## 题解（共 17 篇，已抓取 17 篇）

### 题解 1：ARC108D 题解

- 作者：henrytb（UID 76156）
- 发布时间：2023-03-01 15:40
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/2wn9ngjn

分类讨论题。

先假设 $c_\texttt{AB} = \texttt{B}$，如果是 $\texttt{A}$ 则同理。

假如 $c_\texttt{BB} = \texttt{B}$，那么最终的串只有可能有一种，即为 $\texttt{ABB}\ldots\texttt{B}$。

否则 $c_\texttt{BB} = \texttt{A}$，此时，若 $c_\texttt{BA} = \texttt{A}$，那么所有以 $\texttt{AB}$ 起始、$\texttt{B}$ 结尾的串都可以被取到，答案为 $2^{n - 3}$；若 $c_\texttt{BA} = \texttt{B}$，那么所有以 $\texttt{AB}$ 起始、$\texttt{B}$ 结尾的满足 $\texttt{A}$ 不连续的串都可以被取到，答案即为 $\texttt{Fib}_{n - 2}$。

其中 $\texttt{Fib}_i$ 表示斐波那契数列的第 $i$ 项，$\texttt{Fib}_0 = 1, \texttt{Fib}_1 = 1$。

---

### 题解 2：题解：AT_arc108_d [ARC108D] AB

- 作者：a_small_OIer（UID 1523280）
- 发布时间：2026-09-23 20:39
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/kyxxpzu7

瞪眼观察法。

神秘分讨题。

模拟赛只获得了暴力分！/hec

[AT_arc108_d [ARC108D] AB - Luogu](https://www.luogu.com.cn/problem/AT_arc108_d)

[AT_arc108_d [ARC108D] AB - Atcoder](https://atcoder.jp/contests/ARC108/tasks/arc108_d)

## 题意

有初始字符串为 `AB`。给定四个字符 $c_{\mathrm{AA}}, c_{\mathrm{AB}}, c_{\mathrm{BA}}, c_{\mathrm{BB}}$，每个都是 `A` 或 `B`。可以进行任意次操作：若字符串中存在相邻的 `XY`，则在它们之间插入 $c_{\mathrm{XY}}$。求经过若干操作后，字符串长度恰好为 $n$ 时，可能的字符串个数对 $10^9+7$ 取模。

## 思路

观察到任何操作都不会改变字符串的首尾。注意到 $c_{\mathrm{AA}}, c_{\mathrm{AB}}, c_{\mathrm{BA}}, c_{\mathrm{BB}}$ 一共只有 $16$ 种组合，我们不妨开始大胆分讨。

下面按 $c_{\mathrm{AB}}$ 的取值分两大类讨论，下文中使用 $\texttt{X}$ 表示 “$\texttt{A},\texttt{B}$ 中任何一个均可”的意思，$f_i$ 表示斐波那契数列的第 $i$ 位。

### 当 $c_{\mathrm{AB}} = \texttt{B}$ 时

- 当 $c_{\mathrm{BB}} = \texttt{B}$ 时，显然字符串最终只会变成 $\texttt{ABBB}\cdots \texttt{B}$ 的形式，插入的操作唯一确定，所以答案为 $1$；
- $c_{\mathrm{BB}} = c_{\mathrm{BA}} = \texttt{A}$ 时，字符串最终会变成 $\texttt{ABXXX}\cdots \texttt{B}$ 的形式，中间 $n-3$ 个位置可以是 $\texttt{A},\texttt{B}$ 种任何一个，答案为 $2^{n-3}$；
- $c_{\mathrm{BB}} = \texttt{A},c_{\mathrm{BA}} = \texttt{B}$ 时，答案为 $f_{n-1}$。

::::info[证明]
当 $c_{\mathrm{AB}} = \texttt{B}$，$c_{\mathrm{BB}} = \texttt{A}$，$c_{\mathrm{BA}} = \texttt{B}$ 时，操作规则为：
- 相邻对 `AB` 插入 `B`；
- 相邻对 `BA` 插入 `B`；
- 相邻对 `BB` 插入 `A`。

显然这样永远不会出现子串 `AA`。

我们发现所有以 `A` 开头、以 `B` 结尾且不含 `AA` 的字符串都可以被生成。设 $dp_n$ 为长度为 $n$ 的这类字符串数量。考虑长度为 $n$ 的字符串，其首字符为 `A`，末字符为 `B`，且不含 `AA`。根据倒数第二个字符分类：
- 若倒数第二个字符为 `B`，则字符串以 `BB` 结尾。去掉最后一个 `B`，得到一个长度为 $n-1$ 的、以 `A` 开头、以 `B` 结尾且不含 `AA` 的字符串。这类字符串有 $dp_{n-1}$ 个。
- 若倒数第二个字符为 `A`，则字符串以 `AB` 结尾。由于不含 `AA`，倒数第三个字符必为 `B`。去掉末尾的 `AB`，得到一个长度为 $n-2$ 的、以 `A` 开头、以 `B` 结尾且不含 `AA` 的字符串。这类字符串有 $dp_{n-2}$ 个。

因此 $dp_n = dp_{n-1} + dp_{n-2}$。边界条件为 $dp_2 = 1$（只有 `AB`），$dp_3 = 1$（只有 `ABB`）。

于是我们观察发现 $dp_n$ 恰好是标准斐波那契数列的第 $n-1$ 项，即 $f_{n-1}$（其中 $f_1 = 1, f_2 = 1, f_n = f_{n-1} + f_{n-2}$）。故答案为 $f_{n-1}$。
::::

### 当 $c_{\mathrm{AB}} = \texttt{A}$ 时

利用对称性将字符 $\mathrm{A}$ 和 $\mathrm{B}$ 互换，并将字符串左右反转，操作规则相应互换，答案不变。因此情况与上述一一对应。

- $c_{\mathrm{AA}} = \texttt{A}$ 时，答案为 $1$；
- $c_{\mathrm{AA}} = c_{\mathrm{BA}} = \texttt{B}$ 时，答案为 $2^{n-3}$；
- $c_{\mathrm{AA}} = \texttt{B},c_{\mathrm{BA}} = \texttt{A}$ 时，答案为 $f_{n-1}$。

## 复杂度分析

虽然本题 $n$ 只有 $1000$，但是显然我们可以在 $O(n)$ 时间内计算出所有的 $2^{n-3}$ 和 $f_{n-1}$。

更进一步，显而易见的，$2^{n-3}$ 和 $f_{n-1}$ 都可以做到在 $O(\log n)$ 时间内计算，也就是说本题的 $n$ 开到 $10^{18}$ 也完全可做。

## 实现

记得特判 $n=2$ 的情况。

```cpp
#include <bits/stdc++.h>
#define N 110
using namespace std;
typedef long long LL;
//十年OI一场空，不开long long见祖宗
const int P = 1000000007;
struct Matrix{
	int n , m;
	LL a[N][N];
	inline void clean(){
		memset(a , 0 , sizeof(a));
	}
	inline void build(){
		clean();
		for(int i = 1 ; i <= n ; ++i)
			a[i][i] = 1;
	}
    inline void makefib(){
		clean();
		n = 2;
		m = 2;           
		a[1][1] = a[1][2] = a[2][1] = 1;
    }
	inline void read(int m){
		n = m;
		for(int i = 1 ; i <= n ; ++i)
			for(int j = 1 ; j <= n ; ++j){
				LL x;
				scanf("%lld" , &x);
				a[i][j] = x;
			}
	}
	inline void print(){
		for(int i = 1 ; i <= n ; ++i){
			for(int j = 1 ; j <= m ; ++j)
				printf("%lld " , a[i][j]);
			printf("\n");
		}
	}
    friend Matrix operator *(const Matrix &x , const Matrix &y){
        Matrix res;
        res.clean();
        res.n = x.n;          
        res.m = y.m;             
        for(int i = 1 ; i <= x.n ; ++i)
            for(int j = 1 ; j <= y.m ; ++j)    
                for(int k = 1 ; k <= x.m ; ++k) 
                    res.a[i][j] = (res.a[i][j] + x.a[i][k] * y.a[k][j] % P) % P;
        return res;
    }
    friend Matrix operator %(const Matrix &x , const int &p){
        Matrix res;
        res.n = x.n;
        res.m = x.m;           
        for(int i = 1 ; i <= x.n ; ++i)
            for(int j = 1 ; j <= x.m ; ++j) 
                res.a[i][j] = x.a[i][j] % p;
        return res;
    }
    Matrix qp(LL k){
        Matrix res;
        res.n = n;            
        res.m = m;
        auto &a = *this;
        res.build();
        for(; k ; k >>= 1){
            if(k & 1)
                res = res * a % P;
            a = a * a % P;
        }
        return res;
    }
}matrix;
Matrix fib(){
    Matrix res;
    res.clean();          
    res.n = 2;               
    res.m = 1;               
    res.a[1][1] = 1;
    res.a[2][1] = 0;
    return res;
}
LL fibonacci(LL n){
    Matrix res;
    res.makefib();
    res = res.qp(n - 1);
    res = res * fib();
    return res.a[1][1];
}
LL qp(LL a , LL b){
    LL res = 1;
    for(; b ; b >>= 1){
        if(b & 1)
            res = res * a % P;
        a = a * a % P;
    }
    return res;
}
LL n;
char ab , aa , ba , bb;
int main(){
	//freopen(".in" , "r" , stdin);
	//freopen(".out" , "w" , stdout);
	scanf("%lld" , &n);
    scanf(" %c %c %c %c" , &aa , &ab , &ba , &bb);
    if(n == 2){
        printf("1");
        return 0;
    }
    if(ab == 'A'){
        if(ba == 'A'){
            if(aa == 'A')
                printf("1");
            else
                printf("%lld", fibonacci(n - 1));
        }
        else{
            if(aa == 'A')
                printf("1");
            else printf("%lld", qp(2, n - 3));
        }
    }
    else{ 
        if(bb == 'B')
            printf("1");
        else{
            if(ba == 'A')
                printf("%lld", qp(2, n - 3));
            else
                printf("%lld", fibonacci(n - 1));
        }
    }
    return 0;
}
```

---

### 题解 3：题解：AT_arc108_d [ARC108D] AB

- 作者：2huk（UID 748509）
- 发布时间：2024-11-07 15:18
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/c1u0hlbz

可能写的有点烦琐。想省事的直接看后面的总结吧。

---

我们称在某两个相邻 $\texttt {AA}$ 间添加 $S_{\texttt{AA}}$ 为“$S_\texttt{AA}$ 操作”。其余类似。

首先第一步一定是 $S_{\texttt {AB}}$ 操作。即 $s = \texttt A + S_{\texttt {AB}} +\texttt B$。不妨对 $S_{\texttt {AB}}$ 分类讨论。

到最后你会发现 $S_{\texttt{AB}}$ 是 $\texttt A$ 是 $\texttt B$ 都是类似的。我们以 $S_{\texttt {AB}} = \texttt A$ 为例。

第一步后 $s = \texttt {AAB}$。第二步我们还可以继续进行 $S_{\texttt {AB}}$ 操作，得到 $s = \texttt{AAAB}$。以此类推。也就是我们可以凑出任意的 $s = \texttt{AAA}\dots\texttt{AB}$。

总长度需要是 $n$。不妨枚举上面的过程经过了**最多**几次。即 $s = \underbrace{\texttt{AAA}\dots\texttt A}_k\texttt B$（$k < n$）。

（**最多**的含义是，以后我们不再在最后这个空里进行 $S_{\texttt{AB}}$ 操作。）

那么下一步一定在某两个 $\texttt {AA}$ 之间添加 $S_{\texttt {AA}}$。二级分类讨论。

- $S_{\texttt {AA}} = \texttt A$。那么一定有 $s = \underbrace{\texttt{AAA}\dots\texttt A}_{k+1}\texttt B$。这和最开始的过程执行 $k+1$ 次无异。不讨论。

  换言之，最终字符串一定形如 $s = \underbrace{\texttt{AAA}\dots\texttt A}_{n-1}\texttt B$。也就是说答案为 $1$。

- $S_{\texttt{AA}} = \texttt B$。那么进行若干步这样的操作后，整个字符串一定形如 $s = \texttt{AA}\dots\texttt {A}\texttt B\texttt{AA}\dots\texttt {A}\texttt B\texttt{AA}\dots\texttt {AB}$，即一个连续连续 $\texttt A$ 段后一定紧跟恰好 $1$ 个 $\texttt B$。

  此时如果再进行 $S_\texttt{AB}$ 操作（别忘了 $S_\texttt {AB}=\texttt A$）得到的字符串的形式和这个是一样的。

  所以下一步操作一定是 $S_{\texttt {BA}}$ 操作。

  三级分类讨论。

  - $S_{\texttt{BA}} = \texttt A$。下一步得到的字符串形式还是 $s = \texttt{AA}\dots\texttt {A}\texttt B\texttt{AA}\dots\texttt {A}\texttt B\texttt{AA}\dots\texttt {AB}$。即每个连续 $\texttt B$ 段的长度必为 $1$。做个 DP 即可。
  - $S_{\texttt{AB}} = \texttt B$。连续若干次 $S_\texttt{AB}$ 操作后 $s$ 将变得没有规律。每个连续 $\texttt B$ 段的长度也不固定了。也就是说，除了开头的 $\texttt A$，结尾的 $\texttt B$ 和倒数第二个 $\texttt A$ 固定不变，中间共有 $2^{n-3}$ 种方案。

---

总结一下。当 $S_{\texttt {AB}} = \texttt A$ 时：

- $S_\texttt{AA}=\texttt A$：答案为 $1$。
- $S_{\texttt{AA}} = \texttt B$：
  - $S_{\texttt{BA}} = \texttt A$：考虑 DP。设 $f(i,0/1)$ 表示考虑前 $i$ 个位置，且最后一个位置是 $\texttt A / \texttt B$，且每个连续 $\texttt B$ 段的长度必为 $1$ 的方案数。转移 $f(i,0) +f(i,1) \to f(i+1,0),f(i,1)\to f(i+1,0)$。
  - $S_{\texttt{BA}} = \texttt B$：答案为 $2^{n-3}$。

$S_{\texttt {AB}} = \texttt B$ 几乎一模一样。请读者自行完成。

---

注意需要特判一下 $n = 2$。

代码：<https://atcoder.jp/contests/arc108/submissions/59509364>

---

### 题解 4：题解：AT_arc108_d [ARC108D] AB

- 作者：Victoria3（UID 1720714）
- 发布时间：2026-11-11 08:31
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/hv01z2qp

蒟蒻的第一篇题解。

别样的分分讨大战。

首先我们手模一下样例一，发现：

```
n=2：AB
n=3：ABB
n=4：ABBB，ABAB
n=5：ABBBB，ABABB，ABBAB
n=6：ABBBBB，ABABBB，ABBABB，ABBBAB，ABABAB
n=7：ABBBBBB，ABABBBB，ABBABBB，ABBBABB，ABBBBAB，ABABABB，ABABBAB，ABBABAB
```
可以发现这是一个斐波那契的形式，大胆猜测这些情况的答案就是斐波那契数列。

但是包括哪些情况？我们发现这个情况 $C_{AA}$ 是没用的，所以要满足 $C_{AB}=B,C_{BA}=B,C_{BB}=A$。同理，$C_{AA}=B,C_{AB}=A,C_{BA}=A$ 的答案形式也是这个。那么我们已经完成了 `ABBA,BBBA,BAAA,BAAB` 这四个字符串。

然后考虑样例二，发现只要 $C_{AB}=C_{BB}=B$ 答案恒等于 $1$，同理 $C_{AA}=A,C_{AB}=A$ 答案也是恒等于 $1$，那么我们又完成了八个字符串。

考虑剩下四个，比如 `ABAA`：
```
n=2：AB
n=3：ABB
n=4：ABBB，ABAB
n=5：ABBBB，ABABB，ABBAB，ABAAB
n=6：ABBBBB，ABABBB，ABBABB，ABBBAB，ABAABB，ABABAB，ABBABB，ABAAAB
```
可以发现第三行 $nm_{A}=1$ 的有一个，$nm_{A}=2$ 的有一个；第二行 $nm_{A}=1$ 有一个，$nm_{A}=2$ 有两个，$nm_{A}=3$ 有一个，即：
```
1 1
1 2 1
1 3 3 1
```
发现是杨辉三角的形式，由于数据范围较小可以直接 $O(n^2)$ dp。

等等，这是不是 $2$ 的幂次来着？

有点好笑了。

```
//Just Sayori
#pragma GCC diagnostic ignored "-Wnarrowing"
#include <iostream>
#include <cstdio>
#include <algorithm>
#include <bitset>
#include <vector>
#include <random>
#define ll long long
#define ull unsigned long long
#define gr getchar
#define pr putchar
#define N 500005
#define M 1000000007
//#define M 998244353
//#define M 0x3f3f3f3f3f3f3f3f
#define for1(i,a,b) for (auto i=(a);i<=(b);i++)
#define for2(i,a,b) for (auto i=(a);i>=(b);i--)
using namespace std;
inline ll read()
{
	ll x=0,f=1;
	char ch=gr();
	while (ch<'0' || ch>'9') ch=='-'?f=-1,ch=gr():ch=gr();
	while (ch>='0' && ch<='9') x=(x<<3)+(x<<1)+(ch^48),ch=gr();
	return x*f;
}
inline int add(int a,int b,int mod=M){return (a+=b)>=mod?a-=mod:a;}
inline int del(int a,int b,int mod=M){return (a-=b)<0?a+=mod:a;}
template<typename T> inline bool chkmax(T &x,T y){return (x<y)?x=y,1:0;}
template<typename T> inline bool chkmin(T &x,T y){return (x>y)?x=y,1:0;}
int f[N];
int g[1005][1005];
int main()
{
	int n=read();
	char c1,c2,c3,c4;
	cin>>c1>>c2>>c3>>c4;
	if (c2=='B' && c4=='B') return puts("1"),0;
	if (c2=='A' && c1=='A') return puts("1"),0;
	if (c2=='B' && c3=='B' && c4=='A')
	{
		f[2]=f[3]=1;
		for1 (i,4,n) f[i]=add(f[i-1],f[i-2]);
		return cout<<f[n]<<"\n",0;
	}
	if (c2=='A' && c1=='B' && c3=='A')
	{
		f[2]=f[3]=1;
		for1 (i,4,n) f[i]=add(f[i-1],f[i-2]);
		return cout<<f[n]<<"\n",0;
	}
	f[2]=f[3]=1,f[4]=2,g[4][1]=g[4][2]=1;
	for1 (i,5,n)
		for1 (j,1,i-2) 
			g[i][j]=add(g[i-1][j],g[i-1][j-1]),f[i]=add(f[i],g[i][j]);
	cout<<f[n]<<"\n";
	return 0;
}
```

---

### 题解 5：题解：AT_arc108_d [ARC108D] AB

- 作者：jycjycjyc（UID 1332272）
- 发布时间：2026-10-26 12:00
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/k7e5id4v

分讨题。

不知道数据范围 $n \leq 10^3$ 是何以为，感觉纯是为了把人误导到去想直接 $O(n^2)$ dp。

这个题明明可以开到 $n \leq 10^{18}$。

我们考虑大力分讨。

注意到 $c_{\texttt{AB}}$ 与 $c_{\texttt{BA}}$ 是影响对称性的两个东西，那么把它们作为最外层的分讨。

为了方便，只讨论 $c_{\texttt{AB}}$。

- $c_{\texttt{AB}} = \texttt{A}$

  初始局面为 $\texttt{AB}$，那么扩展一次后的局面就是 $\texttt{AAB}$。

  - $c_{\texttt{AA}} = \texttt{A}$

    手膜样例发现，只有可能是全 $\texttt{A}$ 后面跟着一个 $\texttt{B}$。所以答案为 $1$。

  - $c_{\texttt{AA}} = \texttt{B}$
 
    此时会衍生出来 $2$ 种局面：$\texttt{ABAB}$ 和 $\texttt{AAAB}$。
 
    此时，我们讨论一下 $c_{\texttt{BA}}$ 的取值。
 
    - $c_{\texttt{BA}} = \texttt{A}$

      此时会衍生出来 $3$ 种局面：$\texttt{AABAB},\texttt{ABAAB},\texttt{AAAAB}$。

    - $c_{\texttt{BA}} = \texttt{B}$
   
      此时会衍生出来 $4$ 种局面：$\texttt{AAAAB},\texttt{AABAB},\texttt{ABAAB},\texttt{ABBAB}$。
   
我们重点关注后两种情况。

- $c_{\texttt{AB}} = \texttt{A},c_{\texttt{AA}} = \texttt{B}, c_{\texttt{BA}} = \texttt{A}$

  我们观察一下这个东西实际上是在说什么：两个 $\texttt{A}$ 中间能产生一个 $\texttt{B}$，而 $\texttt{AB},\texttt{BA}$ 之间都只能产生 $\texttt{A}$。

  事实上，我们细想一下就会发现，这是在说：任意两个 $\texttt{B}$ 都不能相邻的方案数。

  到这里，其实就已经能够插板法算了。但是我们考虑有没有什么更加优美的办法。

  我们设 $dp_{i,0/1}$ 为考虑了前 $i$ 位，第 $i$ 位是 $\texttt{A}/\texttt{B}$ 的方案数。最终答案就是 $dp_{n-1,0}$。

  那么有如下转移方程：

  $$
  dp_{i,0} \leftarrow dp_{i-1,0}+dp_{i-1,1}, \quad dp_{i,1} \leftarrow dp_{i-1,0}
  $$

  观察第一个转移方程，我们发现状态的第二维貌似有点冗余，于是我们尝试将第二维扔掉。那么我们重新定义状态：$dp_i$ 为考虑了前 $i$ 位的方案数。

  那么，如果第 $i$ 位是 $\texttt{A}$，就可以直接把 $dp_{i-1}$ 给继承过来。如果第 $i$ 位是 $\texttt{B}$，就相当于钦定了第 $(i-1)$ 位是 $\texttt{A}$，那么需要加上 $dp_{i-2}$。

  即：

  $$
  dp_i = dp_{i-1}+dp_{i-2}
  $$

  实际上，我们观察转移方程并手膜就可以发现，$dp_i = \texttt{Fib}_{i}(\texttt{Fib}_0 = \texttt{Fib}_1 = 1)$。

  做完了吗？并没有。因为我们把两个状态合到了一起，而且第 $n$ 位是 $\texttt{B}$，也就是说你已经钦定了第 $(n-1)$ 位是 $\texttt{A}$。所以最终的答案不能取 $\texttt{Fib}_{n-1}$，而是应该取 $\texttt{Fib}_{n-2}$。

- $c_{\texttt{AB}} = \texttt{A},c_{\texttt{AA}} = \texttt{B}, c_{\texttt{BA}} = \texttt{B}$

  结合衍生出来的 $4$ 种局面，我们发现，除了第 $(n-1)$ 位的值，别的地方好像 $\texttt{A},\texttt{B}$ 都能取到。

  事实也确实如此，但这是为什么呢？

  首先，第 $(n-1)$ 个位置来源于 $c_{\texttt{AB}} = \texttt{A}$，所以那个位置恒为 $\texttt{A}$。归纳法易证，繁而不难。

  现在，最终串一定形如：

  $$
  \texttt{A} \cdots \texttt{AB}
  $$

  中间的部分是任意长度为 $(n-3)$ 的由 $\texttt{A},\texttt{B}$ 组成的字符串。

  通过归纳法，考虑对应操作的逆操作（插入数变成删除数），易证。繁而不难，读者自行推导。

对于 $c_{\texttt{AB}} = \texttt{B}$ 的情况，只需利用对称性解决即可。

:::success[AC code]
```cpp line-numbers
#include<bits/stdc++.h>
#define int long long
using namespace std;
constexpr int N = 1e3+1,mod = 1e9+7;
int n,f[N];
char c1,c2,c3,c4;
inline int qpow(int base,int e){
    int res = 1;
    while(e){
        if(e&1){
            res = res*base%mod;
        }
        base = base*base%mod;
        e>>=1;
    }
    return res;
}
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);
    cin >> n;
    if(n == 2){
        cout << 1;
        return 0;
    }
    cin >> c1 >> c2 >> c3 >> c4;
    f[0] = f[1] = 1;
    for(int i = 2;i<=n;++i){
        f[i] = (f[i-1]+f[i-2])%mod;
    }
    if(c2 == 'A'){
        if(c1 == 'A'){
            cout << 1;
        }else{
            if(c3 == 'A'){
                cout << f[n-2];
            }else{
                cout << qpow(2,n-3);
            }
        }
    }else{
        if(c4 == 'B'){
            cout << 1;
        }else{
            if(c3 == 'A'){
                cout << qpow(2,n-3);
            }else{
                cout << f[n-2];
            }
        }
    }
    return 0;
}
```
:::

---

### 题解 6：题解：AT_arc108_d [ARC108D] AB

- 作者：pyz51（UID 1188369）
- 发布时间：2026-10-26 12:06
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/tg9ud9t9

分类讨论。

先假设 $C_{AB}=B$。

那么字符串先走一步变成 ABB。

此时如果 $C_{BB}=B$，则只能生成 $B$，所以答案为 $1$。

否则字符串可以变成 ABBB 或 ABAB。如果 $C_{BA}=A$，那么下一步可以在开头 AB 和末尾 B 之间随便生成 A 和 B，所以答案是 $2^{n-3}$。

否则只能在两侧都是 B 的时候生成 A，所以 A 不能连续出现。

令 $f_i$ 为中间长度为 $i$ 的方案数，则可以在当前位放 A，那么上一位一定是 B，否则上一位任选，即 $f_i=f_{i-1}+f_{i-2}$，那么 $f$ 就是斐波那契数列。

对于 $C_{AB}=A$，原字符串走一步变成 AAB，翻转变成 BAA，再反转变成 ABB，就变成了刚才的形态，类似的做即可。

---

### 题解 7：题解：AT_arc108_d [ARC108D] AB

- 作者：a_foolish_OIer（UID 1334925）
- 发布时间：2026-09-04 08:18
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/prfcc4gb

不一样的分类讨论？

以下考虑 $c_{ab}=\texttt{a}$ 的情况。

若 $c_{aa}=\text{a}$，最后一定是 $n-1$ 个 $\texttt{a}$ 拼上一个 $\texttt{b}$。

否则若 $c_{ba}=\text{a}$，此时我们先通过 $\texttt{ab}$ 做出 $x+1$ 个 $\texttt{a}$ 和一个 $\texttt{b}$，此时我们发现相邻的两个 $\texttt{a}$ 之间最多只有一个 $\texttt{b}$，因为无法通过 $\texttt{ab}$ 或 $\texttt{b}$ 合成新的 $\texttt{b}$。枚举 $x$ 组合数即可。

若 $c_{bb}=\texttt{b}$，仍然做出 $x+1$ 个 $\texttt{a}$ 和一个 $\texttt{b}$，此时相邻的两个 $\texttt{a}$ 之间可以有若干个 $\texttt{b}$，同样枚举 $x$ 插板法计算。

$c_{ab}=\texttt{b}$ 同理。时间复杂度 $O(n^2)$。

---

### 题解 8：题解：AT_arc108_d [ARC108D] AB

- 作者：AstaVenti_（UID 764773）
- 发布时间：2024-10-03 17:18
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ogn79c5j

# $\mathbf{0x00}$ 启

蒟蒻的第 $\color{red}\mathbf{41}$ 篇题解。

# $\mathbf{0x01}$ 承

对于字符串 $s$，初始为 $\text{AB}$，每次在两个字母中间根据左右两个字母的种类插入新的字母，求使它达到 $n$ 长度时的方案数。 

# $\mathbf{0x02}$ 转

其实就是个找规律。由于初始字符串是 $\text{AB}$，我们就以 $c_{\text{AB}}$ 的不同情况来分类讨论。

- 若 $c_{\text{AB}}=\text{A}$，我们第一次生成的字符串就是 $\text{AAB}$，之后依次在 $\text{AB}$ 之间插入 $\text{A}$，我们就能得到 $\text{A}\cdots\text{AB}$。进而当 $c_\text{AA}=\text{A}$ 时，我们只能得到 $\text{A}\cdots\text{AB}$ 一种情况；当 $c_\text{AA}=\text{B}$ 时，则可以有一段 $\cdots\text{ABA}\cdots$，继续讨论 $c_\text{BA}$ 的情况：当$c_\text{BA}=\text{A}$ 时，则一定会出现形如 $\cdots\text{ABA}\cdots$ 的子串，$\text{B}$ 也不会相邻（因为 $c_\text{BA}$ 和 $c_\text{AB}$ 都是 $\text{A}$），则 $\text{A}\cdots\text{AB}$ 中还有 $n-3$ 位不确定，又因为 $\text{B}$ 不能相邻，简单推算可以算出结果就是斐波那契数列的第 $n-1$ 项。反之 $c_\text{BA}=\text{B}$ 时就没有规定了，结果是 $2^{n-3}$。

- $c_{\text{AB}}=\text{B}$ 的情况同理，但是要注意当且仅当 $c_{\text{BB}}=\text{B}$ 时结果为 $1$。

此外在计算 $2^{n-3}$ 时最好不要用递归的快速幂，直接 $\Theta(n)$ 循环即可，毕竟 $1\leq n\leq 1000$。

# $\mathbf{0x03}$ 合

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
ll n,da=1,mod=1e9+7;
char aa,ab,ba,bb;
ll msm(ll a,ll n){
	int res=1;
	for(int i=0;i<n;i++){
		(res*=2)%=mod;
	}
	return (res+mod)%mod;
}
int main(){
	cin>>n>>aa>>ab>>ba>>bb;
	if((ab=='A'&&aa=='A')||(ab=='B'&&bb=='B'))cout<<1;
	else if((ab=='A'&&ba=='A')||(ab=='B'&&ba=='B')){
		int a=1,b=1;
		for(int i=2;i<n;i++){
			swap(a,b);
			(b+=a)%=mod;
		}
		cout<<a;
	}
	else cout<<msm(2,n-3);
}
```

---

### 题解 9：题解：AT_arc108_d [ARC108D] AB

- 作者：zhengpie（UID 677078）
- 发布时间：2026-02-01 16:21
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/riurrbam

诈骗题。

### 思路

观察题目，发现 $c_\texttt{AA},c_\texttt{AB},c_\texttt{BA},c_\texttt{BB}$ 的组合一共只有 $16$ 情况。于是可以考虑枚举它们的值。

不妨设 $c_\texttt{AB}$ 的值是 $\texttt{A}$。（是 $\texttt{B}$ 的话同理）

那么第一步我们将字符串变成 $\texttt{AAB}$。这时候我们可以往 $\texttt{AA}$ 或是 $\texttt{AB}$ 中加入字符。

如果 $c_\texttt{AA}$ 的值为 $\texttt{A}$，那么最终的字符串一定为 $\texttt{AAA\dots AB}$。否则考虑 $c_\texttt{AA}$ 为 $B$ 的情形。

此时继续分类讨论，考虑 $c_\texttt{BA}$ 的值为 $\texttt{B}$ 的情形，稍作枚举可知，形如 $\texttt{A\dots AB}$ 的字符串都可以取到，其中省略号里的内容可以是任意字符，即该种情况时的答案为 $2^{n-3}$。

否则是最麻烦的情况，也就是 $c_\texttt{BA}$ 的值为 $\texttt{A}$ 的情形。手玩一下数据发现，都没有出现连续的 $\texttt{B}$。于是我们可以大胆假设在这种情况中，不会出现连续的 $\texttt{B}$。那么 $c_\texttt{BB}$ 的值就不重要了。又因为另外两个跟 $\texttt{B}$ 有关的参数的值都是 $\texttt{A}$，所以使用数学归纳法，结合此时的初始状态可知，在这种参数的情况下，不会有 $\texttt{B}$ 连续出现。

现在考虑这种情况下的方案数。记 $f_{i,0/1}$ 表示第 $i$ 位的末尾为 ${\texttt{A}/\texttt{B}}$ 的情况下的方案数，其中第 $i$ 位是去掉原字符串开头的 $\texttt{A}$ 与结尾的 $\texttt{AB}$ 后留下的字符串的第 $i$ 位。推出转移的式子：

$$\begin{cases} f_{i,0} = f_{i - 1,0} + f_{i - 1,1} \\ f_{i,1} = f_{i - 1,0} \end{cases}$$

此时的答案也就是 $f_{i,0}+f_{i,1}$。同时，如果把它当成矩阵，发现这其实就是著名的斐波那契数列，那么做完了。

对于其他的情况，对称的考虑一下即可。

### 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define ioimprove(); ios::sync_with_stdio(0);cin.tie(0);cout.tie(0);
#define FILE(x); freopen(x".in","r",stdin);freopen(x".out","w",stdout);
const int mod = 1e9 + 7;
int n,fib[114514],pow2[114514];
char aa,ab,ba,bb;
void init()
{
	pow2[0] = fib[0] = fib[1] = 1;pow2[1] = 2;
	for(int i = 2;i <= 2000;i++) pow2[i] = pow2[i - 1] * 2 % mod,fib[i] = (fib[i - 1] + fib[i - 2]) % mod;
}
signed main()
{
    ioimprove();
    init();
	cin>>n>>aa>>ab>>ba>>bb;
	if(n == 2) return cout<<1,0;
	if((ab == 'A' && aa == 'A') || (ab == 'B' && bb == 'B')) return cout<<1,0;
	if((ab == 'A' && aa == 'B' && ba == 'B') || (ab == 'B' && bb == 'A' && ba == 'A')) return cout<<pow2[n - 3],0;
	cout<<fib[n - 2];
	
    return 0;
}
```

---

### 题解 10：AtCoder-arc108_d

- 作者：Smi1EMAsk（UID 739250）
- 发布时间：2024-09-13 14:46
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/gqirwcc8

不妨分类讨论，考虑 $cAB=A$ 的情况，对于 $cAB=B$ 同理。

- 若 $cAA=A$ 的情况，显然只有一种串为：$AAAAAA\dots B$。
- 若 $cAA=B$ 的情况，那么考虑最后的串一定为 $A \dots AB$ 这种类型，中间的串不妨将其考虑成每次在尾部加入一个字符有多少种不同的情况，此时若中间串末尾为 $A$，可以任意添加 $A,B$。
  - 若 $cBA=B$，则中间串末尾为 $B$ 时，还是可以任意添加 $A,B$，则总方案数为 $2^{n-3}$。
  - 若 $cBA=A$，则中间串末尾为 $B$ 时，只能添加 $A$，转化对为长度为 $n-3$，$B$ 不相邻的串计数，不妨记 $f_{i}$ 为长度为 $i$ 且 $i$ 为 $B$ 的方案数，答案为 $\sum_{i=0}^{n-3} f_i$，转移有：$f_{i}=\sum_{k=0}^{i-2} f_i$，可以做到 $O(\log n)$，但是笔者懒得写矩阵快速幂写了 $O(n)$ 递推。
```cpp
void Main(){
	n=rd;
	cin>>cAA>>cAB>>cBA>>cBB;
	if(n<=3) return puts("1"),void();
	int ans=qmi(2,n-3),all=2;
	f[0]=f[1]=1;
	for(int i=2;i<=n-3;i++)
		f[i]=(all-f[i-1]+mod)%mod,all=(all+f[i])%mod;
	if(cAB=='A'){
		if(cAA=='A') ans=1;
		else if(cBA=='A') ans=all;
	}
	else{
		if(cBB=='B') ans=1;
		else if(cBA=='B') ans=all;
	}
	cout<<ans<<endl;
}

```

---

### 题解 11：[ARC108D] AB 题解

- 作者：Sakument_tree（UID 786914）
- 发布时间：2026-09-23 20:32
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/h5jadqch

## 题意简述

有一个初始为 $\texttt{AB}$ 的字符串，给定字符 $c_\text{AA},c_\text{AB},c_\text{BA},c_\text{BB}\in\{\texttt A,\texttt B\}$，每次可以进行以下四种操作：

1. 在 $\texttt A$ 和 $\texttt A$ 之间插入一个字符 $c_\text{AA}$；
2. 在 $\texttt A$ 和 $\texttt B$ 之间插入一个字符 $c_\text{AB}$；
3. 在 $\texttt B$ 和 $\texttt A$ 之间插入一个字符 $c_\text{BA}$；
4. 在 $\texttt B$ 和 $\texttt B$ 之间插入一个字符 $c_\text{BB}$。

求当字符串长度变为 $n$ 时，最终字符串有多少种可能，对 $10^9+7$ 取模。

## 解法分析

分类讨论。

### 考虑 $c_\text{AB}$

我们发现第一次操作只能插入 $c_\text{AB}$，考虑从它入手。

存在一种恒等变换可以使 $c_\text{AB}$ 由 $\texttt B$ 变为 $\texttt A$。为了方便理解，我们列出表格：

| | 右 $\texttt{A}$ | 右 $\texttt{B}$ |
| :---: | :---: | :---: |
| 左 $\texttt{A}$ | $c_\text{AA}$ | $c_\text{AB}$ |
| 左 $\texttt{B}$ | $c_\text{BA}$ | $c_\text{BB}$ |

第一步：把所有 $\texttt{A}$ 变成 $\texttt{B}$，把所有 $\texttt{B}$ 变成 $\texttt{A}$。

方便起见，我们定义 $r(c)$：

$$
r(c)=\begin{cases}
\texttt{A}, & c=\texttt{B}\\
\texttt{B}, & c=\texttt{A}
\end{cases}
$$

此时的表格：

| | 右 $\texttt{B}$ | 右 $\texttt{A}$ |
| :---: | :---: | :---: |
| 左 $\texttt{B}$ | $r(c_\text{AA})$ | $r(c_\text{AB})$ |
| 左 $\texttt{A}$ | $r(c_\text{BA})$ | $r(c_\text{BB})$ |

但是此时初始字符串也变成 $\texttt{BA}$ 了，所以还需要进行第二步：将左右方向翻转，也就是把字符串翻转过来，然后把操作的条件反过来。

此时的表格：

| | 左 $\texttt{B}$ | 左 $\texttt{A}$ |
| :---: | :---: | :---: |
| 右 $\texttt{B}$ | $r(c_\text{AA})$ | $r(c_\text{AB})$ |
| 右 $\texttt{A}$ | $r(c_\text{BA})$ | $r(c_\text{BB})$ |

容易发现，经过两步变换后的问题和原问题等价。我们将表格整理成原来的样子：

| | 右 $\texttt{A}$ | 右 $\texttt{B}$ |
| :---: | :---: | :---: |
| 左 $\texttt{A}$ | $r(c_\text{BB})$ | $r(c_\text{AB})$ |
| 左 $\texttt{B}$ | $r(c_\text{BA})$ | $r(c_\text{AA})$ |

因此，当 $c_\text{AB}=\texttt B$ 时，我们进行一次变换，就可以使它变成 $\texttt A$。

接下来只需要考虑 $c_\text{AB}=\texttt A$ 的情况。同时可以确定 $n=3$ 时只有 $\texttt{AAB}$ 一种可能。

### 考虑 $c_\text{AA}$

如果 $c_\text{AA}=\texttt{A}$，由于 $c_\text{AB}$ 被固定为 $\texttt{A}$，无论如何操作也不会生成 $\texttt{B}$，最后的字符串只有可能是 $\texttt{AAA}\cdots\texttt{AB}$，因此答案为 $1$。

接下来只需要考虑 $c_\text{AB}=\texttt{A}$ 且 $c_\text{AA}=\texttt{B}$ 的情况。

### 考虑 $c_\text{BA}=\texttt{A}$

此时 $\texttt{B}$ 只能由两个相邻的 $\texttt{A}$ 生成，因此操作中途不会出现两个 $\texttt{B}$ 相邻的情况，所以可以不用考虑 $c_\text{BB}$。

进一步发现，所有形如 $\texttt{A}+s+\texttt{AB}$（其中 $s$ 中没有相邻的 $\texttt{B}$，$+$ 为字符串拼接）的字符串都可以通过以下方法生成：先通过 $c_\text{AB}$ 生成足够的 $\texttt{A}$，然后通过 $c_\text{AA}$ 生成 $\texttt{B}$。问题转化为求符合条件的 $s$ 的种类数。

考虑线性 DP，设 $dp_{i,c}$ 表示长度为 $i$，且以字符 $c$ 结尾的符合条件的 $s$ 的种类数。转移方程为：

1. $dp_{1,\texttt A}=dp_{1,\texttt B}=1$

2. $dp_{i,\texttt A}=dp_{i-1,\texttt A}+dp_{i-1,\texttt B}$

3. $dp_{i,\texttt B}=dp_{i-1,\texttt A}$

我们暂且不考虑 $dp_{0,\texttt A}$ 是否有意义，将 3 式代入 1,2 式，得到：

1. $dp_{1,\texttt A}=dp_{0,\texttt A}=1$
2. $dp_{i,\texttt A}=dp_{i-1,\texttt A}+dp_{i-2,\texttt A}$

我们发现 $dp_{n,\texttt A}=\text{Fib}_{n+1}$。因此答案为 $dp_{n-3,\texttt A}+dp_{n-3,\texttt B}=\text{Fib}_{n-2}+\text{Fib}_{n-3}=\text{Fib}_{n-1}$。朴素 $O(n)$，矩阵快速幂 $O(\log n)$。

### 考虑 $c_\text{BA}=\texttt{B}$

我们仍然可以通过 $c_\text{AB}$ 生成足够的 $\texttt{A}$，与上一种情况不同的是，只要右边有一个 $\texttt{A}$ 就可以生成任意多的 $\texttt{B}$，因此所有以 $\texttt{A}$ 开头 $\texttt{AB}$ 结尾的字符串都可以生成，显然，在 $n>3$ 的情况下，这种字符串共有 $2^{n-3}$ 种。朴素 $O(n)$，快速幂 $O(\log n)$。

~没错，$c_\text{BB}$ 根本不用考虑。~

## 代码实现

以下给出 $O(n)$ 的朴素实现，理论上可以使用矩阵优化和快速幂优化到 $O(\log n)$。

注意特判 $n\le 3$。

:::success[核心代码]
```cpp
void fib(){
    ll a=1,b=1;
    for(int i=3;i<n;i++){
        ll c=(a+b)%MOD;
        a=b;
        b=c;
    }
    cout<<b;
}
void pow_of_2(){
    ll ans=1;
    for(int i=4;i<=n;i++)ans=(ans<<1)%MOD;
    cout<<ans;
}
void run(){
    cin>>n;
    char ch;
    cin>>ch;
    aa=(ch=='B');
    cin>>ch;
    ab=(ch=='B');
    cin>>ch;
    ba=(ch=='B');
    cin>>ch;
    bb=(ch=='B');
    if(ab){
        aa=!aa;ab=!ab;ba=!ba;bb=!bb;
        swap(aa,bb);
    }
    if(n<=3||!aa){
        cout<<'1';
        return;
    }
    ba?pow_of_2():fib();
}
```
:::

---

### 题解 12：题解：AT_arc108_d [ARC108D] AB

- 作者：Staque（UID 592463）
- 发布时间：2026-03-18 15:38
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/2lvmvp9a

简单分讨一下。

当 $c(AB) = A$ 时，如果只在 $AB$ 中间插的话，最后会形成 $AAAAAB$ 状物，此时如果 $c(AA) = A$，那字符串就一定是这样的，输出 $1$，如果 $c(AA) = B$，那 $A$ 中间就会出现 $B$，这时 $c(BB)$ 是没用的，讨论 $c(BA)$，如果其为 $B$，那最后的状态一定是 $A...AB$，省略号处填啥都行，于是答案就是 $2 ^ {n - 3}$，如果其为 $A$ 那么省略号处会出现 $A$ 连续段和单个 $B$，其中最右侧一定是 $A$，这个用组合数插板法也不难算，$c(AB) = B$ 时的讨论是相似的，注意边界问题就好了。

时间复杂度 $O(n)$。

::::success[AC Code]

```
/*
请输入文本：
*/
#include <bits/stdc++.h>
#include <ext/pb_ds/assoc_container.hpp>
#include <ext/pb_ds/hash_policy.hpp>

bool MED;
using i64 = long long;
using u64 = unsigned long long;
using u32 = unsigned int;
using i128 = __int128;
using ld = long double;
using db = double;
using uc = unsigned char;
using namespace std;

const int N = 1005, mod = 1e9 + 7;
int n, C[N][N];
map<string, char> mp;

int comb(int n, int m) {
    if(m > n || n < 0 || m < 0) return 0;
    return C[n][m];
}

void Main() {
    for(int i = 0; i < N; i++) {
        C[i][i] = C[i][0] = 1;
        for(int j = 1; j < i; j++)
            C[i][j] = (C[i - 1][j] + C[i - 1][j - 1]) % mod;
    }
    cin >> n >> mp["AA"] >> mp["AB"] >> mp["BA"] >> mp["BB"];
    if(mp["AB"] == 'A') {
        if(mp["AA"] == 'A') cout << 1;
        else {
            if(mp["BA"] == 'B') {
                int res = 1;
                for(int i = 3; i < n; i++) res = res * 2 % mod;
                cout << res << "\n";
            } else {
                int res = 0;
                for(int i = 0; i <= n - 2; i++)
                    res = (res + comb(i, n - 2 - i)) % mod;
                cout << res << "\n";
            }
        }
    } else {
        if(mp["BB"] == 'B') cout << 1;
        else {
            if(mp["BA"] == 'A') {
                int res = 1;
                for(int i = 3; i < n; i++) res = res * 2 % mod;
                cout << res << "\n";
            } else {
                int res = 0;
                if(n == 2) res = 1;
                for(int i = 0; i <= n - 3; i++)
                    res = (res + comb(i + 1, n - 3 - i)) % mod;
                cout << res << "\n";
            }
        }
    }
} 

bool MST;
int main() {
    ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
    fprintf(stderr, "%.3lf MB\n", (&MED - &MST) / 1048576.0);
    int TC = 1; while(TC--) Main();
    return 0;
} 
```

::::

---

### 题解 13：solution - AT_arc108_d

- 作者：littlebug（UID 541634）
- 发布时间：2025-11-12 19:37
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8yugwfmr

大力分讨。一个最直接的思路就是直接分讨 $2^4$ 种情况，这个数量并不大，而且很多内容是类似的，所以完全可行。

不过还是从构造的角度考虑简化一些。

---

因为固定了初始串为 $\tt AB$，所以第一步一定是 $c_{\tt AB}$，那么从这里开始分讨。

- $c_{\tt AB} = \tt A$

  于是这一步生成的串一定为 $\tt AAB$。

  继续，发现存在 $c_{\tt AA}$ 和 $c_{\tt AB}$ 两种选择。其中进行 $c_{\tt AB}$ 操作的结果为 $\tt AAAB$，还是这两个分支。所以在进行 $c_{\tt AB}$ 操作之前，可以得到任意一个形如 $\tt AA \ldots AAB$ 的串。

  因为一直只有 $c_{\tt AA}$ 和 $c_{\tt AB}$ 两种选择，而 $c_{\tt AB}$ 已经确定，所以先分讨 $c_{\tt AA}$。

  - $c_{\tt AA} = \tt A$

    发现进行操作后，还是只会产生形如 $\tt AA \ldots AAB$ 的串，且并没有进行其它操作的可能，所以这个分支到这里就结束了。

    方案数为 $1$。

  - $c_{\tt AA} = \tt B$

    进行一步操作后，得到的串形如 $\tt AA \ldots ABA \ldots AAB$。

    此时有 $c_{\tt AA}$、$c_{\tt AB}$、$c_{\tt BA}$ 三种选择。同样先考虑前两种，观察一下可以发现不会出现两个 $\tt B$ 相邻的情况，因为插入的 $\tt B$ 必须在两个相邻的 $\tt A$ 中间。进而可得最终的串一定形如 $\tt AA \ldots ABA \ldots ABA \ldots AB$（一段连续的 $\tt A$ 拼上一个 $\tt B$，重复若干次）。

    然后分讨 $c_{\tt BA}$。

    - $c_{\tt BA} = \tt A$

      可以发现就是新增了一个在 $\tt B$ 后面加 $\tt A$ 的操作，生成的字符串的形式没有变化。同时也不会出现两个 $\tt B$ 相邻的情况。

      显然所有满足上面形式的串都是合法的，这个是好算的，直接 dp 就可以。具体地，令 $f_{i,0/1}$ 为长度为 $i$，最后一位是 ${\tt A} / \tt B$ 的方案数，转移：

      $$
      \begin{aligned}
      f_{i,0} & = f_{i-1,0} + f_{i-1,1} \\
      f_{i,1} & = f_{i-1,0}
      \end{aligned}
      $$

    - $c_{\tt BA} = \tt B$

      此时四种操作都可以进行，所以串的结构就变得比较乱了，不过这也意味着绝大部分串都能被构造出来。具体地，在开头的 $\tt A$ 和结尾的 $\tt B$ 是固定的，然后因为 $c_{\tt AB} = \tt A$，所以结尾的上一个位置一定是 $\tt A$（在第一步生成的）。

      手玩一下，发现其它位置都是可以任意选的，于是方案数为 $2^{n-3}$。

- $c_{\tt AB} = \tt B$

  第一步生成的串是 $\tt ABB$，容易发现后面的操作都可以和 $c_{\tt AB} = \tt A$ 的情况一一对应，所以分讨过程和上面是几乎完全相同的。

然后因为有 $2^{n-3}$ 这个式子，所以要把 $n=2$ 的情况特判掉。

---

代码（和上面的分讨过程一一对应）：

```cpp
// === / 走吧 就算我们无法让大雨停下 还有我 陪你在雨里放肆奔跑啊 / ===

int n,f[N][2]; char aa,ab,ba,bb;

il void solve()
{
	read(n),read(aa,ab,ba,bb),aa=aa-'A'+'a',ab=ab-'A'+'a',ba=ba-'A'+'a',bb=bb-'A'+'a';
	if(n==2) return write(1ll);
	
	if(ab=='a')
	{
		if(aa=='a') write(1ll);
		else
		{
			if(ba=='a')
			{
				f[1][0]=1;
				rep(i,2,n) f[i][0]=mod_(f[i-1][0]+f[i-1][1]),f[i][1]=f[i-1][0];
				write(f[n][1]);
			}
			else write(fpow(2ll,n-3));
		}
	}
	
	else
	{
		if(bb=='b') write(1ll);
		else
		{
			if(ba=='b')
			{
				f[1][0]=1;
				rep(i,2,n) f[i][0]=f[i-1][1],f[i][1]=mod_(f[i-1][0]+f[i-1][1]);
				write(f[n][1]);
			}
			else write(fpow(2ll,n-3));
		}
	}
}
```

---

华风夏韵，洛水天依！

---

### 题解 14：AT_arc108_d

- 作者：NatsuYume_（UID 740322）
- 发布时间：2024-08-19 08:57
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/tbjevs7g

挺有意思的题。

一开始看到 $n\le 1000$ 想的是一个类似区间 dp 的东西，但是没写完就发现这样完全不能去重。

于是考虑推一些性质。一开始序列是 `AB`，不妨设 $c_{AB}=A$，另一种情况大概是对称的。则序列会变成 `AAB`。此时发现，右半边仍然是 `AB`，怎么做都只能再增加一个 `A`。所以只用考虑左半边的 `AA`。

同时注意到这要求最终的 $s_{n-1}=A$。

- 如果 $c_{AA}=A$，那么最终序列就只有 `AAA...AB` 这一种情况。

- 否则若 $c_{BA}=B$，则可以发现，任何一个 $s_1=A,s_{n-1}=A,s_n=B$ 的序列都可以构造出来，方法是先不管开头的 `A` 和结尾的 `B` ，每次找到最后一个连续段，先把这个连续段的第一个位置填上，再往后填。故方案数为 $2^{n-3}$。

- 否则还是类似上面的，但是此时不能有两个连续的 `B`，因为 $c_{AB}=c_{BA}=A$。这是一个经典计数问题，设 $f_n$ 为长为 $n$ 的序列的方案数，则 $f$ 为 $f_0=1,f_1=2$ 的斐波那契数列。方案数为 $f_{n-3}$。

$c_{AB}=B$ 的答案是类似的，对称地推一下即可。

code：

```cpp
int n,m,a[4],f[N];
il int Mod(int x,int y){
	return x+y>=mod?x+y-mod:x+y;
}
il int qpow(int x,int y){
	int ret=1;
	while(y){
		if(y&1){
			ret=1ll*ret*x%mod;
		}
		x=1ll*x*x%mod,y>>=1;
	}
	return ret;
}
void Yorushika(){
	read(n);
	if(n==2){
		puts("1");
		return;
	}
	rep(i,0,3){
		char s[7];scanf("%s",s);
		a[i]=s[0]-'A';
	}
	f[0]=1,f[1]=2;
	rep(i,2,n){
		f[i]=Mod(f[i-1],f[i-2]);
	}
	if(a[1]==0){
		if(a[0]==0){
			puts("1");
		}else{
			if(a[2]==1){
				printf("%d\n",qpow(2,n-3));
			}else{
				printf("%d\n",f[n-3]);
			}
		}
	}else{
		if(a[3]==1){
			puts("1");
		}else{
			if(a[2]==0){
				printf("%d\n",qpow(2,n-3));
			}else{
				printf("%d\n",f[n-3]);
			}
		}
	}
}
signed main(){
	int t=1;
	//read(t);
	while(t--){
		Yorushika();
	}
}
```

---

### 题解 15：ARC108D 题解

- 作者：SoyTony（UID 321177）
- 发布时间：2023-03-26 22:07
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/16yzaxo6

人类智慧分类讨论题。

首先考虑 $c_{\text{AB}}$ 的值，这一定是第一次插入的字符。

我们在 $c_{\text{AB}}=\texttt{A}$ 的基础上讨论，这说明我们开始得到 $\texttt{AAB}$ 且可以得到任意 $\texttt{A}\dots\texttt{AB}$。

在此基础上讨论 $c_{\text{AA}}$ 的值，如果是 $\texttt{A}$ 那么能且只能得到 $\texttt{A}\dots\texttt{AB}$，答案为 $1$。否则 $c_{\text{AA}}=\texttt{B}$，也就是我们可以在相邻 $\texttt{A}$ 之间插入一个 $\texttt{B}$。现在再讨论能不能存在相邻的两个 $\texttt{B}$，由于 $c_{\text{AB}}=\texttt{A}$ 已经确定，可以讨论的只有 $c_{\text{BA}}$。

- $c_{\text{BA}}=\texttt{B}$，那么 $\texttt{B}$ 可以相邻，也就是除了第一个字符和最后一个字符确定，且倒数第二个字符一定是 $\texttt{A}$ 以外，其余位置任意，答案 $2^{n-3}$。

- $c_{\text{BA}}=\texttt{A}$，那么 $\texttt{B}$ 不能相邻，长度依旧是 $n-3$，可以 DP 出来。

$c_{\text{AB}}=\texttt{B}$ 的情况本质相同。

上面的 DP 设 $f_{i,0/1}$ 为长度为 $i$，结尾为可以/不可以相邻的元素的方案数，递推式：

$$\begin{cases}
f_{i,0}=f_{i-1,0}+f_{i-1,1}\\
f_{i,1}=f_{i-1,0}
\end{cases}$$  

答案就是 $f_{n-3,0}+f_{n-3,1}$。

所以 $2\le n\le 1000$ 是什么意思。

---

### 题解 16：题解

- 作者：zhangjiahe__（UID 739120）
- 发布时间：2024-10-03 20:21
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/o3m9vnmp

# 思路：

分类讨论，重在思维。

## 一. $C_{\texttt {AB}} = \texttt A $

这样可以得到开头一个 $\texttt {A}$，结尾为 $\texttt {AB}$ 的串，所以中间的长度为 $n-3$，

1. $C_{\text {AA}} = \texttt A$ 

只能得到 $\texttt{AA...AB}$，一种情况。

2.  $C_{\texttt {BA}} = C_{\texttt {AA}} = \texttt B$

能随意构造，除两端固定的 $3$ 个字符，其余位置随意放。答案为 $2^{n-3}$ 种，快速幂 $\Theta(\log n)$。

3. $C_{\texttt {BA}} = \texttt A$，$C_{\texttt {AA}} = \texttt B$

观察小规模的答案，可以发现这就是斐波那契数列，答案为 $\sum_{i=0}^{n-3} fib_i$，$\Theta(n)$ 做就行。

## 二. $C_{\texttt {AB}} = \texttt B$

同理,类似于上一种情况。

## 记得特判 $n \leq 3$ 的情况！

# 代码：


```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
int n, f[10005], sum=2;
char aa, ab, ba, bb;
signed main()
{
    cin >> n >> aa >> ab >> ba >> bb;
    if(n <= 3) //特判
    {
        cout << 1;
        return 0;
    }
    int p = 1;
    for(int i = 1; i <= n-3; i++)
    {
        p *= 2;
        p %= 1000000007;
    }
    int ans = p;
    f[0] = f[1] = 1;
    for(int i = 2; i <= n-3; i++) //算fib
    {
        f[i] = (sum-f[i-1]+1000000007) % 1000000007;
        sum += f[i];
        sum %= 1000000007;
    }
    if((aa == 'A') && (ab == 'A') || (ab == 'B') && (bb == 'B'))
    {
        cout << 1;
        return 0;
    }
    if(ab == 'A' && ba == 'A' || ab == 'B' && ba == 'B')
    {
        cout <<sum;
        return 0;
    }
    cout << ans;
}
```

---

### 题解 17：[ARC108D] AB 题解

- 作者：TLEWA（UID 515129）
- 发布时间：2024-08-23 17:04
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/9tnarb5w

清新可爱小分讨。

从 $AB$ 开始转移一次有两种情况：$ABB$ 和 $AAB$。考虑将转移后产生的 $AB$ 子串标记，视为“原串”，两种情况分别是 $A[AB]$，$[AB]B$。容易发现两种转移本质相同，仅为字母相反和方向不同。这里我只讨论从 $c_{AB}=B$ 的情况往后转移。

假设 $c_{BB}=B$ 那么显然最终取值为 $ABBB...$，只有一种。

如果 $c_{BB}=A$，那么一定可以向右构造出无数原串。根据 $c_{BA}$ 取值不同，可以在原串之间构造不同的东西：

如果 $c_{BA}=B$，那么最终串形如 $[AB]BB...[AB]B...$

如果 $c_{BA}=A$，那么最终串形如 $[AB]BB...AA...[AB]B...$

对于每种情况，分别讨论，根据实现不同复杂度差异极大，好在本题的 $n$ 较小，正常实现均可通过。

## AC 代码


```cpp
#include<bits/stdc++.h>
#define int long long

/*
考虑初始字符串为 AB，可能出现的第二中转移无非两个

[AB]B
A[AB] 

我们考虑 BB 和 AA 的情况

BB == 'A'
[AB]xB[AB]

BB == 'B'
[AB]BB

A 的情况同理 

AB -> [AB]B

BB -> 'A' AB -> 'B' BA -> 'A'

[AB]x*b x*A[AB]

*/

using namespace std;

const int N=1005,mod=1000000007;

int n;

int dp[N],dp2[N];
char C[2][2]; 

signed main() {
	cin >> n;
	for(int i=0;i<=1;++i)
		for(int j=0;j<=1;++j)
			cin >> C[i][j];
	
	dp[2]=1;
	for(int i=3;i<=n;++i) dp[i]=(dp[i-1]+dp[i-2])%mod;
	
	dp2[2]=1;
	for(int i=3;i<=n;++i) {
		for(int j=2;j<=i-2;++j) {
			dp2[i]=(dp2[i]+((i-2)-j+1)*dp2[j])%mod;
		}
	}
	int ans=0;
	
	if(C[0][1]=='A') { // A[AB]
		if(C[0][0]=='A') {cout << 1;return 0;}
		if(C[1][0]=='A') cout << dp[n];
		else {
			for(int i=2;i<=n;++i) ans=(ans+dp2[i])%mod;
			cout << ans;
		}
	}else {
		if(C[1][1]=='B') {cout << 1;return 0;}
		if(C[1][0]=='B') cout << dp[n];
		else {
			for(int i=2;i<=n;++i) ans=(ans+dp2[i])%mod;
			cout << ans;
		}
	}
	
	return 0;
}

```

---

