# AT_code_festival_morning_med_c eject

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_code_festival_morning_med_c

## 题目描述

独自生活的 amylase 回到家时，发现夏天的房间非常闷热。为了让回家时房间已经变凉，amylase 想在家外就把空调打开。

于是，他制作了一个装置：将空调的开关放在电脑 CD 托盘前面，每次打开或关闭 CD 托盘时就会按下开关。这样，通过远程操作 CD 托盘的开合，就可以远程切换空调的开关状态。

这个空调开关初始状态为 OFF，每按一次开关，空调的状态会在 OFF 和 ON 之间切换。

然而，amylase 手很笨（小学美术手工只拿了 1 分），所以每次开合 CD 托盘时，只有概率 $p$ 能成功按下开关。

于是，amylase 一口气开合了 $n$ 次 CD 托盘。

请计算，最终空调处于 ON 状态的概率。

## 输入格式

输入如下格式：

> $p$ $n$

- 第 $1$ 行包含一个表示按下开关概率的小数 $p$（$0 \leq p \leq 1$）和一个表示 CD 托盘开合次数的整数 $n$（$1 \leq n \leq 10^{18}$）。
- $p$ 最多保留到小数点后第 $10$ 位。

## 输出格式

输出最终空调处于 ON 状态的概率，输出一行。

只要绝对误差或相对误差至少有一项不超过 $10^{-6}$ 即视为正确。

最后需换行，不得输出多余字符或空行。

## 样例

### 样例输入 #1

```text
0.3 1
```

### 样例输出 #1

```text
0.3
```

### 样例输入 #2

```text
0.0000000001 10000000000
```

### 样例输出 #2

```text
0.432332358362
```

## 提示

### 样例解释 2

请注意极端输入情况下的精度问题。

由 ChatGPT 4.1 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：题解：AT_code_festival_morning_med_c eject

- 作者：Ryan_Adam（UID 538159）
- 发布时间：2024-12-14 11:11
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/cu8o00xl

## 题解：AT_code_festival_morning_med_c eject
最优解祭。
### Tag
数学，递推。
### Solution
考虑先构造一下 $\text{dp}$ 式子。

我们设 $f_i$ 为按 $i$ 次开关灯为亮的概率，则显然有：
$$f_i=f_{i-1}\times(1-p)+(1-f_{i-1})\times p$$
化简后得到：
$$f_i=p+f_{i-1}\times(1-2p)$$

对于一个数列 $a$，如果我们知道了它满足 $a_n=k\times a_{n-1}+t$，可以构造一个数 $\lambda$ 使得 $a_n+\lambda=k(a_{n-1}+\lambda)$，设 $b_n=a_{n}+\lambda$，显然数列 $b$ 是等比数列，公比为 $k$，$b_n=\lambda$，所以 $b_n=\lambda\times k^{n}$，所以 $a_n=\lambda\times k^{n}-\lambda$。

下面考虑 $\lambda$ 怎么构造。因为 $a_n+\lambda=k(a_{n-1}+\lambda)$，化简得 $a_n=ka_{n-1}+(k-1)\lambda$，而 $a_n=ka_{n-1}+t$，所以 $(k-1)\lambda=t$，$\lambda=\dfrac{t}{k-1}$。

接下来回到原题，发现形式是一模一样的，$k$ 即为 $1-2p$，$t$ 即为 $p$，所以：
$$\lambda=\dfrac{p}{(1-2p)-1}=-\dfrac{1}{2}$$
套刚才推的式子得到：
$$a_n=-\dfrac{1}{2}(1-2p)^n+\dfrac{1}{2}$$
直接快速幂计算即可，复杂度 $\mathcal{O(\log n)}$。
### Code
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
double p;
int n;

double qpow(double a,int b)
{
    double res=1;
    for(;b;b>>=1)
    {
        if(b&1)res*=a;
        a*=a;
    }
    return res;
}

