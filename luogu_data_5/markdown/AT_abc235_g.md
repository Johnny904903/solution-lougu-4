# AT_abc235_g [ABC235G] Gardens

- 难度：提高+/省选−（difficulty=5）
- 标签：组合数学, 容斥原理
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc235_g

## 题目描述

高桥君有 $A$ 株苹果苗、$B$ 株香蕉苗、$C$ 株樱桃苗。同一种苗是不可区分的。  
高桥君有 $N$ 个花园，他打算按照以下所有条件来种植这些苗：

- 每个花园至少要种植 $1$ 株苗。
- 每个花园内同一种水果的苗不能种 $2$ 株或以上。
- 不需要把所有的苗都种下。

请问满足条件的种植方法有多少种？请将答案对 $998244353$ 取模后输出。  
这里，种植方法不同是指，存在某个花园，在一种种植方法下该花园内的苗的集合与另一种方法不同。

## 输入格式

输入以如下格式从标准输入给出。

> $N$ $A$ $B$ $C$

## 输出格式

请输出答案。

## 样例

### 样例输入 #1

```text
2 2 1 1
```

### 样例输出 #1

```text
21
```

### 样例输入 #2

```text
2 0 0 0
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
2 0 2 2
```

### 样例输出 #3

```text
9
```

### 样例输入 #4

```text
100 12 34 56
```

### 样例输出 #4

```text
769445780
```

### 样例输入 #5

```text
5000000 2521993 2967363 3802088
```

### 样例输出 #5

```text
264705492
```

## 提示

## 限制条件

- $1 \leq N \leq 5 \times 10^6$
- $0 \leq A \leq N$
- $0 \leq B \leq N$
- $0 \leq C \leq N$
- 输入均为整数。

## 样例解释 1

