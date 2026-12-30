# AT_abc412_f [ABC412F] Socks 4

- 难度：提高+/省选−（difficulty=5）
- 标签：数学, 贪心, 期望
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc412_f

## 题目描述

高桥君的抽屉里有 $N$ 种颜色的袜子，第 $i$ 种颜色的袜子有 $A_i$ 只。

高桥君一开始在抽屉外还持有一只颜色为 $C$ 的袜子。接下来，他会重复以下操作，直到满足结束条件为止：

- 从抽屉中等概率随机取出一只袜子。此时，如果抽屉外的两只袜子颜色相同，则操作结束。否则，从这两只袜子中选择一只放回抽屉。高桥君总是选择能使今后取袜子次数的期望值最小的那只袜子放回抽屉。

请计算操作结束前取袜子的次数的期望值，并对 $998244353$ 取模输出。

在本题的约束下，期望值一定存在且为有理数。设其最简分数表示为 $\frac{P}{Q}\ (Q>0)$，且 $Q \not\equiv 0 \pmod{998244353}$。因此，存在唯一的整数 $R$ 满足 $R \times Q \equiv P \pmod{998244353},\ 0 \leq R < 998244353$。本题要求输出该 $R$ 的值。

## 输入格式

输入为一行，格式如下：

> $N\ C\ A_1\ A_2\ \ldots\ A_N$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
3 2
3 1 2
```

### 样例输出 #1

```text
249561092
```

### 样例输入 #2

```text
8 4
4 1 6 2 5 1 7 3
```

### 样例输出 #2

```text
393623786
```

## 提示

## 限制条件

- $1 \leq N \leq 3 \times 10^5$
- $1 \leq C \leq N$
- $1 \leq A_i \leq 3000$
- 输入的所有值均为整数

## 样例解释 1

取袜子的次数的期望值为 $\frac{15}{4}$。

由 ChatGPT 4.1 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：AT_abc412_f 题解

- 作者：I_will_AKIOI（UID 565265）
- 发布时间：2025-06-29 00:04
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/9is3bzvn

被 E 硬控了，最终倒闭。

为了尽可能少操作，对于两只袜子 $x,y$，若 $a_x>a_y$，下一次抽到 $x$ 的概率更大，因此保留 $x$，否则保留 $y$。

由于 $a$ 没有被排序，所以先把抽屉外面颜色为 $c$ 的袜子也算进去，即 $a_c\leftarrow a_c+1$。然后对 $a$ 从小到大进行排序，重新分配袜子的颜色，显然这不会改变答案。这样 $a_x$ 和 $a_y$ 的关系就变成了 $x$ 和 $y$ 的关系。

设 $E(x)$ 表示当前持有袜子 $x$ 还需操作次数的期望，$m$ 表示抽屉里有的袜子数，即 $\displaystyle\sum_{i=1}^n a_i-1$。

接着考虑如何表示 $E(x)$。枚举抽到的袜子 $y$，会出现三种情况。

+ $x<y$，此时保留 $y$ 更优，还需操作 $\displaystyle \sum_{y=x+1}^n a_yE(y)$ 次。

+ $x=y$，直接结束，还需操作 $0$ 次。

+ $x>y$，保留 $x$ 更优，还需操作 $\displaystyle \sum_{y=1}^{x-1} a_yE(x)$ 次。

最后对上面三种情况取平均值，并且算上本次操作的贡献 $1$，得到如下等式。

$$\displaystyle E(x)=\frac{\sum_{y=1}^{x-1} a_yE(x)+\sum_{y=x+1}^n a_yE(y)}{m}+1$$

分数不好看，于是同乘 $m$，得。

$$\displaystyle mE(x)=\sum_{y=1}^{x-1} a_yE(x)+\sum_{y=x+1}^n a_yE(y)+m$$

由于两边都有 $E(x)$，直接求解类似递归，这不是我们想要的。因此移项，把 $E(x)$ 合并，就只有一个 $E(x)$ 了。

$$\displaystyle \Big(m-\sum_{y=1}^{x-1} a_y\Big)E(x)=\sum_{y=x+1}^n a_yE(y)+m$$

系数化一，得到 $E(x)$ 的表达式。

$$E(x)=\frac{\sum_{y=x+1}^n a_yE(y)+m}{m-\sum_{y=1}^{x-1} a_y}$$

接着注意到转移时枚举的 $y$ 始终大于 $x$。因此从大到小转移即可。求和符号的部分前缀和搞一搞就行，最后输出 $E(c)$，注意 $a$ 已经被排序过，因此要记录在原序列的编号。最终时间复杂度 $O(n\log n)$。

```cpp
#include<bits/stdc++.h>
#pragma GCC optimize("O3")
#define int long long
#define mod 998244353
#define N 300005
using namespace std;
int n,m,c,tot,E[N],b[N],vis[N];
pair<int,int>a[N];
int Pow(int x,int y)
{
	int res=1;
	while(y)
	{
		if(y&1) res=res*x%mod;
		x=x*x%mod;
		y>>=1;
 	}
	return res;
}
signed main()
{
	ios::sync_with_stdio(0);
	cin>>n>>c;
	for(int i=1;i<=n;i++) cin>>a[i].first,m+=a[i].first,a[i].second=i;
	a[c].first++;
	sort(a+1,a+n+1);
	for(int i=1;i<=n;i++) b[i]=b[i-1]+a[i].first,vis[a[i].second]=i;
	for(int i=n;i>=1;i--)
	{
		int sum=tot;
		sum=(sum+m)%mod;
		E[i]=sum*Pow(m-b[i-1],mod-2)%mod;
		tot=(tot+a[i].first*E[i]%mod);
	}
	cout<<E[vis[c]];
	return 0;
}
```

---

### 题解 2：题解：AT_abc412_f [ABC412F] Socks 4

- 作者：WuMin4（UID 766913）
- 发布时间：2025-06-29 23:44
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/kj3x3drc

## [\[ABC412F\] Socks 4](https://atcoder.jp/contests/abc412/tasks/abc412_f)

## 题意

抽屉里有 $n$ 种颜色的袜子，第 $i$ 种有 $a_i$ 个，同时你手上也有一种颜色的袜子。每次从抽屉里随机拿一只袜子，若该袜子颜色与手上的袜子相同则结束，否则选择一只放回。问最优策略时结束的期望操作次数为多少。

## 思路

期望 dp 入门题。

显然我们的最优策略是将颜色数量比较少的那一只袜子放回，这样可以保证有更大概率抽到同颜色的袜子。

于是将袜子按照数量从小到大排序。设 $f_i$ 表示手上拥有数量第 $i$ 少的袜子时结束的期望次数，$tot$ 表示总袜子数。

当我们摸到颜色比较少的袜子 $j$，即 $j<i$ 时，我们会保留手中的袜子。所以此时的期望即为 $\sum_{j=1}^{i-1} \frac{a_j}{tot}(f_i+1)$。

当我们摸到颜色比较多的袜子 $j$，即 $j>i$ 时，我们会保留新的袜子，所以此时期望为 $\sum_{j=i+1}^{n} \frac{a_j}{tot}(f_j+1)$。

最后别忘了加上选中自己手上颜色袜子的概率。因为你手上已经有了一只这种颜色的袜子，所以袜子数量要减 $1$。

最后得出的 dp 方程即为：

$$
f_i=\sum_{j=1}^{i-1} \frac{a_j}{tot}(f_i+1)+\sum_{j=i+1}^{n} \frac{a_j}{tot}(f_j+1)+\frac{a_i-1}{tot}
$$

将 $f_i$ 移项，除掉系数便可以得出最终的 dp 方程：

$$
f_i=\frac{\sum_{j=1}^{i-1} \frac{a_j}{tot}+\sum_{j=i+1}^{n} \frac{a_j}{tot}(f_j+1)+\frac{a_i-1}{tot}}{1-\sum_{j=1}^{i-1} \frac{a_j}{tot}}
$$

可以证明，当 $a_i$ 相等时，所对应的 $f_i$ 总是相同的，所以不用特意考虑相等情况。

于是我们提前预处理出 $a_i$ 的前缀和，并从后往前计算 $f_i$。当 $j$ 对应的袜子数量为初始颜色数量时，$f_j$ 即为最终答案。

注意我们手中开始还有一只袜子，计算前要先把这只袜子加上。

## 代码

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int md=998244353;
int fpow(int x,int y,int p){
	int res=1,t=x;
	while(y){
		if(y&1) res=(res*t)%p;
		t=(t*t)%p,y>>=1;
	}
	return res;
}
int n,C,a[300005],b[300005],f[300005],tot;
signed main() {
	ios::sync_with_stdio(false);
	cin.tie(nullptr),cout.tie(nullptr);
	cin>>n>>C;
	for(int i=1;i<=n;i++)
		cin>>a[i],tot+=a[i];
	a[C]++,C=a[C];
	sort(a+1,a+1+n);
	for(int i=1;i<=n;i++)
		b[i]=a[i]+b[i-1];
	int inv=fpow(tot,md-2,md);
	int tt=0;
	for(int i=n;i>=1;i--){
		f[i]=(b[i-1]*inv%md+(a[i]-1)*inv%md+tt)%md*fpow(((1-b[i-1]*inv%md)%md+md)%md,md-2,md)%md;
		tt=(tt+a[i]*inv%md*(f[i]+1)%md)%md;
		if(a[i]==C){
			cout<<f[i]<<endl;
			return 0;
		}
	}
	return 0;
}
```

