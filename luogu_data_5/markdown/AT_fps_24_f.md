# AT_fps_24_f 色紙

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 数学, 矩阵加速, 生成函数, DP 套 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_fps_24_f

## 题目描述

有 $N$ 张纸，编号从 $1$ 到 $N$。  
每张纸可以涂成三种颜色中的一种：红色、蓝色或黄色。  
涂色方案需要满足以下条件：

- 每张纸只能被涂成一种颜色。
- 被涂成蓝色的纸的数量必须是偶数。
- 被涂成黄色的纸的数量必须是奇数。

求满足上述条件的涂色方案总数，并输出对 $998244353$ 取模后的结果。

当存在至少一张纸涂色不同，则两种涂色方案视为不同。

## 输入格式

输入由标准输入给出，格式如下：

> $N$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
3
```

### 样例输出 #1

```text
7
```

### 样例输入 #2

```text
1000000000
```

### 样例输出 #2

```text
224965629
```

## 提示

### 样例解释 1

共有 $7$ 种合法的涂色方案。  
其中，$ (c_1, c_2, c_3) $ 表示第 $1$ 张纸涂成 $c_1$，第 $2$ 张纸为 $c_2$，第 $3$ 张纸为 $c_3$。

- (红色, 红色, 黄色)
- (红色, 黄色, 红色)
- (黄色, 红色, 红色)
- (蓝色, 蓝色, 黄色)
- (蓝色, 黄色, 蓝色)
- (黄色, 蓝色, 蓝色)
- (黄色, 黄色, 黄色)

### 数据范围

- $1 \leq N \leq 10^9$
- $N$ 为整数

由 ChatGPT 5 翻译

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：题解：AT_fps_24_f 色紙

- 作者：liruixiong0101（UID 705526）
- 发布时间：2025-11-22 12:04
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/idprw111

## Sol1：

这是一个有序计数问题，考虑指数生成函数。

列出三种颜色的指数生成函数：
$$
\begin{aligned}
R(x)&=\frac{x^0}{0!}+\frac{x^1}{1!}+\frac{x^2}{2!}+\cdots=e^x \\
B(x)&=\frac{x^0}{0!}+\frac{x^2}{2!}+\frac{x^4}{4!}+\cdots=\frac{e^x+e^{-x}}2 \\
Y(x)&=\frac{x^1}{1!}+\frac{x^3}{3!}+\frac{x^5}{5!}+\cdots=\frac{e^x-e^{-x}}2
\end{aligned}
$$

设 $F(x)=R(x)B(x)Y(x)=\dfrac{e^{3x}-e^{-x}}4$。

那么答案就是 $\left[\dfrac{x^N}{N!}\right]F(x)=\dfrac{3^N-(-1)^N}4$。

## Sol2：

注意到**蓝色数量为偶数，黄色数量为奇数的方案数**等于**蓝色数量为奇数，黄色数量为偶数的方案数**。

所以只需要求出**蓝色与黄色数量和为奇数的方案数**再除以二就行了。

枚举蓝色与黄色的和，就可以得到答案的式子：
$$
\frac 12\sum_{k\bmod 2=1}{N\choose k}2^k
$$

显然答案为：
$$
\frac 14\left(\sum_{k=0}^N{N\choose k}2^k-\sum_{k=0}^N{N\choose k}(-2)^k\right)
=\frac{3^N-(-1)^N}4
$$

## Sol3：

考虑动态规划，设 $f_{i,0/1,0/1}$ 表示选到第 $i$ 张纸，其中蓝色纸的数量为偶数 / 奇数，黄色纸的数量为偶数 / 奇数。

那么答案就是 $f_{N,0,1}$。

转移为：
$$
f_{i,0,0}=f_{i-1,0,0}+f_{i-1,0,1}+f_{i-1,1,0} \\
f_{i,0,1}=f_{i-1,0,0}+f_{i-1,0,1}+f_{i-1,1,1} \\
f_{i,1,0}=f_{i-1,0,0}+f_{i-1,1,0}+f_{i-1,1,1} \\
f_{i,1,1}=f_{i-1,0,1}+f_{i-1,1,0}+f_{i-1,1,1} \\
$$

初始化为 $f_{1,0,0}=f_{1,0,1}=f_{1,1,0}=1,f_{1,1,1}=0$。

这个东西可以直接用矩阵快速幂进行优化，时间复杂度 $O(\log N)$。（但是常数要乘 $64$）

---

注意到 $f_{i,0,0}+f_{i,0,1}+f_{i,1,0}+f_{i,1,1}=3^{i-1}$。

那么转移转化为：
$$
f_{i,0,0}=3^{i-1}-f_{i-1,1,1} \\
f_{i,0,1}=3^{i-1}-f_{i-1,1,0} \\
f_{i,1,0}=3^{i-1}-f_{i-1,0,1} \\
f_{i,1,1}=3^{i-1}-f_{i-1,0,0} \\
$$

我们发现 $f_{i,0,1}$ 只与 $f_{i-1,1,0}$ 有关系，所以只需要考虑第二个式子和第三个式子。

又注意到 $f_{i,0,1}=f_{i,1,0}$。

所以 $f_{i,0,1}=3^{i-1}-f_{i-1,0,1}$。

设 $h_i=f_{i,0,1}$，那么 $h_1=1,h_i=3^{i-1}-h_{i-1}$，答案为 $h_N$。

这个式子就好求了，就是一个公比为 $-3$ 的等比数列，稍微计算一下就得到 $h_N=\dfrac{3^N-(-1)^N}4$。

```cpp
#include <bits/stdc++.h>

