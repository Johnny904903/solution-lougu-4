# AT_abc286_f [ABC286F] Guess The Number 2

- 难度：提高+/省选−（difficulty=5）
- 标签：数论, 中国剩余定理 CRT
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc286_f

## 题目描述

[problemUrl]: https://atcoder.jp/contests/abc286/tasks/abc286_f

本题为**交互题**（你的程序将与评测程序通过标准输入输出进行交互）。

你和评测程序将按照以下步骤进行操作。操作分为阶段 $1$ 和阶段 $2$，首先进行阶段 $1$，紧接着进行阶段 $2$。

（阶段 $1$）

- 评测程序会选择一个 $1$ 到 $10^9$ 之间的整数 $N$，该整数对你是隐藏的。
- 你需要输出一个 $1$ 到 $110$ 之间的整数 $M$。
- 然后你需要输出一个长度为 $M$ 的整数序列 $A=(A_1,A_2,\ldots,A_M)$，其中每个 $A_i$ 满足 $1 \leq A_i \leq M$。

（阶段 $2$）

- 评测程序会给你一个长度为 $M$ 的整数序列 $B=(B_1,B_2,\ldots,B_M)$。其中 $B_i = f^N(i)$。$f(i)$ 对于 $1 \leq i \leq M$ 定义为 $f(i)=A_i$，$f^N(i)$ 表示对 $i$ 反复应用 $f$ 共 $N$ 次后得到的整数。
- 你需要根据 $B$ 的信息，确定评测程序选择的整数 $N$，并输出 $N$。

完成上述步骤后，程序应立即结束，才算作正确解答。

## 输入格式

本题为交互题（你的程序将与评测程序通过标准输入输出进行交互）。

（阶段 $1$）

- 首先，输出一个 $1$ 到 $110$ 之间的整数 $M$，输出后请换行。

> $M$

- 然后，输出一个由空格分隔的、每个元素在 $1$ 到 $M$ 之间的长度为 $M$ 的整数序列 $A=(A_1,A_2,\ldots,A_M)$，输出后请换行。

> $A_1$ $A_2$ $\ldots$ $A_M$

（阶段 $2$）

- 输入一个长度为 $M$ 的整数序列 $B=(B_1,B_2,\ldots,B_M)$。

> $B_1$ $B_2$ $\ldots$ $B_M$

- 你需要求出整数 $N$，并输出 $N$，输出后请换行。

> $N$

如果输出不合法，评测程序会输出 `-1`。此时，提交已经被判为不正确，评测程序会立即结束，你的程序也应立即退出。

## 输出格式

见上文输入格式。

## 提示

### 限制

- $N$ 是 $1$ 到 $10^9$ 之间的整数。

### 注意事项

- **每次输出后都要在末尾加上换行，并及时刷新标准输出。否则可能会因输出缓冲导致 TLE。**
- **如果在交互过程中输出不合法，或程序中途退出，评测结果不确定。**
- 输出答案后（或收到 `-1` 后）应立即正常退出程序，否则评测结果不确定。
- 特别注意，额外的换行也会被视为格式错误输出。

### 输入输出样例

以下是 $N=2$ 时的输入输出示例。

|输入 |输出 |说明|
|:---:|:---:|:---:|
|||评测程序选择了 $N=2$。$N$ 对你是隐藏的。|
||`4`|你输出 $M$。
||`2 3 4 4`|你输出 $A=(2,3,4,4)$。|
|`3 4 4 4`||   由于 $f^2(1)=3, f^2(2)=4, f^2(3)=4, f^2(4)=4$，评测程序会给你 $B=(3,4,4,4)$。|
||`2`| 你根据 $B$ 推断出 $N=2$，输出 $N$ 并正常结束程序。

由 ChatGPT 4.1 翻译

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：题解：AT_abc286_f [ABC286F] Guess The Number 2

- 作者：__Deng_Rui_Song__（UID 854987）
- 发布时间：2026-02-06 11:57
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/tutsq5vm