signed main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cin>>p>>n;
    cout<<setprecision(10)<<-0.5*qpow(1-2*p,n)+0.5<<endl;
    return 0;
}
```

---

### 题解 2：Atcoder_eject 题解

- 作者：chroneZ（UID 710100）
- 发布时间：2022-11-06 01:29
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/at4jhpep

## 形式化题意

有一个初始状态为 OFF 的开关（开关状态有 OFF/ON 两种），每次操作有 $p$ 的概率改变开关状态，求 $n$ 次操作后开关状态为 ON 的概率。

$n,p$ 为给定常数，其中 $1\leq n \leq 10^{18}$，**小数** $p\in [0,1]$。

## Sol

很容易想到一种 $dp$，设 $dp_{i,0/1}$ 表示进行了 $i$ 次操作后开关状态为关/开的概率。

分类第 $i$ 次操作有没有改变开关状态，则转移是显然的：

- $dp_{i,0}=dp_{i-1,1}\times p + dp_{i-1,0}\times (1-p)$

- $dp_{i,1}=dp_{i-1,0}\times p + dp_{i-1,1}\times (1-p)$

当然由于 $dp_{i,0}+dp_{i,1}$ 必定为 $1$，所以这里 $0/1$ 这一维可以省去。

重新定义 $dp_i$ 表示进行了 $i$ 次操作后开关状态为开的概率。

由上述推导可知 $dp_i=(1-dp_{i-1})\times p + dp_{i-1}\times (1-p)=(1-2p)dp_{i-1}+p$ 

直接转移是 $O(n)$ 的，但是我们观察上面那个式子，这不就是我们熟悉的 $a_n=ka_{n-1}+b$ 的数列通项嘛！

最终得到 $dp_n=\dfrac{1-(1-2p)^n}{2}$，直接计算即可。

```cpp
long double t=pow(1-2*p,n);
cout<<setprecision(15)<<fixed<<(1-t)/2;
```

---

### 题解 3：题解：AT_code_festival_morning_med_c eject

- 作者：AzusidNya（UID 61158）
- 发布时间：2024-07-24 16:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1nabh6q0

#### AT_code_festival_morning_med_c

随机跳题跳到的。认为是显然没有蓝的简单概率题。

设 $p_i$ 表示经过了 $i$ 次操作后灯是开的的概率，初始值 $p_0 = 0$。

考虑怎么转移。要在第 $i$ 次操作后灯是开的，那么在第 $i - 1$ 次操作后如果灯是关的一定要通过这次操作以 $P$ 的概率把灯打开，否则就要以 $(1 - P)$ 的概率不改变灯的状态。

然后就可以写出递推式并进行一个简单的化简。
$$
\begin {aligned}
p_i &= P(1 - p_{i - 1}) + (1 - P)p_{i - 1}\\
&= (1 - 2P)p_{i - 1} + P
\end {aligned}
$$
注意到递推式的形式是 $f(n) = af(n - 1) + b$，这种递推式可以用待定系数法解出通项。可以设 $f(n) = Aa^n + B$ 然后待定系数，将 $Aa^n + B$ 代入 $f(0), f(1)$ 中就可以解出递推式了，求解比较工业化。

这里 $a = (1 - 2P), b = P, f(0) = 0, f(1) = P$，直接待定系数。

解得 $A = -\frac 12, B = \frac 12$，代入原递推式得到：
$$
p_i = \frac{1 - (1 - 2P) ^ i}{2}
$$
直接用 pow 算就行了。

```cpp
#include<iostream>
#include<fstream>
#include<algorithm>
#include<vector>
#include<cmath>
#define int long long
using namespace std;
namespace azus{
	int n;
	long double u;
	int main(){
		cin >> u >> n;
		long double ql = pow(1.0 - 2.0 * u, n);
		cout.precision(10);
		cout << 0.5 * (1.0 - ql);
		return 0;
	}
}
signed main(){
	//ios::sync_with_stdio(0);
	//cin.tie(0), cout.tie(0);
	int T = 1;
	while(T --)
		azus::main();
	return 0;
}
```

---

### 题解 4：eject 分治 C++ 题解

- 作者：StayAlone（UID 409236）
- 发布时间：2023-04-27 17:22
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/dyqzbsat

考虑分治。设 $solve(n)$ 表示 $n$ 次操作后，使得灯的状态反转的概率。

设 $p_1 = solve(\lfloor \frac{n}{2}\rfloor),p_2=1-p_1$。

- 当 $n$ 为偶数时，分成长度均为 $\frac{n}{2}$ 的两段：$[1,\frac{n}{2}]$ 和 $[\frac{n}{2}+1,n]$。要么第一段状态反转且第二段状态不反转，要么第一段状态不反转且第二段状态反转。这两种情况的概率都是 $p_1\times p_2$，所以答案就是 $2\times p_1\times p_2$；
- 当 $n$ 为奇数时，分成三段：$[1,\lfloor\frac{n}{2}\rfloor]$，$[\lfloor\frac{n}{2}\rfloor+1,n-1]$ 和 $[n,n]$，长度分别为 $\lfloor\frac{n}{2}\rfloor$，$\lfloor\frac{n}{2}\rfloor$ 和 $1$。想要状态反转，有这些情况：反转，不反转，不反转；不反转，反转，反转；不反转，不反转，反转；反转，反转，反转。其中第一种情况和第二种情况的答案都是 $p_1\times p_2\times (1-p)$，第三种情况的答案是 $p_2\times p_2\times p$，第四种情况的答案是 $p_1\times p_1\times p$。最终答案就是 $2\times p_1\times p_2\times (1-p) + p_2\times p_2\times p + p_1\times p_1\times p$。

边界显然是 $n=1$ 时，答案为 $p$。

时间复杂度 $\mathcal O(\log n)$。

[AC code record](https://www.luogu.com.cn/record/108770777)

```cpp
typedef long double ldb;
ldb p; ll n;

il ldb solve(ll n) {
	if (n == 1) return p;
	ldb p1 = solve(n / 2), p2 = 1 - p1;
	if (n & 1)
		return p1 * p2 * (1 - p) * 2 + p2 * p2 * p + p1 * p1 * p;
	return p1 * p2 * 2;
}

int main() {
	scanf("%Lf%lld", &p, &n);
	printf("%.15Lf", solve(n));
	rout;
}
```

---