---

### 题解 3：ABC412F 题解

- 作者：zhangbo1000（UID 760291）
- 发布时间：2025-06-30 13:26
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/az6439b4

首先你得读明白题：颜色为 $C$ 的袜子已经拿出来一只了，也就是说颜色为 $C$ 的袜子有 $A_C+1$ 只。

考虑人的行为：为了使拿袜子的期望次数最小，策略显然是每次留下数量较多的袜子。

不妨先把 $A$ 从小到大排序，然后考虑 dp 方式：设 $f_i$ 表示从第 $i$ 种颜色开始拿的期望次数，$p_i=\frac{A_i}{\sum_{i=1}^NA_i-1}$（即手上没有颜色为 $i$ 的袜子时拿到 $i$ 的概率），那么：

$$f_i=1+\sum_{j=1}^{i-1}p_jf_i+\sum_{j=i+1}^{N}p_jf_j$$

即：

$$f_i=\frac{1+\sum_{j=i+1}^{N}p_jf_j}{1-\sum_{j=1}^{i-1}p_j}$$

解释：每次操作会拿一次（加上 $1$），有 $\sum_{j=1}^{i-1}p_j$ 概率拿到数量比当前少的（期望仍为 $f_i$），$p_j(j>i)$ 的概率拿到袜子 $j$，此时因为其数量多而保留，期望为 $f_j$。