using namespace std;

const int kM = 998244353;

int n;

int Fpow(int a, int b, int p, int r = 1) {
    for (; b; b >>= 1, a = 1LL * a * a % p) {
        if (b & 1) r = 1LL * r * a % p;
    }
    return r % p;
}

int main() {
    cin >> n;
    cout << 1LL * (Fpow(3, n, kM) + (n % 2 ? 1 : -1)) % kM * Fpow(4, kM - 2, kM) % kM;
    return 0;
}
```

---

### 题解 2：题解：AT_fps_24_f 色紙

- 作者：wanganze（UID 841039）
- 发布时间：2026-08-01 12:58
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/otovv6v2

## 题意

求由颜色 $a,b,c$ 组成的长度为 $n$ 的序列中，$a$ 出现奇数次、$b$ 出现偶数次的方案数。


## 分析

每个颜色是一个对象，对应一个因子：$a$ 对应 $\frac{e^x-e^{-x}}2$，$b$ 对应 $\frac{e^x+e^{-x}}2$，$c$ 就对应 $e^x$。

所以写出生成函数，答案就是 $x^n$ 的系数乘上 $n!$。

$$
\begin{aligned}
\hat G(x)&=\frac{e^x-e^{-x}}2\times\frac{e^x+e^{-x}}2\times e^x\\
&=\frac{e^{2x}-e^{-2x}}4\times e^x\\
&=\frac{e^{3x}-e^{-x}}4\\
&=\frac14\sum_{n=0}^{\infty}3^n\frac{x^n}{n!}-\frac14\sum_{n=0}^{\infty}(-1)^n\frac{x^n}{n!}\\
&=\sum_{n=0}^{\infty}\frac{3^n-(-1)^n}{4}\times\frac{x^n}{n!}
\end{aligned}
$$

所以方案数 $a_n=\dfrac{3^n-(-1)^n}{4}$。

## 实现

```cpp
#include<bits/stdc++.h>
using namespace std;
const int mod = 998244353;
typedef long long LL; 
LL qmi(LL a,LL k)
{
	LL res = 1;
	while(k)
	{
		if(k & 1) res = res * a % mod;
		k >>= 1;
		a = a * a % mod;
	}
	return res;
}
int main()
{
	LL n;
	cin>>n;
	cout<<(qmi(3,n) + mod - qmi(mod - 1,n)) % mod * qmi(4,mod - 2) % mod; 
	return 0;
}
```

---

### 题解 3：题解：AT_fps_24_f 色紙

- 作者：BuQiuRu4587（UID 481476）
- 发布时间：2026-08-26 12:30
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/gqsilh43

另一种生成函数的做法，使用了多元生成函数而没有使用 EGF。

设生成函数 $F(x,y,z)=(x+y+z)^N$。

则所求为 $\sum\limits_{i为奇数，j为偶数,k为自然数} [x^i][y^j][z^k] F(x,y,z)$。

首先考虑一件事情，对于一个普通的单元生成函数 $F(x)$，计算他的系数和，就是计算 $F(1)$ 这个点值；使用单位根反演（或者说就是单纯的拼凑系数），计算 $F(x)$ 偶数次的系数和是 $\dfrac{F(1)+F(-1)}{2}$，奇数则是 $\dfrac{F(1)-F(-1)}{2}$，把这三者带入上面的问题即可。

得到答案就是 $\frac{1}{4}(F(1,1,1)+F(-1,1,1)-F(1,-1,1)-F(-1,-1,1))=\dfrac{3^N-(-1)^N}{4}$。

---

### 题解 4：题解：AT_fps_24_f 色紙

- 作者：_2eyks（UID 1658782）
- 发布时间：2026-05-19 17:56
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/3yu601rw

详细说一下这个题的指数生成函数做法。

前置知识：[泰勒展开](https://www.luogu.com.cn/article/3zzgo91r)、双曲三角函数。

泰勒展开公式：

$$f(x)=$$
$$\frac{f(x_0)}{0!}+\frac{f'(x_0)}{1!}(x-x_0)+\frac{f''(x_0)}{2!}(x-x_0)^2+\dots+\frac{f^{(n)}(x_0)}{n!}(x-x_0)^n+o((x-x_0)^n)$$
$$=[\sum_{i=0}^n\frac{f^{(i)}(x_0)}{i!}(x-x_0)^i]+o((x-x_0)^n)$$

双曲三角函数（这里只需要用到双曲正弦、余弦三角函数）：

$$\sinh(x)=\frac{e^x-e^{-x}}{2}$$
$$\cosh(x)=\frac{e^x+e^{-x}}{2}$$

这两个函数的性质：

$$\sinh^{(k)}(x)=\frac{e^x-(-1)^ke^{-x}}{2}$$
$$\cosh^{(k)}(x)=\frac{e^x+(-1)^ke^{-x}}{2}$$

---

我们先假设每张纸都相同时怎么做，构造生成函数：

$$R(x)=1+x+x^2+x^3+\dots=\frac{1}{1-x}$$
$$B(x)=1+x^2+x^4+x^6+\dots=\frac{1}{1-x^2}$$
$$Y(x)=x+x^3+x^5+x^7+\dots=\frac{x}{1-x^2}$$

乘起来就做完了，这很简单。

但如果每张纸有 $1\sim N$ 编号，这个时候答案需要乘以 $\frac{N!}{cR!cB!cY!}$，其中 $cR,cB,cY$ 分别表示三种颜色的出现次数。

可以把 $N!$ 除掉，最后求答案的时候再乘上去，构造生成函数如下：

$$R(x)=\frac{1}{0!}+\frac{x}{1!}+\frac{x^2}{2!}+\frac{x^3}{3!}+\dots$$
$$B(x)=\frac{1}{0!}+\frac{x^2}{2!}+\frac{x^4}{4!}+\frac{x^6}{6!}+\dots$$
$$Y(x)=\frac{x}{1!}+\frac{x^3}{3!}+\frac{x^5}{5!}+\frac{x^7}{7!}+\dots$$

熟悉泰勒展开的都知道，$R(x)=e^x$。

套用泰勒展开式，可以得到 $B(0)=1,B'(0)=0,B''(0)=1,B'''(0)=0,\dots$。也就是对 $B$ 求奇数次导，代入 $x=0$ 的结果是 $0$，偶数次导是 $1$。而 $\cosh(x)$ 正好满足这个条件，所以 $B(x)=\cosh(x)$。

同理，也可以得到 $Y(x)=\sinh(x)$。

将三个生成函数相乘，得到

$$ans(x)=R(x)B(x)Y(x)=\frac{e^{3x}-e^{-x}}{4}$$

对 $ans(x)$ 泰勒展开，得到

$$ans(x)=x+2x^2+7x^3+\dots+\frac{3^k+(-1)^{k+1}}{4}x^k+\dots$$

所以答案就是 $\frac{3^k+(-1)^{k+1}}{4}$。

---

### 题解 5：Solution：AT_fps_24_f 色紙

- 作者：Argon_Cube（UID 372983）
- 发布时间：2025-11-19 13:03
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/2fdoxv8z

根据 [EGF 的组合意义](https://atcoder.jp/contests/abc422/editorial/13841)，答案即为

$$\left[\frac{x^N}{N!}\right]e^x\sinh x\cosh x=\left[\frac{x^N}{N!}\right]\frac{e^{3x}-e^{-x}}{4}=\frac{3^N-(-1)^N}{4}$$

-----

我们考虑两个 EGF

$$F(x)=\sum_i \frac{f_ix^i}{i!},G(x)=\sum_i \frac{g_ix^i}{i!}$$

并记 $\left[\frac{x^i}{i!}\right]F(x)=f_i$。

它们的乘积 $H(x)=F(x)G(x)$ 的组合意义即为：

> 有一行 $N$ 个球，球有标号。你可以给每个球涂上黑色或白色。最后，如果有 $a$ 个白球，那么白球内部有 $f_a$ 种方案；有 $b$ 个黑球，那么黑球内部有 $g_b$ 种方案。$h_N$ 即为方案数。

这是因为，拆一下组合数，我们就可以发现 $h_n=\sum_{i+j=n}\binom nif_ig_j$ 和 $\frac{h_n}{n!}=\sum_{i}\frac{f_i}{i!}\frac{g_{n-i}}{(n-i)!}$ 这两个式子是一样的，前者即为组合意义，后者即为卷积。

于是 EGF 天然的适合处理序列计数问题。对于本题，三种颜色的 EGF 就分别为

$$R(x)=\sum_{i}\frac{x^i}{i!},B(x)=\sum_{i}\frac{x^{2i}}{(2i)!},Y(x)=\sum_{i}\frac{x^{2i+1}}{(2i+1)!}$$

将三个 EGF 乘起来就得到上面的结果。

---

### 题解 6：题解：AT_fps_24_f 色紙

- 作者：EricWan（UID 377873）
- 发布时间：2026-09-23 22:29
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/cp1hppf3

前置知识：$[1,1,1,1,\dots]$ 的 EGF 是 $e^x$，$[1,-1,1,-1,\dots]$ 的 EGF 是 $e^{-x}$。

脑袋一热发现 $[1,0,1,0,\dots]$ 的 EGF 恰好是 $\frac{e^x+e^{-x}}2$，$[0,1,0,1,\dots]$ 的 EGF 恰好是 $\frac{e^x-e^{-x}}2$。

这个题的相同颜色之间没有区别的合并就是合并每个颜色的 EGF。

红色可以任意取，$[1,1,1,1,\dots]$ 的 EGF 是 $e^x$。

蓝色只能选偶数，$[0,1,0,1,\dots]$ 的 EGF 是 $\frac{e^x-e^{-x}}2$

黄色只能选奇数，$[1,0,1,0,\dots]$ 的 EGF 是 $\frac{e^x+e^{-x}}2$。

把它们乘起来，展开括号变成若干 $ae^{bx}$ 的和的形式。

$$[\frac{x^n}{n!}]ae^{bx}=ab^n$$

所以就做完了。

最终答案是 $\frac{3^n-(-1)^n}4$，当然有更加简洁的通项公式：$\frac{3^n}4$ 的四舍五入。

代码：<https://atcoder.jp/contests/fps-24/submissions/79458483>。

---

### 题解 7：Solution 2：AT_fps_24_f 色紙

- 作者：Argon_Cube（UID 372983）
- 发布时间：2025-12-11 09:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qhh17e5k

原文 https://atcoder.jp/contests/fps-24/editorial/14569 。原文中 $3^N$ 应为笔误，应改为 $3^{N-1}$。

----

设 $N$ 张纸的答案为 $a_N$。考虑把前 $N-1$ 张纸随便涂色，此时如果有奇数张蓝纸、偶数张黄纸，那么最后一张纸怎么涂都不合法，否则最后一张纸的颜色就唯一确定了。显然不合法的方案数就是 $a_{N-1}$，于是 $a_0=0,a_{N}=3^{N-1}-a_{N-1}$，做等比数列求和就得到答案是 $a_N=\frac{3^N-(-1)^N}{4}$。

---