满足条件的种植方法共有 $21$ 种，具体如下图所示。（纵向排列的 $2$ 个框表示花园，$A,B,C$ 分别表示苹果苗、香蕉苗、樱桃苗。）  
![](https://img.atcoder.jp/ghi/30cbec3c4cc587889e3c37933da06c3f.png)

## 样例解释 2

也有可能不存在满足条件的种植方法。

由 ChatGPT 4.1 翻译

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：ABC235G 题解

- 作者：EuphoricStar（UID 275273）
- 发布时间：2023-02-04 08:40
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/b7r47peg

考虑不要求每个盒子至少放一个球，答案即为 $\sum\limits_{i=0}^A \binom{n}{i} \times \sum\limits_{i=0}^B \binom{n}{i} \times \sum\limits_{i=0}^C \binom{n}{i}$。

加上这个条件，考虑容斥，钦定 $i$ 个盒子不能放球，其他随意，则答案为 $\sum\limits_{i=0}^n (-1)^i \binom{n}{i} \sum\limits_{j=0}^A \binom{n-i}{j} \times \sum\limits_{j=0}^B \binom{n-i}{j} \times \sum\limits_{j=0}^C \binom{n-i}{j}$。

似乎没有快速算 $\sum\limits_{i=0}^m \binom{n}{i}$ 的方法，但是观察发现式子中 $m$ 不变，$n$ 每次减一，考虑递推。设 $f_i = \sum\limits_{j=0}^A \binom{i}{j}$，则根据 $\binom{n}{m} = \binom{n-1}{m} + \binom{n-1}{m-1}$，可得 $f_i = \frac{f_{i+1} + \binom{i}{A}}{2}$。按照相同的方法递推出 $g_i = \sum\limits_{j=0}^B \binom{i}{j}$ 和 $h_i = \sum\limits_{j=0}^C \binom{i}{j}$，答案即为 $\sum\limits_{i=0}^n (-1)^i \binom{n}{i} f_{n-i} g_{n-i} h_{n-i}$。

[code](https://atcoder.jp/contests/abc235/submissions/38580844)

---

### 题解 2：题解：AT_abc235_g [ABC235G] Gardens

- 作者：Cx114514（UID 661641）
- 发布时间：2024-11-08 19:49
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/0izv8ecp

### 题目链接：[[ABC235G] Gardens](https://www.luogu.com.cn/problem/AT_abc235_g)
先不考虑“每个盒子至少放一个球”的限制，则有 $n$ 个盒子的答案为 $\sum\limits_{i=0}^{A}C_{n}^{i} \times \sum\limits_{i=0}^{B}C_{n}^{i} \times \sum\limits_{i=0}^{C}C_{n}^{i}$。接下来考虑如何计算该限制下的方案数。

由容斥原理易得答案为**至少 $0$ 个盒子不放 $-$ 至少 $1$ 个盒子不放 $+$ 至少 $2$ 个盒子不放 $-\cdots+/-$ 至少 $n$ 个盒子不放的方案**。

套路地，本问题就转化为了求：

 $$\sum\limits_{i=0}^{n}\left(-1\right)^{i}C_{n}^{i}\left(\sum\limits_{j=0}^{A}C_{n-i}^{j} \times \sum\limits_{j=0}^{B}C_{n-i}^{j} \times \sum\limits_{j=0}^{C}C_{n-i}^{j}\right)$$ 

这个时候，如果我们暴力地统计前缀和，时间复杂度将会到达恐怖的 $O\left(n^2\right)$，是显然无法通过的。

考虑组合数的递推公式 $C_{n}^{m}=C_{n-1}^{m-1}+C_{n-1}^{m}$。

有了该公式，可得：

 $$\sum\limits_{j=0}^{A}C_{i}^{j}=\sum\limits_{j=0}^{A}C_{i-1}^{j-1}+C_{i-1}^{j}=\left(2\times\sum\limits_{j=0}^{A}C_{i-1}^{j}\right)-C_{i-1}^{A}$$ 

设 $f_{i}=\sum\limits_{j=0}^{A}C_{i}^{j}$。

由上式可得递推式：

$$f_{i}=2\times f_{i-1}-C_{i-1}^{A}$$

设 $g_{i}=\sum\limits_{j=0}^{B}C_{i}^{j}$，$h_{i}=\sum\limits_{j=0}^{C}C_{i}^{j}$。

同理可得：

$$g_{i}=2\times g_{i-1}-C_{i-1}^{B}$$

$$h_{i}=2\times h_{i-1}-C_{i-1}^{C}$$

在求得 $f$，$g$，$h$ 后，直接计算答案即可，因为本题数据规模较大，所以需要递推求逆元以及阶乘的逆元，时间复杂度为 $O\left(n\right)$。


```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;

signed int mod = 998244353;

int n, a, b, c, ans, fac[5000005], inv[5000005], facinv[5000005], f[5000005], g[5000005], h[5000005];

int C(int x, int y)
{
	if (x < y) return 0;
	return (fac[x] * facinv[x - y] % mod) * facinv[y] % mod;
}

signed main()
{
	cin >> n >> a >> b >> c;
	fac[0] = 1;
	for (int i = 1; i <= 5000000; i++)
		fac[i] = (fac[i - 1] * i) % mod;
    inv[1] = 1;
    for (int i = 2; i <= 5000000; i++)
        inv[i] = mod - inv[mod % i] * (mod / i) % mod;
    facinv[0] = 1;
    for (int i = 1; i <= 5000000; i++)
        facinv[i] = facinv[i - 1] * inv[i] % mod;
	f[0] = 1;
	for (int i = 1; i <= n; i++)
		f[i] = (2 * f[i - 1] - C(i - 1, a) + mod) % mod;
	g[0] = 1;
	for (int i = 1; i <= n; i++)
		g[i] = (2 * g[i - 1] - C(i - 1, b) + mod) % mod;
	h[0] = 1;
	for (int i = 1; i <= n; i++)
		h[i] = (2 * h[i - 1] - C(i - 1, c) + mod) % mod;
	for (int i = 0; i <= n; i++)
		if (i % 2 == 0) ans = (ans + ((C(n, i) * f[n - i] % mod) * g[n - i] % mod) * h[n - i]) % mod;
        else ans = (ans - ((C(n, i) * f[n - i] % mod) * g[n - i] % mod) * h[n - i]) % mod;
	cout << (ans + mod) % mod << endl;
    return 0;
}

```

---

### 题解 3：题解：AT_abc235_g [ABC235G] Gardens

- 作者：Enoch_xm（UID 821481）
- 发布时间：2025-11-04 12:39
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/230z403s

鉴定为生成函数学魔怔了。

考虑单个花园的生成函数 $F$，设三种植物分别是 $x, y, z$，则有

$$
F(x, y, z) = (1 + x)(1 + y)(1 + z) - 1
$$

考虑 $n$ 个花园生成函数的系数 $[x^a y^b z^c] F(x, y, z)^n$，表示的是 $n$ 个花园分别种 $a, b, c$ 株植物的方案数，答案就是求

$$
\sum_{a = 0}^{A} \sum_{b = 0}^{B} \sum_{c = 0}^{C} [x^a y^b z^c] F(x, y, z)^n
$$

尝试化简

$$
\begin{align*}
&\phantom{=} \sum_{a = 0}^{A} \sum_{b = 0}^{B} \sum_{c = 0}^{C} [x^a y^b z^c] F(x, y, z)^n \\
&= \sum_{a = 0}^{A} \sum_{b = 0}^{B} \sum_{c = 0}^{C} [x^a y^b z^c] \sum_{i = 0}^{n} \binom{n}{i} (-1)^{n - i} ((1 + x) (1 + y) (1 + z))^i \\
&= \sum_{i = 0}^{n} \binom{n}{i} (-1)^{n - i} \sum_{a = 0}^{A} [x^a] \sum_{b = 0}^{B} [y^b] \sum_{c = 0}^{C} [z^c] (1 + x)^i (1 + y)^i (1 + z)^i \\
&= \sum_{i = 0}^{n} \binom{n}{i} (-1)^{n - i} \sum_{a = 0}^{A} [x^a] (1 + x)^i \sum_{b = 0}^{B} [y^b] (1 + y)^i \sum_{c = 0}^{C} [z^c] (1 + z)^i \\
&= \sum_{i = 0}^{n} \binom{n}{i} (-1)^{n - i} \sum_{a = 0}^{A} \binom{i}{a} \sum_{b = 0}^{B} \binom{i}{b} \sum_{c = 0}^{C} \binom{i}{c}
\end{align*}
$$

后面这一坨 $\sum_{i = 0}^{x} \binom{n}{i}$ 是杨辉三角第 $n$ 层前 $x + 1$ 个元素的和，这个东西递推是方便维护的。

时间复杂度 $O(n)$。

---

### 题解 4：AT_abc235_g [ABC235G] Gardens 题解

- 作者：Super_Cube（UID 481893）
- 发布时间：2024-11-08 15:09
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/16jey6h8

# Solution

考虑二项式反演，钦定 $i$ 个盒子放球，枚举要放 $a$ 个第一类球，$b$ 个第二类球，$c$ 个第三类球进行计算方案。

$$\sum_{i=0}^N(-1)^{N-i}\binom{N}{i}\sum_{a=0}^A\binom{i}{a}\sum_{b=0}^B\binom{i}{b}\sum_{c=0}^C\binom{i}{c}$$

而 $\displaystyle\sum_{i=0}^m\binom{n}{i}=\sum_{i=0}^m\binom{n-1}{i-1}+\binom{n-1}{i}=2\sum_{i=0}^m\binom{n-1}{i}-\binom{n-1}{m}$，于是把后面那三大坨递推出来就好了。

---

### 题解 5：AT_abc235_g [ABC235G] Gardens

- 作者：Cute_Fish（UID 1121412）
- 发布时间：2026-03-23 16:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/y3njp93t

二项式反演。

注意到，如果我们没有第一个限制是很好做的。

不妨记 $f(n)$ 表示 $n$ 个花园仅考虑二三两个限制的种植方法。显然有：

$$f(n)=(\sum_{i=0}^A \dbinom{n}{i})(\sum_{i=0}^B \dbinom{n}{i})(\sum_{i=0}^C \dbinom{n}{i})$$

$f(n)$ 所计入的所有方案并不都能满足每个花园都非空，本质上 $f(n)$ 所代表的是至多 $n$ 个花园非空的方案数。

设 $g(n)$ 表示恰好 $n$ 个花园非空的方案数。

则有：

$$f(n)=\sum_{i=0}^n \dbinom{n}{i}g(i)$$

根据二项式反演的式子，有：

$$g(n)=\sum_{i=0}^n (-1)^{n-i}\dbinom{n}{i} f(i)$$

答案即为 $g(n)$。预处理出 $\sum_{i=0}^A \dbinom{x}{i}$ 状物，不难做到 $O(n)$ 求解。

---

### 题解 6：题解：AT_abc235_g [ABC235G] Gardens

- 作者：CuteSheep128（UID 553501）
- 发布时间：2025-08-25 08:03
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/20nvzkic

考虑容斥，通过简单计算得到答案为：

$$\sum_{i=0}^n\binom{n}i(-1)^{n-i}F(i,A)F(i,B)F(i,C)$$

$$F(i,n)=\sum_{j=0}^n\binom ij$$

考虑到：

$$F(i,n)=\sum_{j=0}^n\binom{i-1}j+\binom{i-1}{j-1}=2F(i-1,n)-\binom{i-1}{n}$$

好的做完了。

---

### 题解 7：题解：AT_abc235_g [ABC235G] Gardens

- 作者：rubbishZZZ（UID 1257598）
- 发布时间：2025-08-13 15:21
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ucpy0mho

## ABC235G



### 题意：

- 有三种小球分别有 $A,B,C$ 个，有 $n$ 个盒子。求有多少种将球放入盒子（不一定要放完），使得每个盒子都有至少一个球，一个盒子中一种球至多有一个。



### 解法：

- 如果没有限制每个盒子都有球，则答案是 $\sum\limits_{i=0}^A\dbinom{n}{i}\times\sum\limits_{i=0}^B\dbinom{n}{i}\times \sum\limits_{i=0}^C\dbinom{n}{i}$。

  有这个限制后，我们做个容斥，答案即为 $\sum\limits_{j=0}^n(-1)^j\left(\sum\limits_{i=0}^A\dbinom{n-j}{i}\times\sum\limits_{i=0}^B\dbinom{n-j}{i}\times \sum\limits_{i=0}^C\dbinom{n-j}{i}\right)$。

  而 $\sum\limits_{i=0}^m\dbinom{n}{i}=2\sum\limits_{i=0}^m\dbinom{n-1}{i}-\dbinom{n-1}{m}$，因此可以递推预处理。

  所以该问题可以在 $O(n)$ 的时间内做完。



### 代码：

```cpp
#include <cstdio>
#include <algorithm>
#include <cstring>
#include <iostream>
#include <vector>
#include <set>
#include <queue>
#include <map>
#include <ctime>
#include <random>
#include <cassert>
#include <numeric>
#include <cmath>
#include <bitset>
#include <ext/pb_ds/assoc_container.hpp>
#define pii pair<int, int>
#define fi first
#define se second
#define MP make_pair
#define ep emplace
#define eb emplace_back
#define int long long
#define rep(i, j, k) for (int i = (j); i <= (k); i++)
#define per(i, j, k) for (int i = (j); i >= (k); i--)
typedef double db;
typedef long double ldb;
typedef long long ll;
//typedef __int128 lll;
typedef unsigned long long ull;
typedef unsigned int ui;
using namespace std;
using namespace __gnu_pbds;
bool Mbe;

//char buf[1<<20],*p1,*p2;
//#define getchar() (p1 == p2 && (p2 = (p1 = buf) + fread(buf,1,1<<20,stdin), p1 == p2) ? 0 : *p1++)
int read() {
	int s = 0, f = 1;
	char c = getchar();
	while (c < '0' || c > '9') f ^= (c == '-'), c = getchar();
	while (c >= '0' && c <= '9') s = s * 10 + c - '0', c = getchar();
	return f ? s : -s;
}
template<typename T>void chkmax(T&x,const T&y){if(x<y)x=y;}
template<typename T>void chkmin(T&x,const T&y){if(x>y)x=y;}

const int N=5000005,mod=998244353;
int fpow(int x,int k=mod-2){
	int res=1;
	for(;k;k>>=1){
		if(k&1)res=res*x%mod;
		x=x*x%mod;
	}
	return res;
}
int n,a[5],f[5][N],fac[N],ifac[N],ans;
int C(int x,int y){return fac[x]*ifac[y]%mod*ifac[x-y]%mod;}

bool Med;
signed main() {
	fprintf(stderr,"%.3lfMb\n",(&Mbe-&Med)/1024./1024.);
	fac[0]=1;
	rep(i,1,5000000)fac[i]=fac[i-1]*i%mod;
	ifac[5000000]=fpow(fac[5000000]);
	per(i,5000000,1)ifac[i-1]=ifac[i]*i%mod;
	n=read();
	rep(i,1,3)a[i]=read();
	rep(i,1,3){
		f[i][0]=1;
		rep(j,1,n){
			f[i][j]=f[i][j-1]*2%mod;
			if(j>a[i])f[i][j]=(f[i][j]-C(j-1,a[i])+mod)%mod;
		}
	}
	rep(i,0,n){
		ans=(ans+(((i-n)&1)?mod-1:1)*C(n,i)%mod*f[1][i]%mod*f[2][i]%mod*f[3][i]%mod)%mod;
	}
	printf("%lld\n",ans);
	return 0;
}
```

---

### 题解 8：题解：AT_abc235_g [ABC235G] Gardens

- 作者：Tomatonia（UID 1637760）
- 发布时间：2025-03-05 22:57
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/r0vjsim1

设 $P_m$ 表示有至多 $m$ 个盒子里放球时的方法数，则容易写出
$$P_m=\binom{n}{m}\sum_{j=0}^{a}\binom{m}{j}\sum_{k=0}^{b}\binom{m}{k}\sum_{l=0}^{c}\binom{m}{l}$$
那么根据容斥原理，所求方案数为
$$P_n-P_{n-1}+P_{n-2}-\cdots=\sum_{m=0}^{n}(-1)^{n-m}P_m$$
设 $P_m$ 中的三个求和式分别为 $A_m,B_m$ 和 $C_m$，则由恒等式 $\binom{m}{n}=\binom{m-1}{n}+\binom{m-1}{n-1}$ 可以得到递推关系（其余同理）：
$$\begin{aligned}
A_m&=\sum_{j=0}^{a}\binom{m}{j}\\
&=\sum_{j=0}^{a}\binom{m-1}{j}+\sum_{j=0}^{a-1}\binom{m-1}{j}\\
&=2\sum_{j=0}^{a}\binom{m-1}{j}-\binom{m-1}{a}
\end{aligned}$$
下面考虑程序的实现：可以建立 $(-1)^{n-m}\binom{n}{m},A_m,B_m,C_m,\binom{m}{a},\binom{m}{b}$ 和 $\binom{m}{c}$ 这 $7$ 个量之间的递推关系，分别设为 $f_0(m)$ 至 $f_6(m)$，用一个长度为 $7$ 的 `temp` 数组记录。那么有：
$$\begin{aligned}
f_0(m)&=-\frac{n-m+1}{m}\cdot f_0(m-1)\\
f_1(m)&=2f_1(m-1)-f_4(m-1)\\
f_4(m)&=\frac{m}{m-a}\cdot f_4(m-1)
\end{aligned}$$
即：
```cpp
temp[0] = - temp[0] * (n - m + 1) % mod * inv[m] % mod;
temp[1] = (2 * temp[1] % mod - temp[4]) % mod;
temp[2] = (2 * temp[2] % mod - temp[5]) % mod;
temp[3] = (2 * temp[3] % mod - temp[6]) % mod;
temp[4] = temp[4] * m % mod * inv[m - a] % mod;
temp[5] = temp[5] * m % mod * inv[m - b] % mod;
temp[6] = temp[6] * m % mod * inv[m - c] % mod;
```
注意在 $m=a,b,c$ 时，`temp[4], temp[5], temp[6]` 会从 $0$ 突变至 $1$，需要人工赋值。

总代码：
```cpp
#include <iostream>
using ll = long long;
const int mod = 998244353;
const int maxn = 5e6 + 5;
int n, a, b, c;
ll inv[maxn] = {0}, temp[7] = {0}, ans = 0;
void solve(int m){
    if(m == 0){    //初始化temp数组
        if(n % 2 == 0){
            temp[0] = 1, temp[1] = 1, temp[2] = 1, temp[3] = 1;
            temp[4] = (a == 0), temp[5] = (b == 0), temp[6] = (c == 0);
        }else{
            temp[0] = -1, temp[1] = 1, temp[2] = 1, temp[3] = 1;
            temp[4] = (a == 0), temp[5] = (b == 0), temp[6] = (c == 0);
        }
    }else{
        temp[0] = - temp[0] * (n - m + 1) % mod * inv[m] % mod;
        temp[1] = (2 * temp[1] % mod - temp[4]) % mod;
        temp[2] = (2 * temp[2] % mod - temp[5]) % mod;
        temp[3] = (2 * temp[3] % mod - temp[6]) % mod;
        if(m == a) temp[4] = 1;    //特判突变处
        else if(m > a) temp[4] = temp[4] * m % mod * inv[m - a] % mod;
        if(m == b) temp[5] = 1;
        else if(m > b) temp[5] = temp[5] * m % mod * inv[m - b] % mod;
        if(m == c) temp[6] = 1;
        else if(m > c) temp[6] = temp[6] * m % mod * inv[m - c] % mod;
    }
    ans += temp[0] * temp[1] % mod * temp[2] % mod * temp[3] % mod;
    ans %= mod;
    return;
}
int main(){
    std::cin >> n >> a >> b >> c;
    inv[1] = 1;
    for(int i = 2; i <= n; i++)
        inv[i] = - (mod / i) * inv[mod % i] % mod;    //递推求数论倒数
    for(int i = 0; i <= n; i++)
        solve(i);
    std::cout << (ans + mod) % mod;
    return 0;
}
```

---

### 题解 9：AT_abc235_g [ABC235G] Gardens

- 作者：xiezheyuan（UID 413065）
- 发布时间：2023-10-17 15:33
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/a9ntvot2

## 简要题意

有 $A$ 个林檎，$B$ 个香蕉，$C$ 个樱桃。你需要从中选出任意个放到 $N$ 个篮子里。要求每个篮子至少有一个水果，且每个篮子里不能存在两个相同的水果。

你需要输出方案数，对 $998,244,353$ 取模。

$1 \leq N \leq 5 \times 10^6,0 \leq A,B,C \leq N$

## 思路

考虑使用容斥原理直接计数，枚举至少 $k$ 个篮子放球，内层分别枚举林檎放 $a$ 个，香蕉放 $b$ 个，樱桃放 $c$ 个，则有：

$$
\sum_{k=0}^{N}(-1)^{n-k}\binom{N}{k}\left(\sum_{a=0}^{A}\binom{k}{a}\right)\left(\sum_{b=0}^{B}\binom{k}{b}\right)\left(\sum_{c=0}^{C}\binom{k}{c}\right)
$$

时间复杂度 $O(N(A+B+C))$。考虑优化内层的组合数求和。

设 $f(k)$ 为：

$$
f(k)=\sum_{a=0}^{A}\binom{k}{a}
$$

按照杨辉三角组合恒等式和简单的拆式子，可以得：

$$
\begin{aligned}
&f(k)=\sum_{a=0}^{A}\left(\binom{k+1}{a} - \binom{k}{a-1}\right)\\
&=\sum_{a=0}^{A}\binom{k+1}{a}-\sum_{a=0}^{A-1}\binom{k}{a}\\
&=f(k+1)-f(k)+\binom{k}{A}
\end{aligned}
$$

解方程 $f(k)=f(k+1)-f(k)+\binom{k}{A}$ 得：

$$
f(k)=\frac{1}{2}\left(f(k+1)+\binom{k}{A}\right)
$$

求和上界为 $B,C$ 时同理。

于是我们就可以倒着计算一边容斥一边递推组合数求和。就可以做到 $O(N+A+B+C)$。

## 代码

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;

const int N = 5e6+5;
int n,a,b,c,fact[N],inv[N];
const int mod = 998244353, inv2 = 499122177;

int fastpow(int x,int y){
    int ans = 1;
    while(y){
        if(y&1) ans = ans*x%mod;
        x = x*x%mod;
        y >>= 1;
    }
    return ans;
}

int C(int x,int y){
    if(x < y || x < 0 || y < 0) return 0;
    return (fact[x] * inv[y] % mod) * inv[x-y] % mod;
}

signed main(){
    cin>>n>>a>>b>>c;
    fact[0] = fact[1] = inv[1] = inv[0] = 1;
    for(int i=2;i<=n;i++){
        fact[i] = fact[i-1] * i % mod;
        inv[i] = (mod - mod / i) * inv[mod % i] % mod;
    }
    for(int i=2;i<=n;i++) inv[i] = inv[i] * inv[i-1] % mod;
    int f = 0, g = 0, h = 0, ans = 0;
    for(int i=0;i<=a;i++) f = (f + C(n, i)) % mod;
    for(int i=0;i<=b;i++) g = (g + C(n, i)) % mod;
    for(int i=0;i<=c;i++) h = (h + C(n, i)) % mod;
    for(int i=n;~i;i--){
        int tmp = ((C(n, i) * f % mod) * g % mod) * h % mod;
        if((n - i) & 1) tmp = mod - tmp;
        ans = (ans + tmp) % mod;
        f = inv2 * (f + C(i - 1, a)) % mod;
        g = inv2 * (g + C(i - 1, b)) % mod;
        h = inv2 * (h + C(i - 1, c)) % mod;
    }
    cout<<(ans % mod);
    return 0;
}
```

---

### 题解 10：题解：AT_abc235_g [ABC235G] Gardens

- 作者：a_foolish_OIer（UID 1334925）
- 发布时间：2026-09-23 09:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/fn9dl34o

把每一个盒子都要有球的限制去掉，答案就是 $\sum \limits_{i \le A,j \le B,k \le C} \binom{n}{i}\binom{n}{j}\binom{n}{k}$。

加上这个限制就考虑容斥掉，钦定有 $i$ 个位置是空的答案是 $F(i)$，那么答案就是 $\sum (-1)^i \binom{n}{i}F(i)$。

考虑加速计算 $F(i)$，结果等价将 $i,j,k$ 三个拆掉算出结果最后独立乘起来。此时要解决的问题等价于对于所有的 $S=0,1,2,\ldots,n$ 线性求出 $\sum \limits_{j=0}^m \binom{S}{j}$，注意到 $\binom{S}{j}=\binom{S-1}{j}+\binom{S-1}{j-1}$，线性递推即可。

---

### 题解 11：题解：AT_abc235_g [ABC235G] Gardens

- 作者：WaterM（UID 943083）
- 发布时间：2025-08-19 19:22
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/evqjrho9

看到“每个花园至少种植一株苗”，想到容斥（二项式反演）。

套路地，设 $F_i$ 为恰好有 $i$ 个空花园的方案数，$G_i$ 为钦定 $i$ 个空花园，其他空不空任意的方案数。  
于是 $F_i=\sum_{j=i}^n (-1)^{i-j} \binom{i}{j}G_j$。

再设 $f_i$ 为 $i$ 个花园中只种苹果苗的方案数，有没有空花园任意。同理有 $g_i,h_i$ 对于香蕉、樱桃。  
则 $G_i=f_{n-i}g_{n-i}h_{n-i}$。

而对于 $f_i$，考虑有哪些花园被种了树。因为树是没有标号的，故 $f_i=\sum_{j=0}^{\min(i,a)}\binom{i}{j}$。

这时候分两种情况讨论：
- $i \le k$：由组合数基本公式，$f_i=2^a$。
- $i > k$：

$$
\begin{aligned}
f_i&= \sum_{j=0}^a \binom i j \\
&= \sum_{j=0}^a\left [ \binom{i-1}j + \binom{i-1}{j-1} \right] \\
&= \sum_{j=0}^a \binom{i-1}j + \sum_{j=0}^{a-1} \binom{i-1}j \\
&= -\binom{i-1}a + 2\sum_{j=0}^a \binom{i-1}j \\
&= 2f(i-1)-\binom{i-1}a
\end{aligned}
$$

同理有 $g,h$。

这样就可以线性递推求出 $f,g,h$。

总时间复杂度 $O(n)$。

---