# presafe
自己想出来的，纪念一下
# problem
[题目传送门](/problem/AT_abc286_f)
# solution
简述一下我的思考过程：
## part 1
看到 $f^N(i)$ 这个函数，回想之前做过的[题](/problem/P5151)，立马想到了置换，顺藤摸瓜想到了构造排列以形成置换环。

::::info[什么是置换]
### 定义

说简单点，就是将一个排列映射成另一个排列的规则，一般写成这样：

$$
\begin{pmatrix}
 p1 \\
 p2 \\
\end{pmatrix}
$$

例如：

$$
\begin{pmatrix}
 1\ 3\ 2 \\
 3\ 2\ 1 \\
\end{pmatrix}
$$

那么这个规则就是把 $1$ 变成 $3$，把 $3$ 变成 $2$，把 $2$ 变成 $1$。

### 置换环

如果你把置换的上下两个排列连边，就会变成这样：![](https://cdn.luogu.com.cn/upload/image_hosting/oryajw7o.png)对于图中的环，我们就叫它**置换环**。
::::
## part 2
有了思路后，我没有去想怎么构造，而是去想假设构造出来后应该怎么做。

构造出来后，题目会给我操作后的数组，那么可以对于每一个置换环，求出 $N$ 在这个置换环内转了多少次，进而得到多个同余方程。

::::info[更形象的说法]
假设有个置换环长度为 $4$，他转悠了一圈后一个数从位置 $1$ 转到了位置 $3$，那么可以得出 $N\equiv3-1+1\pmod{4}$
::::
## part 3
我们得到多个同余方程，把它们写出来：
$$
\begin{cases}
N\equiv a_1\pmod{b_1}\\
N\equiv a_2\pmod{b_2}\\
...\\
N\equiv a_n\pmod{b_n}
\end{cases}
$$
这类式子一看就是老 CRT 了，直接求出最小整数解 $N$。

::::info[什么是 CRT]
敲[这里](https://oi-wiki.org/math/number-theory/crt/)就可以了。
::::
# part 4
接下来唯一的问题就是怎么构造，我们发现构造的序列要满足下面三个条件：
$$
\begin{cases}
\sum_{i=1}^nb_i\le110\\
\prod_{i=1}^nb_i\ge 10^9\\
\forall1\le i<n\ b_i\perp b_{i+1}
\end{cases}
$$
::::info[原因]
如果不满足第一个条件就不符合题意；如果不满足第二个条件就会有多个解，不能确定是哪一个；如果不满足第三个条件，就做不了 CRT，~~exCRT走开！~~
::::
为了满足第三个条件，我们可以构造前几个质数：

`2`

我加！

`2 3`

我再加！

`2 3 5`

……

`2 3 5 7 11 13 17 19 23`

好了！不能再加了，不然就超过 $110$ 了。当前的和为 $100$，让我们计算一下他们的乘积：
![](https://cdn.luogu.com.cn/upload/image_hosting/4yxipbcr.png)

太可恶了！差得还挺远，现在我们只能再塞下 $10$ 的数字了，而我们不能再加数字了（不然就会不满足第三个条件），那咋整？修改呗！

考虑将较小的质数平方一下：

我平方！

`4 3 5 7 11 13 17 19 23`

我再平方！

`4 9 5 7 11 13 17 19 23`

好了，不能再平方了！不然就超 $110$ 了，当前的和为 $108$，来计算一下他们的乘积：
![](https://cdn.luogu.com.cn/upload/image_hosting/muxqfgaq.png)

嗯！这下可以了，完结，撒花！
# code
[record](https://atcoder.jp/contests/abc286/submissions/73019605)

---

### 题解 2：题解：AT_abc286_f [ABC286F] Guess The Number 2

- 作者：ZHR100102（UID 947153）
- 发布时间：2026-01-10 18:31
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/pa9zrbqk

[Blog](https://www.cnblogs.com/zhr0102/p/19307627)

序列的迭代显然可以转化为图论问题考虑，那么题意被转化为构造一个 $110$ 个点的内向基环树森林，然后给定从每个点开始跳 $n$ 步抵达的终点，求出 $n$ 的值。

套路地从环的角度入手，假设每个弱连通块都是环，那么得知跳跃的终点后，相当于可以对每个弱连通块列出一个线性同余方程，如果使得所有模数的 $\operatorname{lcm} \ge 10^9$，那么就可以算出 $n$ 的值了，因为在模数的 $\operatorname{lcm}$ 内线性同余方程组的解具有唯一性。

如何找出这样的一组构造呢？感性理解可行的方案很少，于是考虑写一个暴搜：

```cpp
#include <bits/stdc++.h>
#define fi first
#define se second
#define eb(x) emplace_back(x)
#define pb(x) push_back(x)
#define lc(x) (tr[x].ls)
#define rc(x) (tr[x].rs)
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
typedef long double ldb;
typedef __int128 i128;
using pi = pair<int, int>;
const int M = 110, N = 205;
const ll LMT = 1000000000;
ll gcd(ll a, ll b)
{
    if(b == 0) return a;
    return gcd(b, a % b);
}
ll lcm(ll a, ll b)
{
    return a / gcd(a, b) * b;
}
ll cnt, a[N];
void dfs(ll now, ll sm, ll prod)
{
    if(sm > M) return;
    if(prod >= LMT)
    {
        for(int i = 1; i <= cnt; i++) cout << a[i] << " ";
        exit(0);
    }
    for(int i = now; i <= M; i++)
    {
        if(sm + i > M) return;
        if(lcm(i, prod) == prod) continue;
        a[++cnt] = i;
        dfs(i + 1, sm + i, lcm(i, prod));
        cnt--;
    }
}
int main()
{
    //freopen("sample.in", "r", stdin);
    //freopen("sample.out", "w", stdout);
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    dfs(2, 0, 1);
    return 0;
}
```

容易发现 $2, 4, 5, 7, 9, 11, 13, 17, 19, 23$ 是一组合法的构造，于是分别构造出这些长度的环，拿到结果之后使用 exCRT 算法求解即可。时间复杂度 $O(n\log n)$，其中 $n = 10$。


```cpp
#include <bits/stdc++.h>
#define fi first
#define se second
#define eb(x) emplace_back(x)
#define pb(x) push_back(x)
#define lc(x) (tr[x].ls)
#define rc(x) (tr[x].rs)
using namespace std;
typedef long long ll;
typedef unsigned long long ull;
typedef long double ldb;
typedef __int128 i128;
using pi = pair<int, int>;
const int N = 205;
ll exgcd(ll a, ll b, ll &x, ll &y)
{
    if(b == 0)
    {
        x = 1; y = 0;
        return a;
    }
    ll xi, yi, di;
    di = exgcd(b, a % b, xi, yi);
    x = yi;
    y = xi - (a / b) * yi;
    return di;
}
ll EXCRT(ll m[], ll r[])
{
    ll m1 = m[1], r1 = r[1], m2, r2;
    for(int i = 2; i <= 10; i++)
    {
        m2 = m[i], r2 = r[i];
        ll p, q;
        ll d = exgcd(m1, m2, p, q);
        p = p * ((r2 - r1) / d);
        ll ft = m2 / d;
        p = (p % ft + ft) % ft;
        r1 = r1 + m1 * p;
        m1 = m1 / d * m2;
    }
    return r1;
}
ll b[N] = {0, 2, 4, 5, 7, 9, 11, 13, 17, 19, 23};
ll a[N], c[N];
ll m[N], r[N];
int main()
{
    //freopen("sample.in", "r", stdin);
    //freopen("sample.out", "w", stdout);
    ios::sync_with_stdio(0);
    cin.tie(0);
    cout.tie(0);
    cout << 110 << endl;
    int now = 1;
    for(int i = 1; i <= 10; i++)
    {
        for(int j = now; j < now + b[i] - 1; j++)
            a[j] = j + 1;
        a[now + b[i] - 1] = now;
        now += b[i];
    }
    for(int i = 1; i <= 110; i++) cout << a[i] << " ";
    cout << endl;
    for(int i = 1; i <= 110; i++) cin >> c[i];
    now = 1;
    for(int i = 1; i <= 10; i++)
    {
        m[i] = b[i];
        r[i] = c[now] - now;
        now += b[i];
    }
    cout << EXCRT(m, r) << endl;
    return 0;
}
```

---

### 题解 3：ABC286F Sol

- 作者：CarroT1212（UID 319803）
- 发布时间：2023-01-24 20:33
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/60ues3z0

### 题目大意

这是一道交互题。

首先系统会随机选定一个整数 $N\,(1 \le N \le 10^9)$ 但不公布。

你需要输出一个整数 $M\,(1 \le M \le 110)$ 和一个长度为 $M$ 的整数序列 $A\,(1 \le A_i \le M)$。

接着系统会生成一个长度为 $M$ 的序列 $B$，其中 $B_i=i$。对于每个整数 $i\,(1 \le i \le M)$，系统会反复执行“将 $B_i$ 替换为 $A_{B_i}$”的操作 $N$ 次。操作全部完成后，给定 $B$，请你根据 $B$ 求出 $N$。

--------

### 解法分析

首先可以发现，若 $A$ 为一段 $1\sim M$ 的升序排列，将其循环移位一位得到 $A=\{2,3,\cdots,M,1\}$ 后，$N\bmod M=B_1-1$。

同理，若 $A$ 由 $K$ 个这样的循环移位后的升序排列组成，设 $C_1,C_2,\cdots,C_K$ 分别为这些排列的长度（此时 $A=\{2,3\cdots,C_1,1,C_1+2,C_1+3,\cdots,C_1+C_2,C_1+1,\cdots,C_1+C_2+\cdots+C_{K-1}+2,\cdots,C_1+C_2+\cdots+C_K,C_1+C_2+\cdots+C_{K-1}+1\}$），则有 $N \bmod C_1=B_1-1,\ N \bmod C_2=B_{C_1+1}-(C_1+1),\ \cdots,\ N \bmod C_K=B_{C_1+C_2+\cdots+C_{K-1}+1}-(C_1+C_2+\cdots+C_{K-1}+1)$。也就是说，我们可以知道 $N$ 对若干个整数取模的值。

那根据这些，能否通过构造合适的 $C$ 来求出 $N$ 呢？

中国剩余定理点了个赞。（[不会的快去学！](https://www.luogu.com.cn/problem/solution/P1495))

可以使用中国剩余定理求解的问题需要满足所有除数两两互质，于是考虑令 $C=\{2,3,5,7,\cdots\}$，只要 $C$ 内所有元素之积不小于 $10^9$ 就可以保证 $N$ 有唯一解。不过有一个问题，题目要求 $M\le 110$，但是 $2+3+5+7+11+13+17+19+23+29=129>110$，已经不满足条件了，而 $2 \times 3 \times 5 \times 7 \times 11 \times 13 \times 17 \times 19 \times 23=223092870<10^9$，不够，没法确定 $N$。那为了让这个乘积尽量大，我们可以给前面两位 $2,3$ 平个方得到 $4,9$，这时总和为 $108$，而且 $4 \times 9 \times 5 \times 7 \times 11 \times 13 \times 17 \times 19 \times 23=1338557220>10^9$。于是最终 $C=\{4,9,5,7,11,13,17,19,23\}$。根据这个 $C$ 造出 $A$ 再求解即可。

------------

### 代码

```cpp
#pragma GCC optimize(2)
#include <bits/stdc++.h>
#define ll long long
#define pb push_back
#define pii pair<int,int>
#define flsh fflush(stdout)
using namespace std;
const int N=117;
ll a[11]={0,1,5,14,19,26,37,50,67,86,109},b[11],c[N],mul=1,sum;
void exgcd(ll p,ll q,ll &x,ll &y) {
	if (!q) { x=1,y=0; return; }
	exgcd(q,p%q,x,y);
	swap(x,y),y-=x*(p/q);
}
ll crt() {
	for (ll i=1;i<=9;i++) mul*=a[i];
	for (ll i=1,d,x,y;i<=9;i++)
		d=mul/a[i],exgcd(d,a[i],x,y),sum=(sum+b[i]*d*(x+(x<0)*a[i]))%mul;
	return sum;
}
int main() {
	printf("108\n"),flsh;
	for (ll i=1;i<=9;i++) {
		for (ll j=a[i]+1;j<a[i+1];j++) printf("%lld ",j);
		printf("%lld ",a[i]);
	}
	printf("\n"),flsh;
	for (ll i=1;i<=108;i++) scanf("%lld",&c[i]);
	for (ll i=1;i<=9;i++) b[i]=c[a[i]]-a[i],a[i]=a[i+1]-a[i]; // 得到余数
	printf("%lld",crt()),flsh;
	return 0;
}
```

---

### 题解 4：ABC286F 题解

- 作者：DaiRuiChen007（UID 539618）
- 发布时间：2023-01-23 11:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/z3qmjexj

# ABC286F 题解 



## 思路分析

考虑把 $\{a_i\}$ 写成若干个置换环的形式，对于一个大小为 $k$ 的置换环，根据 $\{b_i\}$ 中的置换环的形态，我们能够得到 $n\bmod k$ 的余数的值。

构造一组互质的模数  $\{p_i\}$，使 $\prod p_i\ge 10^9,\sum p_i\le 110$，用 CRT 求解即可。

给一组合法的构造：$\{p_i\}=\{4,9,5,7,11,13,17,19,23\},\sum p_i=108,\prod p_i\approx 1.3\times 10^9$。

时间复杂度 $\Theta(m)$。

## 代码呈现

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int B=1338557220;
const int p[9]={4,9,5,7,11,13,17,19,23};
const int MAXN=111;
vector <int> id[9];
int a[MAXN],b[MAXN],x[9];
signed main() {
	for(int i=0;i<9;++i) {
		int d=B/p[i];
		for(int j=1;j<p[i];++j) {
			if((d*j)%p[i]==1) {
				x[i]=d*j;
				break;
			}
		}
	}
	int m=0;
	for(int i=0;i<9;++i) {
		for(int j=0;j<p[i];++j) {
			id[i].push_back(++m);
		}
		for(int j=0;j<p[i];++j) {
			a[id[i][j]]=id[i][(j+1)%p[i]];
		}
	}
	cout<<m<<endl;
	for(int i=1;i<=m;++i) cout<<a[i]<<" ";
	cout<<endl;
	for(int i=1;i<=m;++i) cin>>b[i];
	int ans=0; 
	for(int i=0;i<9;++i) {
		for(int r=0;r<p[i];++r) {
			if(b[id[i][0]]==id[i][r]) {
				ans=(ans+x[i]*r%B)%B;
			}
		}
	}
	cout<<ans<<endl;
	return 0;
}
```

---

### 题解 5：stO pb Orz

- 作者：Galois_Field_1048576（UID 360265）
- 发布时间：2023-01-22 19:20
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xpuxelju

> 构造一个排列 $\phi$（$|\phi| \le 110$）满足 $|\{\phi^x \mid x \in [0,10^9]\}| = 10^9+1$。
>
> 另外地，你需要构造映射 $f : \{\phi^x \mid x \in [0,10^9]\} \to [0,10^9]$，满足 $f(\phi^x) = x$。

题解：

不妨建有向图：$g : i \to \phi_i$。发现 $g$ 构成基环森林。显然对于每一个点都会有循环。对于基环树 $S \subseteq g$，对于每一个 $x \in S$，经过足够多（不超过 $110$）次 $\phi$，会陷入循环节为 $S$ 上环的大小的循环。而整个基环树的循环显然为这些循环节的 $\operatorname {lcm}$。于是，最优结构显然是基环森林 $g$ 全部由环组成。设所有环的大小组成的集合为 $A$，则 $A$ 需要满足如下条件：

* $\operatorname{lcm} A \geq 10^9$
* $\sum A \le 110$

，爆搜可得 $A = \{4, 5, 7, 9, 11, 13, 17, 19, 23\}$。于是得到了 $a_i$。

于是考虑 $f$ 的构造：发现 $\forall a \in A$，都可以简单地找到 $n \bmod a$，CRT 即可。

---

### 题解 6：[ABC286F] Guess The Number 2

- 作者：yemuzhe（UID 726577）
- 发布时间：2023-01-22 16:14
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/my0yf8dd

### 简化题意

- 本题是一道交互题。
- 首先你输出一个数 $M$，并满足 $1 \le M \le 110$。
- 然后你输出 $M$ 个数 $A _ i$，满足 $1 \le A _ i \le M$。
- 这时交互库会给出 $M$ 个数 $B _ i$，满足 $B _ i = f ^ N (i)$（$N$ 是交互库已经准备好的一个数，你不知道 $N$ 是多少）。
- 其中 $f (i) = A _ i$，$f ^ N (i) = f(f(f(\cdots f(f(i)))))$，其中有 $N$ 个 $f$。换句话说，$f ^ N (i) = A _ {A _ {A _ {A _ {\cdots _ {A _ i}}}}}$其中有 $N$ 个 $A$。
- 最后你要根据 $B _ i$ 猜出 $N$ 的值并输出。
- 在每一次输出完后，要另起一行并用 `std::cout << flush` 或 `fflush (stdout)`，否则可能会 `TLE`。
- $1 \le N \le 10 ^ 9$。

### 解题思路

#### Part 1：余数与环

首先，我们可以构造出由很多个「环」组成的 $A$ 数组。具体地，如 $M = 3$ 时，$A = [2, 3, 1]$，则称 $A$ 数组是「环状」的。

「环状」数组的作用是能知道 $(N - 1) \bmod M$ 的值。比如刚才举的例子，如果 $B = [3, 1, 2]$，则 $(N - 1) \bmod M = 1$。

因为我们发现，$N = 1$ 时 $B _ i = A _ i$。

当 $N = 2$ 时，$B _ 1 = f ^ 2 (1) = A _ {A _ 1} = A _ 2 = 3, B _ 2 = f ^ 2 (2) = A _ {A _ 2} = A _ 3 = 1, B _ 3 = f ^ 2 (3) = A _ {A _ 3} = A _ 1 = 2$。

$N$ 每增加 $1$，位置处于 $[2, M]$ 的数字全都往前移了一位，位置处于 $1$ 的数字则移到了 $M$ 的位置上，就像一个环。$N = k$ 和 $N = k + M$ 时的 $B$ 数组总是一样的。

于是，用刚才举的例子，当 $N = 3k + 2$ 时，$B = [3, 1, 2]$。

如何确定 $(N - 1) \bmod M$ 的值？可按规律发现，$(N - 1) \bmod M = B _ M - 1$。

#### Part 2：多环问题

虽然我们可以确定 $(N - 1) \bmod M$ 的值，但是还是不知道 $N$ 的值是多少。这可通过构造多个长度不等且互质的环来解决。

注意到 $1 \le N \le 10 ^ 9$。根据中国剩余定理，我们可知当这些不等且互质的环长的乘积 $\ge 10 ^ 9$ 时，就可求出 $N$ 的值。

具体来说，设有 $k$ 个环，第 $i$ 个环的长度为 $M _ i$，那么满足 $M = M _ 1 + M _ 2 + \cdots + M _ k \le 110$ 且 $M _ 1 M _ 2 \cdots M _ k \ge 10 ^ 9$。

又由于 $M _ i$ 之间两两互质，最终确定下来 $k = 9, M _ 1 = 4, M _ 2 = 9, M _ 3 = 5, M _ 4 = 7, M _ 5 = 11, M _ 6 = 13, M _ 7 = 17, M _ 8 = 19, M _ 9 = 23$。

这样，$\sum M _ i = 108, \prod M _ i = 1338557220$，符合要求。

**环的具体构成：**

```
2 3 4 1 6 7 8 9 10 11 12 13 5 15 16 17 18 14 20 21 22 23 24 25 19 27 28 29 30 31 32 33 34 35 36 26 38 39 40 41 42 43 44 45 46 47 48 49 37 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 50 68 69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 67 87 88 89 90 91 92 93 94 95 96 97 98 99 100 101 102 103 104 105 106 107 108 86
```

这样，设 $s _ i$ 为 $\sum \limits _ {j = 1} ^ i M _ j$，$r _ i$ 为 $(N - 1) \bmod M _ i$ 的值，则类似一个环的情况，$r _ i = B _ {S _ i} - S _ {i - 1} - 1$。

#### Part 3：中国剩余定理

不会中国剩余定理可以先去做一下中国剩余定理的[模板题](/problem/P1495)。

根据 Part 2，我们得到了一下同余方程组：
$$
\begin {cases}
N - 1 \equiv r _ 1 \pmod {M _ 1} \\
N - 1 \equiv r _ 2 \pmod {M _ 2} \\
\kern {3.141592653589793238462643383em} \vdots \\
N - 1 \equiv r _ k \pmod {M _ k}
\end {cases}
$$
其中 $r _ i$ 之间两两互质。于是我们可通过中国剩余定理求出 $N - 1$，最后输出答案 $N$。

具体地，设 $P$ 为 $\prod M _ i$，由于 $M _ i$ 不大，我们可暴力求出 ${P \over M _ i}$ 的乘法逆元 $\big ({P \over M _ i} \big) ^ {-1}$，$N - 1 = \bigg (\sum \limits _ {i = 1} ^ k {P \over M _ i} \big({P \over M _ i}\big) ^ {-1} r _ i \bigg ) \bmod P$。

### AC Code

```cpp
#include <cstdio>
#define n 9
#define N (int)11.4514
using namespace std;

const int p[N] = {0, 4, 9, 5, 7, 11, 13, 17, 19, 23}; // 选出的几个质数

int tot, a[N], s[N];
long long prod = 1, now, ans;

int main ()
{
    puts ("108"), fflush (stdout);
    for (int i = 1; i <= n; i ++)
    {
        s[i] = s[i - 1] + p[i], prod *= p[i]; // 处理前缀和与乘积
    }
    for (int i = 1; i <= n; i ++)
    {
        while (++ tot < s[i])
        {
            printf ("%d ", tot + 1);
        }
        printf ("%d ", s[i - 1] + 1);
    }
    puts (""), fflush (stdout), tot = 0;
    for (int i = 1; i <= n; i ++)
    {
        while (++ tot < s[i])
        {
            scanf ("%d", &a[i]);
        }
        scanf ("%d", &a[i]), a[i] -= s[i - 1] + 1;
    }
    for (int i = 1; i <= n; i ++)
    {
        for (int j = 1; j < p[i]; j ++)
        {
            if (prod / p[i] * j % p[i] == 1) // 中国剩余定理：j 是模 p[i] 意义下 prod / p[i] 的乘法逆元
            {
                now = prod / p[i] * j;
                break;
            }
        }
        ans = (ans + now * a[i]) % prod; // 中国剩余定理
    }
    printf ("%lld", ans + 1);
    return 0;
}
```

---

### 题解 7：ABC286F 题解

- 作者：Galex（UID 483037）
- 发布时间：2023-01-22 10:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/261troqp

如果将 $i\to a_i$ 连边，就会形成 $k$ 个长度为 $c_1,c_2,\cdots,c_k$ 的环。所以交互库相当于告诉我们了 $n \bmod c_1,n\bmod c_2,\cdots,n\bmod c_k$ 的值。这引导我们构造合适的 $k$ 和两两互质的 $c_1,c_2,\cdots,c_k$，然后使用中国剩余定理求解。

先看看题目中的限制条件：

- $1\le N \le 10^9$

意味着 $\prod c_i$ 需要 $> 10^9$，否则就不能确定唯一解（因为若存在一个 $x$ 满足条件，则 $x+\prod c_i$ 也必定满足条件）。

- $1 \le M \le 110$

意味着 $\sum c_i \le 110$。

然后就可以根据这两个条件去构造 $c_1,c_2,c_3,\cdots,c_k$ 了。不是很难，我最后得到的结果是 $\{4, 9, 5, 7, 11, 13, 17, 19, 23\}$。

最后根据 $c_1,c_2,\cdots,c_k$ 构造 $a_1,a_2,\cdots,a_M$，其中 $M=\sum c_i$，在我的构造中为 $108$。

若只有一个长为 $x$ 的环，则可以构造 $a_1=2,a_2=3,\cdots,a_{x-1}=x,a_x=1$，可得 $n\equiv b_x(\bmod x)$。那么，对于 $k$ 个环，我们一个一个构造即可。对于第 $i$ 个环，构造 $a_{1+v}=2+v,a_{2+v}=3+v,\cdots,a_{c_i-1+v}=c_i+v,a_{c_i+v}=1+v$，可得 $n\equiv b_{v+c_i}-v(\bmod c_i)$，其中 $v=\sum_{j=1}^{i-1} c_j$。

最后跑一遍中国剩余定理即可。

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;

int read() {
	int s = 0, f = 1;
	char ch = getchar();
	while (ch < '0' || ch > '9')
		f = (ch == '-' ? -1 : 1), ch = getchar();
	while (ch >= '0' && ch <= '9')
		s = (s << 1) + (s << 3) + (ch ^ 48), ch = getchar();
	return s * f;
}

int M = 108, a[115], b[115];
int cnt = 9, p[10] = {0, 4, 9, 5, 7, 11, 13, 17, 19, 23}, r[10];
int m[10], t[10];

int phi(int x) {
	int cnt = 0;
	for (int i = 1; i <= x; i++)
		cnt += (__gcd(i, x) == 1);
	return cnt;
}

int fpow(int a, int b, int p) {
	int ans = 1;
	while (b) {
		if (b & 1)
			ans = (ans * a) % p;
		a = (a * a) % p, b >>= 1;
	}
	return ans;
}

int CRT() {
	int M = 1;
	for (int i = 1; i <= cnt; i++)
		M *= p[i];
	for (int i = 1; i <= cnt; i++)
		m[i] = M / p[i], t[i] = fpow(m[i] % p[i], phi(p[i]) - 1, p[i]);
	int ans = 0;
	for (int i = 1; i <= cnt; i++)
		ans += m[i] * t[i] * r[i];
	return ans % M;
}

signed main() {
	cout << M << endl;
	for (int i = 1, cur = 0; i <= cnt; cur += p[i++]) {
		for (int j = 1; j < p[i]; j++)
			cout << (a[cur + j] = cur + j + 1) << ' ';
		cout << (a[cur + p[i]] = cur + 1) << ' ';
	}
	cout << endl;
	for (int i = 1; i <= M; i++)
		b[i] = read();
	for (int i = 1, cur = 0; i <= cnt; cur += p[i++])
		r[i] = b[cur + p[i]] - cur;
	cout << CRT() << endl;
	return 0;
}
```

---