通过预处理 $p_i$ 和 $1-\sum_{j=1}^ip_j$ 的逆元，可以倒序 $O(N)$ 计算。

如果不想写 $O(N)$ 求逆元，那么就是 $O(N\log P)$，也完全能过。

[代码和评测记录。](https://atcoder.jp/contests/abc412/submissions/67196089)

---

### 题解 4：题解：AT_abc412_f [ABC412F] Socks 4

- 作者：CatFromMars（UID 350270）
- 发布时间：2025-12-15 19:59
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/q1jjz42z

noip 过后进行康复训练，挺简单的小诈骗期望题。但是 vp 时被 G 击杀了。

格外注意**使今后取袜子次数的期望值最小的那只袜子**这个条件，也就是说我们会保留 $A_i$ 尽可能大的那个袜子，这是很重要的信息。对于 $A_i$ 相同的袜子等价，所以我们不用额外考虑。于是默认 $A_1\le A_2 \le \dots \le A_n$，设当前拿着袜子 $i$，设 $S = \sum\limits_{i = 1}^n A_i - 1$，令 $f[i]$ 为目前拿着袜子 $i$ 的期望步数。那么期望步数就有：

$$f[i] = \sum\limits_{j = 1}^{i - 1}\dfrac{A_j}{S - 1}(f[i] + 1) + \sum\limits_{j = i + 1}^n \dfrac{A_j}{S - 1}(f[j] + 1)$$

移项，得到：

$$(1 - \dfrac{\sum_{j = 1}^{i - 1}A_j}{S - 1})f[i] = \dfrac{\sum_{j = 1}^{i - 1}A_j}{S - 1} + \sum\limits_{j = i + 1}^n \dfrac{A_j}{S - 1}(f[j] + 1)$$

做一个前缀和即可。

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 3e5;
const int Mod = 998244353;
int a[N + 10], n, m, qz[N + 10], f[N + 10];
int qpow(int n, int m) {
	int res = 1;
	while(m) {
		if(m & 1) res = 1ll * res * n % Mod;
		n = 1ll * n * n % Mod;
		m >>= 1;
	}
	return res;
}
void upd(int &x, int y) {
	x = ((x + y >= Mod) ? (x + y - Mod) : (x + y));
}
struct node {
	int ind, val;
	bool operator < (const node &other) const {
		return val < other.val;
	}
} Q[N + 10];
int main() {
	ios::sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	cin >> n >> m;
	for(int i = 1; i <= n; i++)
		cin >> Q[i].val, Q[i].ind = i;
	Q[m].val++;
	sort(Q + 1, Q + n + 1);
	int lim = 0;
	for(int i = 1; i <= n; i++)
		if(Q[i].ind == m) {
			lim = i;
			break;
		}

	qz[0] = 0;
	for(int i = 1; i <= n; i++) qz[i] = (qz[i - 1] + Q[i].val) % Mod;
	int invs = qpow((qz[n] + Mod - 1) % Mod, Mod - 2);

	int tmp = 0;
	for(int i = n; i >= lim; i--) {
		int t1 = (1 - 1ll * qz[i - 1] * invs % Mod + Mod) % Mod;
		int t2 = (1ll * qz[i - 1] * invs % Mod + tmp) % Mod;
		f[i] = 1ll * t2 * qpow(t1, Mod - 2) % Mod;
		upd(tmp, 1ll * Q[i].val * invs % Mod * (f[i] + 1) % Mod);
	}
	cout << (f[lim] + 1) % Mod << '\n';//这个 + 1 是最开始选袜子那一下
}
```

---

### 题解 5：题解：AT_abc412_f [ABC412F] Socks 4

- 作者：lzdll（UID 925129）
- 发布时间：2025-08-23 22:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4er7apde

## 前言
闲的没事 VP 一下，然后直接被插件的翻译硬控。

请注意：
> 高桥君一开始在抽屉外**还**持有一只颜色为 $C$ 的袜子。

而并非是：
> 最初，高桥把一只颜色为 $C$ 的袜子**放在抽屉外面**。

估计那天晚上好多人因此遗憾离场。
## 思路

首先我们手模一下样例一。可以发现，如果我们又取出了一只袜子，因为我们要最小化次数，所以如果新的这只在抽屉里的总数更多的话，就保留这一只，把原来的放回去。否则就保留原来的。这里使用 $f_A$，$f_B$，$f_C$ 分别表示现在有一只颜色编号为 $1$，$2$，$3$ 的袜子在外边，所需的最小次数。

首先如果是 $1$ 号在外边，因为 $1$ 号比较多，所以我们摸到别的，要保留 $1$ 号，摸到 $1$ 号则直接结束。可以得到 $f_A=\dfrac{2}{3}f_A+1$，$f_A=3$。

然后 $2$ 号 $3$ 号个数相等，所以可以一块考虑。以 $2$ 号为例，如果摸到 $3$ 号，则换不换都一样，如果摸到 $1$ 号一定换，摸到 $2$ 号直接结束，所以有 $f_B=\dfrac{1}{2}f_A+\dfrac{1}{3}f_B+1$，得到 $f_B=\dfrac{15}{4}$。同理 $f_C=\dfrac{15}{4}$。

到这里，思路就比较清晰了。我们可以先按照 $a_i$ 从大到小排序，然后依次解出 $f_{a_i}$ 即可，$f_{a_i}$ 表示数量为 $a_i$ 的袜子在外边，期望次数是多少。首先我们设计 $pre$ 为 $\sum \dfrac{a_if_{a{i}}}{s-1}$，表示取到前面的期望次数，其中 $s$ 表示袜子总数。注意 $sa$ 并不包括自己。然后后面的数量少的袜子是直接放回，所以记录一个前缀和 $sa$ 表示到现在为止取了多少，剩下的就是 $s-sa$ 只袜子。整理一下，可以得到 $f_{a_i}=pre+\dfrac{s-sa}{s-1}f_{a_i}+1$，移项并化简得到 $f_{a_i}=(pre+1)\times \dfrac{sa-1}{s-1}$。然后就做完了。

注意 $f$ 数组大小为 $3000$，不要开小了。

[提交记录](https://atcoder.jp/contests/abc412/submissions/68716330)。

---

### 题解 6：AT_abc412_f [ABC412F] Socks 4

- 作者：Departure_（UID 544520）
- 发布时间：2025-07-06 13:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jweof95y

不难发现，一定不会换成相同颜色数量更少的袜子，将袜子按数量降序排序后，设当前袜子为 $i$ 时结束游戏期望步数为 $f(i)$，有
$$
f(i)=\sum_{j=1}^{i-1} p_jf(j)+f(i)\sum_{j=i+1}^{n} p_j+1
$$
整理得
$$
f(i)=\frac{\displaystyle\sum_{j=1}^{i-1} p_jf(j)+1}{\displaystyle\sum_{j=1}^{i-1}p_j+q_i}
$$
分母有一项 $q_i$ 而不是 $p_i$，因当前拿着一个 $i$ 色袜子，能随到的只有剩下的 $a_i-1$ 个，故 $p_i=\dfrac{a_i}{tot},q_i=\dfrac{a_i-1}{tot}$。

求最后的答案时
- 若袜子颜色不同而相同颜色数量相等，只用取第一个。
- 要将转移方程中的 $q_i$ 改为 $p_i$，因为初始时我们有一个多余的该颜色袜子。

```cpp
inline void main(){
    cin >> n >> c;
    rep(i, 1, n) cin >> a[i], tot += a[i];
    c = a[c];
    tot = fpw(tot, P-2);
    sort(RNG(a, 1, n));
    int ms = 1, ps = 0;
    REP(i, n, 1){
        int p = 1ll * a[i] * tot % P, q = 1ll * (a[i]-1) * tot % P;
        if( a[i] == c ) cout << 1ll * ms * fpw(ps + p, P-2) % P, exit(0);
        f[i] = 1ll * ms * fpw(ps + q, P-2) % P;
        ms = ( ms + 1ll * p * f[i] ) % P;
        ps = ( ps + p ) % P;
    }
}
```

---

